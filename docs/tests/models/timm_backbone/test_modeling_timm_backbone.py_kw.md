# Keywords: test_modeling_timm_backbone.py

**File**: `tests/models/timm_backbone/test_modeling_timm_backbone.py`
**Keywords extracted**: 100

---

## Keyword Index

### `AutoBackbone`

Occurrences: 5

Context: ...inspect import unittest  from transformers import AutoBackbone from transformers.testing_utils import require_ti...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     fro...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ackboneConfig  from ...test_pipeline_mixin import PipelineTesterMixin   class TimmBackboneModelTester:     def __init__...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...   def setUp(self):         # self.config_class = PreTrainedConfig         self.config_class = TimmBackboneConfig   ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ackboneTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TimmBackbone,) if is_t...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `TimmBackbone`

Occurrences: 18

Context: ...s_torch_available():     from transformers import TimmBackbone, TimmBackboneConfig  from ...test_pipeline_mixin ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 3

Context: ...ble():     from transformers import TimmBackbone, TimmBackboneConfig  from ...test_pipeline_mixin import PipelineTeste...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `TimmBackboneModelTest`

Occurrences: 1

Context: ... inputs_dict   @require_torch @require_timm class TimmBackboneModelTest(ModelTesterMixin, BackboneTesterMixin, PipelineTe...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `TimmBackboneModelTester`

Occurrences: 2

Context: ...pipeline_mixin import PipelineTesterMixin   class TimmBackboneModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...terMixin   class TimmBackboneModelTester:     def __init__(         self,         parent,         out_indice...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TimmBackbone,) if is_torch_available() else ()...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ..._names=None,         backbone="resnet18",         batch_size=3,         image_size=32,         num_channels=3,...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...class=self.config_class, has_text_modality=False, common_properties=["num_channels"]         )      def test_config(s...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...ions = False      def setUp(self):         # self.config_class = PreTrainedConfig         self.config_class = Ti...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ster = TimmBackboneModelTester(self)         self.config_tester = ConfigTester(             self, config_class=se...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...mmBackbone uses its own `from_pretrained` without device_map support")     def test_can_load_with_device_conte...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `feature_maps`

Occurrences: 2

Context: ...ts_dict)              self.assertEqual(len(result.feature_maps), len(config.out_indices))             self.asser...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_torch_available():     from transformers ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...oft/resnet-18"          timm_model = AutoBackbone.from_pretrained(timm_checkpoint, use_timm_backbone=True)         ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `has_attentions`

Occurrences: 4

Context: ...) else {}     test_resize_embeddings = False      has_attentions = False      def setUp(self):         # self.conf...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...            self, config_class=self.config_class, has_text_modality=False, common_properties=["num_channels"]        ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         hidden_states....

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...ackbone="resnet18",         batch_size=3,         image_size=32,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...quire_torch, torch_device from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...est.skip(reason="TimmBackbone models doesn't have inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...imitations under the License.  import copy import inspect import unittest  from transformers import AutoBac...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...evice from transformers.utils.import_utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   image_size=32,         num_channels=3,         is_training=True,         use_pretrained_backbone=True,     )...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...lf.config_class = TimmBackboneConfig         self.model_tester = TimmBackboneModelTester(self)         self.conf...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `modified_config`

Occurrences: 6

Context: ...f out_features=None, out_indices=None             modified_config = copy.deepcopy(config)             modified_conf...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     batch_size=3,         image_size=32,         num_channels=3,         is_training=True,         use_pretrain...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... @unittest.skip(reason="TimmBackbone doesn't have num_hidden_layers attribute")     def test_hidden_states_output(sel...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `out_features`

Occurrences: 11

Context: ...        parent,         out_indices=None,         out_features=None,         stage_names=None,         backbone=...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `out_indices`

Occurrences: 16

Context: ...f __init__(         self,         parent,         out_indices=None,         out_features=None,         stage_na...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...config.output_hidden_states = True         config.output_attentions = self.has_attentions          # no need to test ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = self.ha...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...immBackbone,) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": TimmBackbone} if is_torc...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...e         self.is_training = is_training      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...       backbone=self.backbone,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...toBackbone from transformers.testing_utils import require_timm, require_torch, torch_device from transformers.ut...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...m transformers.testing_utils import require_timm, require_torch, torch_device from transformers.utils.import_util...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ... = outputs.hidden_states[0]         hidden_states.retain_grad()          if self.has_attentions:             at...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # `TimmBackbone` has no `_init_weights`. T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ings = False      has_attentions = False      def setUp(self):         # self.config_class = PreTrainedCo...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `stage_names`

Occurrences: 9

Context: ..._indices=None,         out_features=None,         stage_names=None,         backbone="resnet18",         batch_...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_configura...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...the intermediate values during `forward`.     def test_batching_equivalence(self, atol=1e-4, rtol=1e-4):         super().test...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_can_init_all_missing_weights`

Occurrences: 1

Context: ...tialization is managed on the timm side")     def test_can_init_all_missing_weights(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_can_load_with_device_context_manager`

Occurrences: 1

Context: ..._pretrained` without device_map support")     def test_can_load_with_device_context_manager(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_can_load_with_global_device_set`

Occurrences: 1

Context: ..._pretrained` without device_map support")     def test_can_load_with_global_device_set(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_can_use_safetensors`

Occurrences: 1

Context: ...="Safetensors is not supported by timm.")     def test_can_use_safetensors(self):         pass      @unittest.skip(reason="N...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_cannot_load_with_meta_device_context_manager`

Occurrences: 1

Context: ..._pretrained` without device_map support")     def test_cannot_load_with_meta_device_context_manager(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_channels`

Occurrences: 1

Context: ... hidden size info in its configuration.")     def test_channels(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...on_properties=["num_channels"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_create_from_modified_config`

Occurrences: 1

Context: ...onfig doesn't have out_features attribute     def test_create_from_modified_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...e doesn't support feed forward chunking")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ... test_model_is_small(self):         pass      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_from_pretrained_no_checkpoint`

Occurrences: 1

Context: ...ithout specifying a backbone checkpoint")     def test_from_pretrained_no_checkpoint(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...oesn't have num_hidden_layers attribute")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...kbone models doesn't have inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...on timm can be loaded into TimmBackbone")     def test_load_save_without_tied_weights(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...kbone models doesn't have inputs_embeds")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_model_is_small`

Occurrences: 1

Context: ...e and there is no tiny model available.")     def test_model_is_small(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 1

Context: ...on timm can be loaded into TimmBackbone")     def test_model_weights_reload_no_missing_tied_weights(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor   if is_to...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... import TimmBackbone, TimmBackboneConfig  from ...test_pipeline_mixin import PipelineTesterMixin   class TimmBackboneMo...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...TimmBackbone} if is_torch_available() else {}     test_resize_embeddings = False      has_attentions = False      def setU...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...on timm can be loaded into TimmBackbone")     def test_save_load(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `test_timm_transformer_backbone_equivalence`

Occurrences: 1

Context: ...tching_equivalence(atol=atol, rtol=rtol)      def test_timm_transformer_backbone_equivalence(self):         timm_checkpoint = "resnet18"      ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ransformers import AutoBackbone from transformers.testing_utils import require_timm, require_torch, torch_device ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `timm_checkpoint`

Occurrences: 3

Context: ...m_transformer_backbone_equivalence(self):         timm_checkpoint = "resnet18"         transformers_checkpoint = "m...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `timm_model`

Occurrences: 10

Context: ...rmers_checkpoint = "microsoft/resnet-18"          timm_model = AutoBackbone.from_pretrained(timm_checkpoint, u...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...testing_utils import require_timm, require_torch, torch_device from transformers.utils.import_utils import is_to...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... import copy import inspect import unittest  from transformers import AutoBackbone from transformers.testing_uti...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ttest  from transformers import AutoBackbone from transformers.testing_utils import require_timm, require_torch, torch_device ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...rt require_timm, require_torch, torch_device from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `transformers_checkpoint`

Occurrences: 3

Context: ...lf):         timm_checkpoint = "resnet18"         transformers_checkpoint = "microsoft/resnet-18"          timm_model = Aut...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `transformers_model`

Occurrences: 9

Context: ...(timm_checkpoint, use_timm_backbone=True)         transformers_model = AutoBackbone.from_pretrained(transformers_check...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `unittest`

Occurrences: 17

Context: ...r the License.  import copy import inspect import unittest  from transformers import AutoBackbone from trans...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 6

Context: ...num_channels=3,         is_training=True,         use_pretrained_backbone=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...l = AutoBackbone.from_pretrained(timm_checkpoint, use_timm_backbone=True)         transformers_model = AutoBackbone.f...

[View in documentation](test_modeling_timm_backbone.py_docs.md)

