# Keywords: test_backbone_utils.py

**File**: `tests/utils/test_backbone_utils.py`
**Keywords extracted**: 50

---

## Keyword Index

### `BackboneMixin`

Occurrences: 2

Context: ...om transformers.utils.backbone_utils import (     BackboneMixin,     get_aligned_output_features_output_indices, ...

[View in documentation](test_backbone_utils.py_docs.md)

### `BackboneUtilsTester`

Occurrences: 1

Context: ...m transformers import BertPreTrainedModel   class BackboneUtilsTester(unittest.TestCase):     def test_get_aligned_outp...

[View in documentation](test_backbone_utils.py_docs.md)

### `BertPreTrainedModel`

Occurrences: 2

Context: ...):     import torch      from transformers import BertPreTrainedModel   class BackboneUtilsTester(unittest.TestCase):  ...

[View in documentation](test_backbone_utils.py_docs.md)

### `DetrConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import DetrConfig, MaskFormerConfig, ResNetBackbone, ResNetConfig, ...

[View in documentation](test_backbone_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_backbone_utils.py_docs.md)

### `MaskFormerConfig`

Occurrences: 8

Context: ...port pytest  from transformers import DetrConfig, MaskFormerConfig, ResNetBackbone, ResNetConfig, TimmBackbone from ...

[View in documentation](test_backbone_utils.py_docs.md)

### `NewModel`

Occurrences: 9

Context: ...re that the weights are initialized         class NewModel(BertPreTrainedModel):             def __init__(se...

[View in documentation](test_backbone_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...ights loaded.         """          # Inherit from PreTrainedModel to ensure that the weights are initialized       ...

[View in documentation](test_backbone_utils.py_docs.md)

### `ResNetBackbone`

Occurrences: 4

Context: ...transformers import DetrConfig, MaskFormerConfig, ResNetBackbone, ResNetConfig, TimmBackbone from transformers.tes...

[View in documentation](test_backbone_utils.py_docs.md)

### `ResNetConfig`

Occurrences: 3

Context: ...ort DetrConfig, MaskFormerConfig, ResNetBackbone, ResNetConfig, TimmBackbone from transformers.testing_utils imp...

[View in documentation](test_backbone_utils.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...TrainedModel   class BackboneUtilsTester(unittest.TestCase):     def test_get_aligned_output_features_output...

[View in documentation](test_backbone_utils.py_docs.md)

### `TimmBackbone`

Occurrences: 3

Context: ..., MaskFormerConfig, ResNetBackbone, ResNetConfig, TimmBackbone from transformers.testing_utils import require_to...

[View in documentation](test_backbone_utils.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...tage names must be set         with pytest.raises(ValueError, match="Stage_names must be set for transformers ...

[View in documentation](test_backbone_utils.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ss NewModel(BertPreTrainedModel):             def __init__(self, config):                 super().__init__(c...

[View in documentation](test_backbone_utils.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...ig.         """         config = MaskFormerConfig(backbone_config=ResNetConfig(out_indices=(0, 2)))         backbon...

[View in documentation](test_backbone_utils.py_docs.md)

### `backbone_kwargs`

Occurrences: 3

Context: ...nfig(backbone="resnet18", use_timm_backbone=True, backbone_kwargs={"out_indices": (0, 1)})         backbone = load_...

[View in documentation](test_backbone_utils.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...mport require_torch, slow from transformers.utils.backbone_utils import (     BackboneMixin,     get_aligned_outpu...

[View in documentation](test_backbone_utils.py_docs.md)

### `equal_weights`

Occurrences: 19

Context: ..._not_equal_weights(model_0, model_1):             equal_weights = []             not_equal_weights = []          ...

[View in documentation](test_backbone_utils.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 5

Context: ...ls.backbone_utils import (     BackboneMixin,     get_aligned_output_features_output_indices,     load_backbone,     verify_out_features_out_i...

[View in documentation](test_backbone_utils.py_docs.md)

### `get_equal_not_equal_weights`

Occurrences: 5

Context: ...fig.hidden_size, config.hidden_size)          def get_equal_not_equal_weights(model_0, model_1):             equal_weights = []...

[View in documentation](test_backbone_utils.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...            self.layer_0 = torch.nn.Linear(config.hidden_size, config.hidden_size)                 self.layer_1...

[View in documentation](test_backbone_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...t_features_out_indices, ) from transformers.utils.import_utils import is_torch_available   if is_torch_available...

[View in documentation](test_backbone_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...es, ) from transformers.utils.import_utils import is_torch_available   if is_torch_available():     import torch      ...

[View in documentation](test_backbone_utils.py_docs.md)

### `load_backbone`

Occurrences: 10

Context: ...  get_aligned_output_features_output_indices,     load_backbone,     verify_out_features_out_indices, ) from tran...

[View in documentation](test_backbone_utils.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...            for (k0, v0), (k1, v1) in zip(model_0.named_parameters(), model_1.named_parameters()):                 s...

[View in documentation](test_backbone_utils.py_docs.md)

### `negative`

Occurrences: 1

Context: ...es, [0, 2])          # Out features selected from negative indices         out_features, out_indices = get_a...

[View in documentation](test_backbone_utils.py_docs.md)

### `not_equal_weights`

Occurrences: 11

Context: ...el_1):             equal_weights = []             not_equal_weights = []             for (k0, v0), (k1, v1) in zip(mo...

[View in documentation](test_backbone_utils.py_docs.md)

### `out_features`

Occurrences: 21

Context: ...# Defaults to last layer if both are None         out_features, out_indices = get_aligned_output_features_output...

[View in documentation](test_backbone_utils.py_docs.md)

### `out_indices`

Occurrences: 29

Context: ...last layer if both are None         out_features, out_indices = get_aligned_output_features_output_indices(None...

[View in documentation](test_backbone_utils.py_docs.md)

### `pytest`

Occurrences: 14

Context: ...tions under the License.  import unittest  import pytest  from transformers import DetrConfig, MaskFormerC...

[View in documentation](test_backbone_utils.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...mmBackbone from transformers.testing_utils import require_torch, slow from transformers.utils.backbone_utils impo...

[View in documentation](test_backbone_utils.py_docs.md)

### `stage_names`

Occurrences: 10

Context: ...ned_output_features_output_indices(self):         stage_names = ["a", "b", "c"]          # Defaults to last lay...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_backbone_mixin`

Occurrences: 1

Context: ... "d"], [0, 1, -1], ["a", "b", "c", "d"])      def test_backbone_mixin(self):         backbone = BackboneMixin()        ...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_get_aligned_output_features_output_indices`

Occurrences: 1

Context: ...s BackboneUtilsTester(unittest.TestCase):     def test_get_aligned_output_features_output_indices(self):         stage_names = ["a", "b", "c"]     ...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_load_backbone_backbone_kwargs`

Occurrences: 1

Context: ...mmBackbone)      @slow     @require_torch     def test_load_backbone_backbone_kwargs(self):         """         Test that load_backbon...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_load_backbone_from_checkpoint`

Occurrences: 1

Context: ...etBackbone)      @slow     @require_torch     def test_load_backbone_from_checkpoint(self):         """         Test that load_backbon...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_load_backbone_from_config`

Occurrences: 1

Context: ..., [-3, -1])      @slow     @require_torch     def test_load_backbone_from_config(self):         """         Test that load_backbon...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_load_backbone_in_new_model`

Occurrences: 1

Context: ...          )      @slow     @require_torch     def test_load_backbone_in_new_model(self):         """         Tests that new model c...

[View in documentation](test_backbone_utils.py_docs.md)

### `test_verify_out_features_out_indices`

Occurrences: 1

Context: ... self.assertEqual(out_indices, [-3, -1])      def test_verify_out_features_out_indices(self):         # Stage names must be set         ...

[View in documentation](test_backbone_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...one, ResNetConfig, TimmBackbone from transformers.testing_utils import require_torch, slow from transformers.util...

[View in documentation](test_backbone_utils.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h_available   if is_torch_available():     import torch      from transformers import BertPreTrainedModel...

[View in documentation](test_backbone_utils.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...he License.  import unittest  import pytest  from transformers import DetrConfig, MaskFormerConfig, ResNetBackbo...

[View in documentation](test_backbone_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., ResNetBackbone, ResNetConfig, TimmBackbone from transformers.testing_utils import require_torch, slow from transformers.util...

[View in documentation](test_backbone_utils.py_docs.md)

### `transformers.utils.backbone_utils`

Occurrences: 1

Context: ...ers.testing_utils import require_torch, slow from transformers.utils.backbone_utils import (     BackboneMixin,     get_aligned_outpu...

[View in documentation](test_backbone_utils.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...bone,     verify_out_features_out_indices, ) from transformers.utils.import_utils import is_torch_available   if is_torch_available...

[View in documentation](test_backbone_utils.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import pytest  from transformers import DetrConf...

[View in documentation](test_backbone_utils.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 4

Context: ..._equal_weights          config = MaskFormerConfig(use_pretrained_backbone=False, backbone="microsoft/resnet-18")         mo...

[View in documentation](test_backbone_utils.py_docs.md)

### `use_timm_backbone`

Occurrences: 3

Context: ...fig(             backbone="resnet18",             use_timm_backbone=True,         )         backbone = load_backbone(...

[View in documentation](test_backbone_utils.py_docs.md)

### `verify_out_features_out_indices`

Occurrences: 14

Context: ...t_features_output_indices,     load_backbone,     verify_out_features_out_indices, ) from transformers.utils.import_utils import is...

[View in documentation](test_backbone_utils.py_docs.md)

### `weights_are_equal`

Occurrences: 2

Context: ...         self.assertEqual(k0, k1)                 weights_are_equal = torch.allclose(v0, v1)                 if weigh...

[View in documentation](test_backbone_utils.py_docs.md)

