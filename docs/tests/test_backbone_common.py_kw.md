# Keywords: test_backbone_common.py

**File**: `tests/test_backbone_common.py`
**Keywords extracted**: 61

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 1

Context: ..._utils import BackboneType   @require_torch class BackboneTesterMixin:     all_model_classes = ()     has_attentions = ...

[View in documentation](test_backbone_common.py_docs.md)

### `BackboneType`

Occurrences: 2

Context: ...ice from transformers.utils.backbone_utils import BackboneType   @require_torch class BackboneTesterMixin:     a...

[View in documentation](test_backbone_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_backbone_common.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_backbone_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...(out_indices=[0, 1, 2, 3])          with tempfile.TemporaryDirectory() as tmpdirname:             config_first.save_pr...

[View in documentation](test_backbone_common.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...nd to out_features         with self.assertRaises(ValueError):             config = config_class(out_features=...

[View in documentation](test_backbone_common.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...e   @require_torch class BackboneTesterMixin:     all_model_classes = ()     has_attentions = True      def test_conf...

[View in documentation](test_backbone_common.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_backbone_common.py_docs.md)

### `backbone_class`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common()          for backbone_class in self.all_model_classes:             backbone =...

[View in documentation](test_backbone_common.py_docs.md)

### `backbone_type`

Occurrences: 2

Context: ...)              self.assertTrue(hasattr(backbone, "backbone_type"))             self.assertTrue(hasattr(backbone, ...

[View in documentation](test_backbone_common.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...quire_torch, torch_device from transformers.utils.backbone_utils import BackboneType   @require_torch class Backbo...

[View in documentation](test_backbone_common.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...er.prepare_config_and_inputs_for_common()         batch_size = inputs_dict["pixel_values"].shape[0]          f...

[View in documentation](test_backbone_common.py_docs.md)

### `channels_from_stage_names`

Occurrences: 2

Context: ...f channels iterating over stage names             channels_from_stage_names = [                 backbone.out_feature_channels...

[View in documentation](test_backbone_common.py_docs.md)

### `config_class`

Occurrences: 12

Context: ...ntions = True      def test_config(self):         config_class = self.config_class          # test default confi...

[View in documentation](test_backbone_common.py_docs.md)

### `config_first`

Occurrences: 3

Context: ...         config_class = self.config_class         config_first = config_class(out_indices=[0, 1, 2, 3])         ...

[View in documentation](test_backbone_common.py_docs.md)

### `config_second`

Occurrences: 2

Context: ...fig_first.save_pretrained(tmpdirname)             config_second = self.config_class.from_pretrained(tmpdirname)  ...

[View in documentation](test_backbone_common.py_docs.md)

### `copy`

Occurrences: 7

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_backbone_common.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...ames = [*signature.parameters.keys()]             expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_backbone_common.py_docs.md)

### `expected_stage_names`

Occurrences: 2

Context: ..., "depths") else config.num_hidden_layers         expected_stage_names = ["stem"] + [f"stage{idx}" for idx in range(1, n...

[View in documentation](test_backbone_common.py_docs.md)

### `feature_map`

Occurrences: 4

Context: ..._maps) == len(backbone.channels))             for feature_map, n_channels in zip(outputs.feature_maps, backbone...

[View in documentation](test_backbone_common.py_docs.md)

### `feature_maps`

Occurrences: 10

Context: ...ts_dict)              self.assertEqual(len(result.feature_maps), len(config.out_features))             self.asse...

[View in documentation](test_backbone_common.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...me)             config_second = self.config_class.from_pretrained(tmpdirname)          self.assertEqual(config_seco...

[View in documentation](test_backbone_common.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...ckboneTesterMixin:     all_model_classes = ()     has_attentions = True      def test_config(self):         config...

[View in documentation](test_backbone_common.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...ates), len(backbone.stage_names))             for hidden_state, n_channels in zip(outputs.hidden_states, backbon...

[View in documentation](test_backbone_common.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ..._channels))             self.assertIsNone(outputs.hidden_states)             self.assertIsNone(outputs.attentions...

[View in documentation](test_backbone_common.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ...reate_from_modified_config(self):         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_backbone_common.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...imitations under the License.  import copy import inspect import tempfile  from transformers.testing_utils ...

[View in documentation](test_backbone_common.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_backbone_common.py_docs.md)

### `model_tester`

Occurrences: 6

Context: ...forward_signature(self):         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          f...

[View in documentation](test_backbone_common.py_docs.md)

### `modified_config`

Occurrences: 9

Context: ...f out_features=None, out_indices=None             modified_config = copy.deepcopy(config)             modified_conf...

[View in documentation](test_backbone_common.py_docs.md)

### `n_channels`

Occurrences: 6

Context: ...(backbone.channels))             for feature_map, n_channels in zip(outputs.feature_maps, backbone.channels): ...

[View in documentation](test_backbone_common.py_docs.md)

### `new_config`

Occurrences: 6

Context: ...tEqual(model.channels, out_channels)              new_config = copy.deepcopy(config)             new_config.ou...

[View in documentation](test_backbone_common.py_docs.md)

### `num_features`

Occurrences: 10

Context: ....channels), len(config.out_features))             num_features = model.num_features             out_indices = [c...

[View in documentation](test_backbone_common.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ....depths) if hasattr(config, "depths") else config.num_hidden_layers         expected_stage_names = ["stem"] + [f"stag...

[View in documentation](test_backbone_common.py_docs.md)

### `num_stages`

Occurrences: 2

Context: ...ss()         self.assertIsNotNone(config)         num_stages = len(config.depths) if hasattr(config, "depths")...

[View in documentation](test_backbone_common.py_docs.md)

### `out_channels`

Occurrences: 2

Context: ...eat) for feat in config.out_features]             out_channels = [num_features[idx] for idx in out_indices]     ...

[View in documentation](test_backbone_common.py_docs.md)

### `out_feature_channels`

Occurrences: 3

Context: ...))             self.assertTrue(hasattr(backbone, "out_feature_channels"))             self.assertTrue(hasattr(backbone, ...

[View in documentation](test_backbone_common.py_docs.md)

### `out_features`

Occurrences: 23

Context: ...d_stage_names)         self.assertTrue(set(config.out_features).issubset(set(config.stage_names)))          # Te...

[View in documentation](test_backbone_common.py_docs.md)

### `out_indices`

Occurrences: 24

Context: ...g.stage_names)))          # Test out_features and out_indices are correctly set         # out_features and out_...

[View in documentation](test_backbone_common.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...2], (batch_size, n_channels))              # Test output_attentions=True             if self.has_attentions:         ...

[View in documentation](test_backbone_common.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ertIsNone(outputs.attentions)              # Test output_hidden_states=True             outputs = backbone(**inputs_dict...

[View in documentation](test_backbone_common.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...meters.keys()]             expected_arg_names = ["pixel_values"]             self.assertListEqual(arg_names[:1],...

[View in documentation](test_backbone_common.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...ture(self):         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          for model_class in self.all_model_clas...

[View in documentation](test_backbone_common.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ... tempfile  from transformers.testing_utils import require_torch, torch_device from transformers.utils.backbone_ut...

[View in documentation](test_backbone_common.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...rectory() as tmpdirname:             config_first.save_pretrained(tmpdirname)             config_second = self.conf...

[View in documentation](test_backbone_common.py_docs.md)

### `stage_names`

Occurrences: 12

Context: ... num_stages + 1)]         self.assertEqual(config.stage_names, expected_stage_names)         self.assertTrue(se...

[View in documentation](test_backbone_common.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r the License.  import copy import inspect import tempfile  from transformers.testing_utils import require_t...

[View in documentation](test_backbone_common.py_docs.md)

### `test_backbone_common_attributes`

Occurrences: 1

Context: ...           result = model(**inputs_dict)      def test_backbone_common_attributes(self):         config, _ = self.model_tester.prep...

[View in documentation](test_backbone_common.py_docs.md)

### `test_backbone_outputs`

Occurrences: 1

Context: ..._channels) == len(backbone.stage_names))      def test_backbone_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_backbone_common.py_docs.md)

### `test_backbone_stage_selection`

Occurrences: 1

Context: ...self.assertIsNotNone(outputs.attentions)      def test_backbone_stage_selection(self):         config, inputs_dict = self.model_t...

[View in documentation](test_backbone_common.py_docs.md)

### `test_channels`

Occurrences: 1

Context: ...econd.to_dict(), config_first.to_dict())      def test_channels(self):         config, _ = self.model_tester.prep...

[View in documentation](test_backbone_common.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...l_classes = ()     has_attentions = True      def test_config(self):         config_class = self.config_class  ...

[View in documentation](test_backbone_common.py_docs.md)

### `test_config_save_pretrained`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_config_save_pretrained(self):         config_class = self.config_class  ...

[View in documentation](test_backbone_common.py_docs.md)

### `test_create_from_modified_config`

Occurrences: 1

Context: ...qual(model.channels, [num_features[-1]])      def test_create_from_modified_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_backbone_common.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ..."stage1", "stage2"], out_indices=[0, 2])      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_backbone_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import inspect import tempfile  from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_backbone_common.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...pdirname)          self.assertEqual(config_second.to_dict(), config_first.to_dict())      def test_channels...

[View in documentation](test_backbone_common.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... transformers.testing_utils import require_torch, torch_device from transformers.utils.backbone_utils import Bac...

[View in documentation](test_backbone_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import copy import inspect import tempfile  from transformers.testing_utils import require_torch, torch_device from transform...

[View in documentation](test_backbone_common.py_docs.md)

### `transformers.utils.backbone_utils`

Occurrences: 1

Context: ...ing_utils import require_torch, torch_device from transformers.utils.backbone_utils import BackboneType   @require_torch class Backbo...

[View in documentation](test_backbone_common.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...copy.deepcopy(config)             modified_config.use_pretrained_backbone = False             model = model_class(modified_...

[View in documentation](test_backbone_common.py_docs.md)

