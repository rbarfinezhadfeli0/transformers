# Keywords: test_modeling_eomt.py

**File**: `tests/models/eomt/test_modeling_eomt.py`
**Keywords extracted**: 114

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 6

Context: ...ittest  import requests  from transformers import AutoImageProcessor, EomtConfig, EomtForUniversalSegmentation, pipeli...

[View in documentation](test_modeling_eomt.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_eomt.py_docs.md)

### `EomtConfig`

Occurrences: 3

Context: ...sts  from transformers import AutoImageProcessor, EomtConfig, EomtForUniversalSegmentation, pipeline from tran...

[View in documentation](test_modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentation`

Occurrences: 9

Context: ...ansformers import AutoImageProcessor, EomtConfig, EomtForUniversalSegmentation, pipeline from transformers.testing_utils import ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentationIntegrationTest`

Occurrences: 1

Context: ...           loss.backward()   @require_torch class EomtForUniversalSegmentationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentationTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EomtForUniversalSegmentationTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_eomt.py_docs.md)

### `EomtForUniversalSegmentationTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class EomtForUniversalSegmentationTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_eomt.py_docs.md)

### `Image`

Occurrences: 7

Context: ...h   if is_vision_available():     from PIL import Image   class EomtForUniversalSegmentationTester:     d...

[View in documentation](test_modeling_eomt.py_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not configured to run training tests")        ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_eomt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch EoMT model."""  import unittest  import requests ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EomtForUniversalSegmen...

[View in documentation](test_modeling_eomt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class EomtForUniversalSegmentationTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_eomt.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_eomt.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EomtForUniversalSegmentation,) if is_torch_ava...

[View in documentation](test_modeling_eomt.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...ueries_logits[0, 0, :5, :5]         torch.testing.assert_close(output_slice, EXPECTED_SLICE, rtol=1e-2, atol=1e-...

[View in documentation](test_modeling_eomt.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         is_training=True,         image_size=4...

[View in documentation](test_modeling_eomt.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_eomt.py_docs.md)

### `class_labels`

Occurrences: 7

Context: ...ice=torch_device) > 0.5         ).float()         class_labels = (torch.rand((self.batch_size, self.num_labels),...

[View in documentation](test_modeling_eomt.py_docs.md)

### `class_queries_logits`

Occurrences: 6

Context: ... model(**inputs)          self.assertTrue(outputs.class_queries_logits.shape == (1, 200, 134))         self.assertTrue(o...

[View in documentation](test_modeling_eomt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=EomtConfig, has_text_modality=False)      def tes...

[View in documentation](test_modeling_eomt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ForUniversalSegmentationTester(self)         self.config_tester = ConfigTester(self, config_class=EomtConfig, has...

[View in documentation](test_modeling_eomt.py_docs.md)

### `device_map`

Occurrences: 5

Context: ...versalSegmentation.from_pretrained(self.model_id, device_map="auto")         processor = AutoImageProcessor.fr...

[View in documentation](test_modeling_eomt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_eomt.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_eomt.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_eomt.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...lf):         model = EomtForUniversalSegmentation.from_pretrained(self.model_id, device_map="auto")         process...

[View in documentation](test_modeling_eomt.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...       self.seq_length = num_patches + 1      def get_config(self):         config = {             "image_size...

[View in documentation](test_modeling_eomt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...      @unittest.skip(reason="EoMT does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_eomt.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=EomtConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_eomt.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...register_tokens=19,         num_labels=4,         hidden_size=8,         num_attention_heads=2,         num_hid...

[View in documentation](test_modeling_eomt.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_eomt.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...  batch_size=2,         is_training=True,         image_size=40,         patch_size=2,         num_queries=5, ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `inference_mode`

Occurrences: 5

Context: ...ensors="pt").to(model.device)          with torch.inference_mode():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_eomt.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ss)      @unittest.skip(reason="EoMT does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...Segmentation} if is_torch_available() else {}     is_encoder_decoder = False      test_missing_keys = False     test_t...

[View in documentation](test_modeling_eomt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_eomt.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         is_training=True,         image_size=40,         patch_size=2...

[View in documentation](test_modeling_eomt.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_eomt.py_docs.md)

### `label_id`

Occurrences: 15

Context: ...EXPECTED_SEGMENTS_INFO = [             {"id": 0, "label_id": 15, "score": 0.99935},             {"id": 1, "l...

[View in documentation](test_modeling_eomt.py_docs.md)

### `mask_labels`

Occurrences: 7

Context: ...size, self.image_size]).to(torch_device)          mask_labels = (             torch.rand([self.batch_size, self...

[View in documentation](test_modeling_eomt.py_docs.md)

### `masks_queries_logits`

Occurrences: 6

Context: ...== (1, 200, 134))         self.assertTrue(outputs.masks_queries_logits.shape == (1, 200, 160, 160))          # fmt: off ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `model_class`

Occurrences: 16

Context: ...()         config.return_dict = True          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_eomt.py_docs.md)

### `model_id`

Occurrences: 14

Context: ...test.TestCase):     def setUp(self):         self.model_id = "tue-mps/coco_panoptic_eomt_large_640"      @sl...

[View in documentation](test_modeling_eomt.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...rtable = False      def setUp(self):         self.model_tester = EomtForUniversalSegmentationTester(self)       ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...     num_labels=4,         hidden_size=8,         num_attention_heads=2,         num_hidden_layers=2,     ):         se...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...    "num_queries": self.num_queries,             "num_blocks": 1,         }         return EomtConfig(**config...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...en_size=8,         num_attention_heads=2,         num_hidden_layers=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...ueries=5,         num_register_tokens=19,         num_labels=4,         hidden_size=8,         num_attention_h...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...um_register_tokens = num_register_tokens          num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_queries`

Occurrences: 5

Context: ...     image_size=40,         patch_size=2,         num_queries=5,         num_register_tokens=19,         num_la...

[View in documentation](test_modeling_eomt.py_docs.md)

### `num_register_tokens`

Occurrences: 5

Context: ...     patch_size=2,         num_queries=5,         num_register_tokens=19,         num_labels=4,         hidden_size=8, ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...self.model_tester.num_hidden_layers)              out_len = len(outputs)             # Check attention is a...

[View in documentation](test_modeling_eomt.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_eomt.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `output_labels`

Occurrences: 2

Context: ...at", "cat", "couch", "remote", "remote"]          output_labels = [segment["label"] for segment in output]       ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `output_slice`

Occurrences: 10

Context: ...   ]).to(model.device)         # fmt: on          output_slice = outputs.masks_queries_logits[0, 0, :5, :5]     ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ... is_training=True,         image_size=40,         patch_size=2,         num_queries=5,         num_register_to...

[View in documentation](test_modeling_eomt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...egmentation,) if is_torch_available() else ()     pipeline_model_mapping = {"image-segmentation": EomtForUniversalSegmenta...

[View in documentation](test_modeling_eomt.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, 3, self.image_s...

[View in documentation](test_modeling_eomt.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...== (1, 200, 160, 160))          preds = processor.post_process_instance_segmentation(outputs, target_sizes=[(image.size[1], image.size...

[View in documentation](test_modeling_eomt.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 1

Context: ...== (1, 200, 160, 160))          preds = processor.post_process_panoptic_segmentation(outputs, target_sizes=[(image.size[1], image.size...

[View in documentation](test_modeling_eomt.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...== (2, 100, 128, 128))          preds = processor.post_process_semantic_segmentation(outputs, target_sizes=[(image.size[1], image.size...

[View in documentation](test_modeling_eomt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...   }         return EomtConfig(**config)      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_eomt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ... pixel_values, mask_labels, class_labels      def prepare_config_and_inputs_for_common(self):         config, pixel_values, mask_labels,...

[View in documentation](test_modeling_eomt.py_docs.md)

### `prepare_config_and_inputs_for_training`

Occurrences: 2

Context: ...lues}         return config, inputs_dict      def prepare_config_and_inputs_for_training(self):         config, pixel_values, mask_labels,...

[View in documentation](test_modeling_eomt.py_docs.md)

### `requests`

Occurrences: 7

Context: ...e PyTorch EoMT model."""  import unittest  import requests  from transformers import AutoImageProcessor, Eom...

[View in documentation](test_modeling_eomt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..., pipeline from transformers.testing_utils import require_torch, require_torch_accelerator, require_torch_fp16, s...

[View in documentation](test_modeling_eomt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torch_accelerator, require_torch_fp16, slow, torch_device from tran...

[View in documentation](test_modeling_eomt.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_eomt.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             loss = model(**inputs).loss    ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...e).raw)          inputs = processor(images=image, return_tensors="pt").to(model.device)          with torch.infere...

[View in documentation](test_modeling_eomt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_with_labels(self):         ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `segments_info`

Occurrences: 6

Context: ...ize[1], image.size[0])])[0]         segmentation, segments_info = preds["segmentation"], preds["segments_info"]  ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions             self.assertEqual...

[View in documentation](test_modeling_eomt.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def get_config(self):     ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... False     test_torch_exportable = False      def setUp(self):         self.model_tester = EomtForUnivers...

[View in documentation](test_modeling_eomt.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...essor.post_process_semantic_segmentation(outputs, target_sizes=[(image.size[1], image.size[0])])[0]          sel...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...elf.assertTrue(outputs.loss is not None)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ass=EomtConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...(reason="EoMT is not a generative model")     def test_generate_without_input_ids(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...s), self.model_tester.num_hidden_layers)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_inference`

Occurrences: 1

Context: .../coco_panoptic_eomt_large_640"      @slow     def test_inference(self):         model = EomtForUniversalSegmentati...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_inference_fp16`

Occurrences: 1

Context: ...lerator     @require_torch_fp16     @slow     def test_inference_fp16(self):         model = EomtForUniversalSegmentati...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="EoMT does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_instance_segmentation_inference`

Occurrences: 1

Context: ...expected["score"], delta=1e-3)      @slow     def test_instance_segmentation_inference(self):         model_id = "tue-mps/coco_instance_...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...ble() else {}     is_encoder_decoder = False      test_missing_keys = False     test_torch_exportable = False      de...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_model_with_labels`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_with_labels(self):         size = (self.model_tester.image_si...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_panoptic_segmentation_inference`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_panoptic_segmentation_inference(self):         model = EomtForUniversalSegmentati...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...son="EoMT does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      def test_training(self):...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_segmentation_pipeline`

Occurrences: 1

Context: ...expected["score"], delta=1e-3)      @slow     def test_segmentation_pipeline(self):         image = Image.open(requests.get("h...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_semantic_segmentation_inference`

Occurrences: 1

Context: ...s.shape == (1, 200, 160, 160))      @slow     def test_semantic_segmentation_inference(self):         model_id = "tue-mps/ade20k_semanti...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...ecoder = False      test_missing_keys = False     test_torch_exportable = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_eomt.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...ze_tokens_embeddings(self):         pass      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_eomt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...UniversalSegmentation, pipeline from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_eomt.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...uire_torch_accelerator, require_torch_fp16, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_eomt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...model."""  import unittest  import requests  from transformers import AutoImageProcessor, EomtConfig, EomtForUni...

[View in documentation](test_modeling_eomt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...nfig, EomtForUniversalSegmentation, pipeline from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_modeling_eomt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ator, require_torch_fp16, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_eomt.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ting suite for the PyTorch EoMT model."""  import unittest  import requests  from transformers import AutoIm...

[View in documentation](test_modeling_eomt.py_docs.md)

