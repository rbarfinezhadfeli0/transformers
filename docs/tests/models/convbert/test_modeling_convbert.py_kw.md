# Keywords: test_modeling_convbert.py

**File**: `tests/models/convbert/test_modeling_convbert.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import ConvBertConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertForMultipleChoice`

Occurrences: 3

Context: ...ING_MAPPING,         ConvBertForMaskedLM,         ConvBertForMultipleChoice,         ConvBertForQuestionAnswering,         Co...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertForQuestionAnswering`

Occurrences: 4

Context: ...kedLM,         ConvBertForMultipleChoice,         ConvBertForQuestionAnswering,         ConvBertForSequenceClassification,      ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertForSequenceClassification`

Occurrences: 5

Context: ...ce,         ConvBertForQuestionAnswering,         ConvBertForSequenceClassification,         ConvBertForTokenClassification,         ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertForTokenClassification`

Occurrences: 4

Context: ...       ConvBertForSequenceClassification,         ConvBertForTokenClassification,         ConvBertModel,     )   class ConvBertMod...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertModel`

Occurrences: 7

Context: ...,         ConvBertForTokenClassification,         ConvBertModel,     )   class ConvBertModelTester:     def __ini...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertModelIntegrationTest`

Occurrences: 1

Context: ...d_lm(config, *inputs_dict)   @require_torch class ConvBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ConvBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ConvBertModelTester`

Occurrences: 2

Context: ...ssification,         ConvBertModel,     )   class ConvBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_convbert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ConvBERT model."""  import unittest  from transfo...

[View in documentation](test_modeling_convbert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `YituTech`

Occurrences: 2

Context: ...odel_from_pretrained(self):         model_name = "YituTech/conv-bert-base"         model = ConvBertModel.fro...

[View in documentation](test_modeling_convbert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Model,     )   class ConvBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_convbert.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             ConvBertModel,         ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...4432, -0.5432]]]         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_convbert.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_convbert.py_docs.md)

### `choice_labels`

Occurrences: 13

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_convbert.py_docs.md)

### `chunk_length`

Occurrences: 7

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_convbert.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ConvBertConfig, hidden_size=37)      def test_con...

[View in documentation](test_modeling_convbert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = ConvBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=ConvBertConfig,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `correct_outlen`

Occurrences: 5

Context: ...      if self.is_encoder_decoder:                 correct_outlen = 5                  # loss is at first position ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_convbert.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...               # cross attentions                 cross_attentions = outputs.cross_attentions                 self.a...

[View in documentation](test_modeling_convbert.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...             # decoder attentions                 decoder_attentions = outputs.decoder_attentions                 self...

[View in documentation](test_modeling_convbert.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_convbert.py_docs.md)

### `decoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_convbert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_convbert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_convbert.py_docs.md)

### `encoder_key_length`

Occurrences: 6

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_convbert.py_docs.md)

### `encoder_seq_length`

Occurrences: 9

Context: ...el_tester, "decoder_seq_length", seq_len)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_convbert.py_docs.md)

### `end_logits`

Occurrences: 3

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_convbert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_convbert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...            output = model(input_ids)[0]          expected_shape = torch.Size((1, 6, 768))         self.assertEqua...

[View in documentation](test_modeling_convbert.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[[-0.0864, -0.4898, ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_convbert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ech/conv-bert-base"         model = ConvBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_convbert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_convbert.py_docs.md)

### `head_ratio`

Occurrences: 1

Context: ...tester.prepare_config_and_inputs()         config.head_ratio = 4         self.model_tester.create_and_check_fo...

[View in documentation](test_modeling_convbert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_convbert.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_convbert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_convbert.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `input_mask`

Occurrences: 19

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_convbert.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...   batch_size = 2         seq_length = 10         inputs_embeds = torch.rand([batch_size, seq_length, 768], devic...

[View in documentation](test_modeling_convbert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_convbert.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_convbert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions             self.assertEq...

[View in documentation](test_modeling_convbert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nittest  from transformers import ConvBertConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_convbert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_convbert.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_convbert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_convbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_convbert.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...ength * self.model_tester.num_hashes          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_convbert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "YituTech/conv-bert-base"         model = ConvB...

[View in documentation](test_modeling_convbert.py_docs.md)

### `model_tester`

Occurrences: 38

Context: ... else {}     )      def setUp(self):         self.model_tester = ConvBertModelTester(self)         self.config_t...

[View in documentation](test_modeling_convbert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_convbert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_convbert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_convbert.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_hidden_states_types`

Occurrences: 2

Context: ...ass))              if hasattr(self.model_tester, "num_hidden_states_types"):                 added_hidden_states = self.mod...

[View in documentation](test_modeling_convbert.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ncoder_key_length],                 )             out_len = len(outputs)              if self.is_encoder_de...

[View in documentation](test_modeling_convbert.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_convbert.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...gits instead of only 1 output                 if "past_key_values" in outputs:                     correct_outlen +...

[View in documentation](test_modeling_convbert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_convbert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_convbert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_convbert.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 1

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_convbert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_convbert.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_convbert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_convbert.py_docs.md)

### `self_attentions`

Occurrences: 4

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_convbert.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_convbert.py_docs.md)

### `sequence_labels`

Occurrences: 15

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_convbert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = ConvBertModelT...

[View in documentation](test_modeling_convbert.py_docs.md)

### `start_logits`

Occurrences: 3

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=ConvBertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = ConvBertModel.from_pretrai...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_model_for_input_embeds`

Occurrences: 1

Context: ..., encoder_key_length],                 )      def test_model_for_input_embeds(self):         batch_size = 2         seq_length ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "YituTech/conv-bert-b...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_convbert.py_docs.md)

### `test_reducing_attention_heads`

Occurrences: 1

Context: ...h_size, seq_length, config.hidden_size))      def test_reducing_attention_heads(self):         config, *inputs_dict = self.model_...

[View in documentation](test_modeling_convbert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_convbert.py_docs.md)

### `token_labels`

Occurrences: 14

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_convbert.py_docs.md)

### `token_type_ids`

Occurrences: 28

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_convbert.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_convbert.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_convbert.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...PyTorch ConvBERT model."""  import unittest  from transformers import ConvBertConfig, is_torch_available from tr...

[View in documentation](test_modeling_convbert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...rs import ConvBertConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_convbert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_convbert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_convbert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_convbert.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch ConvBERT model."""  import unittest  from transformers import ConvBertConfig, is_torc...

[View in documentation](test_modeling_convbert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_convbert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_convbert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_convbert.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_convbert.py_docs.md)

