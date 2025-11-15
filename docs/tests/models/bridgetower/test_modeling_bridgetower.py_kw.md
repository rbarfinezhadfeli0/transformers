# Keywords: test_modeling_bridgetower.py

**File**: `tests/models/bridgetower/test_modeling_bridgetower.py`
**Keywords extracted**: 160

---

## Keyword Index

### `BridgeTower`

Occurrences: 10

Context: ...der the License. """Testing suite for the PyTorch BridgeTower model."""  import unittest from functools import ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerConfig`

Occurrences: 4

Context: ...t cached_property  from transformers import (     BridgeTowerConfig,     BridgeTowerTextConfig,     BridgeTowerVision...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerForContrastiveLearning`

Occurrences: 5

Context: ...ort torch      from transformers import (         BridgeTowerForContrastiveLearning,         BridgeTowerForImageAndTextRetrieval,    ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerForImageAndTextRetrieval`

Occurrences: 6

Context: ...       BridgeTowerForContrastiveLearning,         BridgeTowerForImageAndTextRetrieval,         BridgeTowerForMaskedLM,         BridgeTo...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerImageModelTester`

Occurrences: 2

Context: ...    vocab_size=self.vocab_size,         )   class BridgeTowerImageModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerModel`

Occurrences: 7

Context: ...etrieval,         BridgeTowerForMaskedLM,         BridgeTowerModel,     )  if is_vision_available():     from PIL im...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class BridgeTowerModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BridgeTowerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerModelTester`

Occurrences: 3

Context: ...ates=self.output_hidden_states,         )   class BridgeTowerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerModelTrainingTest`

Occurrences: 1

Context: ...ape, expected_shape)   @slow @require_torch class BridgeTowerModelTrainingTest(unittest.TestCase):     all_training_supported_mo...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerProcessor`

Occurrences: 4

Context: ...om PIL import Image      from transformers import BridgeTowerProcessor   class BridgeTowerTextModelTester:     def __ini...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerTextConfig`

Occurrences: 2

Context: ... transformers import (     BridgeTowerConfig,     BridgeTowerTextConfig,     BridgeTowerVisionConfig,     is_torch_availa...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerTextModelTester`

Occurrences: 2

Context: ... transformers import BridgeTowerProcessor   class BridgeTowerTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `BridgeTowerVisionConfig`

Occurrences: 2

Context: ...BridgeTowerConfig,     BridgeTowerTextConfig,     BridgeTowerVisionConfig,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `Image`

Occurrences: 3

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import BridgeTowerProcesso...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BridgeTower model."""  import unittest from funct...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...essor   class BridgeTowerTextModelTester:     def __init__(         self,         parent,         hidden_act...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `_get_non_used_layer_names`

Occurrences: 2

Context: ... True         return config, inputs_dict      def _get_non_used_layer_names(self, model_class):         non_used_layer_names ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `_is_layer_used`

Occurrences: 2

Context: ...   ]         return non_used_layer_names      def _is_layer_used(self, model_class, layer_name):         non_used_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `_prepare_inputs_for_training`

Occurrences: 2

Context: ...erConfig, hidden_size=37, vocab_size=99)      def _prepare_inputs_for_training(self, model_class):         config, inputs_dict =...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             BridgeTowerModel,      ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `all_training_supported_model_classes`

Occurrences: 2

Context: ...dgeTowerModelTrainingTest(unittest.TestCase):     all_training_supported_model_classes = (         (BridgeTowerForImageAndTextRetrieval,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.image_features[0, :3, :3], expected_slice...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...ize = 99         self.seq_length = 4         self.batch_size = 1         self.is_training = False         self...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `bridgetower_itm_output_last_dimension`

Occurrences: 2

Context: ... pixel_values,         pixel_mask,     ):         bridgetower_itm_output_last_dimension = 2          model = BridgeTowerForImageAndTextRe...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import (     BridgeTowerConfig...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (confi...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=BridgeTowerConfig, hidden_size=37, vocab_size=99)...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...ester = BridgeTowerModelTester(self)         self.config_tester = ConfigTester(self, config_class=BridgeTowerConf...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `contrastive_hidden_size`

Occurrences: 5

Context: ...init_layernorm_from_vision_encoder=False,         contrastive_hidden_size=512,         logit_scale_init_value=2.6592,      ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `create_and_check_for_image_and_text_retrieval`

Occurrences: 2

Context: ...ion_model_tester.hidden_size),         )      def create_and_check_for_image_and_text_retrieval(         self,         config,         input_ids,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `create_and_check_for_masked_language_modeling`

Occurrences: 2

Context: ... bridgetower_itm_output_last_dimension))      def create_and_check_for_masked_language_modeling(         self,         config,         input_ids,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...e_size=self.intermediate_size,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `cross_modal_image_layers`

Occurrences: 2

Context: ... `1` actually depends on the number of layers in `cross_modal_image_layers` (by minus 1)                 "cross_modal_image_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `cross_modal_image_pooler`

Occurrences: 1

Context: ...   "cross_modal_image_layers.1",                 "cross_modal_image_pooler",                 "cross_modal_text_pooler",     ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `cross_modal_text_pooler`

Occurrences: 1

Context: ...     "cross_modal_image_pooler",                 "cross_modal_text_pooler",             ]         return non_used_layer_nam...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `default_processor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return (             BridgeTowerPr...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ..., hidden_states_cross = (                 outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 2

Context: ...t_value          self.batch_size = 1         self.expected_num_hidden_layers = 8         self.is_training = False          sel...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ... outputs.hidden_states             )              expected_num_layers = self.model_tester.expected_num_hidden_layers   ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size([1, 2])         self.assertEqual(out...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ts.image_features.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.6518, 0.4978, -0...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `extract_output`

Occurrences: 1

Context: ...sor from output per different model_class     def extract_output(self, outputs, model_class):         return outpu...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ridgetower-base"         model = BridgeTowerModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Torch BridgeTower model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_ids, attention_ma...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `has_attentions`

Occurrences: 4

Context: ...g = False      test_resize_embeddings = False     has_attentions = False      @unittest.skip(reason="Does not work...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...f __init__(         self,         parent,         hidden_act="gelu",         hidden_size=64,         initializ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...       parent,         hidden_act="gelu",         hidden_size=64,         initializer_factor=1,         layer_n...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ..._states if config.is_encoder_decoder else outputs.hidden_states             )              expected_num_layers = ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_states_cross`

Occurrences: 4

Context: ...        hidden_states_text, hidden_states_vision, hidden_states_cross = (                 outputs.encoder_hidden_states...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_states_text`

Occurrences: 3

Context: ...for_class(inputs_dict, model_class))              hidden_states_text, hidden_states_vision, hidden_states_cross = (   ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `hidden_states_vision`

Occurrences: 3

Context: ...t, model_class))              hidden_states_text, hidden_states_vision, hidden_states_cross = (                 outputs....

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `image_features`

Occurrences: 3

Context: ...     self.parent.assertEqual(             result["image_features"].shape,             (self.batch_size, self.visio...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ..._pretrained(model_name).to(torch_device)          image_processor = BridgeTowerProcessor.from_pretrained(model_name...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...alse,         output_hidden_states=False,         image_size=64,     ):         self.parent = parent         s...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `init_layernorm_from_vision_encoder`

Occurrences: 10

Context: ...m_eps=1e-05,         num_hidden_layers=2,         init_layernorm_from_vision_encoder=False,         output_hidden_states=False,       ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `initializer_factor`

Occurrences: 10

Context: ...idden_act="gelu",         hidden_size=64,         initializer_factor=1,         layer_norm_eps=1e-05,         num_atte...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `inputs_dict`

Occurrences: 19

Context: ...l_values, pixel_mask) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ... @unittest.skip(reason="Bridge Tower does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(se...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...ion_heads=4,         num_hidden_layers=2,         intermediate_size=128,         tie_word_embeddings=False,         o...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...          outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states             )         ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...TowerTextConfig,     BridgeTowerVisionConfig,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...ngth = 4         self.batch_size = 1         self.is_training = False         self.output_hidden_states = outpu...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...dgeTowerVisionConfig,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import require...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ..._names      def _is_layer_used(self, model_class, layer_name):         non_used_layer_names = self._get_non_us...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `layer_norm_eps`

Occurrences: 10

Context: ...en_size=64,         initializer_factor=1,         layer_norm_eps=1e-05,         num_attention_heads=4,         num...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `link_tower_type`

Occurrences: 5

Context: ...e,         share_link_tower_layers=False,         link_tower_type="add",         init_layernorm_from_vision_encoder...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `logit_scale_init_value`

Occurrences: 5

Context: ...lse,         contrastive_hidden_size=512,         logit_scale_init_value=2.6592,         hidden_size=64,         num_hidde...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...tract meaningful tensor from output per different model_class     def extract_output(self, outputs, model_class...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...    def test_model_from_pretrained(self):         model_name = "BridgeTower/bridgetower-base"         model = ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...puts["logits"]      def setUp(self):         self.model_tester = BridgeTowerModelTester(self)         self.confi...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...are not None             for name, param in model.named_parameters():                 if self._is_layer_used(model_c...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `no_grad`

Occurrences: 8

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `non_used_layer_name`

Occurrences: 2

Context: ...get_non_used_layer_names(model_class)         for non_used_layer_name in non_used_layer_names:             if non_used_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `non_used_layer_names`

Occurrences: 6

Context: ..._non_used_layer_names(self, model_class):         non_used_layer_names = ["text_model.pooler"]         if model_class ==...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...r_factor=1,         layer_norm_eps=1e-05,         num_attention_heads=4,         num_hidden_layers=2,         intermedi...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...= init_layernorm_from_vision_encoder         self.num_channels = 3         self.num_image_features = 17         ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `num_hidden_layers`

Occurrences: 15

Context: ...eps=1e-05,         num_attention_heads=4,         num_hidden_layers=2,         intermediate_size=128,         tie_wor...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `num_image_features`

Occurrences: 8

Context: ...ncoder         self.num_channels = 3         self.num_image_features = 17         self.batch_size = 1         self.ima...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `output`

Occurrences: 7

Context: ...     # function to extract meaningful tensor from output per different model_class     def extract_output(...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = self.has_attentions          # no need to test ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...e=128,         tie_word_embeddings=False,         output_hidden_states=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"feature-extraction": BridgeTowerModel} if is_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `pixel_mask`

Occurrences: 16

Context: ...nnels, self.image_size, self.image_size])         pixel_mask = random_attention_mask([self.batch_size, self.im...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...     self.parent.assertEqual(             result["pooler_output"].shape,             (self.batch_size, self.text_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `predicted_id`

Occurrences: 2

Context: ...d_shape)          # verify predicted word         predicted_id = outputs.logits.argmax(dim=-1).squeeze(0).tolist...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...put_hidden_states = output_hidden_states      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...text_model_tester.vocab_size),         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...ailable, ) from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...outputs.hidden_states[0][0]         hidden_states.retain_grad()          if self.has_attentions:             at...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `return_loss`

Occurrences: 2

Context: ...puts = model(**inputs, output_hidden_states=True, return_loss=True)          # verify the logits         expect...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...a tower."         inputs = processor(image, text, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...eddings         self.vocab_size = 99         self.seq_length = 4         self.batch_size = 1         self.is_t...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...BridgeTowerModel" else outputs["logits"]      def setUp(self):         self.model_tester = BridgeTowerMod...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `share_cross_modal_transformer_layers`

Occurrences: 5

Context: ..._kwargs=None,         vision_kwargs=None,         share_cross_modal_transformer_layers=True,         share_link_tower_layers=False,     ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `share_link_tower_layers`

Occurrences: 5

Context: ...hare_cross_modal_transformer_layers=True,         share_link_tower_layers=False,         link_tower_type="add",         ini...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...TowerProcessor.from_pretrained(model_name, size={"shortest_edge": 180})          image = Image.open("./tests/fixt...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...erConfig, hidden_size=37, vocab_size=99)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_constrastive_learning`

Occurrences: 1

Context: ...loss.item(), 5.7373, places=4)      @slow     def test_constrastive_learning(self):         model = BridgeTowerForContrastiveL...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_cpu_offload(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_disk_offload`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_disk_offload(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_for_image_and_text_retrieval`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_image_and_text_retrieval(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_for_masked_language_modeling`

Occurrences: 1

Context: ...e_and_text_retrieval(*config_and_inputs)      def test_for_masked_language_modeling(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ates output` is different for BridgeTower     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_image_and_text_retrieval`

Occurrences: 1

Context: ...           else None         )      @slow     def test_image_and_text_retrieval(self):         model = BridgeTowerForImageAndText...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ... got {param.grad} for {name}")      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...gs. Thus this test is not applicable.""")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...Bridge Tower does not use inputs_embeds")     def test_inputs_embeds_matches_input_ids(self):         pass   # We will verify our result...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_masked_language_modeling`

Occurrences: 1

Context: ...loss.item(), 0.5108, places=4)      @slow     def test_masked_language_modeling(self):         model = BridgeTowerForMaskedLM.fro...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...e_modeling(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "BridgeTower/bridgeto...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ings. So this test is not applicable.""")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason=""...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_model_parallelism(self):         pass      # function to extract me...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...available() else {}      is_training = False      test_resize_embeddings = False     has_attentions = False      @unittest...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ates output` is different for BridgeTower     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...        return False         return True      def test_training(self):         for model_class in self.all_traini...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `tests_samples`

Occurrences: 2

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `text_features`

Occurrences: 1

Context: ...     self.parent.assertEqual(             result["text_features"].shape,             (self.batch_size, self.text_...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         text_kwargs=None,         vision_kwargs=None,         share_c...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...f, model_class):         non_used_layer_names = ["text_model.pooler"]         if model_class == BridgeTowerFor...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `text_model_tester`

Occurrences: 11

Context: ...s = {}          self.parent = parent         self.text_model_tester = BridgeTowerTextModelTester(parent, **text_kwarg...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ..._layers=2,         intermediate_size=128,         tie_word_embeddings=False,         output_hidden_states=False,     ):...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...  text_config=self.text_model_tester.get_config().to_dict(),             vision_config=self.vision_model_te...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BridgeTow...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import (     BridgeTowerConfig,     BridgeTowerTe...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ite for the PyTorch BridgeTower model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values, pixel_mask = self.vision_model_tes...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...        parent,         text_kwargs=None,         vision_kwargs=None,         share_cross_modal_transformer_layer...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `vision_model_tester`

Occurrences: 9

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = BridgeTowerImageModelTester(parent, **vision_kw...

[View in documentation](test_modeling_bridgetower.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ord_embeddings = tie_word_embeddings         self.vocab_size = 99         self.seq_length = 4         self.bat...

[View in documentation](test_modeling_bridgetower.py_docs.md)

