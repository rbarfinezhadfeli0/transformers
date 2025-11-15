# Keywords: test_modeling_vipllava.py

**File**: `tests/models/vipllava/test_modeling_vipllava.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ort parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     VipLlavaConfig,     ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     VipLlavaConfig,     VipLlavaForConditionalGe...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ch  if is_vision_available():     from PIL import Image   # Copied from transformers.tests.models.llava.t...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `LlavaForConditionalGenerationModelTest`

Occurrences: 2

Context: ...ansformers.tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest with Llava->VipLlava class VipLlavaForConditional...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VipLlava model."""  import copy import unittest  ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `VipLlavaForCondit...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlava`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch VipLlava model."""  import copy import unittest  import re...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaConfig`

Occurrences: 3

Context: ... (     AutoProcessor,     BitsAndBytesConfig,     VipLlavaConfig,     VipLlavaForConditionalGeneration,     VipLla...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaForConditionalGeneration`

Occurrences: 5

Context: ...,     BitsAndBytesConfig,     VipLlavaConfig,     VipLlavaForConditionalGeneration,     VipLlavaModel,     is_torch_available,     i...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class VipLlavaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...nalGenerationModelTest with Llava->VipLlava class VipLlavaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaModel`

Occurrences: 2

Context: ...Config,     VipLlavaForConditionalGeneration,     VipLlavaModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `VipLlavaVisionText2TextModelTester`

Occurrences: 2

Context: ...onText2TextModelTester with Llava->VipLlava class VipLlavaVisionText2TextModelTester:     # Ignore copy     def __init__(         self...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...onText2TextModelTester:     # Ignore copy     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ... `VipLlavaForConditionalGeneration`.     """      all_model_classes = (         (             VipLlavaModel,         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(1).to(torch_device)          input...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...aining=True,         vision_config={             "batch_size": 12,             "image_size": 8,             "p...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ... VipLlavaVisionText2TextModelTester(self)         common_properties = ["image_token_index", "vision_feature_layers", ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=VipLlavaConfig, has_text_modality=False, common_p...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...feature_layers", "image_seq_length"]         self.config_tester = ConfigTester(             self, config_class=Vi...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...= seq_length + self.num_image_tokens         self.encoder_seq_length = self.seq_length      def get_config(self):     ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("llava-hf/vip-llava-7b-hf")      def tearDown(sel...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...elf.encoder_seq_length = self.seq_length      def get_config(self):         return VipLlavaConfig(            ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...r(             self, config_class=VipLlavaConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch  if i...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...re_layers=self.vision_feature_layers,             image_seq_length=self.num_image_tokens,         )      def prepare...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...nfig={             "batch_size": 12,             "image_size": 8,             "patch_size": 2,             "nu...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..._image_tokens] = config.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...aForConditionalGeneration,     VipLlavaModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...n,     VipLlavaModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...at16)          outputs = model.generate(**inputs, max_new_tokens=10)          EXPECTED_OUTPUT = "USER:  \nCan you ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... test_small_model_integration_test(self):         model_id = "llava-hf/vip-llava-7b-hf"          model = Vip...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = VipLlavaVisionText2TextModelTester(self)       ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `model_type`

Occurrences: 1

Context: ..., 0, 1, 1, 0],         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ze": 8,             "patch_size": 2,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...n_feature_layers = vision_feature_layers          num_feature_layers = 1 if isinstance(vision_feature_layers, int) els...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...ls = 3         self.image_size = 336         self.num_image_tokens = (self.vision_config["image_size"] // self.visio...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...import copy import unittest  import requests from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...e": 12,             "image_size": 8,             "patch_size": 2,             "num_channels": 3,             "...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": VipLlavaForConditionalGe...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._length=self.num_image_tokens,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...Generation.from_pretrained(             model_id, quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...va model."""  import copy import unittest  import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...port (     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...TANT:"          inputs = processor(prompt, image, return_tensors="pt").to(torch_device, torch.float16)          ou...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # Copied from tests.models.llava.test_mode...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_layers=[0, 0, 1, 1, 0],...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...beddings = True     _is_composite = True      def setUp(self):         self.model_tester = VipLlavaVision...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    self.assertEqual(processor.decode(outputs[0], skip_special_tokens=True), EXPECTED_OUTPUT) ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...m_pretrained("llava-hf/vip-llava-7b-hf")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class VipLla...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 2

Context: ...ling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_modeling_llava`

Occurrences: 3

Context: ...e   # Copied from transformers.tests.models.llava.test_modeling_llava.LlavaVisionText2TextModelTester with Llava->VipLl...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...lGeneration} if is_torch_available() else {}      test_resize_embeddings = True     _is_composite = True      def setUp(se...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         model_id = "llava-hf/vip-llava-7b-...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layers):         """        ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...nfig_tester.run_common_tests()      # Copied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...   vision_feature_layers=[0, 0, 1, 1, 0],         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `torch`

Occurrences: 4

Context: ... ids_tensor   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...sts from parameterized import parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `transformers.tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from transformers.tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest with Llava->VipLlava class VipLlavaForConditional...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `transformers.tests.models.llava.test_modeling_llava.LlavaVisionText2TextModelTester`

Occurrences: 1

Context: ...able():     from PIL import Image   # Copied from transformers.tests.models.llava.test_modeling_llava.LlavaVisionText2TextModelTester with Llava->VipLlava class VipLlavaVisionText2Tex...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...he PyTorch VipLlava model."""  import copy import unittest  import requests from parameterized import parame...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...: 1,         },         is_training=True,         vision_config={             "batch_size": 12,             "imag...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...E: vipllava uses vision_feature_layers instead of vision_feature_layer as the         # config key. The reason is that o...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `vision_feature_layers`

Occurrences: 12

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_layers=[0, 0, 1, 1, 0],         text_config={           ...

[View in documentation](test_modeling_vipllava.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_vipllava.py_docs.md)

