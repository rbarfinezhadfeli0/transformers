# Keywords: test_modeling_mgp_str.py

**File**: `tests/models/mgp_str/test_modeling_mgp_str.py`
**Keywords extracted**: 99

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import MgpstrProcessor   c...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrConfig`

Occurrences: 3

Context: ...ittest  import requests  from transformers import MgpstrConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrForSceneTextRecognition`

Occurrences: 5

Context: ...rom torch import nn      from transformers import MgpstrForSceneTextRecognition, MgpstrModel   if is_vision_available():     from...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrModel`

Occurrences: 4

Context: ...ransformers import MgpstrForSceneTextRecognition, MgpstrModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrModelIntegrationTest`

Occurrences: 1

Context: ... return im   @require_vision @require_torch class MgpstrModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MgpstrModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrModelTester`

Occurrences: 2

Context: ... from transformers import MgpstrProcessor   class MgpstrModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `MgpstrProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import MgpstrProcessor   class MgpstrModelTester:     def __init__(     ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MGP-STR model."""  import unittest  import reques...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MgpstrForSceneTextReco...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...gpstrProcessor   class MgpstrModelTester:     def __init__(         self,         parent,         is_trainin...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MgpstrForSceneTextRecognition,) if is_torch_av...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ce=torch_device,         )          torch.testing.assert_close(outputs.logits[0][:, 1:4, 1:4], expected_slice, r...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ....Size((1, 27, 38)))          out_strs = processor.batch_decode(outputs.logits)         expected_text = "ticket" ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...       parent,         is_training=False,         batch_size=13,         image_size=(32, 128),         patch_s...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=MgpstrConfig, has_text_modality=False)      def t...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = MgpstrModelTester(self)         self.config_tester = ConfigTester(self, config_class=MgpstrConfig, h...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tes=self.output_hidden_states,         )      def create_and_check_model(self, config, pixel_values):         model = Mgps...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...trs["generated_text"][0], expected_text)          expected_slice = torch.tensor(             [[[-39.5397, -44.4024...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `expected_text`

Occurrences: 2

Context: ... = processor.batch_decode(outputs.logits)         expected_text = "ticket"          self.assertEqual(out_strs["ge...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...se"         model = MgpstrForSceneTextRecognition.from_pretrained(model_name).to(torch_device)         processor = ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ....eval()         with torch.no_grad():             generated_ids = model(pixel_values)         self.parent.assertE...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...xt = "ticket"          self.assertEqual(out_strs["generated_text"][0], expected_text)          expected_slice = to...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ze[0], self.image_size[1]])         config = self.get_config()         return config, pixel_values      def ge...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ing:                 continue              config.gradient_checkpointing = True             model = model_class(config)   ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=MgpstrConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...bels=99,         num_wordpiece_labels=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...is_training=False,         batch_size=13,         image_size=(32, 128),         patch_size=4,         num_chan...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...  @unittest.skip(reason="MgpstrModel does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `is_gradient_checkpointing`

Occurrences: 1

Context: ...l_class(config)             self.assertTrue(model.is_gradient_checkpointing)      def test_hidden_states_output(self):       ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...f __init__(         self,         parent,         is_training=False,         batch_size=13,         image_size=...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `max_token_length`

Occurrences: 6

Context: ...    patch_size=4,         num_channels=3,         max_token_length=27,         num_character_labels=38,         num_...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         mlp_ratio=4.0,         patch_embeds_hidden_size=257,       ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...:     @slow     def test_inference(self):         model_name = "alibaba-damo/mgp-str-base"         model = Mgp...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ...utputs = False      def setUp(self):         self.model_tester = MgpstrModelTester(self)         self.config_tes...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...h_device)         model.eval()         with torch.no_grad():             generated_ids = model(pixel_values...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         mlp_ratio=4.0,         patch_embeds_hi...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_bpe_labels`

Occurrences: 5

Context: ...ngth=27,         num_character_labels=38,         num_bpe_labels=99,         num_wordpiece_labels=99,         hidd...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...age_size=(32, 128),         patch_size=4,         num_channels=3,         max_token_length=27,         num_chara...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_character_labels`

Occurrences: 6

Context: ..._channels=3,         max_token_length=27,         num_character_labels=38,         num_bpe_labels=99,         num_wordpi...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...dpiece_labels=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         mlp_rat...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `num_wordpiece_labels`

Occurrences: 5

Context: ...ter_labels=38,         num_bpe_labels=99,         num_wordpiece_labels=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `out_strs`

Occurrences: 2

Context: ...ogits[0].shape, torch.Size((1, 27, 38)))          out_strs = processor.batch_decode(outputs.logits)         ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ....0,         patch_embeds_hidden_size=257,         output_hidden_states=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `patch_embeds_hidden_size`

Occurrences: 4

Context: ...attention_heads=4,         mlp_ratio=4.0,         patch_embeds_hidden_size=257,         output_hidden_states=None,     ):   ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...ch_size=13,         image_size=(32, 128),         patch_size=4,         num_channels=3,         max_token_leng...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...Recognition,) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": MgpstrForScene...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...put_hidden_states = output_hidden_states      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...th, self.num_character_labels)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ... results on an image from the IIIT-5k dataset def prepare_img():     url = "https://i.postimg.cc/ZKwLg2Gw/367-1...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `requests`

Occurrences: 2

Context: ...yTorch MGP-STR model."""  import unittest  import requests  from transformers import MgpstrConfig from trans...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...pstrConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...re_img()         inputs = processor(images=image, return_tensors="pt").pixel_values.to(torch_device)          # fo...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...False     test_attention_outputs = False      def setUp(self):         self.model_tester = MgpstrModelTes...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...all_model_classes:             if not model_class.supports_gradient_checkpointing:                 continue              config.gra...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_batching_equivalence(self, atol=1e-4, rtol=1e-4):         super().test...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...s=MgpstrConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...l does not support feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_gradient_checkp...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_gradient_checkpointing_backward_compatibility`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_gradient_checkpointing_backward_compatibility(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ertTrue(model.is_gradient_checkpointing)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model_name = "alibaba-damo/mgp-str...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."MgpstrModel does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_attention_outputs = False      d...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass   # We will verify our result...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import MgpstrConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `torch`

Occurrences: 8

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...model."""  import unittest  import requests  from transformers import MgpstrConfig from transformers.testing_uti...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...uests  from transformers import MgpstrConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_mgp_str.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...g suite for the PyTorch MGP-STR model."""  import unittest  import requests  from transformers import Mgpstr...

[View in documentation](test_modeling_mgp_str.py_docs.md)

