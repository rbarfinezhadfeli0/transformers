# Keywords: test_modeling_hgnet_v2.py

**File**: `tests/models/hgnet_v2/test_modeling_hgnet_v2.py`
**Keywords extracted**: 91

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `HGNetV2Backbone`

Occurrences: 5

Context: ...s_torch_available():     from transformers import HGNetV2Backbone, HGNetV2ForImageClassification   class HGNetV2Mod...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `HGNetV2Config`

Occurrences: 3

Context: ... unittest  import torch  from transformers import HGNetV2Config from transformers.testing_utils import require_to...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `HGNetV2ForImageClassificationTest`

Occurrences: 1

Context: ...= HGNetV2ModelTester(self)   @require_torch class HGNetV2ForImageClassificationTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `HGNetV2ModelTester`

Occurrences: 3

Context: ...V2Backbone, HGNetV2ForImageClassification   class HGNetV2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...neTesterMixin from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     from transformers ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `RTDetrResNetBackboneTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RTDetrResNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...rResNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_model_classes = (HGNetV2Backbone,) if i...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `TextNet`

Occurrences: 2

Context: ...erwrite some tests of test_modeling_common.py, as TextNet does not use input_ids, inputs_embeds,     attent...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lassification   class HGNetV2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...Test(BackboneTesterMixin, unittest.TestCase):     all_model_classes = (HGNetV2Backbone,) if is_torch_available() else...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...extNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=3,         image_size=32,         num_channels=3,...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...vailable() else ()     has_attentions = False     config_class = HGNetV2Config      def setUp(self):         sel...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `create_and_check_backbone`

Occurrences: 2

Context: ... out_indices=self.out_indices,         )      def create_and_check_backbone(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `create_and_check_for_image_classification`

Occurrences: 2

Context: ...del.channels, [config.hidden_sizes[-1]])      def create_and_check_for_image_classification(self, config, pixel_values, labels):         conf...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `embeddings_size`

Occurrences: 5

Context: ...   image_size=32,         num_channels=3,         embeddings_size=10,         hidden_sizes=[64, 128, 256, 512],    ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...e maps         self.parent.assertEqual(len(result.feature_maps), len(config.out_features))         self.parent.a...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...tV2Backbone,) if is_torch_available() else ()     has_attentions = False     config_class = HGNetV2Config      def...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 10

Context: ...m_channels=3,         embeddings_size=10,         hidden_sizes=[64, 128, 256, 512],         stage_in_channels=[1...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...lf,         parent,         batch_size=3,         image_size=32,         num_channels=3,         embeddings_si...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...quire_torch, torch_device from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ... test_modeling_common.py, as TextNet does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ing_common.py, as TextNet does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              self.asse...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...evice from transformers.utils.import_utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...[3, 16, 16],         depths=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ..._class in self.all_model_classes:             for layer_type in layers_type:                 config.layer_type...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `layers_type`

Occurrences: 2

Context: ...er.prepare_config_and_inputs_for_common()         layers_type = ["preactivation", "bottleneck"]         for mod...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `model_tester`

Occurrences: 10

Context: ... HGNetV2Config      def setUp(self):         self.model_tester = HGNetV2ModelTester(self)   @require_torch class...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     batch_size=3,         image_size=32,         num_channels=3,         embeddings_size=10,         hidden_siz...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...e_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,         out_features=["sta...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...um_labels         self.scope = scope         self.num_stages = len(hidden_sizes)         self.out_features = o...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `out_features`

Occurrences: 9

Context: ...        num_labels=3,         scope=None,         out_features=["stage2", "stage3", "stage4"],         out_indic...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ..._features=["stage2", "stage3", "stage4"],         out_indices=[2, 3, 4],     ):         self.parent = parent   ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...er_type = layer_type                 inputs_dict["output_hidden_states"] = True                 check_hidden_states_outp...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...etV2Backbone) if is_torch_available() else ()     pipeline_model_mapping = {"image-classification": HGNetV2ForImageClassif...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...etV2Config from transformers.testing_utils import require_torch, torch_device from transformers.utils.import_util...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = (HGNetV2ForImag...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...= False     config_class = HGNetV2Config      def setUp(self):         self.model_tester = HGNetV2ModelTe...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_downsample`

Occurrences: 5

Context: ...],         stage_num_blocks=[1, 1, 2, 1],         stage_downsample=[False, True, True, True],         stage_light_bl...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_in_channels`

Occurrences: 5

Context: ...        hidden_sizes=[64, 128, 256, 512],         stage_in_channels=[16, 64, 128, 256],         stage_mid_channels=[1...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_kernel_size`

Occurrences: 5

Context: ...e_light_block=[False, False, True, True],         stage_kernel_size=[3, 3, 5, 5],         stage_numb_of_layers=[3, 3,...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_light_block`

Occurrences: 5

Context: ...age_downsample=[False, True, True, True],         stage_light_block=[False, False, True, True],         stage_kernel_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_mid_channels`

Occurrences: 5

Context: ...    stage_in_channels=[16, 64, 128, 256],         stage_mid_channels=[16, 32, 64, 128],         stage_out_channels=[64...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_num_blocks`

Occurrences: 5

Context: ...  stage_out_channels=[64, 128, 256, 512],         stage_num_blocks=[1, 1, 2, 1],         stage_downsample=[False, Tr...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_numb_of_layers`

Occurrences: 5

Context: ...,         stage_kernel_size=[3, 3, 5, 5],         stage_numb_of_layers=[3, 3, 3, 3],         stem_channels=[3, 16, 16], ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stage_out_channels`

Occurrences: 5

Context: ...    stage_mid_channels=[16, 32, 64, 128],         stage_out_channels=[64, 128, 256, 512],         stage_num_blocks=[1,...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `stem_channels`

Occurrences: 5

Context: ...       stage_numb_of_layers=[3, 3, 3, 3],         stem_channels=[3, 16, 16],         depths=[1, 1, 2, 1],        ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...son="HGNetV2 does not output attentions")     def test_attention_outputs(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_backbone`

Occurrences: 1

Context: ...el_common_attributes(self):         pass      def test_backbone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_modeling_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...xtNet does not use feedforward chunking")     def test_feed_forward_chunking(self):         pass      def test_for_image_class...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_for_image_classification`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_for_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...e_and_check_backbone(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...son="HGNetV2 does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_model_common_attributes`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_common_attributes(self):         pass      def test_backbone(self):...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...skip(reason="HGNetV2 does not use model")     def test_model_from_pretrained(self):         pass ...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...2 does not have input/output embeddings")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ...ackbone_common import BackboneTesterMixin from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ssification} if is_torch_available() else {}      test_resize_embeddings = False     test_torch_exportable = True     has_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...etain_grad is not supposed to be tested")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_torch_exportable = True     has_attentions = False      def setUp(...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import HGNetV2Config from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `torch`

Occurrences: 2

Context: ...tions under the License.  import unittest  import torch  from transformers import HGNetV2Config from tran...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ... transformers.testing_utils import require_torch, torch_device from transformers.utils.import_utils import is_to...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...the License.  import unittest  import torch  from transformers import HGNetV2Config from transformers.testing_ut...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...orch  from transformers import HGNetV2Config from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...ing_utils import require_torch, torch_device from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...ions and # limitations under the License.  import unittest  import torch  from transformers import HGNetV2Co...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act="relu",         num_labe...

[View in documentation](test_modeling_hgnet_v2.py_docs.md)

