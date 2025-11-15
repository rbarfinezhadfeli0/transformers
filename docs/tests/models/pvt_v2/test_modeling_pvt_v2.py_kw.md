# Keywords: test_modeling_pvt_v2.py

**File**: `tests/models/pvt_v2/test_modeling_pvt_v2.py`
**Keywords extracted**: 129

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 4

Context: ...):     import torch      from transformers import AutoImageProcessor, PvtV2ForImageClassification, PvtV2Model   if is_...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_device, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...l   if is_vision_available():     from PIL import Image   class PvtV2ConfigTester(ConfigTester):     def ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2Backbone`

Occurrences: 2

Context: ...empfile import unittest  from transformers import PvtV2Backbone, PvtV2Config, is_torch_available, is_vision_avail...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2BackboneTest`

Occurrences: 1

Context: ...   _ = model(pixel_values)   @require_torch class PvtV2BackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2ConfigTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class PvtV2ConfigTester(ConfigTester):     def run_common_tests(self):   ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2ModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class PvtV2ModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2ModelTest`

Occurrences: 1

Context: ...769.png")     return image   @require_torch class PvtV2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PvtV2ModelTester`

Occurrences: 3

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class PvtV2ModelTester(ModelTesterMixin):     def __init__(         self...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PvtV2 model."""  import inspect import tempfile i...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...(out_indices=[0, 1, 2, 3])          with tempfile.TemporaryDirectory() as tmpdirname:             config_first.save_pr...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PvtV2Model, PvtV2ForIm...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...nd to out_features         with self.assertRaises(ValueError):             config = config_class(out_features=...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class PvtV2ModelTester(ModelTesterMixin):     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (PvtV2Model, PvtV2ForImageClassification) if is...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...-0.9702]).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=None,         num_channels...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `check_training_gradient_checkpointing`

Occurrences: 2

Context: ...    # Scenario - 1 default behaviour         self.check_training_gradient_checkpointing()      @unittest.skip(reason="This architecture d...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `config_class`

Occurrences: 15

Context: ...def run_common_tests(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `config_first`

Occurrences: 3

Context: ...         config_class = self.config_class         config_first = config_class(out_indices=[0, 1, 2, 3])         ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `config_second`

Occurrences: 5

Context: ...fig_first.save_pretrained(tmpdirname)             config_second = self.config_class.from_pretrained(tmpdirname)  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = PvtV2ModelTester(self)         self.config_tester = PvtV2ConfigTester(self, config_class=PvtV2Confi...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `downsampling_rates`

Occurrences: 3

Context: ...,         hidden_sizes=[16, 32, 64, 128],         downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 2,...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...ce).eval()          image = prepare_img()         encoded_inputs = image_processor(images=image, return_tensors="p...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = len(self.model_tester.depths)             self....

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...           outputs = model(pixel_values)          expected_shape = torch.Size((1, model.config.num_labels))       ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([-1.4192, -1.9158, -0.9702]).to(to...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `expected_stage_names`

Occurrences: 2

Context: ..., "depths") else config.num_hidden_layers         expected_stage_names = [f"stage{idx}" for idx in range(1, num_stages +...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ... "OpenGVLab/pvt_v2_b0"         model = PvtV2Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ge_size], self.num_labels)          config = self.get_config()         return config, pixel_values, labels    ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...      @unittest.skip(reason="Pvt-V2 does not have get_input_embeddings method and get_output_embeddings methods")     de...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...-V2 does not have get_input_embeddings method and get_output_embeddings methods")     def test_model_get_set_embeddings(s...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 1

Context: ...       self.check_training_gradient_checkpointing(gradient_checkpointing_kwargs={"use_reentrant": True})      def test_hidden_sta...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ... {}     )      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...e_labels=True,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...(self):         # only resize + normalize         image_processor = AutoImageProcessor.from_pretrained("OpenGVLab/p...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...f,         parent,         batch_size=13,         image_size=None,         num_channels=3,         num_encoder...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...)      @unittest.skip(reason="Pvt-V2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch PvtV2 model."""  import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...m transformers import PvtV2Backbone, PvtV2Config, is_torch_available, is_vision_available from transformers.models.aut...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `is_training`

Occurrences: 5

Context: ... 4, 8],         out_indices=[0, 1, 2, 3],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...t PvtV2Backbone, PvtV2Config, is_torch_available, is_vision_available from transformers.models.auto.modeling_auto impor...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...alues)         self.parent.assertIsNotNone(result.last_hidden_state)      def prepare_config_and_inputs_for_common(se...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "OpenGVLab/pvt_v2_b0"         model = PvtV2Mode...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...ortable = True      def setUp(self):         self.model_tester = PvtV2ModelTester(self)         self.config_test...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...is_vision_available from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES from transformers.test...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...        downsampling_rates=[1, 4, 8, 16],         num_attention_heads=[1, 2, 4, 8],         out_indices=[0, 1, 2, 3],  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...  batch_size=13,         image_size=None,         num_channels=3,         num_encoder_blocks=4,         depths=[...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_encoder_blocks`

Occurrences: 6

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class PvtV2ModelTester(ModelTesterMixin):   ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ....depths) if hasattr(config, "depths") else config.num_hidden_layers         expected_stage_names = [f"stage{idx}" for...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...prob=0.1,         initializer_range=0.02,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...ss()         self.assertIsNotNone(config)         num_stages = len(config.depths) if hasattr(config, "depths")...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `out_features`

Occurrences: 14

Context: ...d_stage_names)         self.assertTrue(set(config.out_features).issubset(set(config.stage_names)))          # Te...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `out_indices`

Occurrences: 22

Context: ...        num_attention_heads=[1, 2, 4, 8],         out_indices=[0, 1, 2, 3],         is_training=True,         u...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": PvtV2Model, "i...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ssertIsNotNone(result.last_hidden_state)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...AMES from transformers.testing_utils import (     require_accelerate,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...esting_utils import (     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_accelerate,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...   encoded_inputs = image_processor(images=image, return_tensors="pt")         pixel_values = encoded_inputs.pixel...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...   class PvtV2ConfigTester(ConfigTester):     def run_common_tests(self):         config = self.config_class(**self....

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...rectory() as tmpdirname:             config_first.save_pretrained(tmpdirname)             config_second = self.conf...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = PvtV2ModelTest...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `sr_ratios`

Occurrences: 5

Context: ...er_blocks=4,         depths=[2, 2, 2, 2],         sr_ratios=[8, 4, 2, 1],         hidden_sizes=[16, 32, 64, 1...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `stage_names`

Occurrences: 6

Context: ... num_stages + 1)]         self.assertEqual(config.stage_names, expected_stage_names)         self.assertTrue(se...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...he PyTorch PvtV2 model."""  import inspect import tempfile import unittest  from transformers import PvtV2Ba...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...orch_fp16,     slow,     torch_device, )  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_batching_equivalence(self, atol=5e-4, rtol=5e-4):         super().test...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...igTester(self, config_class=PvtV2Config)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_config_save_pretrained`

Occurrences: 1

Context: ..."stage1", "stage2"], out_indices=[0, 2])      def test_config_save_pretrained(self):         config_class = self.config_class  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...pointing_kwargs={"use_reentrant": True})      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_fp16(self):         r"""         A small test to make ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_inference_image_classification`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_image_classification(self):         # only resize + normalize         ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_inference_model`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_model(self):         model = PvtV2Model.from_pretrained...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ason="Pvt-V2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...names[:1], expected_arg_names)      @slow     def test_model_from_pretrained(self):         model_name = "OpenGVLab/pvt_v2_b0"...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ethod and get_output_embeddings methods")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...ure does not work with using reentrant.")     def test_training_gradient_checkpointing(self):         # Scenario - 1 default behaviour  ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...ure does not work with using reentrant.")     def test_training_gradient_checkpointing_use_reentrant(self):         # Scenario - 2 with `use_reentrant...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...auto import MODEL_MAPPING_NAMES from transformers.testing_utils import (     require_accelerate,     require_torc...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...age_size)          self.assertEqual(config_second.to_dict(), config_first.to_dict())      def setUp(self): ...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `torch`

Occurrences: 14

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import AutoImageProcessor,...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...test_backbone_common import BackboneT...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort inspect import tempfile import unittest  from transformers import PvtV2Backbone, PvtV2Config, is_torch_avail...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES from transformers.test...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...uto.modeling_auto import MODEL_MAPPING_NAMES from transformers.testing_utils import (     require_accelerate,     require_torc...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `unittest`

Occurrences: 8

Context: ... model."""  import inspect import tempfile import unittest  from transformers import PvtV2Backbone, PvtV2Con...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[0, 1, 2, 3],         is_training=True,         use_labels=True,         hidden_act="gelu",         hidden_d...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

### `use_reentrant`

Occurrences: 2

Context: ...use_reentrant(self):         # Scenario - 2 with `use_reentrant=True` - this is the default value that is used in...

[View in documentation](test_modeling_pvt_v2.py_docs.md)

