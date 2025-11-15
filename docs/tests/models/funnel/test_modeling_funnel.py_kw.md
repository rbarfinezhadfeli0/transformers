# Keywords: test_modeling_funnel.py

**File**: `tests/models/funnel/test_modeling_funnel.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_funnel.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...e()         else {}     )      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelBaseModel`

Occurrences: 5

Context: ... (         MODEL_FOR_PRETRAINING_MAPPING,         FunnelBaseModel,         FunnelForMaskedLM,         FunnelForMult...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelBaseModelTest`

Occurrences: 1

Context: ...      weight.data.fill_(3)   @require_torch class FunnelBaseModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelConfig`

Occurrences: 4

Context: ...ense.   import unittest  from transformers import FunnelConfig, FunnelTokenizer, is_torch_available from transfo...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelForMultipleChoice`

Occurrences: 3

Context: ...nnelBaseModel,         FunnelForMaskedLM,         FunnelForMultipleChoice,         FunnelForPreTraining,         FunnelForQ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelForPreTraining`

Occurrences: 3

Context: ...askedLM,         FunnelForMultipleChoice,         FunnelForPreTraining,         FunnelForQuestionAnswering,         Funn...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelForQuestionAnswering`

Occurrences: 4

Context: ...ipleChoice,         FunnelForPreTraining,         FunnelForQuestionAnswering,         FunnelForSequenceClassification,        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelForSequenceClassification`

Occurrences: 5

Context: ...ning,         FunnelForQuestionAnswering,         FunnelForSequenceClassification,         FunnelForTokenClassification,         Fu...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelForTokenClassification`

Occurrences: 4

Context: ...         FunnelForSequenceClassification,         FunnelForTokenClassification,         FunnelModel,     )   class FunnelModelTe...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelModel`

Occurrences: 7

Context: ...on,         FunnelForTokenClassification,         FunnelModel,     )   class FunnelModelTester:     """You can ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelModelIntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class FunnelModelIntegrationTest(unittest.TestCase):     def test_inference_tiny_m...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FunnelModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelModelTester`

Occurrences: 4

Context: ...lassification,         FunnelModel,     )   class FunnelModelTester:     """You can also import this e.g, from .test_...

[View in documentation](test_modeling_funnel.py_docs.md)

### `FunnelTokenizer`

Occurrences: 2

Context: ... unittest  from transformers import FunnelConfig, FunnelTokenizer, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_funnel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_funnel.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eling_funnel import FunnelModelTester"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_funnel.py_docs.md)

### `_mock_init_weights`

Occurrences: 2

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_funnel.py_docs.md)

### `_prepare_for_class`

Occurrences: 3

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_funnel.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         activation_dropout=0.0,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             FunnelModel,           ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...mean = torch.tensor(0.8052)         torch.testing.assert_close(output.sum(), expected_output_sum, rtol=1e-4, ato...

[View in documentation](test_modeling_funnel.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...t="gelu_new",         hidden_dropout=0.1,         attention_dropout=0.1,         activation_dropout=0.0,         max_...

[View in documentation](test_modeling_funnel.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_funnel.py_docs.md)

### `block_sizes`

Occurrences: 6

Context: ...  use_labels=True,         vocab_size=99,         block_sizes=[1, 1, 2],         num_decoder_layers=1,         ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `choice_labels`

Occurrences: 13

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_funnel.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=FunnelConfig)      def test_config(self):        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...del_tester = FunnelModelTester(self)         self.config_tester = ConfigTester(self, config_class=FunnelConfig)  ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_base_model`

Occurrences: 2

Context: ...ch_size, self.seq_length, self.d_model))      def create_and_check_base_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_masked_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_multiple_choice(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_pretraining`

Occurrences: 2

Context: ...ape, (self.batch_size, 2, self.d_model))      def create_and_check_for_pretraining(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_sequence_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...izer_std=self.initializer_std,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `d_head`

Occurrences: 5

Context: ...=1,         d_model=32,         n_head=4,         d_head=8,         d_inner=37,         hidden_act="gelu_n...

[View in documentation](test_modeling_funnel.py_docs.md)

### `d_inner`

Occurrences: 5

Context: ...l=32,         n_head=4,         d_head=8,         d_inner=37,         hidden_act="gelu_new",         hidden...

[View in documentation](test_modeling_funnel.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...=[1, 1, 2],         num_decoder_layers=1,         d_model=32,         n_head=4,         d_head=8,         d...

[View in documentation](test_modeling_funnel.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_funnel.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_funnel.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...e decoder).         if not base:             self.expected_num_hidden_layers = self.num_hidden_layers + 2      def prepare_con...

[View in documentation](test_modeling_funnel.py_docs.md)

### `expected_output_mean`

Occurrences: 6

Context: ...cted_output_sum = torch.tensor(2344.8352)         expected_output_mean = torch.tensor(0.8052)         torch.testing.asse...

[View in documentation](test_modeling_funnel.py_docs.md)

### `expected_output_sum`

Occurrences: 6

Context: ... token_type_ids=token_type_ids)[0].abs()          expected_output_sum = torch.tensor(2344.8352)         expected_output...

[View in documentation](test_modeling_funnel.py_docs.md)

### `fake_token_labels`

Occurrences: 12

Context: ...([self.batch_size], self.num_choices)             fake_token_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...) for a in lengths])          model = FunnelModel.from_pretrained("sgugger/funnel-random-tiny")         output = mo...

[View in documentation](test_modeling_funnel.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...d_head=8,         d_inner=37,         hidden_act="gelu_new",         hidden_dropout=0.1,         attention_d...

[View in documentation](test_modeling_funnel.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...size, self.seq_length], 1)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_se...

[View in documentation](test_modeling_funnel.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...=4,         d_head=8,         d_inner=37,         hidden_act="gelu_new",         hidden_dropout=0.1,         a...

[View in documentation](test_modeling_funnel.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ..._inner=37,         hidden_act="gelu_new",         hidden_dropout=0.1,         attention_dropout=0.1,         activ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...k the size of the first hidden state         self.hidden_size = self.d_model         # Used in the tests to che...

[View in documentation](test_modeling_funnel.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_funnel.py_docs.md)

### `initializer_std`

Occurrences: 5

Context: ...mbeddings=512,         type_vocab_size=3,         initializer_std=0.02,  # Set to a smaller value, so we can keep t...

[View in documentation](test_modeling_funnel.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `input_mask`

Occurrences: 21

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_funnel.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...ransformers import FunnelConfig, FunnelTokenizer, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_funnel.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_funnel.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.d_...

[View in documentation](test_modeling_funnel.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...pout=0.1,         activation_dropout=0.0,         max_position_embeddings=512,         type_vocab_size=3,         initializ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_funnel.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_funnel.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_funnel.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_funnel.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_funnel.py_docs.md)

### `n_head`

Occurrences: 6

Context: ...num_decoder_layers=1,         d_model=32,         n_head=4,         d_head=8,         d_inner=37,         ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...he size of the first attention layer         self.num_attention_heads = n_head         # Used in the tests to check the...

[View in documentation](test_modeling_funnel.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ... (1e-5) in the test         num_labels=3,         num_choices=4,         scope=None,         base=False,     ):...

[View in documentation](test_modeling_funnel.py_docs.md)

### `num_decoder_layers`

Occurrences: 6

Context: ...b_size=99,         block_sizes=[1, 1, 2],         num_decoder_layers=1,         d_model=32,         n_head=4,         ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...r of output hidden states/attentions         self.num_hidden_layers = sum(self.block_sizes) + (0 if base else self.nu...

[View in documentation](test_modeling_funnel.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ... small error threshold (1e-5) in the test         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": (...

[View in documentation](test_modeling_funnel.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...dden_layers = self.num_hidden_layers + 2      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_funnel.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_funnel.py_docs.md)

### `r_kernel`

Occurrences: 2

Context: ...)          for param in ["r_w_bias", "r_r_bias", "r_kernel", "r_s_bias", "seg_embed"]:             if hasatt...

[View in documentation](test_modeling_funnel.py_docs.md)

### `r_r_bias`

Occurrences: 2

Context: ...bias.fill_(3)          for param in ["r_w_bias", "r_r_bias", "r_kernel", "r_s_bias", "seg_embed"]:          ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `r_s_bias`

Occurrences: 2

Context: ...or param in ["r_w_bias", "r_r_bias", "r_kernel", "r_s_bias", "seg_embed"]:             if hasattr(module, pa...

[View in documentation](test_modeling_funnel.py_docs.md)

### `r_w_bias`

Occurrences: 2

Context: ...     module.bias.fill_(3)          for param in ["r_w_bias", "r_r_bias", "r_kernel", "r_s_bias", "seg_embed"...

[View in documentation](test_modeling_funnel.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_funnel.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_funnel.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_funnel.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_funnel.py_docs.md)

### `return_labels`

Occurrences: 5

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_funnel.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...izer("Hello! I am the Funnel Transformer model.", return_tensors="pt")         output = model(**inputs)[0]        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_funnel.py_docs.md)

### `seg_embed`

Occurrences: 2

Context: ...["r_w_bias", "r_r_bias", "r_kernel", "r_s_bias", "seg_embed"]:             if hasattr(module, param) and geta...

[View in documentation](test_modeling_funnel.py_docs.md)

### `separate_cls`

Occurrences: 2

Context: ....seq_length, self.d_model))          model.config.separate_cls = False         result = model(input_ids)        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `seq_length`

Occurrences: 17

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_funnel.py_docs.md)

### `sequence_labels`

Occurrences: 15

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_funnel.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...tiny_model(self):         batch_size = 13         sequence_length = 7         input_ids = torch.arange(0, batch_siz...

[View in documentation](test_modeling_funnel.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = FunnelModelTes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_base_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_base_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...gTester(self, config_class=FunnelConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...izers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...heck_for_pretraining(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_pretraining`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...and_check_base_model(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_inference_model`

Occurrences: 1

Context: ...ut_mean, rtol=1e-4, atol=1e-4)      @slow     def test_inference_model(self):         tokenizer = FunnelTokenizer.from_p...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_inference_tiny_model`

Occurrences: 1

Context: ...lModelIntegrationTest(unittest.TestCase):     def test_inference_tiny_model(self):         batch_size = 13         sequence_l...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_modeling_common`

Occurrences: 4

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_modeling_funnel`

Occurrences: 1

Context: ...ester:     """You can also import this e.g, from .test_modeling_funnel import FunnelModelTester"""      def __init__(   ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_funnel.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def test_training(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_funnel.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `this`

Occurrences: 2

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_modeling_funnel.py_docs.md)

### `token_labels`

Occurrences: 14

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_funnel.py_docs.md)

### `token_type_ids`

Occurrences: 39

Context: ...ch_size, self.seq_length], vocab_size=2)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `torch`

Occurrences: 18

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_funnel.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_funnel.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers import FunnelConfig, FunnelTokenizer, is_torch_av...

[View in documentation](test_modeling_funnel.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...lConfig, FunnelTokenizer, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_funnel.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_funnel.py_docs.md)

### `truncate_seq`

Occurrences: 2

Context: ....seq_length, self.d_model))          model.config.truncate_seq = False         result = model(input_ids)        ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `type_sequence_label_size`

Occurrences: 2

Context: ...lf.type_vocab_size = type_vocab_size         self.type_sequence_label_size = 2         self.num_labels = num_labels         ...

[View in documentation](test_modeling_funnel.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.0,         max_position_embeddings=512,         type_vocab_size=3,         initializer_std=0.02,  # Set to a smal...

[View in documentation](test_modeling_funnel.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ons and # limitations under the License.   import unittest  from transformers import FunnelConfig, FunnelTok...

[View in documentation](test_modeling_funnel.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_funnel.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         block_sizes=...

[View in documentation](test_modeling_funnel.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_funnel.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         block_sizes=[1, 1, 2],         num_de...

[View in documentation](test_modeling_funnel.py_docs.md)

