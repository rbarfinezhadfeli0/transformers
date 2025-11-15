# Keywords: test_modeling_patchtst.py

**File**: `tests/models/patchtst/test_modeling_patchtst.py`
**Keywords extracted**: 136

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `PatchTSTModelIntegrationTests`

Occurrences: 1

Context: ... not yet downloadable. @require_torch @slow class PatchTSTModelIntegrationTests(unittest.TestCase):     # Publishing of pretraine...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `PatchTSTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PatchTSTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `PatchTSTModelTester`

Occurrences: 2

Context: ...      PatchTSTModel,     )   @require_torch class PatchTSTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if is_torch_available():     ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PatchTST model."""  import inspect import random ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...@require_torch class PatchTSTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `_prepare_for_class`

Occurrences: 3

Context: ...   self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...  context_length=self.context_length,             activation_function=self.hidden_act,             seed=self.seed,     ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             PatchTSTModel,         ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...ice=torch_device,         )         torch.testing.assert_close(output[0, :7, :1, :1], expected_slice, rtol=TOLER...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             co...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         distil=False,         seed=42,      ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         prediction_length=7,         context_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=PatchTSTConfig,             has_text_modality=Fal...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = PatchTSTModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `context_length`

Occurrences: 8

Context: ...tch_size=13,         prediction_length=7,         context_length=14,         patch_length=5,         patch_stride=...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...put_channels=self.num_input_channels,             d_model=self.hidden_size,             num_hidden_layers=s...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `expected_arg_names`

Occurrences: 6

Context: ..._class == PatchTSTForPretraining:                 expected_arg_names = [                     "past_values",           ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers            ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...       ) // model.config.patch_stride + 1         expected_shape = torch.Size([64, model.config.num_input_channels...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[[-0.0173]], [[-1.03...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_patchtst.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `future_values`

Occurrences: 9

Context: ... _past_length, self.num_input_channels])          future_values = floats_tensor([self.batch_size, config.predicti...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...      self.seq_length = self.num_patches      def get_config(self):         return PatchTSTConfig(            ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `get_values`

Occurrences: 5

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import is_flaky, ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...ngs = False     test_mismatched_shapes = True     has_attentions = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         config_class=PatchTSTConfig,             has_text_modality=False,             prediction_length=self.model_t...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...file import unittest  from huggingface_hub import hf_hub_download  from transformers import is_torch_available from...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ime_features=1,         is_training=True,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...port random import tempfile import unittest  from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ...iction_length, self.num_input_channels])          inputs_dict = {             "past_values": past_values,      ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `inspect`

Occurrences: 3

Context: ... suite for the PyTorch PatchTST model."""  import inspect import random import tempfile import unittest  fr...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...atchTSTModel} if is_torch_available() else {}     is_encoder_decoder = False      test_missing_keys = True     test_in...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transform...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... import hf_hub_download  from transformers import is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._channels=1,         num_time_features=1,         is_training=True,         hidden_size=16,         num_hidden_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...keys())[1]         self.assertEqual(PatchTSTModel.main_input_name, observed_main_input_name)      def test_forward_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...e)         batch = prepare_batch()          torch.manual_seed(0)         with torch.no_grad():             outp...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...torch_load_is_safe()     batch = torch.load(file, map_location=torch_device, weights_only=True)     return batch...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `mask_type`

Occurrences: 5

Context: ...,         seed=42,         num_targets=2,         mask_type="random",         random_mask_ratio=0,     ):    ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `mean_prediction`

Occurrences: 4

Context: ...           device=torch_device,         )         mean_prediction = outputs.sequences.mean(dim=1)         torch.tes...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_hidden_states_output(self...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `model_class`

Occurrences: 19

Context: ...()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...    def test_model_main_input_name(self):         model_signature = inspect.signature(getattr(PatchTSTModel, "forwa...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...entions = True      def setUp(self):         self.model_tester = PatchTSTModelTester(self)         self.config_t...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...is_training=True,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_input_channels`

Occurrences: 12

Context: ...  patch_length=5,         patch_stride=5,         num_input_channels=1,         num_time_features=1,         is_traini...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_parallel_samples`

Occurrences: 1

Context: ...    expected_shape = torch.Size((64, model.config.num_parallel_samples, model.config.num_targets))         self.assertEq...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_patch`

Occurrences: 5

Context: ....context_length         # bs, num_input_channels, num_patch, patch_len          # [bs x seq_len x num_input_c...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...targets         self.distil = distil         self.num_patches = (max(self.context_length, self.patch_length) - ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_targets`

Occurrences: 8

Context: ...1,         distil=False,         seed=42,         num_targets=2,         mask_type="random",         random_mas...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `num_time_features`

Occurrences: 3

Context: ...h_stride=5,         num_input_channels=1,         num_time_features=1,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ... is the name of the argument after `self`         observed_main_input_name = list(model_signature.parameters.keys())[1]     ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...     "output_hidden_states",                     "output_attentions",                     "return_dict",             ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `past_observed_mask`

Occurrences: 3

Context: ...              "past_values",                     "past_observed_mask",                 ]             elif model_class ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `past_values`

Occurrences: 14

Context: ...    # [bs x seq_len x num_input_channels]         past_values = floats_tensor([self.batch_size, _past_length, s...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `patch_len`

Occurrences: 1

Context: ...ngth         # bs, num_input_channels, num_patch, patch_len          # [bs x seq_len x num_input_channels]   ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `patch_length`

Occurrences: 10

Context: ...tion_length=7,         context_length=14,         patch_length=5,         patch_stride=5,         num_input_chan...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `patch_stride`

Occurrences: 7

Context: ...ontext_length=14,         patch_length=5,         patch_stride=5,         num_input_channels=1,         num_time...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...f is_torch_available()         else ()     )      pipeline_model_mapping = {"feature-extraction": PatchTSTModel} if is_tor...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prediction_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         prediction_length=7,         context_length=14,         patch_lengt...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prediction_output`

Occurrences: 1

Context: ...ast_values=batch["past_values"].to(torch_device)).prediction_output         num_patch = (             max(model.confi...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prediction_outputs`

Occurrences: 1

Context: ...["future_values"].to(torch_device),             ).prediction_outputs         expected_shape = torch.Size([64, model.co...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prepare_batch`

Occurrences: 5

Context: ...odel_get_set_embeddings(self):         pass   def prepare_batch(repo_id="hf-internal-testing/etth1-hourly-batch",...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...es,         }         return inputs_dict      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...nfig)         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `prepare_patchtst_inputs_dict`

Occurrences: 2

Context: ..._ratio=self.random_mask_ratio,         )      def prepare_patchtst_inputs_dict(self, config):         _past_length = config.cont...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `random`

Occurrences: 4

Context: ...PyTorch PatchTST model."""  import inspect import random import tempfile import unittest  from huggingface...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `random_mask_ratio`

Occurrences: 5

Context: ...um_targets=2,         mask_type="random",         random_mask_ratio=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `regression_distribution_batch`

Occurrences: 1

Context: ...tch(repo_id="ibm/patchtst-etth1-test-data", file="regression_distribution_batch.pt")          torch.manual_seed(0)         model....

[View in documentation](test_modeling_patchtst.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...mbeddings(self):         pass   def prepare_batch(repo_id="hf-internal-testing/etth1-hourly-batch", file="t...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...= hf_hub_download(repo_id=repo_id, filename=file, repo_type="dataset")     check_torch_load_is_safe()     bat...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ... from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...        "output_attentions",                     "return_dict",                 ]             )              se...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...t_channels, num_patch, patch_len          # [bs x seq_len x num_input_channels]         past_values = float...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...length) // self.patch_stride + 1         # define seq_length so that it can pass the test_attention_outputs   ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._shapes = True     has_attentions = True      def setUp(self):         self.model_tester = PatchTSTModelT...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `target_values`

Occurrences: 5

Context: ...er.num_targets, rng=rng)             inputs_dict["target_values"] = labels             inputs_dict.pop("future_va...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ST model."""  import inspect import random import tempfile import unittest  from huggingface_hub import hf_h...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...      # define seq_length so that it can pass the test_attention_outputs         self.seq_length = self.num_patches      d...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...odel_tester.prediction_length,         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rs.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...in_input_name, observed_main_input_name)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...decoder = False      test_missing_keys = True     test_inputs_embeds = False      test_resize_embeddings = True     te...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...e     test_resize_position_embeddings = False     test_mismatched_shapes = True     has_attentions = True      def setUp(s...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...ble() else {}     is_encoder_decoder = False      test_missing_keys = True     test_inputs_embeds = False      test_r...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...n="Model does not have input embeddings")     def test_model_get_set_embeddings(self):         pass   def prepare_batch(repo_id="...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...ze_tokens_embeddings(self):         pass      def test_model_main_input_name(self):         model_signature = inspect.signatur...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_prediction_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_prediction_generation(self):         model = PatchTSTForPrediction.from...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_prediction_head`

Occurrences: 1

Context: ...Pretrained model is not yet downloadable.     def test_prediction_head(self):         model = PatchTSTForPrediction.from...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_pretrain_head`

Occurrences: 1

Context: ...Pretrained model is not yet downloadable.     def test_pretrain_head(self):         model = PatchTSTForPretraining.fro...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_regression_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_regression_generation(self):         model = PatchTSTForRegression.from...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...g_keys = True     test_inputs_embeds = False      test_resize_embeddings = True     test_resize_position_embeddings = Fals...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 1

Context: ...ds = False      test_resize_embeddings = True     test_resize_position_embeddings = False     test_mismatched_shapes = True     has...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...ip(reason="we have no tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      def test_model_main_inpu...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...s)], expected_arg_names)      @is_flaky()     def test_retain_grad_hidden_states_attentions(self):         super().test_retain_grad_hidden_st...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...ture_values")         return inputs_dict      def test_save_load_strict(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `torch`

Occurrences: 23

Context: ...RANCE = 1e-4  if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...sting_utils import is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_i...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...from huggingface_hub import hf_hub_download  from transformers import is_torch_available from transformers.model...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_con...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...port inspect import random import tempfile import unittest  from huggingface_hub import hf_hub_download  fro...

[View in documentation](test_modeling_patchtst.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...tch = torch.load(file, map_location=torch_device, weights_only=True)     return batch   # Note: Pretrained model...

[View in documentation](test_modeling_patchtst.py_docs.md)

