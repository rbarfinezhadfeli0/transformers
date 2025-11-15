# Keywords: test_modeling_decision_transformer.py

**File**: `tests/models/decision_transformer/test_modeling_decision_transformer.py`
**Keywords extracted**: 84

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformer`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch DecisionTransformer model."""  import inspect import unittest  from t...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformerConfig`

Occurrences: 3

Context: ...inspect import unittest  from transformers import DecisionTransformerConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformerModel`

Occurrences: 6

Context: ...):     import torch      from transformers import DecisionTransformerModel   class DecisionTransformerModelTester:     def _...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformerModelIntegrationTest`

Occurrences: 1

Context: ...ddings(self):         pass   @require_torch class DecisionTransformerModelIntegrationTest(unittest.TestCase):     @slow     def test_autore...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DecisionTransformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `DecisionTransformerModelTester`

Occurrences: 2

Context: ...nsformers import DecisionTransformerModel   class DecisionTransformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 1

Context: ...() else {}      # Ignoring of a failing test from GenerationTesterMixin, as the model does not use inputs_ids     test_ge...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DecisionTransformer model."""  import inspect imp...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DecisionTransformerMod...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...l   class DecisionTransformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `act_dim`

Occurrences: 8

Context: ...     batch_size=13,         seq_length=7,         act_dim=6,         state_dim=17,         hidden_size=23, ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `action_pred`

Occurrences: 4

Context: ...         with torch.no_grad():                 _, action_pred, _ = model(                     states=states,   ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `action_preds`

Occurrences: 1

Context: ...tes.shape)         self.parent.assertEqual(result.action_preds.shape, actions.shape)         self.parent.assertE...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DecisionTransformerModel,) if is_torch_availab...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...d.shape, actions.shape)             torch.testing.assert_close(action_pred[0, -1], expected_outputs[step], rtol=...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ..._size, self.seq_length), vocab_size=1000)         attention_mask = random_attention_mask((self.batch_size, self.se...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         act_dim=6,     ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DecisionTransformerConfig, hidden_size=37)      d...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...DecisionTransformerModelTester(self)         self.config_tester = ConfigTester(self, config_class=DecisionTransfo...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... hidden_size=self.hidden_size,         )      def create_and_check_model(         self,         config,         states,   ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "states",                 "ac...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `expected_outputs`

Occurrences: 2

Context: ...ice, dtype=torch.float32)  # env.reset()          expected_outputs = torch.tensor(             [[0.242793, -0.286930...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `floats_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...-medium"         model = DecisionTransformerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length))          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...         act_dim=6,         state_dim=17,         hidden_size=23,         is_training=True,     ):         self...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ntion_mask,         ) = config_and_inputs         inputs_dict = {             "states": states,             "ac...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ... GenerationTesterMixin, as the model does not use inputs_ids     test_generate_without_input_ids = False      ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...the PyTorch DecisionTransformer model."""  import inspect import unittest  from transformers import Decisio...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...om transformers import DecisionTransformerConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    state_dim=17,         hidden_size=23,         is_training=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.seq_length * 3, sel...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...vice)         config = model.config         torch.manual_seed(0)         state = torch.randn(1, 1, config.state...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "edbeeching/decision-transformer-gym-hopper-med...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...inting = False      def setUp(self):         self.model_tester = DecisionTransformerModelTester(self)         se...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ng, device=states.device)              with torch.no_grad():                 _, action_pred, _ = model(    ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...formerModel,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": DecisionTransformerModel...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `pred_return`

Occurrences: 2

Context: ...s = torch.cat([states, state], dim=1)             pred_return = returns_to_go[0, -1] - reward             retur...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...e         self.is_training = is_training      def prepare_config_and_inputs(self):         states = floats_tensor((self.batch...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ... modelities: states, returns and actions      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...ttention_mask=attention_mask,                     return_dict=False,                 )              self.assert...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `return_preds`

Occurrences: 1

Context: ...ons.shape)         self.parent.assertEqual(result.return_preds.shape, returns_to_go.shape)         self.parent.a...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `returns_to_go`

Occurrences: 15

Context: ...or((self.batch_size, self.seq_length, 1))         returns_to_go = floats_tensor((self.batch_size, self.seq_length...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         act_dim=6,         state_dim=17,      ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...     test_gradient_checkpointing = False      def setUp(self):         self.model_tester = DecisionTransf...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `state_dim`

Occurrences: 8

Context: ...         seq_length=7,         act_dim=6,         state_dim=17,         hidden_size=23,         is_training=T...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `state_preds`

Occurrences: 1

Context: ...ion_mask)          self.parent.assertEqual(result.state_preds.shape, states.shape)         self.parent.assertEq...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... features      test_resize_embeddings = False     test_attention_outputs = False     test_hidden_states_output = False    ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_autoregressive_prediction`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_autoregressive_prediction(self):         """         An integration test th...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...cisionTransformerConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...erMixin, as the model does not use inputs_ids     test_generate_without_input_ids = False      # Ignoring of a failing tests from M...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_gradient_checkpointing`

Occurrences: 1

Context: ...output = False     test_inputs_embeds = False     test_gradient_checkpointing = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...gs = False     test_attention_outputs = False     test_hidden_states_output = False     test_inputs_embeds = False     test_g...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...= False     test_hidden_states_output = False     test_inputs_embeds = False     test_gradient_checkpointing = False  ...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...heck_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "edbeeching/decision-...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...n="Model does not have input embeddings")     def test_model_get_set_embeddings(self):         pass   @require_torch class Decisi...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ... the model does not implement these features      test_resize_embeddings = False     test_attention_outputs = False     te...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ormerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `torch`

Occurrences: 28

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DecisionTransformer...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...r model."""  import inspect import unittest  from transformers import DecisionTransformerConfig, is_torch_availa...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ecisionTransformerConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...isionTransformer model."""  import inspect import unittest  from transformers import DecisionTransformerConf...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... = ids_tensor((self.batch_size, self.seq_length), vocab_size=1000)         attention_mask = random_attention_m...

[View in documentation](test_modeling_decision_transformer.py_docs.md)

