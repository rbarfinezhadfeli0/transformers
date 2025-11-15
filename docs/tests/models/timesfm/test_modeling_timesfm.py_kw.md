# Keywords: test_modeling_timesfm.py

**File**: `tests/models/timesfm/test_modeling_timesfm.py`
**Keywords extracted**: 71

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google LLC and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin   if is_torch_available():     from transformers ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class TimesFmModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (TimesFmModelForPredict...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TimesFmConfig`

Occurrences: 3

Context: ...umpy as np import torch  from transformers import TimesFmConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TimesFmModelForPrediction`

Occurrences: 6

Context: ...s_torch_available():     from transformers import TimesFmModelForPrediction  TOLERANCE = 1e-4   class TimesFmModelTester:    ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TimesFmModelIntegrationTests`

Occurrences: 1

Context: ...ved_main_input_name)   @require_torch @slow class TimesFmModelIntegrationTests(unittest.TestCase):     def test_inference(self):...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TimesFmModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TimesFmModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `TimesFmModelTester`

Occurrences: 2

Context: ...mesFmModelForPrediction  TOLERANCE = 1e-4   class TimesFmModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ERANCE = 1e-4   class TimesFmModelTester:     def __init__(         self,         parent,         patch_leng...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...rPrediction,) if is_torch_available() else ()     all_generative_model_classes = ()      test_resize_embeddings = False     is_e...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (TimesFmModelForPrediction,) if is_torch_availa...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...= 0.0,         is_training: bool = False,         batch_size: int = 3,     ):         self.parent = parent    ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=TimesFmConfig)      def test_create_and_run_model...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...el_tester = TimesFmModelTester(self)         self.config_tester = ConfigTester(self, config_class=TimesFmConfig) ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `context_length`

Occurrences: 6

Context: ...  parent,         patch_length: int = 32,         context_length: int = 512,         horizon_length: int = 128,   ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...nfig.horizon_length]))         # fmt: off         expected_slice = torch.tensor(             [ 0.9813,  1.0086,  0...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `forecast_input`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         forecast_input = [             torch.tensor(np.sin(np.linspace(0...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `forecast_input_tensor`

Occurrences: 2

Context: ...p.sin(np.linspace(0, 20, 400)),         ]         forecast_input_tensor = [torch.tensor(ts, dtype=torch.float32, device=t...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `freq_size`

Occurrences: 5

Context: ...= 512,         horizon_length: int = 128,         freq_size: int = 3,         num_hidden_layers: int = 1,    ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `frequency_input`

Occurrences: 6

Context: ....float32, device=torch_device),         ]         frequency_input = torch.tensor([0, 1, 2], dtype=torch.long, devic...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...(self):         model = TimesFmModelForPrediction.from_pretrained("google/timesfm-2.0-500m-pytorch").to(torch_devic...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h         self.hidden_size = hidden_size      def get_config(self):         return TimesFmConfig(             ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...actor=self.initializer_factor,         )      def get_pipeline_config(self):         return self.get_config()      def ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ... 16,         intermediate_size: int = 32,         head_dim: int = 8,         num_heads: int = 2,         tol...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... = 3,         num_hidden_layers: int = 1,         hidden_size: int = 16,         intermediate_size: int = 32,  ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `horizon_length`

Occurrences: 6

Context: ... = 32,         context_length: int = 512,         horizon_length: int = 128,         freq_size: int = 3,         n...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `initializer_factor`

Occurrences: 5

Context: ...   use_positional_embedding: bool = True,         initializer_factor: float = 0.0,         is_training: bool = False, ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...nput) = self.prepare_config_and_inputs()          inputs_dict = {             "past_values": forecast_input,   ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import unittest  import numpy as np import torch ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...: int = 1,         hidden_size: int = 16,         intermediate_size: int = 32,         head_dim: int = 8,         num...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...sses = ()      test_resize_embeddings = False     is_encoder_decoder = False     test_inputs_embeds = False      def s...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rt torch  from transformers import TimesFmConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...         initializer_factor: float = 0.0,         is_training: bool = False,         batch_size: int = 3,     )...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...       self.assertEqual(TimesFmModelForPrediction.main_input_name, observed_main_input_name)   @require_torch @slow...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `mean_predictions`

Occurrences: 5

Context: ...lts = model(**inputs_dict)         assert results.mean_predictions is not None      @unittest.skip(reason="Compile n...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...    def test_model_main_input_name(self):         model_signature = inspect.signature(getattr(TimesFmModelForPredic...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...embeds = False      def setUp(self):         self.model_tester = TimesFmModelTester(self)         self.config_te...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  frequency_input = [0, 1, 2]          with torch.no_grad():             output = model(past_values=forecas...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...um_hidden_layers = num_hidden_layers         self.num_attention_heads = num_heads         self.tolerance = tolerance   ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ize: int = 32,         head_dim: int = 8,         num_heads: int = 2,         tolerance: float = 1e-6,       ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...h: int = 128,         freq_size: int = 3,         num_hidden_layers: int = 1,         hidden_size: int = 16,         ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... License.  import inspect import unittest  import numpy as np import torch  from transformers import Time...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ... is the name of the argument after `self`         observed_main_input_name = list(model_signature.parameters.keys())[1]     ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `pad_val`

Occurrences: 5

Context: ... 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9],         pad_val: float = 1123581321.0,         use_positional_emb...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `past_values`

Occurrences: 2

Context: ...nd_inputs()          inputs_dict = {             "past_values": forecast_input,             "freq": frequency_i...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `patch_length`

Occurrences: 6

Context: ...f __init__(         self,         parent,         patch_length: int = 32,         context_length: int = 512,    ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...(self):         return self.get_config()      def prepare_config_and_inputs(self):         forecast_input = [             tor...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...forecast_input, dim=0), frequency_input)      def prepare_config_and_inputs_for_common(self):         (config, forecast_input, frequency...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...int = 2,         tolerance: float = 1e-6,         rms_norm_eps: float = 1e-6,         quantiles: list[float] = [...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...ze          # The size of test input         self.seq_length = context_length // patch_length         self.hid...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...r = False     test_inputs_embeds = False      def setUp(self):         self.model_tester = TimesFmModelTe...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_create_and_run_model`

Occurrences: 1

Context: ...Tester(self, config_class=TimesFmConfig)      def test_create_and_run_model(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...ModelIntegrationTests(unittest.TestCase):     def test_inference(self):         model = TimesFmModelForPrediction....

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ddings = False     is_encoder_decoder = False     test_inputs_embeds = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...n="Model does not have input embeddings")     def test_model_get_set_embeddings(self):         pass      # the main input name is...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...ss      # the main input name is `inputs`     def test_model_main_input_name(self):         model_signature = inspect.signatur...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin   if is_torch_available()...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...lse ()     all_generative_model_classes = ()      test_resize_embeddings = False     is_encoder_decoder = False     test_i...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...pile not yet supported because of masks")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mesFmConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_timesfm.py_docs.md)

### `torch`

Occurrences: 16

Context: ...nspect import unittest  import numpy as np import torch  from transformers import TimesFmConfig, is_torch...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t unittest  import numpy as np import torch  from transformers import TimesFmConfig, is_torch_available from tra...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import TimesFmConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_timesfm.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...tations under the License.  import inspect import unittest  import numpy as np import torch  from transforme...

[View in documentation](test_modeling_timesfm.py_docs.md)

### `use_positional_embedding`

Occurrences: 5

Context: ...],         pad_val: float = 1123581321.0,         use_positional_embedding: bool = True,         initializer_factor: float =...

[View in documentation](test_modeling_timesfm.py_docs.md)

