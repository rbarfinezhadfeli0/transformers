# Keywords: test_modeling_upernet.py

**File**: `tests/models/upernet/test_modeling_upernet.py`
**Keywords extracted**: 124

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 3

Context: ..._vision_available():     from transformers import AutoImageProcessor   class UperNetModelTester:     def __init__(    ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_upernet.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ..._states), expected_num_stages + 1)              # ConvNext's feature maps are of shape (batch_size, num_chan...

[View in documentation](test_modeling_upernet.py_docs.md)

### `ConvNextConfig`

Occurrences: 2

Context: ...ets import load_dataset  from transformers import ConvNextConfig, UperNetConfig from transformers.testing_utils im...

[View in documentation](test_modeling_upernet.py_docs.md)

### `DataParallel`

Occurrences: 1

Context: ...ing `add_module` which doesn't work well with `nn.DataParallel`")     def test_multi_gpu_data_parallel_forward(s...

[View in documentation](test_modeling_upernet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_upernet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_upernet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch UperNet."""  import unittest  from datasets impor...

[View in documentation](test_modeling_upernet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNet`

Occurrences: 6

Context: ...der the License. """Testing suite for the PyTorch UperNet."""  import unittest  from datasets import load_d...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetConfig`

Occurrences: 3

Context: ...dataset  from transformers import ConvNextConfig, UperNetConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetForSemanticSegmentation`

Occurrences: 7

Context: ...):     import torch      from transformers import UperNetForSemanticSegmentation   if is_vision_available():     from transformers...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetForUniversalSegmentation`

Occurrences: 2

Context: ...val()             if model.__class__.__name__ == "UperNetForUniversalSegmentation":                 self.assertEqual(model.backbone...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetModelIntegrationTest`

Occurrences: 1

Context: ...GB")   @require_torch @require_vision @slow class UperNetModelIntegrationTest(unittest.TestCase):     def test_inference_swin_b...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class UperNetModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_upernet.py_docs.md)

### `UperNetModelTester`

Occurrences: 2

Context: ...om transformers import AutoImageProcessor   class UperNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...mageProcessor   class UperNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_upernet.py_docs.md)

### `add_module`

Occurrences: 1

Context: ...ttest.skip(reason="UperNet has some layers using `add_module` which doesn't work well with `nn.DataParallel`")...

[View in documentation](test_modeling_upernet.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (UperNetForSemanticSegmentation,) if is_torch_a...

[View in documentation](test_modeling_upernet.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...         ).to(torch_device)         torch.testing.assert_close(outputs.logits[0, 0, :3, :3], expected_slice, rto...

[View in documentation](test_modeling_upernet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...perNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `auxiliary_channels`

Occurrences: 1

Context: ...            auxiliary_in_channels=40,             auxiliary_channels=32,             auxiliary_num_convs=1,           ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 1

Context: ...2,             auxiliary_num_convs=1,             auxiliary_concat_input=False,             loss_ignore_index=255,        ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `auxiliary_in_channels`

Occurrences: 1

Context: ...           auxiliary_loss_weight=0.4,             auxiliary_in_channels=40,             auxiliary_channels=32,           ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 1

Context: ...             use_auxiliary_head=True,             auxiliary_loss_weight=0.4,             auxiliary_in_channels=40,       ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 1

Context: ...0,             auxiliary_channels=32,             auxiliary_num_convs=1,             auxiliary_concat_input=False,     ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...(self):         return UperNetConfig(             backbone_config=self.get_backbone_config(),             backbone=...

[View in documentation](test_modeling_upernet.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_p...

[View in documentation](test_modeling_upernet.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         num_channels=3...

[View in documentation](test_modeling_upernet.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_upernet.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["hidden_size"],         )      def test_config(s...

[View in documentation](test_modeling_upernet.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=UperNetConfig,             has_text_modality=Fals...

[View in documentation](test_modeling_upernet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = UperNetModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_upernet.py_docs.md)

### `create_and_check_for_semantic_segmentation`

Occurrences: 2

Context: ...   num_labels=self.num_labels,         )      def create_and_check_for_semantic_segmentation(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_upernet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...or the PyTorch UperNet."""  import unittest  from datasets import load_dataset  from transformers import Con...

[View in documentation](test_modeling_upernet.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_upernet.py_docs.md)

### `expected_num_stages`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_stages = self.model_tester.num_stages             self.a...

[View in documentation](test_modeling_upernet.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...):             outputs = model(**inputs)          expected_shape = torch.Size((1, model.config.num_labels, 512, 51...

[View in documentation](test_modeling_upernet.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor(             [[-7.5958, -7.5958, -...

[View in documentation](test_modeling_upernet.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...heckpoint with timm backbone, as we can't specify features_only and out_indices         config.backbone = "resnet...

[View in documentation](test_modeling_upernet.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_upernet.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...y"         model = UperNetForSemanticSegmentation.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `get_backbone_config`

Occurrences: 2

Context: ...     return config, pixel_values, labels      def get_backbone_config(self):         return ConvNextConfig(            ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 2

Context: ...lable from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_upernet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     has_attentions = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_upernet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...          config_class=UperNetConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_upernet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...abels=True,         intermediate_size=37,         hidden_act="gelu",         type_sequence_label_size=10,     ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ..._config(),             backbone=None,             hidden_size=64,             pool_scales=[1, 2, 3, 6],        ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...    num_channels=3,         num_stages=4,         hidden_sizes=[10, 20, 30, 40],         depths=[1, 1, 1, 1],   ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_upernet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_upernet.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         image_size=32,         num_channels=3,         num_stages=4,...

[View in documentation](test_modeling_upernet.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...able, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_upernet.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...lu",         type_sequence_label_size=10,         initializer_range=0.02,         out_features=["stage2", "stage3", "...

[View in documentation](test_modeling_upernet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... test_modeling_common.py, as UperNet does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_upernet.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_upernet.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ing_common.py, as UperNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         intermediate_size=37,         hidden_act="gelu",         type_seque...

[View in documentation](test_modeling_upernet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_upernet.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.utils.impo...

[View in documentation](test_modeling_upernet.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...20, 30, 40],         depths=[1, 1, 1, 1],         is_training=True,         use_labels=True,         intermedia...

[View in documentation](test_modeling_upernet.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_upernet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...perNet."""  import unittest  from datasets import load_dataset  from transformers import ConvNextConfig, UperNet...

[View in documentation](test_modeling_upernet.py_docs.md)

### `loss_ignore_index`

Occurrences: 1

Context: ...        auxiliary_concat_input=False,             loss_ignore_index=255,             num_labels=self.num_labels,     ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "openmmlab/upernet-convnext-tiny"         model...

[View in documentation](test_modeling_upernet.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...ion() != "2.7"      def setUp(self):         self.model_tester = UperNetModelTester(self)         self.config_te...

[View in documentation](test_modeling_upernet.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_upernet.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...    batch_size=13,         image_size=32,         num_channels=3,         num_stages=4,         hidden_sizes=[10...

[View in documentation](test_modeling_upernet.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ..._features=["stage2", "stage3", "stage4"],         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_upernet.py_docs.md)

### `num_stages`

Occurrences: 6

Context: ...   image_size=32,         num_channels=3,         num_stages=4,         hidden_sizes=[10, 20, 30, 40],        ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `out_features`

Occurrences: 5

Context: ..._size=10,         initializer_range=0.02,         out_features=["stage2", "stage3", "stage4"],         num_label...

[View in documentation](test_modeling_upernet.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ..._config = None         config.backbone_kwargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbo...

[View in documentation](test_modeling_upernet.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_upernet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...egmentation,) if is_torch_available() else ()     pipeline_model_mapping = {"image-segmentation": UperNetForSemanticSegmen...

[View in documentation](test_modeling_upernet.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_upernet.py_docs.md)

### `pool_scales`

Occurrences: 1

Context: ...one=None,             hidden_size=64,             pool_scales=[1, 2, 3, 6],             use_auxiliary_head=True...

[View in documentation](test_modeling_upernet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... = num_labels         self.scope = scope      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_upernet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...f.image_size, self.image_size)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_upernet.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...will verify our results on an image of ADE20k def prepare_img():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_modeling_upernet.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     require_timm,     require_torch,     require_torch_multi_gpu, ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     require_timm,     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_upernet.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...import (     require_timm,     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_upernet.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...re_img()         inputs = processor(images=image, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_upernet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_for_semantic_segmentation(self): ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (UperNetForSema...

[View in documentation](test_modeling_upernet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...torch_major_and_minor_version() != "2.7"      def setUp(self):         self.model_tester = UperNetModelTe...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ..., config, model_class)      @require_timm     def test_backbone_selection(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...on_properties=["hidden_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_for_semantic_segmentation`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_for_semantic_segmentation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_inference_convnext_backbone`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_convnext_backbone(self):         processor = AutoImageProcessor.fro...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_inference_swin_backbone`

Occurrences: 1

Context: ...tModelIntegrationTest(unittest.TestCase):     def test_inference_swin_backbone(self):         processor = AutoImageProcessor.fro...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...son="UperNet does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...key_ignore(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "openmmlab/upernet-co...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      @require_torch_multi_gpu...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...oesn't work well with `nn.DataParallel`")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...egmentation} if is_torch_available() else {}      test_resize_embeddings = False     has_attentions = False     test_torch...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_tied_model_weights_key_ignore`

Occurrences: 1

Context: ...son="UperNet does not have tied weights")     def test_tied_model_weights_key_ignore(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...embeddings = False     has_attentions = False     test_torch_exportable = True     test_torch_exportable_strictly = get_t...

[View in documentation](test_modeling_upernet.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...ions = False     test_torch_exportable = True     test_torch_exportable_strictly = get_torch_major_and_minor_version() != "2.7"   ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t ConvNextConfig, UperNetConfig from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import UperNetForSemanticS...

[View in documentation](test_modeling_upernet.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_upernet.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...unittest  from datasets import load_dataset  from transformers import ConvNextConfig, UperNetConfig from transfo...

[View in documentation](test_modeling_upernet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import ConvNextConfig, UperNetConfig from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_upernet.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_upernet.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="gelu",         type_sequence_label_size=10,         initializer_range=0.02,         out_f...

[View in documentation](test_modeling_upernet.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...Testing suite for the PyTorch UperNet."""  import unittest  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_upernet.py_docs.md)

### `use_auxiliary_head`

Occurrences: 1

Context: ...            pool_scales=[1, 2, 3, 6],             use_auxiliary_head=True,             auxiliary_loss_weight=0.4,     ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 1, 1, 1],         is_training=True,         use_labels=True,         intermediate_size=37,         hidde...

[View in documentation](test_modeling_upernet.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...wargs = {"out_indices": [1, 2, 3]}         config.use_pretrained_backbone = True          # Load a timm backbone         # ...

[View in documentation](test_modeling_upernet.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True          for model_class in self.all_model...

[View in documentation](test_modeling_upernet.py_docs.md)

