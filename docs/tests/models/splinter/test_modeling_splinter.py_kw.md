# Keywords: test_modeling_splinter.py

**File**: `tests/models/splinter/test_modeling_splinter.py`
**Keywords extracted**: 128

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_splinter.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...     model.eval()              # Wrap model in nn.DataParallel             model = nn.DataParallel(model)       ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `FeatureExtractionPipelineTests`

Occurrences: 1

Context: ...urn True         elif pipeline_test_case_name == "FeatureExtractionPipelineTests" and tokenizer_name.endswith("Fast"):            ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_splinter.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_splinter.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Splinter model."""  import copy import unittest  ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterConfig`

Occurrences: 3

Context: ...):     import torch      from transformers import SplinterConfig, SplinterForPreTraining, SplinterForQuestionAnswe...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterForPreTraining`

Occurrences: 14

Context: ...rch      from transformers import SplinterConfig, SplinterForPreTraining, SplinterForQuestionAnswering, SplinterModel   cl...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterForQuestionAnswering`

Occurrences: 6

Context: ...rs import SplinterConfig, SplinterForPreTraining, SplinterForQuestionAnswering, SplinterModel   class SplinterModelTester:     d...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterModel`

Occurrences: 5

Context: ...nterForPreTraining, SplinterForQuestionAnswering, SplinterModel   class SplinterModelTester:     def __init__(   ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterModelIntegrationTest`

Occurrences: 1

Context: ...ntrant(self):         pass   @require_torch class SplinterModelIntegrationTest(unittest.TestCase):     @slow     def test_splint...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SplinterModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_splinter.py_docs.md)

### `SplinterModelTester`

Occurrences: 2

Context: ...linterForQuestionAnswering, SplinterModel   class SplinterModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...ning):                     with self.assertRaises(TypeError):                         # question_positions mu...

[View in documentation](test_modeling_splinter.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...plinterModel   class SplinterModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_splinter.py_docs.md)

### `_prepare_for_class`

Occurrences: 3

Context: ...       return True          return False      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_splinter.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             SplinterModel,         ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...f __init__(         self,         parent,         batch_size=13,         num_questions=3,         seq_length=7...

[View in documentation](test_modeling_splinter.py_docs.md)

### `common`

Occurrences: 1

Context: ...self.assertIsNotNone(model)      # overwrite from common since `SplinterForPreTraining` could contain diff...

[View in documentation](test_modeling_splinter.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_splinter.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = SplinterModelTester(self)         self.config_tester = ConfigTester(self, config_class=SplinterConfig,...

[View in documentation](test_modeling_splinter.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_splinter.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_pretraining(         self,         config,         input_ids,...

[View in documentation](test_modeling_splinter.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_splinter.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ions, end_positions, question_positions)      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_splinter.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...r_input_ids = inputs["input_ids"]                 decoder_input_ids = inputs.get("decoder_input_ids", encoder_input_i...

[View in documentation](test_modeling_splinter.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_splinter.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_splinter.py_docs.md)

### `end_logits`

Occurrences: 9

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_splinter.py_docs.md)

### `end_positions`

Occurrences: 23

Context: ...cab_size)          start_positions = None         end_positions = None         question_positions = None         ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `end_positions_with_padding`

Occurrences: 2

Context: ...ch.tensor([[7, 10, 0]], dtype=torch.long)         end_positions_with_padding = torch.tensor([7, 12, 0], dtype=torch.long)     ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...     )         output = model(input_ids)          expected_shape = torch.Size((1, 16))         self.assertEqual(ou...

[View in documentation](test_modeling_splinter.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_splinter.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ..."tau/splinter-base"         model = SplinterModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         question_token_id=1,         num_hidd...

[View in documentation](test_modeling_splinter.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_splinter.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ... model's         # config is used for the losse's ignore_index in SplinterForPreTraining,         # we add this ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_splinter.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_splinter.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...input_ids[:, 1] = self.question_token_id          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ..._positions,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...puts_dict, model_class))              if not self.is_encoder_decoder:                 input_ids = inputs["input_ids"] ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...k, v in inputs_dict.items():             if torch.is_tensor(v):                 inputs_dict[k] = v.to(0)     ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt copy import unittest  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_splinter.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   num_questions=3,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_splinter.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_splinter.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_splinter.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_splinter.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...se      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_splinter.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "tau/splinter-base"         model = SplinterMod...

[View in documentation](test_modeling_splinter.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...sitions"] = torch.zeros(                     self.model_tester.batch_size,                     self.model_tester...

[View in documentation](test_modeling_splinter.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 if isinstance(model, SplinterF...

[View in documentation](test_modeling_splinter.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..._token_id=1,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_splinter.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_splinter.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...den_size=32,         question_token_id=1,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_splinter.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `num_questions`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         num_questions=3,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_splinter.py_docs.md)

### `output_with_padding`

Occurrences: 2

Context: ...n_positions=question_positions,         )         output_with_padding = model(             input_ids,             start...

[View in documentation](test_modeling_splinter.py_docs.md)

### `output_with_positions`

Occurrences: 3

Context: ...tput_without_positions = model(input_ids)         output_with_positions = model(input_ids, question_positions=question_po...

[View in documentation](test_modeling_splinter.py_docs.md)

### `output_without_positions`

Occurrences: 3

Context: ... [3, 4, 0], [6, 0, 0]], dtype=torch.long)         output_without_positions = model(input_ids)         output_with_positions ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...      # and their start and end positions. As the pad_token_id of the model's         # config is used for the l...

[View in documentation](test_modeling_splinter.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"feature-extraction": SplinterModel,...

[View in documentation](test_modeling_splinter.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 3

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_splinter.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_splinter.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...e, self.num_questions, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_splinter.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_splinter.py_docs.md)

### `question_positions`

Occurrences: 24

Context: ...tions = None         end_positions = None         question_positions = None         if self.use_labels:             st...

[View in documentation](test_modeling_splinter.py_docs.md)

### `question_positions_with_padding`

Occurrences: 2

Context: ...orch.tensor([7, 12, 0], dtype=torch.long)         question_positions_with_padding = torch.tensor([[1, 5, 0]], dtype=torch.long)    ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `question_token_id`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=32,         question_token_id=1,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_splinter.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_splinter.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device  fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_multi_gpu, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_splinter.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_splinter.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_splinter.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...  batch_size=13,         num_questions=3,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_splinter.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = SplinterModelT...

[View in documentation](test_modeling_splinter.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `start_positions`

Occurrences: 23

Context: ... self.seq_length], self.type_vocab_size)          start_positions = None         end_positions = None         quest...

[View in documentation](test_modeling_splinter.py_docs.md)

### `start_positions_with_padding`

Occurrences: 2

Context: ... torch.tensor([[1, 5]], dtype=torch.long)         start_positions_with_padding = torch.tensor([[7, 10, 0]], dtype=torch.long)   ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=SplinterConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...uire_torch_multi_gpu, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...            model(**inputs)[0]      @slow     def test_model_from_pretrained(self):         model_name = "tau/splinter-base"  ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...s an output.     @require_torch_multi_gpu     def test_multi_gpu_data_parallel_forward(self):         from torch import nn          conf...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_pretraining`

Occurrences: 1

Context: ...argmax(output.end_logits), 12)      @slow     def test_splinter_pretraining(self):         model = SplinterForPreTraining.fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_pretraining_loss`

Occurrences: 1

Context: ...s=end_positions,             )      @slow     def test_splinter_pretraining_loss(self):         model = SplinterForPreTraining.fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_pretraining_loss_requires_question_positions`

Occurrences: 1

Context: ...(output.end_logits[0, 1]), 12)      @slow     def test_splinter_pretraining_loss_requires_question_positions(self):         model = SplinterForPreTraining.fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_pretraining_loss_with_padding`

Occurrences: 1

Context: ...output.loss.item(), 0.0024, 4)      @slow     def test_splinter_pretraining_loss_with_padding(self):         model = SplinterForPreTraining.fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_pretraining_prepare_question_positions`

Occurrences: 1

Context: ...(model.config.pad_token_id, 0)      @slow     def test_splinter_pretraining_prepare_question_positions(self):         model = SplinterForPreTraining.fro...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_splinter_question_answering`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_splinter_question_answering(self):         model = SplinterForQuestionAnsweri...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ... after deprecated args are removed"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ... after deprecated args are removed"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass   @require_torch class Splint...

[View in documentation](test_modeling_splinter.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_splinter.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_splinter.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_splinter.py_docs.md)

### `torch`

Occurrences: 55

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import SplinterConfig, Spl...

[View in documentation](test_modeling_splinter.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...ort require_torch, require_torch_multi_gpu, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_splinter.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...nter model."""  import copy import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_splinter.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch, require_torch_multi_gpu, sl...

[View in documentation](test_modeling_splinter.py_docs.md)

### `type_sequence_label_size`

Occurrences: 5

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_splinter.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_splinter.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...he PyTorch Splinter model."""  import copy import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_splinter.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_splinter.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_splinter.py_docs.md)

### `use_reentrant`

Occurrences: 2

Context: ...)      @unittest.skip(         "Splinter GC with `use_reentrant` fails after #38751, FIXME raushan after deprecat...

[View in documentation](test_modeling_splinter.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_splinter.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         question_toke...

[View in documentation](test_modeling_splinter.py_docs.md)

