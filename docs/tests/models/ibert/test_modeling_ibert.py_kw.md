# Keywords: test_modeling_ibert.py

**File**: `tests/models/ibert/test_modeling_ibert.py`
**Keywords extracted**: 188

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IBertConfig`

Occurrences: 3

Context: ...rt copy import unittest  from transformers import IBertConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IBertModelIntegrationTest`

Occurrences: 1

Context: ...ut_ids(self):         pass   @require_torch class IBertModelIntegrationTest(unittest.TestCase):     def test_quant_embedding(...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class IBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IBertModelTester`

Occurrences: 2

Context: ...create_position_ids_from_input_ids,     )   class IBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IntLayerNorm`

Occurrences: 8

Context: ...        IBertEmbeddings,         IntGELU,         IntLayerNorm,         IntSoftmax,         QuantAct,         Qu...

[View in documentation](test_modeling_ibert.py_docs.md)

### `IntSoftmax`

Occurrences: 8

Context: ...s,         IntGELU,         IntLayerNorm,         IntSoftmax,         QuantAct,         QuantEmbedding,       ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...e=True, output_bit=output_bit)         ln_dq = nn.LayerNorm(x.shape[1:], 1e-5)          ln_q.weight = nn.Para...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...elf.quantize(m)         elif isinstance(model, nn.ModuleList):             for n in model:                 sel...

[View in documentation](test_modeling_ibert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_ibert.py_docs.md)

### `QuantAct`

Occurrences: 3

Context: ...        IntLayerNorm,         IntSoftmax,         QuantAct,         QuantEmbedding,         QuantLinear,    ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `QuantEmbedding`

Occurrences: 3

Context: ...rm,         IntSoftmax,         QuantAct,         QuantEmbedding,         QuantLinear,         create_position_ids...

[View in documentation](test_modeling_ibert.py_docs.md)

### `QuantLinear`

Occurrences: 3

Context: ...        QuantAct,         QuantEmbedding,         QuantLinear,         create_position_ids_from_input_ids,     ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_resize_embeddings = False      all_mod...

[View in documentation](test_modeling_ibert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...nput_ids,     )   class IBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_ibert.py_docs.md)

### `_test`

Occurrences: 7

Context: ...y()      def test_quant_linear(self):         def _test(per_channel):             linear_q = QuantLinear(...

[View in documentation](test_modeling_ibert.py_docs.md)

### `_test_identity`

Occurrences: 2

Context: ...expected_scaling_factor, atol=1e-4))          def _test_identity():             # test if identity and identity_sc...

[View in documentation](test_modeling_ibert.py_docs.md)

### `_test_range`

Occurrences: 2

Context: ...ctor))      def test_quant_act(self):         def _test_range():             act = QuantAct(activation_bit, act...

[View in documentation](test_modeling_ibert.py_docs.md)

### `act_range_momentum`

Occurrences: 7

Context: ...nge():             act = QuantAct(activation_bit, act_range_momentum, quant_mode=True)              # First pass      ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `activation_bit`

Occurrences: 5

Context: ...    def _test_range():             act = QuantAct(activation_bit, act_range_momentum, quant_mode=True)            ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...estCase):     test_resize_embeddings = False      all_model_classes = (         (             IBertForMaskedLM,      ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...eddings(config=config)          input_ids = torch.as_tensor([[12, 31, 13, model.padding_idx]])         expect...

[View in documentation](test_modeling_ibert.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_ibert.py_docs.md)

### `choice_labels`

Occurrences: 10

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_ibert.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=IBertConfig, hidden_size=37)      def test_config...

[View in documentation](test_modeling_ibert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = IBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=IBertConfig, hi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...pe, (self.batch_size, self.num_choices))      def create_and_check_for_question_answering(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_token_classification(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...     QuantEmbedding,         QuantLinear,         create_position_ids_from_input_ids,     )   class IBertModelTester:     def __init__...

[View in documentation](test_modeling_ibert.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...gle_positions])         position_ids = embeddings.create_position_ids_from_inputs_embeds(inputs_embeds)         self.assertEqual(position_...

[View in documentation](test_modeling_ibert.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...r_input_ids = inputs["input_ids"]                 decoder_input_ids = inputs.get("decoder_input_ids", encoder_input_i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_ibert.py_docs.md)

### `dq_scaling_factor`

Occurrences: 4

Context: ...     q_int = q / q_scaling_factor             dq, dq_scaling_factor = linear_dq(x, x_scaling_factor)              if ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `embed_scaling_factor`

Occurrences: 1

Context: ...t self.is_encoder_decoder:                 embed, embed_scaling_factor = wte(input_ids)                 inputs["inputs_e...

[View in documentation](test_modeling_ibert.py_docs.md)

### `embedding_weight`

Occurrences: 5

Context: ..., quant_mode=True, weight_bit=weight_bit)         embedding_weight = torch.tensor([[-1.0, -2.0, -3.0, -4.0], [5.0, 6...

[View in documentation](test_modeling_ibert.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_ibert.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_ibert.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_positions`

Occurrences: 6

Context: ...tensor([[12, 31, 13, model.padding_idx]])         expected_positions = torch.as_tensor(             [[0 + model.paddin...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_range`

Occurrences: 6

Context: ...ollow the symmetric quantization rule             expected_range = torch.max(expected_x_min.abs(), expected_x_max....

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_scaling_factor`

Occurrences: 15

Context: ....weight = nn.Parameter(embedding_weight)          expected_scaling_factor = embedding_weight.abs().max() / (2 ** (weight_bi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...2]])         output = model(input_ids)[0]         expected_shape = torch.Size((1, 11, 50265))         self.assertE...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_single_positions`

Occurrences: 3

Context: ...    inputs_embeds = torch.empty(2, 4, 30)         expected_single_positions = [             0 + embeddings.padding_idx + 1,  ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_slice`

Occurrences: 3

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[[33.8802, -4.3103, ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_tensor`

Occurrences: 3

Context: ...assertEqual(output.shape, expected_shape)         expected_tensor = torch.tensor([[-0.9469, 0.3913, 0.5118]])      ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_x_max`

Occurrences: 8

Context: ...h x.min() and x.max()             expected_x_min, expected_x_max = x.min(), x.max()             self.assertTrue(to...

[View in documentation](test_modeling_ibert.py_docs.md)

### `expected_x_min`

Occurrences: 8

Context: ... initialized with x.min() and x.max()             expected_x_min, expected_x_max = x.min(), x.max()             se...

[View in documentation](test_modeling_ibert.py_docs.md)

### `fc_scaling_factor`

Occurrences: 1

Context: ...          self.assertTrue(torch.allclose(linear_q.fc_scaling_factor, expected_scaling_factor, atol=1e-4))            ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `force_dequant`

Occurrences: 15

Context: ... True: [                 IntGELU(quant_mode=True, force_dequant="nonlinear"),                 IntGELU(quant_mode=...

[View in documentation](test_modeling_ibert.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...en/ibert-roberta-base"         model = IBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `gelu_dq`

Occurrences: 4

Context: ...        gelu_q = IntGELU(quant_mode=True)         gelu_dq = nn.GELU()          x_int = torch.arange(-10000,...

[View in documentation](test_modeling_ibert.py_docs.md)

### `gelu_fdq`

Occurrences: 2

Context: ...u_fdqs in gelu_fdqs_dict.items():             for gelu_fdq in gelu_fdqs:                 q, q_scaling_factor...

[View in documentation](test_modeling_ibert.py_docs.md)

### `gelu_fdqs`

Occurrences: 2

Context: ...= gelu_dq(x, x_scaling_factor)         for label, gelu_fdqs in gelu_fdqs_dict.items():             for gelu_f...

[View in documentation](test_modeling_ibert.py_docs.md)

### `gelu_fdqs_dict`

Occurrences: 2

Context: ...      gelu_dq = IntGELU(quant_mode=False)         gelu_fdqs_dict = {             True: [                 IntGELU(q...

[View in documentation](test_modeling_ibert.py_docs.md)

### `gelu_q`

Occurrences: 2

Context: ...test(False)      def test_int_gelu(self):         gelu_q = IntGELU(quant_mode=True)         gelu_dq = nn.G...

[View in documentation](test_modeling_ibert.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), QuantEmbedding)             model.set_input_em...

[View in documentation](test_modeling_ibert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...dings(nn.Embedding(10, 10))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_ibert.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...,             quant_mode=True,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_ibert.py_docs.md)

### `identity_scaling_factor`

Occurrences: 1

Context: ...st_identity():             # test if identity and identity_scaling_factor are given             # should add the input valu...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_ibert.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `inputs_dict`

Occurrences: 5

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_ibert.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...eddings = IBertEmbeddings(config=config)          inputs_embeds = torch.empty(2, 4, 30)         expected_single_p...

[View in documentation](test_modeling_ibert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_ibert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...puts_dict, model_class))              if not self.is_encoder_decoder:                 input_ids = inputs["input_ids"] ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t unittest  from transformers import IBertConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_ibert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_ibert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `linear_dq`

Occurrences: 3

Context: ...l=per_channel, weight_bit=weight_bit)             linear_dq = QuantLinear(2, 4, quant_mode=False, per_channel...

[View in documentation](test_modeling_ibert.py_docs.md)

### `linear_q`

Occurrences: 4

Context: ...elf):         def _test(per_channel):             linear_q = QuantLinear(2, 4, quant_mode=True, per_channel=...

[View in documentation](test_modeling_ibert.py_docs.md)

### `linear_weight`

Occurrences: 5

Context: ...l=per_channel, weight_bit=weight_bit)             linear_weight = torch.tensor([[-1.0, 2.0, 3.0, -4.0], [5.0, -6....

[View in documentation](test_modeling_ibert.py_docs.md)

### `ln_dq`

Occurrences: 8

Context: ..., quant_mode=True, output_bit=output_bit)         ln_dq = nn.LayerNorm(x.shape[1:], 1e-5)          ln_q.w...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ln_fdq`

Occurrences: 4

Context: ... ln_fdqs in ln_fdqs_dict.items():             for ln_fdq in ln_fdqs:                 ln_fdq.weight = nn.Pa...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ln_fdqs`

Occurrences: 2

Context: ...r = ln_dq(x, x_scaling_factor)         for label, ln_fdqs in ln_fdqs_dict.items():             for ln_fdq i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ln_fdqs_dict`

Occurrences: 2

Context: ... quant_mode=False, output_bit=output_bit)         ln_fdqs_dict = {             True: [                 IntLayerN...

[View in documentation](test_modeling_ibert.py_docs.md)

### `ln_q`

Occurrences: 4

Context: ....1)         x = x_int * x_scaling_factor          ln_q = IntLayerNorm(x.shape[1:], 1e-5, quant_mode=True...

[View in documentation](test_modeling_ibert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_ibert.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_ibert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "kssteven/ibert-roberta-base"         model = I...

[View in documentation](test_modeling_ibert.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ... else {}     )      def setUp(self):         self.model_tester = IBertModelTester(self)         self.config_test...

[View in documentation](test_modeling_ibert.py_docs.md)

### `modeling_ibert`

Occurrences: 1

Context: ...rtModel,     )     from transformers.models.ibert.modeling_ibert import (         IBertEmbeddings,         IntGELU...

[View in documentation](test_modeling_ibert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_ibert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_ibert.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_ibert.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...el, nn.Sequential):             for n, m in model.named_children():                 self.quantize(m)         elif ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @unitt...

[View in documentation](test_modeling_ibert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_ibert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_ibert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_ibert.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `output_bit`

Occurrences: 27

Context: ...l=1e-4))      def test_int_softmax(self):         output_bit = 8         softmax_q = IntSoftmax(output_bit, qu...

[View in documentation](test_modeling_ibert.py_docs.md)

### `padding_idx`

Occurrences: 12

Context: ...ble non-padding position index is IBertEmbeddings.padding_idx + 1         """         config = self.model_teste...

[View in documentation](test_modeling_ibert.py_docs.md)

### `per_channel`

Occurrences: 6

Context: ...   def test_quant_linear(self):         def _test(per_channel):             linear_q = QuantLinear(2, 4, quant_...

[View in documentation](test_modeling_ibert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": I...

[View in documentation](test_modeling_ibert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...g_idx + 1, model.padding_idx]]         )          position_ids = create_position_ids_from_input_ids(input_ids, m...

[View in documentation](test_modeling_ibert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_ibert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_ibert.py_docs.md)

### `q_int`

Occurrences: 12

Context: ...actor = linear_q(x, x_scaling_factor)             q_int = q / q_scaling_factor             dq, dq_scaling...

[View in documentation](test_modeling_ibert.py_docs.md)

### `q_max`

Occurrences: 3

Context: ...tor)              if per_channel:                 q_max = linear_weight.abs().max(dim=1).values          ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `q_scaling_factor`

Occurrences: 11

Context: ...ght = nn.Parameter(linear_weight)              q, q_scaling_factor = linear_q(x, x_scaling_factor)             q_int...

[View in documentation](test_modeling_ibert.py_docs.md)

### `quant_mode`

Occurrences: 30

Context: ...ializer_range=self.initializer_range,             quant_mode=True,         )      def get_pipeline_config(self...

[View in documentation](test_modeling_ibert.py_docs.md)

### `quantize`

Occurrences: 7

Context: ...round(), atol=1e-4))              # Output of the quantize Softmax should not exceed the output_bit         ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_ibert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_ibert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_ibert.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_ibert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = IBertModelTest...

[View in documentation](test_modeling_ibert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...t_embeddings(), QuantEmbedding)             model.set_input_embeddings(nn.Embedding(10, 10))             x = model.get_o...

[View in documentation](test_modeling_ibert.py_docs.md)

### `softmax_dq`

Occurrences: 4

Context: ...= IntSoftmax(output_bit, quant_mode=True)         softmax_dq = nn.Softmax()          def _test(array):        ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `softmax_fdq`

Occurrences: 2

Context: ...dqs in softmax_fdqs_dict.items():             for softmax_fdq in softmax_fdqs:                 q, q_scaling_fac...

[View in documentation](test_modeling_ibert.py_docs.md)

### `softmax_fdqs`

Occurrences: 2

Context: ...oftmax_dq(x, x_scaling_factor)         for label, softmax_fdqs in softmax_fdqs_dict.items():             for sof...

[View in documentation](test_modeling_ibert.py_docs.md)

### `softmax_fdqs_dict`

Occurrences: 2

Context: ... IntSoftmax(output_bit, quant_mode=False)         softmax_fdqs_dict = {             True: [                 IntSoftma...

[View in documentation](test_modeling_ibert.py_docs.md)

### `softmax_q`

Occurrences: 2

Context: ...int_softmax(self):         output_bit = 8         softmax_q = IntSoftmax(output_bit, quant_mode=True)        ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...onfig_class=IBertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def test_create_position_ids_from_inputs_embeds(self):         """This is a regression test for h...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_create_position_ids_respects_padding_index`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_create_position_ids_respects_padding_index(self):         """This is a regression test for h...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...isinstance(x, nn.Linear))      # Override     def test_feed_forward_chunking(self):         pass  # I-BERT does not support ch...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_force_dequant_gelu`

Occurrences: 1

Context: ...lclose(q_int, q_int.round(), atol=1e-4))      def test_force_dequant_gelu(self):         x_int = torch.arange(-10000, 10001...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_force_dequant_layernorm`

Occurrences: 1

Context: ...lclose(q_int, q_int.round(), atol=1e-4))      def test_force_dequant_layernorm(self):         output_bit = 8         array = [[[...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_force_dequant_softmax`

Occurrences: 1

Context: ... in range(-10, 10)]         _test(array)      def test_force_dequant_softmax(self):         output_bit = 8         array = [[i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_inference_classification_head`

Occurrences: 1

Context: ...3], expected_slice, atol=0.1))      @slow     def test_inference_classification_head(self):         # I-BERT should be "equivalent" to...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...            self.quantize(mod)      @slow     def test_inference_masked_lm(self):         # I-BERT should be "equivalent" to...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...does not support chunking      # Override     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...rrides scaling to None if inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass   @require_torch class IBertM...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_int_gelu`

Occurrences: 1

Context: ...        _test(True)         _test(False)      def test_int_gelu(self):         gelu_q = IntGELU(quant_mode=True) ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_int_layernorm`

Occurrences: 1

Context: ...tFalse(torch.allclose(q, dq, atol=1e-4))      def test_int_layernorm(self):         output_bit = 8          # some ran...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_int_softmax`

Occurrences: 1

Context: ...tFalse(torch.allclose(q, dq, atol=1e-4))      def test_int_softmax(self):         output_bit = 8         softmax_q =...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._answering(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "kssteven/ibert-rober...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ds, expected_positions)))      # Override     def test_model_get_set_embeddings(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_modeling_roberta`

Occurrences: 2

Context: ...BERTa if not quantized         # Test coped from `test_modeling_roberta.py`         model = IBertForMaskedLM.from_pretrai...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_quant_act`

Occurrences: 1

Context: ...eight[1], atol=expected_scaling_factor))      def test_quant_act(self):         def _test_range():             act...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_quant_embedding`

Occurrences: 1

Context: ...tModelIntegrationTest(unittest.TestCase):     def test_quant_embedding(self):         weight_bit = 8         embedding =...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_quant_linear`

Occurrences: 1

Context: ...  _test_range()         _test_identity()      def test_quant_linear(self):         def _test(per_channel):           ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_resize_embeddings = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...IBertConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_ibert.py_docs.md)

### `token_labels`

Occurrences: 11

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_ibert.py_docs.md)

### `token_type_ids`

Occurrences: 23

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `torch`

Occurrences: 93

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_ibert.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... the License.   import copy import unittest  from transformers import IBertConfig, is_torch_available from trans...

[View in documentation](test_modeling_ibert.py_docs.md)

### `transformers.models.ibert.modeling_ibert`

Occurrences: 1

Context: ...lassification,         IBertModel,     )     from transformers.models.ibert.modeling_ibert import (         IBertEmbeddings,         IntGELU...

[View in documentation](test_modeling_ibert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import IBertConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_ibert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_ibert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_ibert.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...mitations under the License.   import copy import unittest  from transformers import IBertConfig, is_torch_a...

[View in documentation](test_modeling_ibert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_ibert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_ibert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_ibert.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_ibert.py_docs.md)

### `weight_bit`

Occurrences: 10

Context: ...ase):     def test_quant_embedding(self):         weight_bit = 8         embedding = QuantEmbedding(2, 4, quan...

[View in documentation](test_modeling_ibert.py_docs.md)

### `x_int`

Occurrences: 12

Context: ...t_mode=True)         gelu_dq = nn.GELU()          x_int = torch.arange(-10000, 10001, 1)         x_scalin...

[View in documentation](test_modeling_ibert.py_docs.md)

### `x_max`

Occurrences: 5

Context: ...or              # After the first pass, x_min and x_max should be initialized with x.min() and x.max()   ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `x_min`

Occurrences: 5

Context: ...aling_factor              # After the first pass, x_min and x_max should be initialized with x.min() and ...

[View in documentation](test_modeling_ibert.py_docs.md)

### `x_scaling_factor`

Occurrences: 33

Context: ...().max() / (2 ** (weight_bit - 1) - 1)         x, x_scaling_factor = embedding(torch.tensor(0))         y, y_scaling...

[View in documentation](test_modeling_ibert.py_docs.md)

### `y_int`

Occurrences: 6

Context: ...ing_factor = act(x, x_scaling_factor)             y_int = y / y_scaling_factor              # After the f...

[View in documentation](test_modeling_ibert.py_docs.md)

### `y_scaling_factor`

Occurrences: 11

Context: ...ng_factor = embedding(torch.tensor(0))         y, y_scaling_factor = embedding(torch.tensor(1))          # scaling f...

[View in documentation](test_modeling_ibert.py_docs.md)

### `z_int`

Occurrences: 3

Context: ..._scaling_factor, y, y_scaling_factor)             z_int = z / z_scaling_factor             self.assertTru...

[View in documentation](test_modeling_ibert.py_docs.md)

### `z_scaling_factor`

Occurrences: 2

Context: ...scaling_factor = torch.tensor(0.5)             z, z_scaling_factor = act(x, x_scaling_factor, y, y_scaling_factor)  ...

[View in documentation](test_modeling_ibert.py_docs.md)

