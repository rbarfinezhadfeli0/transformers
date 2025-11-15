# Keywords: test_modeling_patchtsmixer.py

**File**: `tests/models/patchtsmixer/test_modeling_patchtsmixer.py`
**Keywords extracted**: 228

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 IBM and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...       gated_attn: bool = True,         norm_mlp="LayerNorm",         swin_hier: int = 0,         # masking r...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerFunctionalTests`

Occurrences: 1

Context: ...TOLERANCE, atol=TOLERANCE)   @require_torch class PatchTSMixerFunctionalTests(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerModelIntegrationTests`

Occurrences: 1

Context: ...ue)     return batch   @require_torch @slow class PatchTSMixerModelIntegrationTests(unittest.TestCase):     def test_pretrain_head(se...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PatchTSMixerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PatchTSMixerModelTester`

Occurrences: 2

Context: ...TSMixerPretrainHead,     )   @require_torch class PatchTSMixerModelTester:     def __init__(         self,         context_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if is_torch_available():     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PatchTSMixer model."""  import inspect import ite...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...uire_torch class PatchTSMixerModelTester:     def __init__(         self,         context_length: int = 32, ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `_prepare_for_class`

Occurrences: 11

Context: ...   self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             PatchTSMixerModel,     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...=torch_device)  # fmt: skip         torch.testing.assert_close(output[0, :7, :1, :1], expected_slice, rtol=TOLER...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...     [True, False],                 ["max_pool", "avg_pool"],             )         )     )     def test_cla...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ... | None = None,         # Trainer related         batch_size=13,         is_training=True,         seed_number...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `channel_consistent_masking`

Occurrences: 9

Context: ...  mask_mode: str = "mask_before_encoder",         channel_consistent_masking: bool = True,         scaling: str | bool | None ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 2

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `check_module`

Occurrences: 6

Context: ...__class__.correct_forecast_output.shape)      def check_module(         self,         task,         params=None,...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `common_channel`

Occurrences: 7

Context: ...       dropout: float = 0.5,         mode: str = "common_channel",         gated_attn: bool = True,         norm_m...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...=self.model_tester.prediction_length,             common_properties=["hidden_size", "expansion_factor", "num_hidden_l...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=PatchTSMixerConfig,             has_text_modality...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = PatchTSMixerModelTester()         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `context_length`

Occurrences: 11

Context: ...elTester:     def __init__(         self,         context_length: int = 32,         patch_length: int = 8,        ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_classification_classes`

Occurrences: 4

Context: ...cls.params["num_targets"],         )          cls.correct_classification_classes = torch.randint(0, cls.params["num_targets"], (ba...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_classification_output`

Occurrences: 5

Context: ... cls.params["prediction_length"], 2)          cls.correct_classification_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_forecast_output`

Occurrences: 5

Context: ...ls.params["patch_length"],         )          cls.correct_forecast_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_pred_output`

Occurrences: 1

Context: ...    cls.params["d_model"],         )          cls.correct_pred_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_pretrain_output`

Occurrences: 7

Context: ...tch_size, cls.params["num_targets"])          cls.correct_pretrain_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_regression_output`

Occurrences: 16

Context: ...rams["num_input_channels"],         )         cls.correct_regression_output = torch.rand(batch_size, cls.params["num_targets"...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `correct_sel_forecast_output`

Occurrences: 3

Context: ...ams["num_input_channels"],         )          cls.correct_sel_forecast_output = torch.rand(batch_size, cls.params["prediction_l...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `d_model`

Occurrences: 9

Context: ...int = 3,         patch_stride: int = 8,         # d_model: int = 128,         hidden_size: int = 8,        ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `dict_inputs`

Occurrences: 12

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ...      attributes_ = vars(output_)                 dict_output = tuple(attributes_.values())                  de...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `distribution_output`

Occurrences: 6

Context: ...dices=[0, 2],             loss="nll",             distribution_output="normal",         )          self.forecast_full_m...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `enc_data`

Occurrences: 3

Context: ...ams["num_input_channels"],         )          cls.enc_data = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `enc_output`

Occurrences: 23

Context: ...ls.params["patch_length"],         )          cls.enc_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expansion_factor`

Occurrences: 7

Context: ... = 8,         num_hidden_layers: int = 2,         expansion_factor: int = 2,         dropout: float = 0.5,         m...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_arg_names`

Occurrences: 6

Context: ...ss == PatchTSMixerForPretraining:                 expected_arg_names = [                     "past_values",           ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_hidden_size`

Occurrences: 2

Context: ...hidden_states), expected_num_layers)              expected_hidden_size = self.model_tester.hidden_size             self....

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...              self.model_tester,                 "expected_num_hidden_layers",                 self.model_tester.num_hidden_la...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester,    ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...       ) // model.config.patch_stride + 1         expected_shape = torch.Size(             [                 64,  ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor([[[-0.9106]],[[1.5326]],[[-0.8245]...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `flat_enc_output`

Occurrences: 1

Context: ...    cls.params["d_model"],         )          cls.flat_enc_output = torch.rand(             batch_size,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `forecast_batch`

Occurrences: 2

Context: ...torch_device)         batch = prepare_batch(file="forecast_batch.pt")          model.eval()         torch.manual_s...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `forecast_full_module`

Occurrences: 11

Context: ...k_module(task="pretrain", params=params)      def forecast_full_module(self, params=None, output_hidden_states=False, re...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `forecast_mask_ratios`

Occurrences: 6

Context: ...0.5,         mask_patches: list = [2, 3],         forecast_mask_ratios: list = [1, 1],         mask_value=0,         mas...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...rname)                 model2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `future_values`

Occurrences: 6

Context: ...  rng=rng,             )             inputs_dict["future_values"] = labels         elif model_class in get_values...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `gated_attn`

Occurrences: 18

Context: ....5,         mode: str = "common_channel",         gated_attn: bool = True,         norm_mlp="LayerNorm",      ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._parallel_samples = num_parallel_samples      def get_config(self):         config_ = PatchTSMixerConfig(     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `get_values`

Occurrences: 5

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import is_flaky, ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `ground_truth_arg`

Occurrences: 5

Context: ... config.num_parallel_samples, -1, -1)             ground_truth_arg = "future_values"             output_predictions_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...ngs = False     test_mismatched_shapes = True     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...     config_class=PatchTSMixerConfig,             has_text_modality=False,             prediction_length=self.model_t...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `head_aggregation`

Occurrences: 12

Context: ...        output_range: list | None = None,         head_aggregation: str | None = None,         # Trainer related    ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `head_dropout`

Occurrences: 6

Context: ...ol | None = "std",         # Head related         head_dropout: float = 0.2,         # forecast related         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...e: int = 8,         # d_model: int = 128,         hidden_size: int = 8,         # num_layers: int = 8,         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ... _past_length, self.num_input_channels])          inputs_dict = {             "past_values": past_values,      ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...te for the PyTorch PatchTSMixer model."""  import inspect import itertools import random import tempfile im...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...TSMixerModel} if is_torch_available() else {}     is_encoder_decoder = False      test_missing_keys = False     test_i...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transform...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ed import parameterized  from transformers import is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ... # Trainer related         batch_size=13,         is_training=True,         seed_number=42,         post_init=T...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `itertools`

Occurrences: 5

Context: ...rch PatchTSMixer model."""  import inspect import itertools import random import tempfile import unittest  im...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `last_hidden_state`

Occurrences: 11

Context: ...class__.enc_data)         self.assertEqual(output.last_hidden_state.shape, self.__class__.enc_output.shape)      def ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...())[1]         self.assertEqual(PatchTSMixerModel.main_input_name, observed_main_input_name)      def test_forward_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `manual_seed`

Occurrences: 3

Context: ...e)         batch = prepare_batch()          torch.manual_seed(0)         with torch.no_grad():             outp...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...torch_load_is_safe()     batch = torch.load(file, map_location=torch_device, weights_only=True)     return batch...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mask_before_encoder`

Occurrences: 1

Context: ...ked_loss: bool = False,         mask_mode: str = "mask_before_encoder",         channel_consistent_masking: bool = True...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mask_mode`

Occurrences: 5

Context: ...lue=0,         masked_loss: bool = False,         mask_mode: str = "mask_before_encoder",         channel_con...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mask_patches`

Occurrences: 6

Context: ...forecast",         random_mask_ratio=0.5,         mask_patches: list = [2, 3],         forecast_mask_ratios: lis...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mask_type`

Occurrences: 9

Context: ..._hier: int = 0,         # masking related         mask_type: str = "forecast",         random_mask_ratio=0.5,...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mask_value`

Occurrences: 6

Context: ...     forecast_mask_ratios: list = [1, 1],         mask_value=0,         masked_loss: bool = False,         mas...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `masked_loss`

Occurrences: 9

Context: ...ios: list = [1, 1],         mask_value=0,         masked_loss: bool = False,         mask_mode: str = "mask_bef...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `max_pool`

Occurrences: 2

Context: ...                 [True, False],                 ["max_pool", "avg_pool"],             )         )     )     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mean_prediction`

Occurrences: 2

Context: ...          device=torch_device,         )          mean_prediction = outputs.sequences.mean(dim=1)          torch.te...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_hidden_states_output(self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `mix_channel`

Occurrences: 13

Context: ...       mode="common_channel",  # common_channel,  mix_channel             gated_attn=True,             norm_mlp...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `model_class`

Occurrences: 30

Context: ...()      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...    def test_model_main_input_name(self):         model_signature = inspect.signature(getattr(PatchTSMixerModel, "f...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...ntions = False      def setUp(self):         self.model_tester = PatchTSMixerModelTester()         self.config_t...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `modeling_patchtsmixer`

Occurrences: 1

Context: ...,     )     from transformers.models.patchtsmixer.modeling_patchtsmixer import (         PatchTSMixerEncoder,         Pat...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `n_vars`

Occurrences: 2

Context: ...past_length = config.context_length         # bs, n_vars, num_patch, patch_length          # [bs x context...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `norm_mlp`

Occurrences: 6

Context: ...hannel",         gated_attn: bool = True,         norm_mlp="LayerNorm",         swin_hier: int = 0,         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...: int = 8,         # num_layers: int = 8,         num_hidden_layers: int = 2,         expansion_factor: int = 2,     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_input_channels`

Occurrences: 17

Context: ... int = 32,         patch_length: int = 8,         num_input_channels: int = 3,         patch_stride: int = 8,         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...    # Classification/regression related         # num_labels: int = 3,         num_targets: int = 3,         o...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...nt = 128,         hidden_size: int = 8,         # num_layers: int = 8,         num_hidden_layers: int = 2,    ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_parallel_samples`

Occurrences: 9

Context: ...  seed_number=42,         post_init=True,         num_parallel_samples=4,     ):         self.num_input_channels = num_i...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_patch`

Occurrences: 5

Context: ...gth = config.context_length         # bs, n_vars, num_patch, patch_length          # [bs x context_length x n...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ... post_init=self.post_init,         )         self.num_patches = config_.num_patches         return config_     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `num_targets`

Occurrences: 11

Context: ...on related         # num_labels: int = 3,         num_targets: int = 3,         output_range: list | None = Non...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt random import tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ... is the name of the argument after `self`         observed_main_input_name = list(model_signature.parameters.keys())[1]     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `observed_mask`

Occurrences: 3

Context: ...              "past_values",                     "observed_mask",                     "output_hidden_states",    ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `out_channels`

Occurrences: 6

Context: ...ated         prediction_length: int = 16,         out_channels: int | None = None,         # Classification/regr...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...t["target_values"] = labels          inputs_dict["output_hidden_states"] = True         return inputs_dict      def test...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `output_predictions_arg`

Occurrences: 5

Context: ...   ground_truth_arg = "future_values"             output_predictions_arg = "prediction_outputs"         elif task == "clas...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `output_range`

Occurrences: 6

Context: ...s: int = 3,         num_targets: int = 3,         output_range: list | None = None,         head_aggregation: st...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `parameterized`

Occurrences: 6

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import is...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `past_values`

Occurrences: 14

Context: ...         # [bs x context_length x n_vars]         past_values = floats_tensor([self.batch_size, _past_length, s...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `patch_input`

Occurrences: 1

Context: ...enc_output.shape)         self.assertEqual(output.patch_input.shape, self.__class__.enc_data.shape)      def te...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `patch_last`

Occurrences: 1

Context: ...sked_loss         # patching related         self.patch_last = True         # forecast related         self.pr...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `patch_length`

Occurrences: 15

Context: ...  self,         context_length: int = 32,         patch_length: int = 8,         num_input_channels: int = 3,   ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `patch_stride`

Occurrences: 8

Context: ...= 8,         num_input_channels: int = 3,         patch_stride: int = 8,         # d_model: int = 128,         h...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"feature-extraction": PatchTSMixerModel} if is...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `positional_encoding`

Occurrences: 2

Context: ...       use_positional_encoding=False,             positional_encoding="sincos",             self_attn=False,           ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...is_training=True,         seed_number=42,         post_init=True,         num_parallel_samples=4,     ):     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prediction_channel_indices`

Occurrences: 10

Context: ...s__.correct_forecast_output             if config.prediction_channel_indices is not None:                 target_output = self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prediction_length`

Occurrences: 15

Context: ...: float = 0.2,         # forecast related         prediction_length: int = 16,         out_channels: int | None = Non...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prediction_outputs`

Occurrences: 13

Context: ...ast_values=batch["past_values"].to(torch_device)).prediction_outputs         num_patch = (             max(model.confi...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prepare_batch`

Occurrences: 4

Context: ...odel_get_set_embeddings(self):         pass   def prepare_batch(repo_id="ibm/patchtsmixer-etth1-test-data", file=...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...es,         }         return inputs_dict      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...nfig)         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `prepare_patchtsmixer_inputs_dict`

Occurrences: 2

Context: ...nfig_.num_patches         return config_      def prepare_patchtsmixer_inputs_dict(self, config):         _past_length = config.cont...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `pretrain_batch`

Occurrences: 1

Context: ...repo_id="ibm/patchtsmixer-etth1-test-data", file="pretrain_batch.pt"):     # TODO: Make repo public     file = hf_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `random`

Occurrences: 6

Context: ...model."""  import inspect import itertools import random import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `random_mask_ratio`

Occurrences: 6

Context: ...ated         mask_type: str = "forecast",         random_mask_ratio=0.5,         mask_patches: list = [2, 3],        ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `raw_data`

Occurrences: 2

Context: ...       # output = head(self.__class__.enc_output, raw_data = self.__class__.correct_pretrain_output)        ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ... tuple(attributes_.values())                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `ref_samples`

Occurrences: 9

Context: ...         target_output = target_input             ref_samples = target_output.unsqueeze(1).expand(-1, config.nu...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `regression_outputs`

Occurrences: 7

Context: ...get_values"             output_predictions_arg = "regression_outputs"         elif task == "pretrain":             mdl...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...mbeddings(self):         pass   def prepare_batch(repo_id="ibm/patchtsmixer-etth1-test-data", file="pretrai...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...= hf_hub_download(repo_id=repo_id, filename=file, repo_type="dataset")     check_torch_load_is_safe()     bat...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ... from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 outpu...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `return_labels`

Occurrences: 7

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `return_loss`

Occurrences: 3

Context: ...     "output_hidden_states",                     "return_loss",                 ]             elif model_class ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def _prepare_for_class(self, inputs_dict, ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model2, info = model_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `seed_number`

Occurrences: 6

Context: ... batch_size=13,         is_training=True,         seed_number=42,         post_init=True,         num_parallel_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `self_attn`

Occurrences: 14

Context: ...        positional_encoding="sincos",             self_attn=False,             self_attn_heads=1,            ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `self_attn_heads`

Occurrences: 1

Context: ...sincos",             self_attn=False,             self_attn_heads=1,             num_parallel_samples=4,         ) ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...shapes = True     has_attentions = False      def setUp(self):         self.model_tester = PatchTSMixerMo...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ests(unittest.TestCase):     @classmethod     def setUpClass(cls):         """Setup method: Called once before...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `student_t`

Occurrences: 1

Context: ...   params.update(loss="nll", distribution_output="student_t")          config = PatchTSMixerConfig(**params) ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `swin_hier`

Occurrences: 5

Context: ...ool = True,         norm_mlp="LayerNorm",         swin_hier: int = 0,         # masking related         mask_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `target_input`

Occurrences: 7

Context: ...l = PatchTSMixerForPrediction(config)             target_input = self.__class__.correct_forecast_output         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `target_output`

Occurrences: 9

Context: ...tion_channel_indices is not None:                 target_output = self.__class__.correct_sel_forecast_output     ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `target_val`

Occurrences: 4

Context: ... mdl = PatchTSMixerForPrediction(config)          target_val = self.__class__.correct_forecast_output         ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `target_values`

Occurrences: 11

Context: ...er.num_targets, rng=rng)             inputs_dict["target_values"] = labels         elif model_class in get_values...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ort inspect import itertools import random import tempfile import unittest  import numpy as np from huggingf...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_classification`

Occurrences: 1

Context: ...avg_pool"],             )         )     )     def test_classification(self, mode, self_attn, scaling, gated_attn, head_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_classification_full`

Occurrences: 1

Context: ...s__.correct_classification_output.shape)      def test_classification_full(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_classification_full_with_return_dict`

Occurrences: 1

Context: ...Equal(output.loss.item() < np.inf, True)      def test_classification_full_with_return_dict(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_classification_head`

Occurrences: 1

Context: ...       self.forecast_full_module(params)      def test_classification_head(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...factor", "num_hidden_layers"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rs.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast`

Occurrences: 1

Context: ...e", "nll"],             )         )     )     def test_forecast(self, mode, self_attn, scaling, gated_attn, predi...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full`

Occurrences: 1

Context: ...ples.sequences.shape, ref_samples.shape)      def test_forecast_full(self):         self.check_module(task="forecast",...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_2`

Occurrences: 1

Context: ...s__.params, output_hidden_states = True)      def test_forecast_full_2(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_2_with_return_dict`

Occurrences: 1

Context: ...odule(params, output_hidden_states=True)      def test_forecast_full_2_with_return_dict(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_3`

Occurrences: 1

Context: ...t_hidden_states=True, return_dict=False)      def test_forecast_full_3(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_4`

Occurrences: 1

Context: ...odule(params, output_hidden_states=True)      def test_forecast_full_4(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_5`

Occurrences: 1

Context: ...odule(params, output_hidden_states=True)      def test_forecast_full_5(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_distributional`

Occurrences: 1

Context: ...       self.forecast_full_module(params)      def test_forecast_full_distributional(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_distributional_2`

Occurrences: 1

Context: ...       self.forecast_full_module(params)      def test_forecast_full_distributional_2(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_distributional_3`

Occurrences: 1

Context: ...       self.forecast_full_module(params)      def test_forecast_full_distributional_3(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_full_distributional_4`

Occurrences: 1

Context: ...       self.forecast_full_module(params)      def test_forecast_full_distributional_4(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecast_head`

Occurrences: 1

Context: ...rtEqual(output[0].item() < np.inf, True)      def test_forecast_head(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forecasting_head`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_forecasting_head(self):         model = PatchTSMixerForPrediction....

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...in_input_name, observed_main_input_name)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ecoder = False      test_missing_keys = False     test_inputs_embeds = False      test_resize_embeddings = True     te...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...e     test_resize_position_embeddings = False     test_mismatched_shapes = True     has_attentions = False      def setUp(...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...ble() else {}     is_encoder_decoder = False      test_missing_keys = False     test_inputs_embeds = False      test_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...n="Model does not have input embeddings")     def test_model_get_set_embeddings(self):         pass   def prepare_batch(repo_id="...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...              dict_inputs,             )      def test_model_main_input_name(self):         model_signature = inspect.signatur...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...ze_tokens_embeddings(self):         pass      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_patchmodel`

Occurrences: 1

Context: ....shape, self.__class__.enc_output.shape)      def test_patchmodel(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_patchtsmixer_encoder`

Occurrences: 1

Context: ...ls.params["num_targets"], (batch_size,))      def test_patchtsmixer_encoder(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_prediction_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_prediction_generation(self):         model = PatchTSMixerForPrediction....

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pretrain`

Occurrences: 1

Context: ...ue, False],             )         )     )     def test_pretrain(         self,         mode,         self_attn,  ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pretrain_full`

Occurrences: 1

Context: ...__class__.correct_pretrain_output.shape)      def test_pretrain_full(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pretrain_full_with_return_dict`

Occurrences: 1

Context: ...Equal(output.loss.item() < np.inf, True)      def test_pretrain_full_with_return_dict(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pretrain_head`

Occurrences: 1

Context: ...ModelIntegrationTests(unittest.TestCase):     def test_pretrain_head(self):         model = PatchTSMixerForPretraining...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_pretrainhead`

Occurrences: 1

Context: ...ut.shape, self.__class__.enc_data.shape)      def test_pretrainhead(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression`

Occurrences: 1

Context: ...e", "nll"],             )         )     )     def test_regression(self, mode, self_attn, scaling, gated_attn, head_...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression_full`

Occurrences: 1

Context: ...class__.correct_regression_output.shape)      def test_regression_full(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression_full_distribute`

Occurrences: 1

Context: ...Equal(output.loss.item() < np.inf, True)      def test_regression_full_distribute(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression_full_distribute_2`

Occurrences: 1

Context: ...ples.sequences.shape, ref_samples.shape)      def test_regression_full_distribute_2(self):         params = self.__class__.params.cop...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression_full_with_return_dict`

Occurrences: 1

Context: ...Equal(output.loss.item() < np.inf, True)      def test_regression_full_with_return_dict(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_regression_head`

Occurrences: 1

Context: ...Equal(output.loss.item() < np.inf, True)      def test_regression_head(self):         config = PatchTSMixerConfig(**self...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ..._keys = False     test_inputs_embeds = False      test_resize_embeddings = True     test_resize_position_embeddings = Fals...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_resize_position_embeddings`

Occurrences: 1

Context: ...ds = False      test_resize_embeddings = True     test_resize_position_embeddings = False     test_mismatched_shapes = True     has...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...ttest.skip(reason="No tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...s)], expected_arg_names)      @is_flaky()     def test_retain_grad_hidden_states_attentions(self):         super().test_retain_grad_hidden_st...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...ates"] = True         return inputs_dict      def test_save_load_strict(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `torch`

Occurrences: 37

Context: ...RANCE = 1e-4  if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...sting_utils import is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_i...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...oad from parameterized import parameterized  from transformers import is_torch_available from transformers.model...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `transformers.models.patchtsmixer.modeling_patchtsmixer`

Occurrences: 1

Context: ...cation,         PatchTSMixerModel,     )     from transformers.models.patchtsmixer.modeling_patchtsmixer import (         PatchTSMixerEncoder,         Pat...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_con...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `tuple_inputs`

Occurrences: 12

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...s_.values())                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...rt itertools import random import tempfile import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `use_positional_encoding`

Occurrences: 2

Context: ...tion=None,             scaling="std",             use_positional_encoding=False,             positional_encoding="sincos", ...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...tch = torch.load(file, map_location=torch_device, weights_only=True)     return batch   @require_torch @slow cla...

[View in documentation](test_modeling_patchtsmixer.py_docs.md)

