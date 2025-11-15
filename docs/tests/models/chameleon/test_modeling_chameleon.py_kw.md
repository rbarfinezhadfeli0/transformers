# Keywords: test_modeling_chameleon.py

**File**: `tests/models/chameleon/test_modeling_chameleon.py`
**Keywords extracted**: 132

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 4

Context: ...ittest  import requests  from transformers import BitsAndBytesConfig, ChameleonConfig, is_torch_available, is_vision_a...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonConfig`

Occurrences: 4

Context: ...sts  from transformers import BitsAndBytesConfig, ChameleonConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonForConditionalGeneration`

Occurrences: 8

Context: ...ort torch      from transformers import (         ChameleonForConditionalGeneration,         ChameleonModel,         ChameleonProcess...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonIntegrationTest`

Occurrences: 1

Context: ...pixel_values=pixel_values)   @require_torch class ChameleonIntegrationTest(unittest.TestCase):     @slow     @require_bitsan...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonModel`

Occurrences: 5

Context: ...       ChameleonForConditionalGeneration,         ChameleonModel,         ChameleonProcessor,     )   class Chamel...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ChameleonModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonModelTester`

Occurrences: 3

Context: ...nModel,         ChameleonProcessor,     )   class ChameleonModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonProcessor`

Occurrences: 4

Context: ...tionalGeneration,         ChameleonModel,         ChameleonProcessor,     )   class ChameleonModelTester:     def __in...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonVision2SeqModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ChameleonVision2SeqModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ChameleonVision2SeqModelTester`

Occurrences: 2

Context: ..._batching_equivalence(self):         pass   class ChameleonVision2SeqModelTester(ChameleonModelTester):     def __init__(self, par...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ... 3,             "base_channels": 32,  # we have a GroupNorm of 32 groups, so can't do less             "chann...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `Image`

Occurrences: 6

Context: ...n   if is_vision_available():     from PIL import Image  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch chameleon model."""  import copy import unittest ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (ChameleonModel, Chamel...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...ssor,     )   class ChameleonModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (ChameleonModel, ChameleonForConditionalGenerat...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `base_channels`

Occurrences: 1

Context: ...d_dim,             "in_channels": 3,             "base_channels": 32,  # we have a GroupNorm of 32 groups, so can...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...ens=40, do_sample=False)         text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=35,         is_training=Fa...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `channel_multiplier`

Occurrences: 1

Context: ...pNorm of 32 groups, so can't do less             "channel_multiplier": self.vq_channel_multiplier,         }      def ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=ChameleonConfig, hidden_size=37)      def test_co...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ..._tester = ChameleonModelTester(self)         self.config_tester = ConfigTester(self, config_class=ChameleonConfig...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...": self.vq_channel_multiplier,         }      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # the below tests mo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...ion_config=BitsAndBytesConfig(load_in_4bit=True), device_map="auto"         )         processor = ChameleonPro...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...ids = model.generate(**inputs, max_new_tokens=40, do_sample=False)         text = processor.batch_decode(gene...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...et_vq_config(self):         return {             "embed_dim": self.vq_embed_dim,             "num_embeddings"...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...        model = ChameleonForConditionalGeneration.from_pretrained(             "facebook/chameleon-7b", quantizatio...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...ECTED_TEXT_COMPLETIONS.get_expectation()          generated_ids = model.generate(**inputs, max_new_tokens=40, do_...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...ECTED_TEXT_COMPLETION = EXPECTED_TEXT_COMPLETIONS.get_expectation()          generated_ids = model.generate(**input...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `get_vq_config`

Occurrences: 2

Context: ...in vocab_map.items()},             vq_config=self.get_vq_config(),         )      def get_vq_config(self):       ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ue_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... vocab_size=99,         image_token_id=4,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...        self.image_size = image_size         self.image_seq_length = 25      def prepare_config_and_inputs(self):   ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...eleonModelTester):     def __init__(self, parent, image_size=10, **kwargs):         super().__init__(parent, *...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...  use_labels=True,         vocab_size=99,         image_token_id=4,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `image_token_infix`

Occurrences: 2

Context: ...s         for i in range(start, end):             image_token_infix = "".join(chr(ord("A") + int(c)) for c in str(i))...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...latent_channels": self.vq_embed_dim,             "in_channels": 3,             "base_channels": 32,  # we have ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...n_heads=2,         num_key_value_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...rmers import BitsAndBytesConfig, ChameleonConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...    batch_size=13,         seq_length=35,         is_training=False,         use_input_mask=True,         use_l...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...BytesConfig, ChameleonConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `latent_channels`

Occurrences: 1

Context: ...num_embeddings": self.vq_num_embeds,             "latent_channels": self.vq_embed_dim,             "in_channels": 3...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=40, do_sample=False)         text = processor.bat...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ... else {}     )      def setUp(self):         self.model_tester = ChameleonModelTester(self)         self.config_...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         vq_num_embeds=...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...     "embed_dim": self.vq_embed_dim,             "num_embeddings": self.vq_num_embeds,             "latent_channel...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...image_token_id=4,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         num_key_value_heads=2,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          sequence_la...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         vq_num_embeds=5,         vq_embed_dim=...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": C...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...ds.ne(self.pad_token_id).to(torch_device)         pixel_values = floats_tensor([self.batch_size, 3, self.image_s...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...g_token_start_id = vq_img_token_start_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ..._pretrained(             "facebook/chameleon-7b", quantization_config=BitsAndBytesConfig(load_in_4bit=True), device_map...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `requests`

Occurrences: 6

Context: ...on model."""  import copy import unittest  import requests  from transformers import BitsAndBytesConfig, Cha...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `require_bitsandbytes`

Occurrences: 4

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_read_token,     require_torch,     s...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `require_read_token`

Occurrences: 4

Context: ...(     Expectations,     require_bitsandbytes,     require_read_token,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...require_bitsandbytes,     require_read_token,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(model.device, torch.float16)          # ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=35,         is_training=False,         use_input_...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = ChameleonModel...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...     text = processor.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...eleon forces some token ids to be -inf!")     def test_batching_equivalence(self):         pass   class ChameleonVision2SeqMo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...g_class=ChameleonConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...it uses `self.linear.weight` in forward")     def test_cpu_offload(self):         pass      @unittest.skip("Chameleo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...it uses `self.linear.weight` in forward")     def test_disk_offload_bin(self):         pass      @unittest.skip("Chameleo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...it uses `self.linear.weight` in forward")     def test_disk_offload_safetensors(self):         pass      @unittest.skip("Chameleo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Chameleo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Chameleo...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...ee_with_position_ids(self):         pass      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_model_7b`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_7b(self):         model = ChameleonForConditionalGen...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_model_7b_batched`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_7b_batched(self):         model = ChameleonForConditionalGen...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_model_7b_multi_image`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_model_7b_multi_image(self):         model = ChameleonForConditionalGen...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_availab...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      def test_mismatching_num...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ..._device))          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `torch`

Occurrences: 8

Context: ...import Image  if is_torch_available():     import torch      from transformers import (         Chameleon...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...uire_read_token,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mport copy import unittest  import requests  from transformers import BitsAndBytesConfig, ChameleonConfig, is_to...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...e PyTorch chameleon model."""  import copy import unittest  import requests  from transformers import BitsAn...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...seq_length=35,         is_training=False,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ining=False,         use_input_mask=True,         use_labels=True,         vocab_size=99,         image_token_...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vocab_map`

Occurrences: 4

Context: ...ll need "vq_num_embeds" amount of tokens          vocab_map = {i: chr(i) for i in range(self.vocab_size)}    ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         image_token_id=4,         hidden_size...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vocabulary_map`

Occurrences: 1

Context: ...      pad_token_id=self.pad_token_id,             vocabulary_map={v: k for k, v in vocab_map.items()},            ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vq_channel_multiplier`

Occurrences: 4

Context: ... vq_num_embeds=5,         vq_embed_dim=5,         vq_channel_multiplier=[1, 2],         vq_img_token_start_id=10,  # has ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...{v: k for k, v in vocab_map.items()},             vq_config=self.get_vq_config(),         )      def get_vq_c...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vq_embed_dim`

Occurrences: 5

Context: ... pad_token_id=0,         vq_num_embeds=5,         vq_embed_dim=5,         vq_channel_multiplier=[1, 2],         ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vq_img_token_start_id`

Occurrences: 5

Context: ...=5,         vq_channel_multiplier=[1, 2],         vq_img_token_start_id=10,  # has to be less than vocab size when added ...

[View in documentation](test_modeling_chameleon.py_docs.md)

### `vq_num_embeds`

Occurrences: 7

Context: ...   num_choices=4,         pad_token_id=0,         vq_num_embeds=5,         vq_embed_dim=5,         vq_channel_mul...

[View in documentation](test_modeling_chameleon.py_docs.md)

