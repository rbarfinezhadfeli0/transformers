# Keywords: test_modeling_visual_bert.py

**File**: `tests/models/visual_bert/test_modeling_visual_bert.py`
**Keywords extracted**: 147

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VisualBERT model."""  import copy import unittest...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertConfig`

Occurrences: 3

Context: ...rt copy import unittest  from transformers import VisualBertConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertForMultipleChoice`

Occurrences: 6

Context: ...ort torch      from transformers import (         VisualBertForMultipleChoice,         VisualBertForPreTraining,         Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertForPreTraining`

Occurrences: 5

Context: ...rt (         VisualBertForMultipleChoice,         VisualBertForPreTraining,         VisualBertForQuestionAnswering,         ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertForQuestionAnswering`

Occurrences: 5

Context: ...Choice,         VisualBertForPreTraining,         VisualBertForQuestionAnswering,         VisualBertForRegionToPhraseAlignment,   ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertForRegionToPhraseAlignment`

Occurrences: 5

Context: ...,         VisualBertForQuestionAnswering,         VisualBertForRegionToPhraseAlignment,         VisualBertForVisualReasoning,         Vi...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertForVisualReasoning`

Occurrences: 5

Context: ...    VisualBertForRegionToPhraseAlignment,         VisualBertForVisualReasoning,         VisualBertModel,     )   class VisualBer...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertModel`

Occurrences: 5

Context: ...nt,         VisualBertForVisualReasoning,         VisualBertModel,     )   class VisualBertModelTester:     def __i...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertModelIntegrationTest`

Occurrences: 1

Context: ..._false(self):         pass   @require_torch class VisualBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertModelTest`

Occurrences: 1

Context: ...sual_seq_length)         )   @require_torch class VisualBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `VisualBertModelTester`

Occurrences: 2

Context: ...Reasoning,         VisualBertModel,     )   class VisualBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...del,     )   class VisualBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `_prepare_for_class`

Occurrences: 5

Context: ...rtModel} if is_torch_available() else {}      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             VisualBertModel,       ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...9939, -5.9297]]]         )          torch.testing.assert_close(output.prediction_logits[:, :3, :3], expected_sli...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ..._seq_length, self.visual_embedding_dim])          attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `batch_size`

Occurrences: 42

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         visual_seq_leng...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `chunk_length`

Occurrences: 10

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VisualBertConfig, hidden_size=37)      def test_a...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = VisualBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=VisualBertConfi...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_for_flickr`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_flickr(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_multiple_choice(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_for_nlvr`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_nlvr(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...seq_length, self.hidden_size),         )      def create_and_check_for_pretraining(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_for_vqa`

Occurrences: 2

Context: ..._seq_length, self.vocab_size),         )      def create_and_check_for_vqa(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...bels})         return config, input_dict      def create_and_check_model(self, config, input_dict):         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `encoder_key_length`

Occurrences: 5

Context: ...sual_seq_len is not None else 0         )         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `encoder_seq_length`

Occurrences: 10

Context: ...model_tester, "visual_seq_length", None)          encoder_seq_length = (seq_len if seq_len is not None else 0) + (    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...           )          vocab_size = 30522          expected_shape = torch.Size((1, 16, vocab_size))         self.as...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...prediction_logits.shape, expected_shape)          expected_slice = torch.tensor(             [[[-5.1858, -5.1903, ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `flickr_labels`

Occurrences: 3

Context: ...         ),             dim=-1,         )         flickr_labels = None         if self.use_labels:             fl...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...p/visualbert-vqa"         model = VisualBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...= num_choices         self.scope = scope      def get_config(self):         return VisualBertConfig(          ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `ids_tensor`

Occurrences: 12

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `input_dict`

Occurrences: 24

Context: ...quence_label_size,             )          config, input_dict = self.prepare_config_and_inputs_for_common()    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `inputs_dict`

Occurrences: 33

Context: ...lable() else {}      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         input...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...          num_labels=self.num_labels,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions             self.assertEq...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ttest  from transformers import VisualBertConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...eq_length=7,         visual_seq_length=5,         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.seq_len...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `masked_lm_labels`

Occurrences: 3

Context: ..._config_and_inputs_for_pretraining(self):         masked_lm_labels = None         sentence_image_labels = None      ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         visual_embedding_dim=20,         typ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `model_class`

Occurrences: 21

Context: ...{}      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "uclanlp/visualbert-vqa"         model = Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `model_tester`

Occurrences: 58

Context: ...    inputs_dict[key].unsqueeze(1).expand(-1, self.model_tester.num_choices, -1).contiguous()                    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `nlvr_labels`

Occurrences: 3

Context: ...prepare_config_and_inputs_for_nlvr(self):         nlvr_labels = None          if self.use_labels:             n...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `no_grad`

Occurrences: 8

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_choices`

Occurrences: 13

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ... dtype=torch.long)         attention_mask = torch.ones_like(input_ids)         token_type_ids = torch.ones_li...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ncoder_key_length],                 )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"feature-extraction": VisualBertModel} if is_t...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prediction_logits`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.prediction_logits.shape,             (self.batch_size, self.seq_len...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 8

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_common(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_flickr`

Occurrences: 2

Context: ...bels})         return config, input_dict      def prepare_config_and_inputs_for_flickr(self):         region_to_phrase_position = torch....

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_multiple_choice`

Occurrences: 2

Context: ...els})          return config, input_dict      def prepare_config_and_inputs_for_multiple_choice(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_nlvr`

Occurrences: 2

Context: ...bels})         return config, input_dict      def prepare_config_and_inputs_for_nlvr(self):         nlvr_labels = None          if sel...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_pretraining`

Occurrences: 2

Context: ..._mask": visual_attention_mask,         }      def prepare_config_and_inputs_for_pretraining(self):         masked_lm_labels = None         se...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `prepare_config_and_inputs_for_vqa`

Occurrences: 2

Context: ...             "labels": labels,         }      def prepare_config_and_inputs_for_vqa(self):         vqa_labels = None          if self...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `region_to_phrase_position`

Occurrences: 4

Context: ...epare_config_and_inputs_for_flickr(self):         region_to_phrase_position = torch.cat(             (                 ids_te...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `self_attentions`

Occurrences: 4

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `sentence_image_labels`

Occurrences: 5

Context: ...ng(self):         masked_lm_labels = None         sentence_image_labels = None          if self.use_labels:             m...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `seq_length`

Occurrences: 25

Context: ...f,         parent,         batch_size=13,         seq_length=7,         visual_seq_length=5,         is_traini...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 2

Context: ...orch.Size((1, 2))         self.assertEqual(output.seq_relationship_logits.shape, expected_shape_2)          expected_slice_...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = VisualBertMode...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ..._class=VisualBertConfig, hidden_size=37)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ..., encoder_key_length],                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_inference_nlvr`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_nlvr(self):         model = VisualBertForVisualReasoni...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_inference_vcr`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_vcr(self):         model = VisualBertForMultipleChoic...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_inference_vqa`

Occurrences: 1

Context: ...slice_2, rtol=1e-4, atol=1e-4)      @slow     def test_inference_vqa(self):         model = VisualBertForQuestionAnswe...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_inference_vqa_coco_pre`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_vqa_coco_pre(self):         model = VisualBertForPreTraining.f...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_for_flickr`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_model_for_flickr(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_for_multiple_choice`

Occurrences: 1

Context: ...e_and_check_for_nlvr(*config_and_inputs)      def test_model_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_for_nlvr`

Occurrences: 1

Context: ...te_and_check_for_vqa(*config_and_inputs)      def test_model_for_nlvr(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_for_vqa`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_model_for_vqa(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...for_flickr(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "uclanlp/visualbert-v...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch class Visual...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lBertConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ....long, device=torch_device             )          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `torch`

Occurrences: 89

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         VisualBer...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `total_length`

Occurrences: 6

Context: ...VisualBertForRegionToPhraseAlignment:             total_length = self.model_tester.seq_length + self.model_teste...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...BERT model."""  import copy import unittest  from transformers import VisualBertConfig, is_torch_available from ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import VisualBertConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...dding_dim=20,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 9

Context: ...ngs=512,         visual_embedding_dim=20,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... PyTorch VisualBERT model."""  import copy import unittest  from transformers import VisualBertConfig, is_to...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `use_attention_mask`

Occurrences: 5

Context: ...l_seq_length=5,         is_training=True,         use_attention_mask=True,         use_visual_attention_mask=True,    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `use_labels`

Occurrences: 8

Context: ...,         use_visual_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `use_token_type_ids`

Occurrences: 5

Context: ...,         use_visual_attention_mask=True,         use_token_type_ids=True,         use_visual_token_type_ids=True,    ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `use_visual_attention_mask`

Occurrences: 5

Context: ...ng=True,         use_attention_mask=True,         use_visual_attention_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `use_visual_token_type_ids`

Occurrences: 5

Context: ...sk=True,         use_token_type_ids=True,         use_visual_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_attention_mask`

Occurrences: 20

Context: ..., dtype=torch.long, device=torch_device)          visual_attention_mask = None         if self.use_visual_attention_mask:...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_embedding_dim`

Occurrences: 8

Context: ...0.1,         max_position_embeddings=512,         visual_embedding_dim=20,         type_vocab_size=16,         type_sequ...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_embeds`

Occurrences: 19

Context: ..._size, self.seq_length], self.vocab_size)         visual_embeds = floats_tensor([self.batch_size, self.visual_seq...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_seq_len`

Occurrences: 3

Context: ...tr(self.model_tester, "seq_length", None)         visual_seq_len = getattr(self.model_tester, "visual_seq_length",...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_seq_length`

Occurrences: 24

Context: ...     batch_size=13,         seq_length=7,         visual_seq_length=5,         is_training=True,         use_attentio...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `visual_token_type_ids`

Occurrences: 21

Context: ... self.seq_length], self.type_vocab_size)          visual_token_type_ids = None         if self.use_visual_token_type_ids:...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_visual_bert.py_docs.md)

### `vqa_labels`

Occurrences: 3

Context: ... prepare_config_and_inputs_for_vqa(self):         vqa_labels = None          if self.use_labels:             v...

[View in documentation](test_modeling_visual_bert.py_docs.md)

