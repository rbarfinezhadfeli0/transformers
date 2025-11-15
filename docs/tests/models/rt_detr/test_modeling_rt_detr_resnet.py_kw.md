# Keywords: test_modeling_rt_detr_resnet.py

**File**: `tests/models/rt_detr/test_modeling_rt_detr_resnet.py`
**Keywords extracted**: 45

---

## Keyword Index

### `BackboneTesterMixin`

Occurrences: 2

Context: ...ch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_modeling_common import floats_tensor...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetBackbone`

Occurrences: 2

Context: ...s_torch_available():     from transformers import RTDetrResNetBackbone   class RTDetrResNetModelTester:     def __init__...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetBackboneTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class RTDetrResNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetConfig`

Occurrences: 3

Context: ...cense.  import unittest  from transformers import RTDetrResNetConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `RTDetrResNetModelTester`

Occurrences: 2

Context: ... transformers import RTDetrResNetBackbone   class RTDetrResNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...rResNetBackboneTest(BackboneTesterMixin, unittest.TestCase):     all_model_classes = (RTDetrResNetBackbone,)...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Backbone   class RTDetrResNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...Test(BackboneTesterMixin, unittest.TestCase):     all_model_classes = (RTDetrResNetBackbone,) if is_torch_available()...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=3,         image_size=32,         num_channels=3,...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...vailable() else ()     has_attentions = False     config_class = RTDetrResNetConfig      def setUp(self):       ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `embeddings_size`

Occurrences: 5

Context: ...   image_size=32,         num_channels=3,         embeddings_size=10,         hidden_sizes=[10, 20, 30, 40],       ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...neTesterMixin from ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_available():     from t...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...NetBackbone,) if is_torch_available() else ()     has_attentions = False     config_class = RTDetrResNetConfig    ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...s_training=True,         use_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ...m_channels=3,         embeddings_size=10,         hidden_sizes=[10, 20, 30, 40],         depths=[1, 1, 2, 1],   ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rom ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_available():     from transformers ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...lf,         parent,         batch_size=3,         image_size=32,         num_channels=3,         embeddings_si...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...torch from transformers.utils.import_utils import is_torch_available  from ...test_backbone_common import BackboneTest...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...20, 30, 40],         depths=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...trResNetConfig      def setUp(self):         self.model_tester = RTDetrResNetModelTester(self) ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     batch_size=3,         image_size=32,         num_channels=3,         embeddings_size=10,         hidden_siz...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...e_labels=True,         hidden_act="relu",         num_labels=3,         scope=None,         out_features=["sta...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...um_labels         self.scope = scope         self.num_stages = len(hidden_sizes)         self.out_features = o...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...        num_labels=3,         scope=None,         out_features=["stage2", "stage3", "stage4"],         out_indic...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ..._features=["stage2", "stage3", "stage4"],         out_indices=[2, 3, 4],     ):         self.parent = parent   ...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...s         self.out_indices = out_indices      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ... out_indices=self.out_indices,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sNetConfig from transformers.testing_utils import require_torch from transformers.utils.import_utils import is_to...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...se     config_class = RTDetrResNetConfig      def setUp(self):         self.model_tester = RTDetrResNetMo...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `test_backbone_common`

Occurrences: 1

Context: ...s.import_utils import is_torch_available  from ...test_backbone_common import BackboneTesterMixin from ...test_modeling_...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...ackbone_common import BackboneTesterMixin from ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_av...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import RTDetrResNetConfig from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers import RTDetrResNetConfig from transformers.testi...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import RTDetrResNetConfig from transformers.testing_utils import require_torch from transformers.utils.impo...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils.import_utils import is_torch_available  from ...test_backbone_...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import RTDetrResNetConfig from...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...s=[1, 1, 2, 1],         is_training=True,         use_labels=True,         hidden_act="relu",         num_labe...

[View in documentation](test_modeling_rt_detr_resnet.py_docs.md)

