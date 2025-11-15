# Keywords: test_modeling_mm_grounding_dino.py

**File**: `tests/models/mm_grounding_dino/test_modeling_mm_grounding_dino.py`
**Keywords extracted**: 236

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoProcessor   # Copied from tests.models.grounding_dino.test_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `DeformableDetr`

Occurrences: 2

Context: ...ormableDetrModelTest.test_two_stage_training with DeformableDetr->MMGroundingDino     def test_two_stage_training(...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `DeformableDetrModelTest`

Occurrences: 1

Context: ...els.deformable_detr.test_modeling_deformable_detr.DeformableDetrModelTest.test_two_stage_training with DeformableDetr->MMGr...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `EduardoPacheco`

Occurrences: 1

Context: ...nding_dino_loss(self):         ds = load_dataset("EduardoPacheco/aquarium-sample", split="train")         image_pr...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `GroundingDino`

Occurrences: 1

Context: ...ling_grounding_dino.GroundingDinoModelTester with GroundingDino->MMGroundingDino class MMGroundingDinoModelTester...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `GroundingDinoModelTest`

Occurrences: 1

Context: ...odels.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTest with Grounding->MMGrounding class MMGroundingDino...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `GroundingDinoModelTester`

Occurrences: 1

Context: ...odels.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTester with GroundingDino->MMGroundingDino class MMGroun...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e   if is_vision_available():     from PIL import Image      from transformers import AutoProcessor   # C...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoConfig`

Occurrences: 4

Context: ...port load_dataset  from transformers import (     MMGroundingDinoConfig,     SwinConfig,     is_torch_available,     is_v...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoModelIntegrationTests`

Occurrences: 1

Context: ... text   @require_timm @require_vision @slow class MMGroundingDinoModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoModelTest`

Occurrences: 1

Context: ...ngDinoModelTest with Grounding->MMGrounding class MMGroundingDinoModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `MMGroundingDinoModelTester`

Occurrences: 2

Context: ...lTester with GroundingDino->MMGroundingDino class MMGroundingDinoModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch MM Grounding DINO model."""  import collections i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...nsformers import (     MMGroundingDinoConfig,     SwinConfig,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MMGroundingDinoModel, ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...   if not isinstance(n_boxes, int):         raise TypeError("n_boxes must be an integer")     if n_boxes <= 0...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e an integer")     if n_boxes <= 0:         raise ValueError("n_boxes must be a positive integer")      # Gene...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ingDino class MMGroundingDinoModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `_prepare_for_class`

Occurrences: 10

Context: ...    )      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (MMGroundingDinoModel, MMGroundingDinoForObject...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `assert_close`

Occurrences: 11

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_logits, rtol=...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             nu...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         num_queries=2,         num_channels=...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `auxiliary_loss`

Occurrences: 3

Context: ...ue         config.two_stage = True         config.auxiliary_loss = True         config.with_box_refine = True     ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...             use_timm_backbone=False,             backbone_config=swin_config,             max_text_len=self.max_te...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `backbone_kwargs`

Occurrences: 2

Context: ...     config.backbone_config = None         config.backbone_kwargs = {"in_chans": 3, "out_indices": (2, 3, 4)}      ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=4,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `bbox_embed`

Occurrences: 1

Context: ...the group lens to be 2             # one for self.bbox_embed in MMGroundingDinoForObjectDetection and another ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `bounding_boxes`

Occurrences: 7

Context: ...he format (center_x, center_y, width, height)     bounding_boxes = torch.rand((n_boxes, 4))      # Extract the com...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `build_label_maps`

Occurrences: 1

Context: ...this structure.         # Otherwise when running `build_label_maps` it will throw an error when trying to split the ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...h import re import unittest from functools import cached_property  from datasets import load_dataset  from transfor...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `center_x`

Occurrences: 10

Context: ...s):     """Generate bounding boxes in the format (center_x, center_y, width, height)"""     # Validate the i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `center_y`

Occurrences: 10

Context: ..."Generate bounding boxes in the format (center_x, center_y, width, height)"""     # Validate the input     i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...              target = {}                 target["class_labels"] = torch.randint(                     high=self....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `collections`

Occurrences: 2

Context: ...r the PyTorch MM Grounding DINO model."""  import collections import inspect import math import re import unitt...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["d_model", "encoder_attention_heads", "decoder_a...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=MMGroundingDinoConfig,             has_text_modal...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...r = MMGroundingDinoModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 12              # loss is at first position    ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `cpu_outputs`

Occurrences: 5

Context: ...[:100]          with torch.no_grad():             cpu_outputs = model(**encoding)          # 2. run model on GP...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._ids}         return config, inputs_dict      def create_and_check_model(self, config, pixel_values, pixel_mask, input_ids...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `create_and_check_object_detection_head_model`

Occurrences: 2

Context: ...ze, self.num_queries, self.hidden_size))      def create_and_check_object_detection_head_model(self, config, pixel_values, pixel_mask, input_ids...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `cross_attentions`

Occurrences: 7

Context: ...    )              # cross attentions             cross_attentions = outputs.decoder_attentions[-1]             self...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...        return MMGroundingDinoConfig(             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset  from transformers import (  ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions[0]             self....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...           )              hidden_states = outputs.decoder_hidden_states              self.assertIsInstance(hidden_states,...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_n_points`

Occurrences: 6

Context: ...ure_levels=4,         encoder_n_points=2,         decoder_n_points=6,         max_text_len=7,     ):         self.pa...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `decoder_seq_length`

Occurrences: 4

Context: ...seq_length_text = self.max_text_len          self.decoder_seq_length = self.num_queries      def prepare_config_and_in...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `default_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return (             AutoProcessor...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...sertTrue(outputs)      # Copied from tests.models.deformable_detr.test_modeling_deformable_detr.DeformableDetrModel...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...winConfig(             window_size=7,             embed_dim=8,             depths=[1, 1, 1, 1],             n...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions[-1]             self.assertEqual(len(attentions),...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_hidden_states`

Occurrences: 3

Context: ...l(**inputs)          output = outputs[0]          encoder_hidden_states = outputs.encoder_vision_hidden_states[0]        ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_n_points`

Occurrences: 7

Context: ...m_labels=2,         num_feature_levels=4,         encoder_n_points=2,         decoder_n_points=6,         max_text_l...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_seq_length_text`

Occurrences: 2

Context: ...elf.image_size / 64) ** 2         )          self.encoder_seq_length_text = self.max_text_len          self.decoder_seq_len...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_seq_length_vision`

Occurrences: 2

Context: ... length for both encoder and decoder         self.encoder_seq_length_vision = (             math.ceil(self.image_size / 8) **...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_text_hidden_states`

Occurrences: 2

Context: ...)      # overwrite since hidden_states are called encoder_text_hidden_states     def test_hidden_states_output(self):         ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoder_vision_hidden_states`

Occurrences: 2

Context: ...odel_class))              hidden_states = outputs.encoder_vision_hidden_states              expected_num_layers = getattr(      ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `encoding_batched`

Occurrences: 2

Context: ... equal to         # The singe text result         encoding_batched = processor(             images=[image] * len(tex...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_arg_names`

Occurrences: 3

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values", "input_ids"]             self....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_boxes`

Occurrences: 2

Context: ...uts.logits.shape, expected_shape_logits)          expected_boxes = torch.tensor(             [[0.7666, 0.4142, 0.4...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...         # verify grounded postprocessing         expected_labels = ["a cat", "a cat"]         results = processor....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...5133, 0.9767]]         ).to(torch_device)         expected_logits = torch.tensor(             [[-5.1160, -0.2143, -...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...ou_enc": torch.tensor(0.6335),         }          expected_loss = torch.tensor(52.4340)          for key in expec...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_loss_dict`

Occurrences: 3

Context: ... GPU, also this can be changed in future.         expected_loss_dict = {             "loss_ce": torch.tensor(1.1799), ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_num_layers`

Occurrences: 4

Context: ...outputs.encoder_vision_hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_scores`

Occurrences: 3

Context: ...(image.height, image.width)]         )[0]         expected_scores = torch.tensor([0.4480, 0.3973]).to(torch_device)...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...GroundingDinoForObjectDetection":                 expected_shape = (                     self.model_tester.batch_s...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_shape_boxes`

Occurrences: 2

Context: ..., expected_logits, rtol=1e-3, atol=1e-3)          expected_shape_boxes = torch.Size((1, model.config.num_queries, 4))   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_shape_logits`

Occurrences: 2

Context: ...             outputs = model(**encoding)          expected_shape_logits = torch.Size((1, model.config.num_queries, model....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `expected_slice_boxes`

Occurrences: 3

Context: ...tensor([0.4480, 0.3973]).to(torch_device)         expected_slice_boxes = torch.tensor([343.7321, 23.8182, 637.5044, 373....

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...self):         return (             AutoProcessor.from_pretrained("openmmlab-community/mm_grounding_dino_tiny_o365v...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `functools`

Occurrences: 1

Context: ...nspect import math import re import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `generate_fake_bounding_boxes`

Occurrences: 3

Context: ...odels.grounding_dino.test_modeling_grounding_dino.generate_fake_bounding_boxes def generate_fake_bounding_boxes(n_boxes):     ""...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...     labels.append(target)          config = self.get_config()         return config, pixel_values, pixel_mask...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...est.skip(reason="MMGrounding DINO does not have a get_input_embeddings method")     def test_model_get_set_embeddings(se...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `gpu_outputs`

Occurrences: 3

Context: ...device)         with torch.no_grad():             gpu_outputs = model(**encoding)          # 3. assert equivale...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `grounding_dino`

Occurrences: 3

Context: ...import AutoProcessor   # Copied from tests.models.grounding_dino.test_modeling_grounding_dino.generate_fake_boundi...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...  config_class=MMGroundingDinoConfig,             has_text_modality=False,             common_properties=["d_model", ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ...          ],             )      # overwrite since hidden_states are called encoder_text_hidden_states     def tes...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `id_tensor_storage`

Occurrences: 2

Context: ...oModel     from transformers.pytorch_utils import id_tensor_storage   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `image_inputs`

Occurrences: 2

Context: ...er([prompt, prompt], return_tensors="pt")         image_inputs = image_processor(             images=list(ds["im...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...verify postprocessing         results = processor.image_processor.post_process_object_detection(             output...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `image_size`

Occurrences: 17

Context: ...   num_queries=2,         num_channels=3,         image_size=98,         n_targets=8,         num_labels=2,   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ..._config = None         config.backbone_kwargs = {"in_chans": 3, "out_indices": (2, 3, 4)}          for model...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...to avoid errors when running tests with `labels` `input_ids` have to follow this structure.         # Otherwi...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `inputs_dict`

Occurrences: 32

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"pixel_values": pixel_values, "pixel_mask": pi...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ittest.skip(reason="MMGrounding DINO does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ounding DINO model."""  import collections import inspect import math import re import unittest from functo...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ectDetection) if is_torch_available() else ()     is_encoder_decoder = True      test_missing_keys = False     pipelin...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `is_flaky`

Occurrences: 3

Context: ...e, ) from transformers.testing_utils import (     is_flaky,     require_timm,     require_torch,     require...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... (     MMGroundingDinoConfig,     SwinConfig,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=4,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...nfig,     SwinConfig,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.num_queries, self.h...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset  from transformers import (     MMGroundingDinoCo...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_bbox`

Occurrences: 1

Context: ...    "loss_ce": torch.tensor(1.1799),             "loss_bbox": torch.tensor(0.2348),             "loss_giou": ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_bbox_enc`

Occurrences: 1

Context: ...loss_ce_enc": torch.tensor(10.2381),             "loss_bbox_enc": torch.tensor(0.2886),             "loss_giou_en...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_ce`

Occurrences: 1

Context: ...ture.         expected_loss_dict = {             "loss_ce": torch.tensor(1.1799),             "loss_bbox": ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_ce_enc`

Occurrences: 1

Context: ..."loss_giou_4": torch.tensor(0.5679),             "loss_ce_enc": torch.tensor(10.2381),             "loss_bbox_e...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_dict`

Occurrences: 1

Context: ...           self.assertTrue(torch.allclose(outputs.loss_dict[key], expected_loss_dict[key], atol=1e-3))       ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_giou`

Occurrences: 1

Context: ...  "loss_bbox": torch.tensor(0.2348),             "loss_giou": torch.tensor(0.5834),             "loss_ce_0": ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `loss_giou_enc`

Occurrences: 1

Context: ...oss_bbox_enc": torch.tensor(0.2886),             "loss_giou_enc": torch.tensor(0.6335),         }          expect...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `math`

Occurrences: 5

Context: ...del."""  import collections import inspect import math import re import unittest from functools import c...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...             "intermediate_size": 8,             "max_position_embeddings": 8,             "model_type": "bert",         } ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `max_text_len`

Occurrences: 10

Context: ...r_n_points=2,         decoder_n_points=6,         max_text_len=7,     ):         self.parent = parent         se...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `model_class`

Occurrences: 37

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `model_tester`

Occurrences: 49

Context: ...  labels = []                 for i in range(self.model_tester.batch_size):                     target = {}     ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `model_tied`

Occurrences: 4

Context: ...odel_class in self.all_model_classes:             model_tied = model_class(config)              ptrs = collect...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...       "max_position_embeddings": 8,             "model_type": "bert",         }         return MMGroundingDin...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `n_boxes`

Occurrences: 6

Context: ...e_bounding_boxes def generate_fake_bounding_boxes(n_boxes):     """Generate bounding boxes in the format (c...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `n_targets`

Occurrences: 9

Context: ...   num_channels=3,         image_size=98,         n_targets=8,         num_labels=2,         num_feature_leve...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `no_grad`

Occurrences: 11

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ..._dropout_prob=0.1,         num_queries=2,         num_channels=3,         image_size=98,         n_targets=8,   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_feature_levels`

Occurrences: 8

Context: ...       n_targets=8,         num_labels=2,         num_feature_levels=4,         encoder_n_points=2,         decoder_n_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...m=8,             depths=[1, 1, 1, 1],             num_heads=[1, 1, 1, 1],             image_size=self.image_s...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...      image_size=98,         n_targets=8,         num_labels=2,         num_feature_levels=4,         encoder_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 19

Context: ...        attention_probs_dropout_prob=0.1,         num_queries=2,         num_channels=3,         image_size=98,...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...          image_size=self.image_size,             out_features=["stage2", "stage3", "stage4"],             out_i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `out_indices`

Occurrences: 3

Context: ...tures=["stage2", "stage3", "stage4"],             out_indices=[2, 3, 4],         )         text_backbone = {   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...nts,                 ],             )             out_len = len(outputs)              correct_outlen = 12  ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `outputs_batched`

Occurrences: 3

Context: ...        outputs2 = model(**encoding2)             outputs_batched = model(**encoding_batched)          torch.testin...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...decoder = True      test_missing_keys = False     pipeline_model_mapping = (         {             "image-feature-extracti...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pixel_mask`

Occurrences: 13

Context: ...nnels, self.image_size, self.image_size])         pixel_mask = torch.ones([self.batch_size, self.image_size, s...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ... = ["a cat", "a cat"]         results = processor.post_process_grounded_object_detection(             outputs=outputs,             input_i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `post_process_object_detection`

Occurrences: 3

Context: ...ssing         results = processor.image_processor.post_process_object_detection(             outputs, threshold=0.35, target_size...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 5

Context: ...text_len))         self.parent.assertEqual(result.pred_boxes.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pred_logits`

Occurrences: 1

Context: ...ning             # Object Detection model returns pred_logits and pred_boxes and input_ids             if model...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...lf.decoder_seq_length = self.num_queries      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...    text_config=text_backbone,         )      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_mask, ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `prepare_img`

Occurrences: 4

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `prepare_text`

Occurrences: 3

Context: ...es/COCO/000000039769.png")     return image   def prepare_text():     text = "a cat."     return text   @require...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...ction, MMGroundingDinoModel     from transformers.pytorch_utils import id_tensor_storage   if is_vision_available...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `query_position_embeddings`

Occurrences: 4

Context: ...odel.config.num_queries = 100         model.model.query_position_embeddings.weight.data = model.model.query_position_embeddin...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `require_timm`

Occurrences: 3

Context: ...sformers.testing_utils import (     is_flaky,     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tils import (     is_flaky,     require_timm,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s_flaky,     require_timm,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `result_gpu`

Occurrences: 3

Context: ...image.height, image.width)]         )[0]          result_gpu = processor.image_processor.post_process_object_d...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `results_cpu`

Occurrences: 3

Context: ...ol=1e-3)          # assert postprocessing         results_cpu = processor.image_processor.post_process_object_d...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...(inputs_dict, config, model_class)      # removed retain_grad and grad on decoder_hidden_states, as queries don...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `return_labels`

Occurrences: 5

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...    encoding = processor(images=image, text=text, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 3, len(outputs))              self_attentions = outputs.encoder_attentions[-1]              sel...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...hidden_states), expected_num_layers)              seq_len = self.model_tester.encoder_seq_length_vision    ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...            seq_len = getattr(self.model_tester, "seq_length", None)             decoder_seq_length = getattr(...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s"] = labels          return inputs_dict      def setUp(self):         self.model_tester = MMGroundingDin...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...(list)             for name, tensor in model_tied.state_dict().items():                 ptrs[id_tensor_storage...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `swin_config`

Occurrences: 2

Context: ...ut_ids, labels      def get_config(self):         swin_config = SwinConfig(             window_size=7,         ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ...t_detection(             outputs, threshold=0.35, target_sizes=[(image.height, image.width)]         )[0]       ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...", "decoder_attention_heads"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_cross_attention_mask`

Occurrences: 1

Context: ...), rtol=1e-3, atol=1e-3)      @is_flaky()     def test_cross_attention_mask(self):         model = MMGroundingDinoForObjectDe...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_different_timm_backbone`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_different_timm_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...f.assertIsNotNone(cross_attentions.grad)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_hf_backbone`

Occurrences: 1

Context: ...lf.assertTrue(outputs)      @require_timm     def test_hf_backbone(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes are called encoder_text_hidden_states     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...ilable()             else None         )      def test_inference_object_detection_head(self):         model = MMGroundingDinoForObjectDe...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_inference_object_detection_head_equivalence_cpu_gpu`

Occurrences: 1

Context: ...require_torch_accelerator     @is_flaky()     def test_inference_object_detection_head_equivalence_cpu_gpu(self):         processor = self.default_processor...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ounding DINO does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      test_missing_keys = False     pipeline_model_mapping = (         { ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_mm_grounding_dino_loss`

Occurrences: 1

Context: ...utputs_batched.logits[1:], atol=1.8e-3))      def test_mm_grounding_dino_loss(self):         ds = load_dataset("EduardoPacheco/...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... not have a get_input_embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor from ...te...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_modeling_deformable_detr`

Occurrences: 1

Context: ...)      # Copied from tests.models.deformable_detr.test_modeling_deformable_detr.DeformableDetrModelTest.test_two_stage_training w...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_modeling_grounding_dino`

Occurrences: 3

Context: ...essor   # Copied from tests.models.grounding_dino.test_modeling_grounding_dino.generate_fake_bounding_boxes def generate_fake_bo...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_object_detection_head_model`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_object_detection_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...on import ModelTesterMixin, floats_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...ding DINO does not use token embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="F...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...den_states, as queries don't require grad     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ...l(**inputs).loss         loss.backward()      def test_tied_weights_keys(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `test_two_stage_training`

Occurrences: 2

Context: ..._modeling_deformable_detr.DeformableDetrModelTest.test_two_stage_training with DeformableDetr->MMGroundingDino     def test...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     is_flaky,     require_timm,     requ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tests.models.deformable_detr.test_modeling_deformable_detr.DeformableDetrModelTest.test_two_stage_training`

Occurrences: 1

Context: ...      self.assertTrue(outputs)      # Copied from tests.models.deformable_detr.test_modeling_deformable_detr.DeformableDetrModelTest.test_two_stage_training with DeformableDetr->MMGroundingDino     def test...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tests.models.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTest`

Occurrences: 1

Context: ...f.num_queries, 4))   @require_torch # Copied from tests.models.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTest with Grounding->MMGrounding class MMGroundingDino...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tests.models.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTester`

Occurrences: 1

Context: ...dim=1)      return bounding_boxes   # Copied from tests.models.grounding_dino.test_modeling_grounding_dino.GroundingDinoModelTester with GroundingDino->MMGroundingDino class MMGroun...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tests.models.grounding_dino.test_modeling_grounding_dino.generate_fake_bounding_boxes`

Occurrences: 1

Context: ...transformers import AutoProcessor   # Copied from tests.models.grounding_dino.test_modeling_grounding_dino.generate_fake_bounding_boxes def generate_fake_bounding_boxes(n_boxes):     ""...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   def pr...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_backbone`

Occurrences: 2

Context: ...         out_indices=[2, 3, 4],         )         text_backbone = {             "hidden_size": 8,             "nu...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_batched`

Occurrences: 3

Context: ...cat."         text2 = "a remote control."         text_batched = [text1, text2]          encoding1 = processor(i...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...      max_text_len=self.max_text_len,             text_config=text_backbone,         )      def prepare_config_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...mpt = ". ".join(id2label.values()) + "."          text_inputs = tokenizer([prompt, prompt], return_tensors="pt"...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_labels`

Occurrences: 1

Context: ... atol=1e-2)         self.assertListEqual(results["text_labels"], expected_labels)      @require_torch_accelerat...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `text_threshold`

Occurrences: 1

Context: ...nput_ids,             threshold=0.35,             text_threshold=0.3,             target_sizes=[(image.height, ima...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.tie_word_embeddings = True         for model_class in self.all_model_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tied`

Occurrences: 3

Context: ...                raise ValueError(f"{key} is not a tied weight key for {model_class}.")              # Re...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tied_params`

Occurrences: 9

Context: ...e all the pointers of shared tensors.             tied_params = [names for _, names in ptrs.items() if len(name...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `tied_weight_keys`

Occurrences: 3

Context: ...s in ptrs.items() if len(names) > 1]              tied_weight_keys = model_tied._tied_weights_keys if model_tied._ti...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `torch`

Occurrences: 75

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import MMGroundingDinoConf...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `torch_device`

Occurrences: 31

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...property  from datasets import load_dataset  from transformers import (     MMGroundingDinoConfig,     SwinConfi...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...ForObjectDetection, MMGroundingDinoModel     from transformers.pytorch_utils import id_tensor_storage   if is_vision_available...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     is_flaky,     require_timm,     requ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ...         config.return_dict = True         config.two_stage = True         config.auxiliary_loss = True      ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...tions import inspect import math import re import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  batch_size=4,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...  config.use_timm_backbone = False         config.use_pretrained_backbone = True         config.backbone_kwargs = {"out_ind...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `use_timm_backbone`

Occurrences: 3

Context: ...coder_n_points=self.decoder_n_points,             use_timm_backbone=False,             backbone_config=swin_config,  ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...f):         swin_config = SwinConfig(             window_size=7,             embed_dim=8,             depths=[1...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

### `with_box_refine`

Occurrences: 1

Context: ...      config.auxiliary_loss = True         config.with_box_refine = True          model = model_class(config)      ...

[View in documentation](test_modeling_mm_grounding_dino.py_docs.md)

