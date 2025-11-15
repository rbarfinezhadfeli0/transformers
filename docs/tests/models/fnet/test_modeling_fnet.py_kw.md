# Keywords: test_modeling_fnet.py

**File**: `tests/models/fnet/test_modeling_fnet.py`
**Keywords extracted**: 141

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `FNetConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import FNetConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_fnet.py_docs.md)

### `FNetConfigTester`

Occurrences: 2

Context: ...enizerFast,     )   # Override ConfigTester class FNetConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_fnet.py_docs.md)

### `FNetModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class FNetModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_fnet.py_docs.md)

### `FNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FNetModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_fnet.py_docs.md)

### `FNetModelTester`

Occurrences: 2

Context: ...rue(hasattr(config, "num_hidden_layers"))   class FNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...rue          return False      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_fnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_fnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FNet model."""  import unittest  from transformer...

[View in documentation](test_modeling_fnet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...hidden_layers"))   class FNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_fnet.py_docs.md)

### `_prepare_for_class`

Occurrences: 11

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_fnet.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             FNetModel,             ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...ce=torch_device,         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_fnet.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_fnet.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_fnet.py_docs.md)

### `choice_labels`

Occurrences: 12

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_fnet.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         if self.has_text_moda...

[View in documentation](test_modeling_fnet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = FNetModelTester(self)         self.config_tester = FNetConfigTester(self, config_class=FNetConfig,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ship_logits.shape, (self.batch_size, 2))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_pretraining(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...rt_seq_length=self.seq_length,         )      def create_and_check_model(self, config, input_ids, token_type_ids, sequence...

[View in documentation](test_modeling_fnet.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ...ter class FNetConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_fnet.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_fnet.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_fnet.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_fnet.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...nput_ids)[0]          vocab_size = 32000          expected_shape = torch.Size((1, 6, vocab_size))         self.ass...

[View in documentation](test_modeling_fnet.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[[-1.7819, -7.7384, ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_fnet.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...me = "google/fnet-base"         model = FNetModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_fnet.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_fnet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ....config_class(**self.inputs_dict)         if self.has_text_modality:             self.parent.assertTrue(hasattr(confi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...n_layers=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_size"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_fnet.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...l(**inputs)          output = outputs[0]          hidden_states = outputs.hidden_states[0]          hidden_states...

[View in documentation](test_modeling_fnet.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_fnet.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_fnet.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_fnet.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `inputs_dict`

Occurrences: 20

Context: ...(self):         config = self.config_class(**self.inputs_dict)         if self.has_text_modality:             s...

[View in documentation](test_modeling_fnet.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_fnet.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...p Tests      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import FNetConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_fnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_fnet.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...        return_tensors="pt",             padding="max_length",             max_length=512,         )          ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_fnet.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_fnet.py_docs.md)

### `model_class`

Occurrences: 16

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_fnet.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/fnet-base"         model = FNetModel.fr...

[View in documentation](test_modeling_fnet.py_docs.md)

### `model_tester`

Occurrences: 20

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_fnet.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_fnet.py_docs.md)

### `next_sentence_label`

Occurrences: 2

Context: ...ids,             labels=token_labels,             next_sentence_label=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_fnet.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_fnet.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_fnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_hidden_layers"))   class FNetModelTester:     def __init__(    ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = True          # no need to test all models as d...

[View in documentation](test_modeling_fnet.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_hidden_states": True})              tuple_inputs = self._prepar...

[View in documentation](test_modeling_fnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": F...

[View in documentation](test_modeling_fnet.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_fnet.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_fnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_fnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_fnet.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_fnet.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_fnet.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import require_tokenizers, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_fnet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sformers.testing_utils import require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_fnet.py_docs.md)

### `retain_grad`

Occurrences: 1

Context: ...= outputs.hidden_states[0]          hidden_states.retain_grad()          output.flatten()[0].backward(retain_gr...

[View in documentation](test_modeling_fnet.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_fnet.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_fnet.py_docs.md)

### `return_labels`

Occurrences: 8

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_fnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...",             "this is his [MASK].",             return_tensors="pt",             padding="max_length",          ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_fnet.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_fnet.py_docs.md)

### `seq_relationship_logits`

Occurrences: 1

Context: ...cab_size))         self.parent.assertEqual(result.seq_relationship_logits.shape, (self.batch_size, 2))      def create_and_...

[View in documentation](test_modeling_fnet.py_docs.md)

### `sequence_labels`

Occurrences: 15

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_fnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...self.assertIsNotNone(hidden_states.grad)      def setUp(self):         self.model_tester = FNetModelTeste...

[View in documentation](test_modeling_fnet.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...    # Overridden Tests     @unittest.skip     def test_attention_outputs(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=FNetConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...izers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_inference_for_masked_lm`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_for_masked_lm(self):         model = FNetForMaskedLM.from_pretr...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_inference_for_next_sentence_prediction`

Occurrences: 1

Context: ...ife", "job", "story", "name"])      @slow     def test_inference_for_next_sentence_prediction(self):         model = FNetForNextSentencePredict...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_inference_long_sentence`

Occurrences: 1

Context: ...=1e-4)      @slow     @require_tokenizers     def test_inference_long_sentence(self):         tokenizer = FNetTokenizerFast.from...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_inference_model`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_model(self):         model = FNetModel.from_pretrained(...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/fnet-base"   ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ..._use_reentrant_false(self):         pass      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ..._inputs, {"output_hidden_states": True})      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_fnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_tokenizers, require_torch, slow, t...

[View in documentation](test_modeling_fnet.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_fnet.py_docs.md)

### `token_labels`

Occurrences: 14

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_fnet.py_docs.md)

### `token_type_ids`

Occurrences: 27

Context: ...size, self.seq_length], self.vocab_size)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_fnet.py_docs.md)

### `torch`

Occurrences: 30

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_fnet.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...s import require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tpu_short_seq_length`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             tpu_short_seq_length=self.seq_length,         )      def create_and_ch...

[View in documentation](test_modeling_fnet.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...the PyTorch FNet model."""  import unittest  from transformers import FNetConfig, is_torch_available from transf...

[View in documentation](test_modeling_fnet.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ormers import FNetConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_fnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_tokenizers, require_torch, slow, t...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_fnet.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_fnet.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_fnet.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_fnet.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ting suite for the PyTorch FNet model."""  import unittest  from transformers import FNetConfig, is_torch_av...

[View in documentation](test_modeling_fnet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_fnet.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_fnet.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...          self.parent.assertTrue(hasattr(config, "vocab_size"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_fnet.py_docs.md)

