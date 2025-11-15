# Keywords: test_modeling_vitmatte.py

**File**: `tests/models/vitmatte/test_modeling_vitmatte.py`
**Keywords extracted**: 116

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...version  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `Image`

Occurrences: 3

Context: ...g   if is_vision_available():     from PIL import Image      from transformers import VitMatteImageProces...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...one         if self.use_labels:             raise NotImplementedError("Training is not yet supported")          config ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VitMatte model."""  import unittest  from hugging...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitDetConfig`

Occurrences: 2

Context: ...):     import torch      from transformers import VitDetConfig, VitMatteForImageMatting   if is_vision_available...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatte`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch VitMatte model."""  import unittest  from huggingface_hub ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import VitMatteConfig from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteForImageMatting`

Occurrences: 6

Context: ...torch      from transformers import VitDetConfig, VitMatteForImageMatting   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VitMatteImageProcessor   class VitMatteModelTester:     def __init__(   ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteModelIntegrationTest`

Occurrences: 1

Context: ... _validate_backbone_init()   @require_torch class VitMatteModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VitMatteModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `VitMatteModelTester`

Occurrences: 2

Context: ...ransformers import VitMatteImageProcessor   class VitMatteModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ageProcessor   class VitMatteModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `_validate_backbone_init`

Occurrences: 3

Context: ...   def test_backbone_selection(self):         def _validate_backbone_init():             for model_class in self.all_model_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (VitMatteForImageMatting,) if is_torch_availabl...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice=torch_device         )         torch.testing.assert_close(alphas[0, 0, :3, :3], expected_slice, rtol=1e-4, ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...tMatte does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...self):         return VitMatteConfig(             backbone_config=self.get_backbone_config(),             backbone=...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"out_indices": [-2, -1]}         # Force load_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=13,         image_size=32,         patch_size=16,...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ty=False,             hidden_size=37,             common_properties=["hidden_size"],         )      def test_config(s...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=VitMatteConfig,             has_text_modality=Fal...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = VitMatteModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...izes=self.fusion_hidden_sizes,         )      def create_and_check_model(self, config, pixel_values, labels):         mode...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...         alphas = model(**inputs).alphas          expected_shape = torch.Size((1, 1, 640, 960))         self.asser...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(alphas.shape, expected_shape)          expected_slice = torch.tensor(             [[0.9977, 0.9987, 0.9...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ition-1k"         model = VitMatteForImageMatting.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `fusion_hidden_sizes`

Occurrences: 5

Context: ...pe=None,         out_features=["stage1"],         fusion_hidden_sizes=[128, 64, 32, 16],     ):         self.parent = p...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `get_backbone_config`

Occurrences: 2

Context: ...     return config, pixel_values, labels      def get_backbone_config(self):         return VitDetConfig(             i...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ing is not yet supported")          config = self.get_config()          return config, pixel_values, labels   ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `get_torch_major_and_minor_version`

Occurrences: 2

Context: ...lable from transformers.utils.import_utils import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         config_class=VitMatteConfig,             has_text_modality=False,             hidden_size=37,             co...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ..."""  import unittest  from huggingface_hub import hf_hub_download  from transformers import VitMatteConfig from tra...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_act="gelu",         type_sequence_label_size=10,     ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ..._training=True,         use_labels=False,         hidden_size=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...PyTorch VitMatte model."""  import unittest  from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         image_size=32,         patch_size=16,         num_channels=4...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...able, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...lu",         type_sequence_label_size=10,         initializer_range=0.02,         scope=None,         out_features=["...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...test_modeling_common.py, as VitMatte does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ... pixel_values, labels = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...ng_common.py, as VitMatte does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_states              expected_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `is_hybrid`

Occurrences: 1

Context: ...        # Force load_backbone path         config.is_hybrid = False          # Load a timm backbone         c...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.utils.impo...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...   patch_size=16,         num_channels=4,         is_training=True,         use_labels=False,         hidden_si...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.utils.import_utils import get_t...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `load_backbone`

Occurrences: 1

Context: ...wargs = {"out_indices": [-2, -1]}         # Force load_backbone path         config.is_hybrid = False          # ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...f check_hidden_states_output(inputs_dict, config, model_class):             model = model_class(config)        ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "hustvl/vitmatte-small-composition-1k"         ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `model_tester`

Occurrences: 7

Context: ...ion() != "2.7"      def setUp(self):         self.model_tester = VitMatteModelTester(self)         self.config_t...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...dden_size=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_act="gelu",         type_sequen...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...    image_size=32,         patch_size=16,         num_channels=4,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... use_labels=False,         hidden_size=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...itializer_range=0.02,         scope=None,         out_features=["stage1"],         fusion_hidden_sizes=[128, 64,...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `out_indices`

Occurrences: 3

Context: ...teForImageMatting":                     # Confirm out_indices propagated to backbone                     self.a...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=13,         image_size=32,         patch_size=16,         num_channels=4,         is_training=T...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...mageMatting,) if is_torch_available() else ()     pipeline_model_mapping = {}      test_resize_embeddings = False     test...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...self.image_size // self.patch_size) ** 2      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...e, 1, self.image_size, self.image_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...          filepath = hf_hub_download(             repo_id="hf-internal-testing/image-matting-fixtures", fil...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ng/image-matting-fixtures", filename="image.png", repo_type="dataset"         )         image = Image.open(fi...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...nfig from transformers.testing_utils import (     require_timm,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     require_timm,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... inputs = processor(images=image, trimaps=trimap, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="VitMatte does not u...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..._hidden_sizes = fusion_hidden_sizes          self.seq_length = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...torch_major_and_minor_version() != "2.7"      def setUp(self):         self.model_tester = VitMatteModelT...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ..., config, model_class)      @require_timm     def test_backbone_selection(self):         def _validate_backbone_init():    ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...on_properties=["hidden_size"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import get_torch_major_and_minor_version  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...en_states_attentions(self):         pass      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         processor = VitMatteImageProcessor...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...on="VitMatte does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...heck_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "hustvl/vitmatte-smal...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...not support input and output embeddings")     def test_model_get_set_embeddings(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...le() else ()     pipeline_model_mapping = {}      test_resize_embeddings = False     test_torch_exportable = True     test...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ... retaining gradient on attention logits")     def test_retain_grad_hidden_states_attentions(self):         pass      def test_hidden_states_o...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...ping = {}      test_resize_embeddings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_t...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_torch_exportable_strictly`

Occurrences: 1

Context: ...ings = False     test_torch_exportable = True     test_torch_exportable_strictly = get_torch_major_and_minor_version() != "2.7"   ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...p(reason="Training is not yet supported")     def test_training(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...p(reason="Training is not yet supported")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="V...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import VitMatteConfig from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import VitDetConfig, VitMa...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...   require_timm,     require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...from huggingface_hub import hf_hub_download  from transformers import VitMatteConfig from transformers.testing_u...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...oad  from transformers import VitMatteConfig from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.utils.import_utils import get_torch_major_and_minor_version  from .....

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...ntion_heads=2,         hidden_act="gelu",         type_sequence_label_size=10,         initializer_range=0.02,         scope...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `unittest`

Occurrences: 10

Context: ... suite for the PyTorch VitMatte model."""  import unittest  from huggingface_hub import hf_hub_download  fro...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...num_channels=4,         is_training=True,         use_labels=False,         hidden_size=2,         num_hidden_...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.use_pretrained_backbone = True         config.backbone_config = None     ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

### `use_timm_backbone`

Occurrences: 2

Context: ...      config.backbone = "resnet18"         config.use_timm_backbone = True         _validate_backbone_init()         ...

[View in documentation](test_modeling_vitmatte.py_docs.md)

