# Keywords: test_modeling_yolos.py

**File**: `tests/models/yolos/test_modeling_yolos.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoImageProcessor   class YolosModelTester:     def __init__(      ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_yolos.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_yolos.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image      from transformers import AutoImageProcessor ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_yolos.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_yolos.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch YOLOS model."""  import unittest from functools i...

[View in documentation](test_modeling_yolos.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import YolosConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosForObjectDetection`

Occurrences: 6

Context: ...rom torch import nn      from transformers import YolosForObjectDetection, YolosModel   if is_vision_available():     from ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosModel`

Occurrences: 5

Context: ...from transformers import YolosForObjectDetection, YolosModel   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class YolosModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class YolosModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_yolos.py_docs.md)

### `YolosModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class YolosModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...oImageProcessor   class YolosModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_yolos.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ...= True      # special case for head model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_yolos.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_yolos.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (YolosModel, YolosForObjectDetection) if is_tor...

[View in documentation](test_modeling_yolos.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ...vice=torch_device         )         torch.testing.assert_close(outputs.logits[0, :3, :3], expected_slice_logits,...

[View in documentation](test_modeling_yolos.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... YOLOS does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `attn_implementation`

Occurrences: 6

Context: ...rgets=8,         num_detection_tokens=10,         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=[30, 30],         patch_si...

[View in documentation](test_modeling_yolos.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import YolosConfig from transf...

[View in documentation](test_modeling_yolos.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_yolos.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_yolos.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_yolos.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=YolosConfig, has_text_modality=False, hidden_size...

[View in documentation](test_modeling_yolos.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = YolosModelTester(self)         self.config_tester = ConfigTester(self, config_class=YolosConfig, ha...

[View in documentation](test_modeling_yolos.py_docs.md)

### `create_and_check_for_object_detection`

Occurrences: 2

Context: ...ted_seq_len, self.hidden_size)         )      def create_and_check_for_object_detection(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_yolos.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_yolos.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return AutoImageProcessor.from_pre...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...0.9978, 0.9875, 0.9848]).to(torch_device)         expected_labels = [75, 75, 17, 63, 17]         expected_slice_box...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_scores`

Occurrences: 2

Context: ...get_sizes=[image.size[::-1]]         )[0]         expected_scores = torch.tensor([0.9991, 0.9801, 0.9978, 0.9875, 0...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_seq_len`

Occurrences: 4

Context: ...ize) * (image_size[0] // patch_size)         self.expected_seq_len = num_patches + 1 + self.num_detection_tokens    ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...s.pixel_values)          # verify outputs         expected_shape = torch.Size((1, 100, 92))         self.assertEqu...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_slice_boxes`

Occurrences: 4

Context: ...           device=torch_device,         )         expected_slice_boxes = torch.tensor(             [[0.2536, 0.5449, 0.4...

[View in documentation](test_modeling_yolos.py_docs.md)

### `expected_slice_logits`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice_logits = torch.tensor(             [[-23.7219, -10.3165,...

[View in documentation](test_modeling_yolos.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_yolos.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...= "hustvl/yolos-small"         model = YolosModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `functools`

Occurrences: 1

Context: ...the PyTorch YOLOS model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_yolos.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_yolos.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er = ConfigTester(self, config_class=YolosConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_yolos.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_yolos.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_yolos.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...d("hustvl/yolos-small").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_yolos.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         image_size=[30, 30],         patch_size=2,         num_chann...

[View in documentation](test_modeling_yolos.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...of test_modeling_common.py, as YOLOS does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_yolos.py_docs.md)

### `inputs_dict`

Occurrences: 23

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_yolos.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...eling_common.py, as YOLOS does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_yolos.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_yolos.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_yolos.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_yolos.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_yolos.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.expected_seq_len, s...

[View in documentation](test_modeling_yolos.py_docs.md)

### `model_class`

Occurrences: 18

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_yolos.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "hustvl/yolos-small"         model = YolosModel...

[View in documentation](test_modeling_yolos.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `n_targets`

Occurrences: 7

Context: ...        num_labels=3,         scope=None,         n_targets=8,         num_detection_tokens=10,         attn_...

[View in documentation](test_modeling_yolos.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...mage_size=[30, 30],         patch_size=2,         num_channels=3,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_detection_tokens`

Occurrences: 11

Context: ...         scope=None,         n_targets=8,         num_detection_tokens=10,         attn_implementation="eager",     ):  ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ..._size=10,         initializer_range=0.02,         num_labels=3,         scope=None,         n_targets=8,      ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...veral tests)         # expected sequence length = num_patches + 1 (we add 1 for the [CLS] token) + num_detectio...

[View in documentation](test_modeling_yolos.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ads, seq_len, seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_yolos.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...tch_size=13,         image_size=[30, 30],         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_yolos.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ectDetection) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": YolosMod...

[View in documentation](test_modeling_yolos.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_yolos.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ... postprocessing         results = image_processor.post_process_object_detection(             outputs, threshold=0.3, target_sizes...

[View in documentation](test_modeling_yolos.py_docs.md)

### `pred_boxes`

Occurrences: 3

Context: ...bels + 1))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_detection_token...

[View in documentation](test_modeling_yolos.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ..._patches + 1 + self.num_detection_tokens      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_yolos.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...tch_size, self.num_detection_tokens, 4))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_yolos.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_yolos.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...olosConfig from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_yolos.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_yolos.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          # in YOLOS, the seq_len is differ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_yolos.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="YOLOS does not use ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_yolos.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...onfig.return_dict = True          # in YOLOS, the seq_len is different         seq_len = self.model_tester....

[View in documentation](test_modeling_yolos.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (YolosModel, Yo...

[View in documentation](test_modeling_yolos.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = YolosModelTest...

[View in documentation](test_modeling_yolos.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...ct_detection(             outputs, threshold=0.3, target_sizes=[image.size[::-1]]         )[0]         expected_...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_for_object_detection`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_for_object_detection(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ..._heads, seq_len, seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_object_detection_head(self):         model = YolosForObjectDetection.fr...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...eason="YOLOS does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._detection(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "hustvl/yolos-small" ...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True      # s...

[View in documentation](test_modeling_yolos.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True      # special case for head model     def...

[View in documentation](test_modeling_yolos.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...transformers import YolosConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_yolos.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_yolos.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_yolos.py_docs.md)

### `torch_device`

Occurrences: 17

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_yolos.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import YolosConfig from transformers.testing_util...

[View in documentation](test_modeling_yolos.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...operty  from transformers import YolosConfig from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_yolos.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_yolos.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_yolos.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ing suite for the PyTorch YOLOS model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_yolos.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_yolos.py_docs.md)

