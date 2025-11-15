# Keywords: test_modeling_timm_wrapper.py

**File**: `tests/models/timm_wrapper/test_modeling_timm_wrapper.py`
**Keywords extracted**: 129

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...quantized(self):         from transformers import BitsAndBytesConfig          checkpoint = "timm/vit_small_patch16_384...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `Image`

Occurrences: 2

Context: ...m   if is_vision_available():     from PIL import Image      from transformers import TimmWrapperImagePro...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...from_pretrained(checkpoint)         with tempfile.TemporaryDirectory() as tmpdirname:             config.save_pretrain...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TimmWrapperModel, Timm...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapper`

Occurrences: 4

Context: ...pes, resulted_shapes)      @unittest.skip(reason="TimmWrapper models doesn't have inputs_embeds")     def test_...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 11

Context: ...):     import torch      from transformers import TimmWrapperConfig, TimmWrapperForImageClassification, TimmWrapperMo...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperForImageClassification`

Occurrences: 8

Context: ...      from transformers import TimmWrapperConfig, TimmWrapperForImageClassification, TimmWrapperModel   if is_timm_available():     i...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperImageProcessor`

Occurrences: 5

Context: ...om PIL import Image      from transformers import TimmWrapperImageProcessor   class TimmWrapperModelTester:     def __init__(...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModel`

Occurrences: 9

Context: ...WrapperConfig, TimmWrapperForImageClassification, TimmWrapperModel   if is_timm_available():     import timm   if is...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModelIntegrationTest`

Occurrences: 1

Context: ...require_torch @require_timm @require_vision class TimmWrapperModelIntegrationTest(unittest.TestCase):     # some popular ones     m...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModelTest`

Occurrences: 1

Context: ... inputs_dict   @require_torch @require_timm class TimmWrapperModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `TimmWrapperModelTester`

Occurrences: 2

Context: ...sformers import TimmWrapperImageProcessor   class TimmWrapperModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...Processor   class TimmWrapperModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TimmWrapperModel, TimmWrapperForImageClassific...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ice = outputs.logits[0, :3]         torch.testing.assert_close(resulted_slice, expected_slice, atol=1e-3, rtol=1...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...f __init__(         self,         parent,         batch_size=3,         image_size=32,         num_channels=3,...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `checkpoint_path`

Occurrences: 1

Context: ...odel(                 "resnet18", num_classes=10, checkpoint_path=f"{tmpdirname}/model.safetensors"             )  ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `cls_model`

Occurrences: 2

Context: ...rtEqual(len(model.timm_model.blocks), 3)          cls_model = TimmWrapperForImageClassification(config)      ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=[],             model_name="timm/resnet18.a1_in1k...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `config`

Occurrences: 48

Context: ...nnels, self.image_size, self.image_size])         config = self.get_config()          return config, pixel...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...ntions = False      def setUp(self):         self.config_class = TimmWrapperConfig         self.model_tester = T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = TimmWrapperModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `create_model`

Occurrences: 3

Context: ..._device).eval()                 timm_model = timm.create_model(model_name, pretrained=True).to(torch_device).eva...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...orImageClassification.from_pretrained(checkpoint, device_map=torch_device).eval()         image_processor = Ti...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `different_weights`

Occurrences: 4

Context: ...hat all weights are the same after reload         different_weights = []         for (name1, param1), (name2, param2)...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `do_pooling`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.do_pooling = False          model = TimmWrapperModel._from_c...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_label`

Occurrences: 6

Context: ...al(outputs.logits.shape, expected_shape)          expected_label = 281  # tabby cat         self.assertEqual(torch...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_score`

Occurrences: 2

Context: ...      expected_label = "tabby, tabby cat"         expected_score = 0.4329          self.assertEqual(result[0]["lab...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...s)          # verify the shape and logits         expected_shape = torch.Size((1, 1000))         self.assertEqual(...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_shapes`

Occurrences: 4

Context: ...utputs.hidden_states)}"             )             expected_shapes = [[16, 16], [8, 8], [4, 4], [2, 2], [1, 1]]     ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ....6208, -10.3199],             }         )         expected_slice = torch.tensor(expectations.get_expectation()).to...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `folder`

Occurrences: 1

Context: ... # there is no direct way to load timm model from folder, use the same config + path to weights           ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `from_pretrained`

Occurrences: 18

Context: ...d_model(self):         config = TimmWrapperConfig.from_pretrained("timm/hrnet_w18.ms_aug_in1k")         model = Tim...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...       expected_slice = torch.tensor(expectations.get_expectation()).to(torch_device)          resulted_slice = out...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...{}     )      test_resize_embeddings = False      has_attentions = False      def setUp(self):         self.config...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...      config_class=self.config_class,             has_text_modality=False,             common_properties=[],         ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...     self.assertTrue(                 len(outputs.hidden_states) == 5, f"expected 5 hidden states, but got {len(o...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...          "timm/resnet18.a1_in1k", num_labels=10, ignore_mismatched_sizes=True         )          with tempfile.TemporaryDi...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...eckpoint, device_map=torch_device).eval()         image_processor = TimmWrapperImageProcessor.from_pretrained(check...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...lf,         parent,         batch_size=3,         image_size=32,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_timm_available, is_torch_available, is_...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...(torch_device).eval()                  with torch.inference_mode():                     outputs = model(pixel_valu...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...test.skip(reason="TimmWrapper models doesn't have inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ions and # limitations under the License.  import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_timm_available, is_torch_available, is_vision_available  from .....

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...mers.utils.import_utils import is_timm_available, is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   image_size=32,         num_channels=3,         is_training=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ils import is_timm_available, is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `model_args`

Occurrences: 4

Context: ... need this to make the model smaller         self.model_args = {"channels": (16, 16, 16, 16)}         self.bat...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...se,             common_properties=[],             model_name="timm/resnet18.a1_in1k",         )      def test_...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `model_names_to_test`

Occurrences: 3

Context: ...t(unittest.TestCase):     # some popular ones     model_names_to_test = [         "vit_small_patch16_384.augreg_in21k_f...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...elf.config_class = TimmWrapperConfig         self.model_tester = TimmWrapperModelTester(self)         self.confi...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `models_to_test`

Occurrences: 2

Context: ...el logits          image = prepare_img()          models_to_test = ["vit_small_patch16_224.dino"] + self.model_nam...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...me2, param2) in zip(             model.timm_model.named_parameters(), timm_model.named_parameters()         ):      ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ... # check all hidden states             with torch.no_grad():                 outputs = model(**inputs_dict,...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     batch_size=3,         image_size=32,         num_channels=3,         is_training=True,     ):         self....

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ... = timm.create_model(model_name, pretrained=True, num_classes=0).to(torch_device).eval()                  with ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g = TimmWrapperConfig.from_pretrained(checkpoint, num_labels=2)         self.assertEqual(config.num_labels, 2)...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...):                 outputs = model(**inputs_dict, output_hidden_states=True)             self.assertTrue(               ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `pipeline`

Occurrences: 2

Context: ...empfile import unittest  from transformers import pipeline from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...assification) if is_torch_available() else ()     pipeline_model_mapping = (         {"image-feature-extraction": TimmWrap...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `pooler_output`

Occurrences: 4

Context: ...l(**inputs_dict)         self.assertIsNone(output.pooler_output)          # check there is pooler output         ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...s         self.is_training = is_training      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...rchitecture, model_args=self.model_args)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `prepare_img`

Occurrences: 6

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ..._small_patch16_384.augreg_in21k_ft_in1k"          quantization_config = BitsAndBytesConfig(load_in_8bit=True)         m...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_timm,     require_torch,     require...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `require_timm`

Occurrences: 3

Context: ...(     Expectations,     require_bitsandbytes,     require_timm,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...,     require_bitsandbytes,     require_timm,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ndbytes,     require_timm,     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `restored_config`

Occurrences: 4

Context: ...   config.save_pretrained(tmpdirname)             restored_config = TimmWrapperConfig.from_pretrained(tmpdirname)  ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `restored_model`

Occurrences: 2

Context: ...    model.save_pretrained(tmpdirname)             restored_model = TimmWrapperModel.from_pretrained(tmpdirname)   ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `resulted_shapes`

Occurrences: 4

Context: ... 16], [8, 8], [4, 4], [2, 2], [1, 1]]             resulted_shapes = [list(h.shape[2:]) for h in outputs.hidden_stat...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `resulted_slice`

Occurrences: 4

Context: ...ions.get_expectation()).to(torch_device)          resulted_slice = outputs.logits[0, :3]         torch.testing.ass...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_hidden_states_output(self):      ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...raryDirectory() as tmpdirname:             config.save_pretrained(tmpdirname)             restored_config = TimmWra...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ings = False      has_attentions = False      def setUp(self):         self.config_class = TimmWrapperCon...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...from_config(config)         self.assertTrue(model.supports_gradient_checkpointing)      def test_gradient_checkpointing_on_non_supp...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...tations under the License.  import inspect import tempfile import unittest  from transformers import pipelin...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_can_init_all_missing_weights`

Occurrences: 1

Context: ...tialization is managed on the timm side")     def test_can_init_all_missing_weights(self):         pass      def test_gradient_checkp...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._name="timm/resnet18.a1_in1k",         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_do_pooling_option`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_do_pooling_option(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(model.supports_gradient_checkpointing)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_gradient_checkpointing`

Occurrences: 1

Context: ..._all_missing_weights(self):         pass      def test_gradient_checkpointing(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_gradient_checkpointing_on_non_supported_model`

Occurrences: 1

Context: ...e(model.supports_gradient_checkpointing)      def test_gradient_checkpointing_on_non_supported_model(self):         config = TimmWrapperConfig.from_pr...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_hidden_states_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_inference_image_classification_head`

Occurrences: 1

Context: ..."hrnet_w18.ms_aug_in1k",     ]      @slow     def test_inference_image_classification_head(self):         checkpoint = "timm/resnet18.a1_in1...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_inference_image_classification_quantized`

Occurrences: 1

Context: ...s=3)      @slow     @require_bitsandbytes     def test_inference_image_classification_quantized(self):         from transformers import BitsAndBy...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_inference_with_pipeline`

Occurrences: 1

Context: ...d_slice, atol=1e-3, rtol=1e-3)      @slow     def test_inference_with_pipeline(self):         image = prepare_img()         clas...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...apper models doesn't have inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...apper models doesn't have inputs_embeds")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_model_init_args`

Occurrences: 1

Context: ...nfig.label2id, restored_config.label2id)      def test_model_init_args(self):         # test init from config         co...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False      has_attentions = False      def setU...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...ason="TimmWrapper doesn't support this.")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_save_load_to_timm`

Occurrences: 1

Context: ...   self.assertLess(diff, 1e-4)      @slow     def test_save_load_to_timm(self):         # test that timm model can be load...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_timm_config_labels`

Occurrences: 1

Context: ...lf.assertIsNotNone(output.pooler_output)      def test_timm_config_labels(self):         # test timm config with no labels ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_transformers_model_for_classification_is_equivalent_to_timm`

Occurrences: 1

Context: ...ted_slice, atol=0.1, rtol=0.1)      @slow     def test_transformers_model_for_classification_is_equivalent_to_timm(self):         # check that wrapper logits are th...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `test_transformers_model_is_equivalent_to_timm`

Occurrences: 1

Context: ...   self.assertLess(diff, 1e-4)      @slow     def test_transformers_model_is_equivalent_to_timm(self):         # check that wrapper logits are th...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...om transformers import pipeline from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `timm`

Occurrences: 26

Context: ...WrapperModel   if is_timm_available():     import timm   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `timm_model`

Occurrences: 10

Context: ...rModel(config)         self.assertEqual(len(model.timm_model.blocks), 3)          cls_model = TimmWrapperForIm...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `timm_outputs`

Occurrences: 6

Context: ...outputs = model(pixel_values)                     timm_outputs = timm_model(pixel_values)                  # che...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import TimmWrapperConfig, ...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ort inspect import tempfile import unittest  from transformers import pipeline from transformers.testing_utils i...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... unittest  from transformers import pipeline from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils.import_utils import is_timm_available, is_torch_available, is_...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...e License.  import inspect import tempfile import unittest  from transformers import pipeline from transform...

[View in documentation](test_modeling_timm_wrapper.py_docs.md)

