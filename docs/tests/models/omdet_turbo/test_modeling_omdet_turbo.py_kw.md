# Keywords: test_modeling_omdet_turbo.py

**File**: `tests/models/omdet_turbo/test_modeling_omdet_turbo.py`
**Keywords extracted**: 222

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import AutoProcessor   class OmDetTurboModelTester:     def __init__( ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...from transformers.feature_extraction_utils import BatchFeature from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ...m functools import cached_property from io import BytesIO  import requests  from transformers import OmDetT...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `Image`

Occurrences: 3

Context: ...n   if is_vision_available():     from PIL import Image      from transformers import AutoProcessor   cla...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDet`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch OmDet-Turbo model."""  import copy import unittest from...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDetTurboConfig`

Occurrences: 3

Context: ...ytesIO  import requests  from transformers import OmDetTurboConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDetTurboForObjectDetection`

Occurrences: 9

Context: ....nn.functional as F      from transformers import OmDetTurboForObjectDetection   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDetTurboModelIntegrationTests`

Occurrences: 1

Context: ...ask3]   @require_timm @require_vision @slow class OmDetTurboModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDetTurboModelTest`

Occurrences: 1

Context: ...elf.num_classes)         )   @require_torch class OmDetTurboModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `OmDetTurboModelTester`

Occurrences: 2

Context: ...   from transformers import AutoProcessor   class OmDetTurboModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch OmDet-Turbo model."""  import copy import unittes...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OmDetTurboForObjectDet...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     with self.assertRaisesRegex(                 ValueError,                 "Asking to pad the embedding mat...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...oProcessor   class OmDetTurboModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `_prepare_for_class`

Occurrences: 10

Context: ...    )      # special case for head models     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OmDetTurboForObjectDetection,) if is_torch_ava...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `apply_layernorm_after_vision_backbone`

Occurrences: 5

Context: ...mm_backbone=False,         backbone=None,         apply_layernorm_after_vision_backbone=False,         image_size=224,         text_proje...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `assert_close`

Occurrences: 20

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.decoder_class_logits[:3, :3], expected_cl...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `attention_mask_classes`

Occurrences: 2

Context: ...ike(input_ids_tasks, device=torch_device)         attention_mask_classes = torch.ones_like(input_ids_classes, device=torch...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `attention_mask_tasks`

Occurrences: 2

Context: ...sses = input_ids_classes.to(torch_device)         attention_mask_tasks = torch.ones_like(input_ids_tasks, device=torch_d...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...model_type": "clip_text_model",         }         backbone_config = {             "embed_dim": self.hidden_size,   ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=6,         is_training=False,         num_channel...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batched_input`

Occurrences: 6

Context: ... """          def get_tensor_equivalence_function(batched_input):             # models operating on continuous sp...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...d_inputs_for_model_class(model_class)             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batched_object`

Occurrences: 9

Context: ...(tensor1 - tensor2))          def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batched_object_value`

Occurrences: 4

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...index in single_row_object.shape]                 batched_row = batched_object[slice_ids]                 self....

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import copy import unittest from functools import cached_property from io import BytesIO  import requests  from tra...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `class_embed_dim`

Occurrences: 5

Context: ...m=16,         text_projection_out_dim=16,         class_embed_dim=16,         hidden_size=8,         num_hidden_lay...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `classes_attention_mask`

Occurrences: 1

Context: ...s_input_ids": input_ids_classes,                 "classes_attention_mask": attention_mask_classes,                 "tasks_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `classes_input_ids`

Occurrences: 5

Context: ...   "pixel_values": pixel_values,                 "classes_input_ids": input_ids_classes,                 "classes_att...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `classes_structure`

Occurrences: 3

Context: ...e(input_ids_classes, device=torch_device)         classes_structure = torch.ones(self.batch_size, dtype=torch.long, d...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `clip_text_model`

Occurrences: 1

Context: ...sition_embeddings": 8,             "model_type": "clip_text_model",         }         backbone_config = {          ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["d_model", "encoder_attention_heads", "decoder_n...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=OmDetTurboConfig,             has_text_modality=F...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = OmDetTurboModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cos_similarity`

Occurrences: 1

Context: ...rts from zero-init queries to decoder, leading to cos_similarity = `nan`                 if hasattr(self, "zero_in...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...a tensor1, tensor2: (                     1.0 - F.cosine_similarity(tensor1.float().flatten(), tensor2.float().flatte...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cpu_outputs`

Occurrences: 4

Context: ...y-hf")          with torch.no_grad():             cpu_outputs = model(**encoding)          # 2. run model on ac...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `create_and_check_object_detection_head_model`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_object_detection_head_model(self, config, inputs_dict):         model = OmDet...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `cross_attentions`

Occurrences: 7

Context: ...    )              # cross attentions             cross_attentions = outputs.decoder_attentions[-1]             self...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...t_modality=False,             common_properties=["d_model", "encoder_attention_heads", "decoder_num_heads"]...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...   )             # decoder attentions             decoder_attentions = outputs.decoder_attentions[0]             self....

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_class_logits`

Occurrences: 11

Context: ...      self.parent.assertEqual(             result.decoder_class_logits.shape, (self.batch_size, self.num_queries, self.n...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_classes`

Occurrences: 1

Context: ...              if key in ("decoder_class_logits", "decoder_classes", "encoder_class_logits"):                     # ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_coord_logits`

Occurrences: 10

Context: ...uts_dict)          self.parent.assertEqual(result.decoder_coord_logits.shape, (self.batch_size, self.num_queries, 4))   ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_dim_feedforward`

Occurrences: 1

Context: ...den_dim=self.encoder_dim_feedforward,             decoder_dim_feedforward=self.encoder_dim_feedforward,             class_e...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_hidden_dim`

Occurrences: 1

Context: ... encoder_hidden_dim=self.hidden_size,             decoder_hidden_dim=self.hidden_size,             vision_features_cha...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...  if hasattr(self, "zero_init_hidden_state") and "decoder_hidden_states" in key:                     model_batched_output...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...ite as OmDet-Turbo does not have "input_ids" and "decoder_input_ids"         (             original_config,          ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_n_points`

Occurrences: 5

Context: ...ward=32,         num_projection_layers=1,         decoder_n_points=4,         num_feature_levels=3,     ):         s...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_num_heads`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             decoder_num_heads=self.num_attention_heads,             decoder_num...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_num_layers`

Occurrences: 1

Context: ...pply_layernorm_after_vision_backbone,             decoder_num_layers=self.num_hidden_layers,             image_size=se...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_num_points`

Occurrences: 1

Context: ...r_num_heads=self.num_attention_heads,             decoder_num_points=self.decoder_n_points,             num_feature_le...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `decoder_seq_length`

Occurrences: 2

Context: ...ength_vision = self.image_size // 32         self.decoder_seq_length = self.num_queries      def prepare_config_and_in...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `default_processor`

Occurrences: 6

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return AutoProcessor.from_pretrain...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...       }         backbone_config = {             "embed_dim": self.hidden_size,             "depths": (1, 1, ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...ces=[2] * self.num_projection_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_num...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions[-1]             self.assertEqual(len(attentions),...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_class_logits`

Occurrences: 1

Context: ...y in ("decoder_class_logits", "decoder_classes", "encoder_class_logits"):                     # check if all elements ar...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_dim_feedforward`

Occurrences: 7

Context: ...        encoder_in_channels=(16, 32, 64),         encoder_dim_feedforward=32,         num_projection_layers=1,         deco...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 1

Context: ...out_dim=self.text_projection_out_dim,             encoder_hidden_dim=self.hidden_size,             decoder_hidden_dim=...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...          ],             )      # overwrite since encoder_hidden_states are 3-dim and not 2-dim     def test_hidden_state...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_in_channels`

Occurrences: 5

Context: ...ttention_heads=2,         num_queries=20,         encoder_in_channels=(16, 32, 64),         encoder_dim_feedforward=32,...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...        num_queries=self.num_queries,             encoder_layers=self.num_hidden_layers,             encoder_proje...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_projection_indices`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             encoder_projection_indices=[2] * self.num_projection_layers,             enc...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `encoder_seq_length_vision`

Occurrences: 6

Context: ...feature_levels = num_feature_levels          self.encoder_seq_length_vision = self.image_size // 32         self.decoder_seq_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_class_logits`

Occurrences: 10

Context: ...gits.shape, expected_shape_class_logits)          expected_class_logits = torch.tensor([[[0.9427, -2.5958], [0.2105, -3.4...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_coord_logits`

Occurrences: 10

Context: ...]).to(             torch_device         )         expected_coord_logits = torch.tensor(             [[[0.2550, 0.5501, 0....

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 2

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_projection_layers + 1    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_num_layers`

Occurrences: 4

Context: ...tates = outputs.encoder_hidden_states             expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_scores`

Occurrences: 8

Context: ...get_sizes=[image.size[::-1]]         )[0]         expected_scores = torch.tensor([0.7675, 0.7196, 0.5634, 0.5524])....

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_shape_class_logits`

Occurrences: 8

Context: ...ch.Size((1, model.config.num_queries, 4))         expected_shape_class_logits = torch.Size((1, model.config.num_queries, 2))   ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_shape_coord_logits`

Occurrences: 8

Context: ...             outputs = model(**encoding)          expected_shape_coord_logits = torch.Size((1, model.config.num_queries, 4))   ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_slice_boxes`

Occurrences: 8

Context: ...0.7196, 0.5634, 0.5524]).to(torch_device)         expected_slice_boxes = torch.tensor([39.8870, 70.3522, 176.7424, 118.0...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `expected_text_labels`

Occurrences: 8

Context: ...ected_slice_boxes, rtol=1e-2, atol=1e-2)          expected_text_labels = ["remote", "cat", "remote", "cat"]         self...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ult_processor(self):         return AutoProcessor.from_pretrained("omlab/omdet-turbo-swin-tiny-hf") if is_vision_av...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `functools`

Occurrences: 1

Context: ...Turbo model."""  import copy import unittest from functools import cached_property from io import BytesIO  im...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...re,             }         )         config = self.get_config()         return config, encoding      def get_co...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...evice)             model_embed_pre_resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `get_tensor_equivalence_function`

Occurrences: 2

Context: ...issuecomment-1775317535)         """          def get_tensor_equivalence_function(batched_input):             # models operating on...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `gpu_outputs`

Occurrences: 2

Context: ...device)         with torch.no_grad():             gpu_outputs = model(**encoding)          # 3. assert equivale...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...       config_class=OmDetTurboConfig,             has_text_modality=False,             common_properties=["d_model", ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...n_out_dim=16,         class_embed_dim=16,         hidden_size=8,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `hidden_states`

Occurrences: 7

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states             expec...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...ly_layernorm_after_vision_backbone=False,         image_size=224,         text_projection_in_dim=16,         t...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `images_batched`

Occurrences: 5

Context: ...       processor = self.default_processor         images_batched = prepare_img_batched()         text_labels_batch...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `init_reference_points`

Occurrences: 2

Context: ...ize, pad_to_multiple_of=1.3)      # Overwrite as `init_reference_points` is not batch dependent and contains `inf` values...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...:         # rewrite as OmDet-Turbo does not have "input_ids" and "decoder_input_ids"         (             or...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `input_ids_classes`

Occurrences: 5

Context: ..._tasks = input_ids_tasks.to(torch_device)         input_ids_classes = torch.cat(             [ids_tensor([self.num_cl...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `input_ids_tasks`

Occurrences: 5

Context: ...nels, self.image_size, self.image_size])          input_ids_tasks = ids_tensor([self.batch_size, self.max_text_len]...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `inputs_dict`

Occurrences: 34

Context: ...nfig_and_inputs_for_common(self):         config, inputs_dict = self.prepare_config_and_inputs()         return...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...  @unittest.skip(reason="OmDet-Turbo does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...           "num_attention_heads": 2,             "intermediate_size": 16,             "max_position_embeddings": 8,  ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ctDetection,) if is_torch_available() else ()     is_encoder_decoder = True      pipeline_model_mapping = (         {"...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...uests  from transformers import OmDetTurboConfig, is_torch_available, is_vision_available from transformers.feature_ex...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...lf,         parent,         batch_size=6,         is_training=False,         num_channels=3,         max_text_l...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...mers import OmDetTurboConfig, is_torch_available, is_vision_available from transformers.feature_extraction_utils import...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...            "intermediate_size": 16,             "max_position_embeddings": 8,             "model_type": "clip_text_model",...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `max_text_len`

Occurrences: 7

Context: ...s_training=False,         num_channels=3,         max_text_len=7,         num_classes=3,         use_timm_backbo...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_batched_output`

Occurrences: 10

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_class`

Occurrences: 28

Context: ...els     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_embed`

Occurrences: 15

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_embed_pre_resize`

Occurrences: 2

Context: ...g)             model.to(torch_device)             model_embed_pre_resize = model.get_input_embeddings()             type_m...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...ecursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batched_object, ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...Tensor):                 model_batched_output = {"model_output": model_batched_output}                 model_row...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_row_output`

Occurrences: 8

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              if isins...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_tester`

Occurrences: 41

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = OmDetTurboModelTester(self)         self.config...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...       "max_position_embeddings": 8,             "model_type": "clip_text_model",         }         backbone_c...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `model_vocab_size`

Occurrences: 14

Context: ... False:                 model.eval()              model_vocab_size = config.text_config.vocab_size if hasattr(config...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `new_model_vocab_size`

Occurrences: 9

Context: ...ken_embeddings(model_vocab_size + 10)             new_model_vocab_size = (                 model.config.text_config.voca...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `no_grad`

Occurrences: 11

Context: ...alue[:single_batch_shape]              with torch.no_grad():                 model_batched_output = model(*...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...dden_size=8,         num_hidden_layers=2,         num_attention_heads=2,         num_queries=20,         encoder_in_cha...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ... batch_size=6,         is_training=False,         num_channels=3,         max_text_len=7,         num_classes=3,...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_classes`

Occurrences: 8

Context: ...  num_channels=3,         max_text_len=7,         num_classes=3,         use_timm_backbone=False,         backb...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_feature_levels`

Occurrences: 6

Context: ...ion_layers=1,         decoder_n_points=4,         num_feature_levels=3,     ):         super().__init__()         self...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...             "depths": (1, 1, 1, 1),             "num_heads": (1, 1, 1, 1),             "window_size": 7,    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...lass_embed_dim=16,         hidden_size=8,         num_hidden_layers=2,         num_attention_heads=2,         num_que...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_projection_layers`

Occurrences: 7

Context: ... 64),         encoder_dim_feedforward=32,         num_projection_layers=1,         decoder_n_points=4,         num_featur...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `num_queries`

Occurrences: 18

Context: ..._layers=2,         num_attention_heads=2,         num_queries=20,         encoder_in_channels=(16, 32, 64),    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...orch_device)         attention_mask_tasks = torch.ones_like(input_ids_tasks, device=torch_device)         att...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `original_config`

Occurrences: 3

Context: ...ds" and "decoder_input_ids"         (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...      "image_size": self.image_size,             "out_indices": (2, 3, 4),             "model_type": "swin",   ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...ass in self.all_model_classes:             config.output_hidden_states = True              model_name = model_class.__na...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `pad_to_multiple`

Occurrences: 1

Context: ...   # Check that resizing a model to a multiple of pad_to_multiple leads to a model of exactly that size            ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...el.resize_token_embeddings(model_vocab_size + 10, pad_to_multiple_of=1)             new_model_vocab_size = (          ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = True      pipeline_model_mapping = (         {"zero-shot-object-detection": OmDetT...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 6

Context: ...ounded postprocessing         results = processor.post_process_grounded_object_detection(             outputs, text_labels=[text_labels], ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...lf.decoder_seq_length = self.num_queries      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...idden_size, self.hidden_size],         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 2

Context: ...name__             if hasattr(self.model_tester, "prepare_config_and_inputs_for_model_class"):                 config, batched_input = self.m...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_img_batched`

Occurrences: 2

Context: ...(text_labels))     return text_labels, task   def prepare_img_batched():     url1 = "http://images.cocodataset.org/val2...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_text`

Occurrences: 5

Context: ...=True).raw).convert("RGB")     return image   def prepare_text():     text_labels = ["cat", "remote"]     task =...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `prepare_text_batched`

Occurrences: 2

Context: ...nvert("RGB") for url in [url1, url2, url3]]   def prepare_text_batched():     text_labels1 = ["cat", "remote"]     text_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...ch.max(torch.abs(tensor1 - tensor2))          def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `requests`

Occurrences: 3

Context: ...rt cached_property from io import BytesIO  import requests  from transformers import OmDetTurboConfig, is_to...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ...ture from transformers.testing_utils import (     require_timm,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mers.testing_utils import (     require_timm,     require_torch,     require_torch_accelerator,     require_visio...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...import (     require_timm,     require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `resize_token_embeddings`

Occurrences: 8

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `result_gpu`

Occurrences: 3

Context: ...get_sizes=[image.size[::-1]]         )[0]         result_gpu = processor.post_process_grounded_object_detectio...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `results_cpu`

Occurrences: 3

Context: ...         # verify grounded postprocessing         results_cpu = processor.post_process_grounded_object_detectio...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...(inputs_dict, config, model_class)      # removed retain_grad and grad on decoder_hidden_states, as queries don...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          for model_class in self.all_model...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...cessor(images=image, text=text_labels, task=task, return_tensors="pt").to(torch_device)          with torch.no_gra...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_object_detection_head_model(self)...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              self_attentions = outputs.encoder_attentions[-1]              sel...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...hidden_states), expected_num_layers)              seq_len = self.model_tester.encoder_seq_length_vision    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...turn_labels)          return inputs_dict      def setUp(self):         self.model_tester = OmDetTurboMode...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `single_batch_shape`

Occurrences: 2

Context: ...n batched_input_prepared.items():                 single_batch_shape = value.shape[0] // batch_size                 si...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `single_row_input`

Occurrences: 3

Context: ...h_size = self.model_tester.batch_size             single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `single_row_object`

Occurrences: 8

Context: ...r2))          def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `single_row_object_value`

Occurrences: 4

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `slice_ids`

Occurrences: 2

Context: ...(N, M) would need to index [0, 0]                 slice_ids = [slice(0, index) for index in single_row_object...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `target_dimension`

Occurrences: 3

Context: ...leads to a model of exactly that size             target_dimension = 128             model_embed = model.resize_toke...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `target_sizes`

Occurrences: 6

Context: ...(             outputs, text_labels=[text_labels], target_sizes=[image.size[::-1]]         )[0]         expected_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `task_encoder_hidden_dim`

Occurrences: 1

Context: ...forward=self.encoder_dim_feedforward,             task_encoder_hidden_dim=self.encoder_dim_feedforward,             decoder...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `tasks_attention_mask`

Occurrences: 1

Context: ...sks_input_ids": input_ids_tasks,                 "tasks_attention_mask": attention_mask_tasks,                 "classes_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `tasks_batched`

Occurrences: 2

Context: ...repare_img_batched()         text_labels_batched, tasks_batched = prepare_text_batched()         encoding = proce...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `tasks_input_ids`

Occurrences: 2

Context: ...n_mask": attention_mask_classes,                 "tasks_input_ids": input_ids_tasks,                 "tasks_attenti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... model_row_output[key], model_name, key)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...batch dependent and contains `inf` values     def test_batching_equivalence(self):         """         Tests that the model s...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._heads", "decoder_num_heads"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...re_vision,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...der_hidden_states are 3-dim and not 2-dim     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inference_object_detection_head`

Occurrences: 1

Context: ...-hf") if is_vision_available() else None      def test_inference_object_detection_head(self):         model = OmDetTurboForObjectDetecti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inference_object_detection_head_batched`

Occurrences: 1

Context: ...ts["text_labels"], expected_text_labels)      def test_inference_object_detection_head_batched(self):         torch_device = "cpu"         model...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inference_object_detection_head_equivalence_cpu_accelerator`

Occurrences: 1

Context: ...t_labels)      @require_torch_accelerator     def test_inference_object_detection_head_equivalence_cpu_accelerator(self):         processor = self.default_processor...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inference_object_detection_head_fp16`

Occurrences: 1

Context: ...ts["text_labels"], expected_text_labels)      def test_inference_object_detection_head_fp16(self):         model = OmDetTurboForObjectDetecti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inference_object_detection_head_no_task`

Occurrences: 1

Context: ...ts["text_labels"], expected_text_labels)      def test_inference_object_detection_head_no_task(self):         model = OmDetTurboForObjectDetecti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ..."OmDet-Turbo does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_resize_tokens_e...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...gingface/transformers/issues/33669"     )     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="O...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_object_detection_head_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_object_detection_head_model(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...onfig_and_inputs_for_common()         if not self.test_resize_embeddings:             self.skipTest(reason="test_resize_em...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_resize_tokens_embeddings(self):         # rewrite as OmDet-Turbo does not ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...den_states, as queries don't require grad     def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ction_utils import BatchFeature from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_backbone`

Occurrences: 2

Context: ...nfig, encoding      def get_config(self):         text_backbone = {             "hidden_size": 16,             "n...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...  }          return OmDetTurboConfig(             text_config=text_backbone,             backbone_config=backbo...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_labels`

Occurrences: 26

Context: ..."RGB")     return image   def prepare_text():     text_labels = ["cat", "remote"]     task = "Detect {}.".forma...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_labels_batched`

Occurrences: 3

Context: ...   images_batched = prepare_img_batched()         text_labels_batched, tasks_batched = prepare_text_batched()         e...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_projection_in_dim`

Occurrences: 5

Context: ...n_backbone=False,         image_size=224,         text_projection_in_dim=16,         text_projection_out_dim=16,         c...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `text_projection_out_dim`

Occurrences: 5

Context: ...e=224,         text_projection_in_dim=16,         text_projection_out_dim=16,         class_embed_dim=16,         hidden_si...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `torch`

Occurrences: 87

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import OmDetTurboForO...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `torch_device`

Occurrences: 42

Context: ...ch_accelerator,     require_vision,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...rty from io import BytesIO  import requests  from transformers import OmDetTurboConfig, is_torch_available, is_v...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `transformers.feature_extraction_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...feature_extraction_utils import BatchFeature from transformers.testing_utils import (     require_timm,     require_torch,    ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `type_model_embed_post_resize`

Occurrences: 2

Context: ...ost resizing is same as type of input             type_model_embed_post_resize = type(model_embed)             self.assertEqual(...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `type_model_embed_pre_resize`

Occurrences: 2

Context: ...resize = model.get_input_embeddings()             type_model_embed_pre_resize = type(model_embed_pre_resize)              if se...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...PyTorch OmDet-Turbo model."""  import copy import unittest from functools import cached_property from io imp...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `use_timm_backbone`

Occurrences: 5

Context: ...   max_text_len=7,         num_classes=3,         use_timm_backbone=False,         backbone=None,         apply_layer...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `vision_features_channels`

Occurrences: 1

Context: ... decoder_hidden_dim=self.hidden_size,             vision_features_channels=[self.hidden_size, self.hidden_size, self.hidden_...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...            model_vocab_size = config.text_config.vocab_size if hasattr(config, "text_config") else config.voc...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...          "num_heads": (1, 1, 1, 1),             "window_size": 7,             "image_size": self.image_size,  ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `zero`

Occurrences: 2

Context: ... = True      pipeline_model_mapping = (         {"zero-shot-object-detection": OmDetTurboForObjectDetect...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `zero_init_hidden_state`

Occurrences: 1

Context: ...ilarity = `nan`                 if hasattr(self, "zero_init_hidden_state") and "decoder_hidden_states" in key:            ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...                 model_batched_output[key], torch.zeros_like(model_batched_output[key]), atol=1e-6            ...

[View in documentation](test_modeling_omdet_turbo.py_docs.md)

