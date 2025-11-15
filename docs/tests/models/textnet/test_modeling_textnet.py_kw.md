# Keywords: test_modeling_textnet.py

**File**: `tests/models/textnet/test_modeling_textnet.py`
**Keywords extracted**: 123

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_textnet.py_docs.md)

### `BitBackboneTest`

Occurrences: 1

Context: ... # Copied from tests.models.bit.test_modeling_bit.BitBackboneTest with Bit->TextNet class TextNetBackboneTest(Backb...

[View in documentation](test_modeling_textnet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_textnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 the Fast authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_textnet.py_docs.md)

### `Image`

Occurrences: 2

Context: ... import unittest  import requests from PIL import Image  from transformers import TextNetConfig from tran...

[View in documentation](test_modeling_textnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch TextNet model."""  import unittest  import reques...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some tests o...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNet`

Occurrences: 8

Context: ...der the License. """Testing suite for the PyTorch TextNet model."""  import unittest  import requests from ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetBackbone`

Occurrences: 5

Context: ...):     import torch      from transformers import TextNetBackbone, TextNetForImageClassification, TextNetModel   cl...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetBackboneTest`

Occurrences: 1

Context: ...eling_bit.BitBackboneTest with Bit->TextNet class TextNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetConfig`

Occurrences: 4

Context: ...s from PIL import Image  from transformers import TextNetConfig from transformers.models.textnet.image_processing...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetConfigTester`

Occurrences: 2

Context: ...xtNetForImageClassification, TextNetModel   class TextNetConfigTester(ConfigTester):     def create_and_test_config_com...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetForImageClassification`

Occurrences: 4

Context: ...ch      from transformers import TextNetBackbone, TextNetForImageClassification, TextNetModel   class TextNetConfigTester(ConfigT...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetImageProcessor`

Occurrences: 2

Context: ...rs.models.textnet.image_processing_textnet import TextNetImageProcessor from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetModel`

Occurrences: 6

Context: ...t TextNetBackbone, TextNetForImageClassification, TextNetModel   class TextNetConfigTester(ConfigTester):     de...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetModelIntegrationTest`

Occurrences: 1

Context: ...one(model)   @require_torch @require_vision class TextNetModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TextNetModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `TextNetModelTester`

Occurrences: 3

Context: ...ue(hasattr(config, "num_encoder_blocks"))   class TextNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...der_blocks"))   class TextNetModelTester:     def __init__(         self,         parent,         stem_kerne...

[View in documentation](test_modeling_textnet.py_docs.md)

### `act_func`

Occurrences: 3

Context: ...tem_out_channels = stem_out_channels         self.act_func = stem_act_func         self.dropout_rate = dropo...

[View in documentation](test_modeling_textnet.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (TextNetModel, TextNetForImageClassification, T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ice=torch_device,         )         torch.testing.assert_close(             output.last_hidden_state[0, 12, :3, ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...extNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...age4"],         out_indices=[1, 2, 3, 4],         batch_size=3,         num_channels=3,         image_size=[32...

[View in documentation](test_modeling_textnet.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_textnet.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_textnet.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...ig_common_properties(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTru...

[View in documentation](test_modeling_textnet.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...el_tester = TextNetModelTester(self)         self.config_tester = TextNetConfigTester(self, config_class=TextNetC...

[View in documentation](test_modeling_textnet.py_docs.md)

### `conv_layer_kernel_sizes`

Occurrences: 5

Context: ...ate=0,         ops_order="weight_bn_act",         conv_layer_kernel_sizes=[             [[3, 3]],             [[3, 3]],    ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `conv_layer_strides`

Occurrences: 5

Context: ...[3, 3]],             [[3, 3]],         ],         conv_layer_strides=[             [2],             [2],             [...

[View in documentation](test_modeling_textnet.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ...     return config, pixel_values, labels      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_textnet.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ..._sizes[-1], scale_h, scale_w),         )      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_textnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   image_size=self.image_size,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_textnet.py_docs.md)

### `create_and_test_config_common_properties`

Occurrences: 1

Context: ... class TextNetConfigTester(ConfigTester):     def create_and_test_config_common_properties(self):         config = self.config_class(**self....

[View in documentation](test_modeling_textnet.py_docs.md)

### `dropout_rate`

Occurrences: 5

Context: ...hannels=32,         stem_act_func="relu",         dropout_rate=0,         ops_order="weight_bn_act",         con...

[View in documentation](test_modeling_textnet.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `expected_slice_backbone`

Occurrences: 2

Context: ...tate.shape, torch.Size([1, 512, 20, 27]))         expected_slice_backbone = torch.tensor(             [                 [0....

[View in documentation](test_modeling_textnet.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...e maps         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         scale_h = sel...

[View in documentation](test_modeling_textnet.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_textnet.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...czczup/textnet-base"         model = TextNetModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...idden_sizes          self.num_stages = 5      def get_config(self):         return TextNetConfig(             ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...ings = False     test_torch_exportable = True     has_attentions = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...NetConfigTester(self, config_class=TextNetConfig, has_text_modality=False)      @unittest.skip(reason="TextNet does n...

[View in documentation](test_modeling_textnet.py_docs.md)

### `hidden_sizes`

Occurrences: 11

Context: ...)         self.parent.assertTrue(hasattr(config, "hidden_sizes"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_textnet.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_textnet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_textnet.py_docs.md)

### `image_processing_textnet`

Occurrences: 1

Context: ...rt TextNetConfig from transformers.models.textnet.image_processing_textnet import TextNetImageProcessor from transformers.te...

[View in documentation](test_modeling_textnet.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...    batch_size=3,         num_channels=3,         image_size=[32, 32],         is_training=True,         use_l...

[View in documentation](test_modeling_textnet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... test_modeling_common.py, as TextNet does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_textnet.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...(self):         config = self.config_class(**self.inputs_dict)         self.parent.assertTrue(hasattr(config, "...

[View in documentation](test_modeling_textnet.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ing_common.py, as TextNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              self.asse...

[View in documentation](test_modeling_textnet.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...   torch_device, ) from transformers.utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_textnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._channels=3,         image_size=[32, 32],         is_training=True,         use_labels=True,         num_labels...

[View in documentation](test_modeling_textnet.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.batch_size, self.hidden_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ..._class in self.all_model_classes:             for layer_type in layers_type:                 config.layer_type...

[View in documentation](test_modeling_textnet.py_docs.md)

### `layers_type`

Occurrences: 2

Context: ...er.prepare_config_and_inputs_for_common()         layers_type = ["preactivation", "bottleneck"]         for mod...

[View in documentation](test_modeling_textnet.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "czczup/textnet-base"         model = TextNetMo...

[View in documentation](test_modeling_textnet.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...ntions = False      def setUp(self):         self.model_tester = TextNetModelTester(self)         self.config_te...

[View in documentation](test_modeling_textnet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_textnet.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...)         self.parent.assertTrue(hasattr(config, "num_attention_heads"))         self.parent.assertTrue(hasattr(config,...

[View in documentation](test_modeling_textnet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...dices=[1, 2, 3, 4],         batch_size=3,         num_channels=3,         image_size=[32, 32],         is_traini...

[View in documentation](test_modeling_textnet.py_docs.md)

### `num_encoder_blocks`

Occurrences: 1

Context: ...)         self.parent.assertTrue(hasattr(config, "num_encoder_blocks"))   class TextNetModelTester:     def __init__( ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         num_labels=3,         hidden_sizes=[32, 32, 32, 32, 32],    ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...   self.hidden_sizes = hidden_sizes          self.num_stages = 5      def get_config(self):         return Tex...

[View in documentation](test_modeling_textnet.py_docs.md)

### `ops_order`

Occurrences: 5

Context: ..._act_func="relu",         dropout_rate=0,         ops_order="weight_bn_act",         conv_layer_kernel_sizes=...

[View in documentation](test_modeling_textnet.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...         [2],             [2],         ],         out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...["stage1", "stage2", "stage3", "stage4"],         out_indices=[1, 2, 3, 4],         batch_size=3,         num_c...

[View in documentation](test_modeling_textnet.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...er_type = layer_type                 inputs_dict["output_hidden_states"] = True                 check_hidden_states_outp...

[View in documentation](test_modeling_textnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...tNetBackbone) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": TextNetModel, ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...  )      def create_and_check_model(self, config, pixel_values, labels):         model = TextNetModel(config=con...

[View in documentation](test_modeling_textnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_textnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...del.channels, [config.hidden_sizes[-1]])      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_textnet.py_docs.md)

### `requests`

Occurrences: 2

Context: ...yTorch TextNet model."""  import unittest  import requests from PIL import Image  from transformers import T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...ssor from transformers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_textnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ue).raw)         inputs = processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `scale_h`

Occurrences: 6

Context: ...al()         result = model(pixel_values)         scale_h = self.image_size[0] // 32         scale_w = self...

[View in documentation](test_modeling_textnet.py_docs.md)

### `scale_w`

Occurrences: 6

Context: ...       scale_h = self.image_size[0] // 32         scale_w = self.image_size[1] // 32         self.parent.as...

[View in documentation](test_modeling_textnet.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (TextNetModel, ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...rtable = True     has_attentions = False      def setUp(self):         self.model_tester = TextNetModelTe...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_act_func`

Occurrences: 2

Context: ...channels=3,         stem_out_channels=32,         stem_act_func="relu",         dropout_rate=0,         ops_order...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_in_channels`

Occurrences: 4

Context: ...tem_kernel_size=3,         stem_stride=2,         stem_in_channels=3,         stem_out_channels=32,         stem_act...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_kernel_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         stem_kernel_size=3,         stem_stride=2,         stem_in_channel...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_num_channels`

Occurrences: 1

Context: ...        stem_stride=self.stem_stride,             stem_num_channels=self.stem_in_channels,             stem_out_chann...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_out_channels`

Occurrences: 5

Context: ...tem_stride=2,         stem_in_channels=3,         stem_out_channels=32,         stem_act_func="relu",         dropout...

[View in documentation](test_modeling_textnet.py_docs.md)

### `stem_stride`

Occurrences: 5

Context: ...      parent,         stem_kernel_size=3,         stem_stride=2,         stem_in_channels=3,         stem_out_c...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...son="TextNet does not output attentions")     def test_attention_outputs(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...xtNet does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_for_image_class...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         processor = TextNetImageProcessor....

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...son="TextNet does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...el_common_attributes(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_common_attributes(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "czczup/textnet-base"...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...t does not have input/output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_modeling_bit`

Occurrences: 1

Context: ...)   @require_torch # Copied from tests.models.bit.test_modeling_bit.BitBackboneTest with Bit->TextNet class TextNetBa...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_torch_exportable = True     has_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_torch_exportable = True     has_attentions = False      def setUp(...

[View in documentation](test_modeling_textnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...et import TextNetImageProcessor from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `tests.models.bit.test_modeling_bit.BitBackboneTest`

Occurrences: 1

Context: ...tol=1e-2         )   @require_torch # Copied from tests.models.bit.test_modeling_bit.BitBackboneTest with Bit->TextNet class TextNetBackboneTest(Backb...

[View in documentation](test_modeling_textnet.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import TextNetBackbone, Te...

[View in documentation](test_modeling_textnet.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_textnet.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...test  import requests from PIL import Image  from transformers import TextNetConfig from transformers.models.tex...

[View in documentation](test_modeling_textnet.py_docs.md)

### `transformers.models.textnet.image_processing_textnet`

Occurrences: 1

Context: ...mage  from transformers import TextNetConfig from transformers.models.textnet.image_processing_textnet import TextNetImageProcessor from transformers.te...

[View in documentation](test_modeling_textnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...cessing_textnet import TextNetImageProcessor from transformers.testing_utils import (     require_torch,     require_vision,  ...

[View in documentation](test_modeling_textnet.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_textnet.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...g suite for the PyTorch TextNet model."""  import unittest  import requests from PIL import Image  from tran...

[View in documentation](test_modeling_textnet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ..._size=[32, 32],         is_training=True,         use_labels=True,         num_labels=3,         hidden_sizes=...

[View in documentation](test_modeling_textnet.py_docs.md)

### `weight_bn_act`

Occurrences: 1

Context: ...relu",         dropout_rate=0,         ops_order="weight_bn_act",         conv_layer_kernel_sizes=[             [...

[View in documentation](test_modeling_textnet.py_docs.md)

