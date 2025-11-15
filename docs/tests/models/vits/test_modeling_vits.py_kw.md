# Keywords: test_modeling_vits.py

**File**: `tests/models/vits/test_modeling_vits.py`
**Keywords extracted**: 133

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...et_seed  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_vits.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...     model.eval()              # Wrap model in nn.DataParallel             model = torch.nn.DataParallel(model) ...

[View in documentation](test_modeling_vits.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vits.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     global_rng,     ids_tensor,     random_atten...

[View in documentation](test_modeling_vits.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vits.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import PreTrainedConfig, VitsConfig from transformers.testing_utils impor...

[View in documentation](test_modeling_vits.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VITS model."""  import copy import os import temp...

[View in documentation](test_modeling_vits.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...dict, model_class))[0]              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_vits.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (VitsModel,) if is_torc...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsConfig`

Occurrences: 3

Context: ...as np  from transformers import PreTrainedConfig, VitsConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsModel`

Occurrences: 7

Context: ...):     import torch      from transformers import VitsModel, VitsTokenizer   CONFIG_NAME = "config.json" GENE...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsModelIntegrationTests`

Occurrences: 1

Context: ...module.bias.fill_(3)   @require_torch @slow class VitsModelIntegrationTests(unittest.TestCase):     def test_forward(self):  ...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsModelTest`

Occurrences: 1

Context: ...4), result.waveform.shape)   @require_torch class VitsModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsModelTester`

Occurrences: 2

Context: ...    return configs_no_init   @require_torch class VitsModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vits.py_docs.md)

### `VitsTokenizer`

Occurrences: 3

Context: ...rt torch      from transformers import VitsModel, VitsTokenizer   CONFIG_NAME = "config.json" GENERATION_CONFIG_N...

[View in documentation](test_modeling_vits.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...t   @require_torch class VitsModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vits.py_docs.md)

### `_config_zero_init`

Occurrences: 2

Context: ...TION_CONFIG_NAME = "generation_config.json"   def _config_zero_init(config):     configs_no_init = copy.deepcopy(conf...

[View in documentation](test_modeling_vits.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_vits.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_vits.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (VitsModel,) if is_torch_available() else ()   ...

[View in documentation](test_modeling_vits.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...        )         # fmt: on         torch.testing.assert_close(outputs.waveform[0, 10000:10030].cpu(), EXPECTED_...

[View in documentation](test_modeling_vits.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...lf.seq_length], self.vocab_size).clamp(2)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_vits.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=7,         is_training=Fals...

[View in documentation](test_modeling_vits.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...      self.assertEqual(                     model.can_generate(), os.path.exists(os.path.join(tmpdirname, GENERA...

[View in documentation](test_modeling_vits.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_vits.py_docs.md)

### `check_save_load`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def check_save_load(out1, out2):             # make sure we don't hav...

[View in documentation](test_modeling_vits.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...eed(12345)         global_rng.seed(12345)         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_vits.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=VitsConfig, hidden_size=37)      def test_config(...

[View in documentation](test_modeling_vits.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = VitsModelTester(self)         self.config_tester = ConfigTester(self, config_class=VitsConfig, hid...

[View in documentation](test_modeling_vits.py_docs.md)

### `configs_no_init`

Occurrences: 7

Context: ...config.json"   def _config_zero_init(config):     configs_no_init = copy.deepcopy(config)     for key in configs_no...

[View in documentation](test_modeling_vits.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_vits.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 2

Context: ...=self.resblock_dilation_sizes,         )      def create_and_check_model_forward(self, config, inputs_dict):         model = VitsM...

[View in documentation](test_modeling_vits.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_vits.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_vits.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_vits.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ...args)                 set_seed(0)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_vits.py_docs.md)

### `duration_predictor_filter_channels`

Occurrences: 5

Context: ...,         duration_predictor_num_flows=2,         duration_predictor_filter_channels=16,         prior_encoder_num_flows=2,         up...

[View in documentation](test_modeling_vits.py_docs.md)

### `duration_predictor_num_flows`

Occurrences: 5

Context: ...ocab_size=38,         spectrogram_bins=8,         duration_predictor_num_flows=2,         duration_predictor_filter_channels=16,...

[View in documentation](test_modeling_vits.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...orm.shape, (1, 87040))         # fmt: off         expected_logits = Expectations({             ("cuda", None): [   ...

[View in documentation](test_modeling_vits.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             flow_size=sel...

[View in documentation](test_modeling_vits.py_docs.md)

### `flow_size`

Occurrences: 5

Context: ...on_heads=2,         intermediate_size=64,         flow_size=16,         vocab_size=38,         spectrogram_bi...

[View in documentation](test_modeling_vits.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...           )                  model = model_class.from_pretrained(tmpdirname)                 model.to(torch_device...

[View in documentation](test_modeling_vits.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...IG_NAME = "config.json" GENERATION_CONFIG_NAME = "generation_config.json"   def _config_zero_init(config):     config...

[View in documentation](test_modeling_vits.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()         inputs_dict = {             "input_ids"...

[View in documentation](test_modeling_vits.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...   EXPECTED_LOGITS = torch.tensor(expected_logits.get_expectation(), dtype=torch.float16)          # fmt: on       ...

[View in documentation](test_modeling_vits.py_docs.md)

### `global_rng`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     global_rng,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_vits.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...r = False      test_resize_embeddings = False     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_vits.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... seq_length=7,         is_training=False,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vits.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...mport (     ModelTesterMixin,     global_rng,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_vits.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...:         if "_range" in key or "_std" in key or "initializer_factor" in key or "layer_scale" in key:             seta...

[View in documentation](test_modeling_vits.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_vits.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...     set_seed(555)  # make deterministic          input_text = "Mister quilter is the apostle of the middle cl...

[View in documentation](test_modeling_vits.py_docs.md)

### `inputs_dict`

Occurrences: 29

Context: ...gth])          config = self.get_config()         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_vits.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...     pass      @unittest.skip(reason="VITS has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_vits.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=2,         intermediate_size=64,         flow_size=16,         vocab_size=38, ...

[View in documentation](test_modeling_vits.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...sModel} if is_torch_available() else {}     )     is_encoder_decoder = False      test_resize_embeddings = False     h...

[View in documentation](test_modeling_vits.py_docs.md)

### `is_flaky`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     is_flaky,     is_torch_available,     require_torch,     r...

[View in documentation](test_modeling_vits.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...alue in inputs_dict.items():             if torch.is_tensor(value):                 # make all elements of th...

[View in documentation](test_modeling_vits.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...tils import (     Expectations,     is_flaky,     is_torch_available,     require_torch,     require_torch_fp16,     r...

[View in documentation](test_modeling_vits.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      batch_size=2,         seq_length=7,         is_training=False,         hidden_size=16,         num_hidden...

[View in documentation](test_modeling_vits.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ... "_std" in key or "initializer_factor" in key or "layer_scale" in key:             setattr(configs_no_init, key...

[View in documentation](test_modeling_vits.py_docs.md)

### `max_diff`

Occurrences: 2

Context: ...           out_1[np.isnan(out_1)] = 0             max_diff = np.amax(np.abs(out_1 - out_2))             self...

[View in documentation](test_modeling_vits.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...      inputs_dict[key] = value.to(0)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vits.py_docs.md)

### `model_tester`

Occurrences: 6

Context: ...ntions = False      def setUp(self):         self.model_tester = VitsModelTester(self)         self.config_teste...

[View in documentation](test_modeling_vits.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...             set_seed(555)             with torch.no_grad():                 _ = model(**self._prepare_for_...

[View in documentation](test_modeling_vits.py_docs.md)

### `no_init_subconfig`

Occurrences: 2

Context: ..._init, key, None), PreTrainedConfig):             no_init_subconfig = _config_zero_init(getattr(configs_no_init, key)...

[View in documentation](test_modeling_vits.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=2,         intermediate_size=64,         flow_siz...

[View in documentation](test_modeling_vits.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...s_training=False,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=2,         interme...

[View in documentation](test_modeling_vits.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...import os import tempfile import unittest  import numpy as np  from transformers import PreTrainedConfig,...

[View in documentation](test_modeling_vits.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_attentions": True})                  tuple_inputs = self._pr...

[View in documentation](test_modeling_vits.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...k_equivalence(model, tuple_inputs, dict_inputs, {"output_hidden_states": True})              tuple_inputs = self._prepar...

[View in documentation](test_modeling_vits.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... (VitsModel,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": VitsModel, "te...

[View in documentation](test_modeling_vits.py_docs.md)

### `posterior_encoder_num_wavenet_layers`

Occurrences: 1

Context: ...f.duration_predictor_filter_channels,             posterior_encoder_num_wavenet_layers=self.num_hidden_layers,             upsample_init...

[View in documentation](test_modeling_vits.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...dilation_sizes = resblock_dilation_sizes      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_vits.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...    }         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_vits.py_docs.md)

### `prior_encoder_num_flows`

Occurrences: 5

Context: ...   duration_predictor_filter_channels=16,         prior_encoder_num_flows=2,         upsample_initial_channel=16,         u...

[View in documentation](test_modeling_vits.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...lTesterMixin,     global_rng,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_vits.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_vits.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...ations,     is_flaky,     is_torch_available,     require_torch,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_vits.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...e,     require_torch,     require_torch_fp16,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_vits.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 5

Context: ...4],         resblock_kernel_sizes=[3, 7],         resblock_dilation_sizes=[[1, 3, 5], [1, 3, 5]],     ):         self.paren...

[View in documentation](test_modeling_vits.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 5

Context: ...],         upsample_kernel_sizes=[16, 4],         resblock_kernel_sizes=[3, 7],         resblock_dilation_sizes=[[1, 3, 5...

[View in documentation](test_modeling_vits.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 set_s...

[View in documentation](test_modeling_vits.py_docs.md)

### `return_labels`

Occurrences: 8

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_vits.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ospel!"         input_ids = tokenizer(input_text, return_tensors="pt").input_ids.to(torch_device)          with to...

[View in documentation](test_modeling_vits.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # TODO: @ydshieh     @is_flaky(description...

[View in documentation](test_modeling_vits.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # the config file (a...

[View in documentation](test_modeling_vits.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=2,         seq_length=7,         is_training=False,         hidden_size...

[View in documentation](test_modeling_vits.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...dings = False     has_attentions = False      def setUp(self):         self.model_tester = VitsModelTeste...

[View in documentation](test_modeling_vits.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_vits.py_docs.md)

### `set_seed`

Occurrences: 9

Context: ..._device, ) from transformers.trainer_utils import set_seed  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vits.py_docs.md)

### `spectrogram_bins`

Occurrences: 5

Context: ...     flow_size=16,         vocab_size=38,         spectrogram_bins=8,         duration_predictor_num_flows=2,       ...

[View in documentation](test_modeling_vits.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...orch VITS model."""  import copy import os import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ....skip(reason="VITS is not deterministic")     def test_batching_equivalence(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=VitsConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ansformers.trainer_utils import set_seed  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ....skip(reason="VITS is not deterministic")     def test_determinism(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_forward`

Occurrences: 1

Context: ...ModelIntegrationTests(unittest.TestCase):     def test_forward(self):         # GPU gives different results than...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_forward_fp16`

Occurrences: 1

Context: ...1e-4, atol=1e-4)      @require_torch_fp16     def test_forward_fp16(self):         # GPU gives different results than...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ....skip(reason="VITS has no inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...p(reason="Need to fix this after #26538")     def test_model_forward(self):         set_seed(12345)         global_rng...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ip(reason="VITS has no input embeddings")     def test_model_get_set_embeddings(self):         pass      # override since the mod...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...eed to set the seed for each forward pass     def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     global_rng,   ...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...have the same sequence length across GPUs     def test_multi_gpu_data_parallel_forward(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_pipeline_feature_extraction`

Occurrences: 2

Context: ...on="torch 2.2.0 gives `Timeout >120.0s`")     def test_pipeline_feature_extraction(self):         super().test_pipeline_feature_extr...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_pipeline_feature_extraction_fp16`

Occurrences: 2

Context: ...on="torch 2.2.0 gives `Timeout >120.0s`")     def test_pipeline_feature_extraction_fp16(self):         super().test_pipeline_feature_extr...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...else {}     )     is_encoder_decoder = False      test_resize_embeddings = False     has_attentions = False      def setUp...

[View in documentation](test_modeling_vits.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...eed to set the seed for each forward pass     def test_save_load(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vits.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt PreTrainedConfig, VitsConfig from transformers.testing_utils import (     Expectations,     is_flaky,     is_t...

[View in documentation](test_modeling_vits.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_vits.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import VitsModel, VitsToke...

[View in documentation](test_modeling_vits.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ..._fp16,     require_torch_multi_gpu,     slow,     torch_device, ) from transformers.trainer_utils import set_see...

[View in documentation](test_modeling_vits.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from ...test_configuration_commo...

[View in documentation](test_modeling_vits.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers import PreTrainedConfig, VitsConfig from transfor...

[View in documentation](test_modeling_vits.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers import PreTrainedConfig, VitsConfig from transformers.testing_utils import (     Expectations,     is_flaky,     is_t...

[View in documentation](test_modeling_vits.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...rch_multi_gpu,     slow,     torch_device, ) from transformers.trainer_utils import set_seed  from ...test_configuration_commo...

[View in documentation](test_modeling_vits.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_vits.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_vits.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_vits.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...ad():                 set_seed(0)                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_vits.py_docs.md)

### `unittest`

Occurrences: 8

Context: ..."""  import copy import os import tempfile import unittest  import numpy as np  from transformers import Pre...

[View in documentation](test_modeling_vits.py_docs.md)

### `upsample_initial_channel`

Occurrences: 5

Context: ...ls=16,         prior_encoder_num_flows=2,         upsample_initial_channel=16,         upsample_rates=[8, 2],         upsamp...

[View in documentation](test_modeling_vits.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 5

Context: ...hannel=16,         upsample_rates=[8, 2],         upsample_kernel_sizes=[16, 4],         resblock_kernel_sizes=[3, 7],   ...

[View in documentation](test_modeling_vits.py_docs.md)

### `upsample_rates`

Occurrences: 5

Context: ...s=2,         upsample_initial_channel=16,         upsample_rates=[8, 2],         upsample_kernel_sizes=[16, 4],   ...

[View in documentation](test_modeling_vits.py_docs.md)

### `use_stochastic_duration_prediction`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.use_stochastic_duration_prediction = False          # move input tensors to cuda:O  ...

[View in documentation](test_modeling_vits.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...termediate_size=64,         flow_size=16,         vocab_size=38,         spectrogram_bins=8,         duration_...

[View in documentation](test_modeling_vits.py_docs.md)

### `weight_g`

Occurrences: 3

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_vits.py_docs.md)

### `weight_v`

Occurrences: 3

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_vits.py_docs.md)

