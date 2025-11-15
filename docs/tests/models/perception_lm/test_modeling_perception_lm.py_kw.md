# Keywords: test_modeling_perception_lm.py

**File**: `tests/models/perception_lm/test_modeling_perception_lm.py`
**Keywords extracted**: 158

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...t hf_hub_download  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     PerceptionLMConfig, ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 4

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     PerceptionLMConfig,     PerceptionLMForCondi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `PerceptionLMForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...uire_bitsandbytes @slow @require_read_token class PerceptionLMForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `PerceptionLMForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PerceptionLMForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `PerceptionLMVisionText2TextModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class PerceptionLMVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PerceptionLM model."""  import unittest  from hug...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `PerceptionLMForCo...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `TimmWrapperModel`

Occurrences: 1

Context: ...self):         pass      @unittest.skip("ViT PE / TimmWrapperModel cannot be tested with meta device")     def test_...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**input_dict)        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...s PerceptionLMVisionText2TextModelTester:     def __init__(         self,         parent,         image_toke...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...rsation1],             num_frames=32,             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ...rceptionLMForConditionalGeneration`.     """      all_model_classes = (         (             PerceptionLMModel,     ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...r="./"         )          inputs = self.processor.apply_chat_template(             [self.conversation1],             nu...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ts_embeds, **inputs)[0]             torch.testing.assert_close(out_embeds, out_ids)      def test_mismatching_nu...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...t configuration:     ## from_pretrained(model_id, attn_implementation={"text_config": "flash_attention_2", "vision_conf...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...          self.assertEqual(             processor.batch_decode(generate_ids_without_inputs, skip_special_tokens=...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...rd_embeddings = tie_word_embeddings          self.batch_size = 3         self.num_tiles = 1         self.num_f...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `cache_dir`

Occurrences: 1

Context: ...ion_config=BitsAndBytesConfig(load_in_4bit=True), cache_dir="./"         )          inputs = self.processor.a...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...ceptionLMVisionText2TextModelTester(self)         common_properties = [             "image_token_id",             "vi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=PerceptionLMConfig,             has_text_modality...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...         "video_token_id",         ]         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...36",             "model_args": {                 "embed_dim": 64,                 "img_size": (14, 14),      ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...= seq_length + self.num_image_tokens         self.encoder_seq_length = self.seq_length      def get_config(self):     ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ... tests below     ## correct configuration:     ## from_pretrained(model_id, attn_implementation={"text_config": "fl...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ..._side="left",         ).to(torch_device)          generate_ids = model.generate(**inputs, max_new_tokens=18)    ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `generate_ids_without_inputs`

Occurrences: 4

Context: ...put_length = inputs["input_ids"].shape[1]         generate_ids_without_inputs = generate_ids[:, input_length:]          EXPECTE...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...elf.encoder_seq_length = self.seq_length      def get_config(self):         return PerceptionLMConfig(        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...s["pixel_values_videos"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `global_pool`

Occurrences: 1

Context: ...14),                 "depth": 2,                 "global_pool": "",                 "use_post_transformer_norm"...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...     config_class=PerceptionLMConfig,             has_text_modality=False,             common_properties=common_prope...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ..."""  import unittest  from huggingface_hub import hf_hub_download  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rch PerceptionLM model."""  import unittest  from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `image_file`

Occurrences: 2

Context: ...sor.from_pretrained(TEST_MODEL_PATH)         self.image_file = hf_hub_download(             repo_id="shumingh/...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...es = 1         self.num_channels = 3         self.image_size = self.vision_config["model_args"]["img_size"][0]...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...f __init__(         self,         parent,         image_token_id=0,         video_token_id=2,         seq_length=7...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `img_size`

Occurrences: 8

Context: ...                "embed_dim": 64,                 "img_size": (14, 14),                 "depth": 2,          ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `init_values`

Occurrences: 1

Context: ...e_post_transformer_norm": False,                 "init_values": 0.1,                 "ref_feat_shape": (1, 1), ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `input_dict`

Occurrences: 7

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...videos = self.prepare_config_and_inputs()         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `input_length`

Occurrences: 4

Context: ...del.generate(**inputs, max_new_tokens=18)         input_length = inputs["input_ids"].shape[1]         generate_i...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...um_image_tokens] = config.video_token_id          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `inputs_embeds`

Occurrences: 9

Context: ...config_tester.run_common_tests()      # overwrite inputs_embeds tests because we need to delete "pixel values" fo...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `is_torch_available`

Occurrences: 7

Context: ...ConditionalGeneration,     PerceptionLMModel,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...erceptionLMForConditionalGeneration does not have language_model, vision_tower, multi_modal_projector."     )     ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...          generate_ids = model.generate(**inputs, max_new_tokens=18)         input_length = inputs["input_ids"].sh...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `model_args`

Occurrences: 8

Context: ...e": "vit_pe_core_large_patch14_336",             "model_args": {                 "embed_dim": 64,             ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `model_id`

Occurrences: 2

Context: ... ## correct configuration:     ## from_pretrained(model_id, attn_implementation={"text_config": "flash_atten...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...mposite = True      def setUp(self):         self.model_tester = PerceptionLMVisionText2TextModelTester(self)   ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...oling_ratio=1,         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...ation does not have language_model, vision_tower, multi_modal_projector."     )     def test_sdpa_can_dispatch_composite_...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)      # overwri...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...iles = 1         self.num_frames = 1         self.num_channels = 3         self.image_size = self.vision_config[...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ..._size = 3         self.num_tiles = 1         self.num_frames = 1         self.num_channels = 3         self.im...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ..._config["model_args"]["img_size"][0]         self.num_image_tokens = (self.vision_config["model_args"]["img_size"][0...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_tiles`

Occurrences: 2

Context: ...eddings          self.batch_size = 3         self.num_tiles = 1         self.num_frames = 1         self.num_...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `num_video_tokens`

Occurrences: 2

Context: ...el_args"]["img_size"][0] // 14) ** 2         self.num_video_tokens = (self.vision_config["model_args"]["img_size"][0...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...input_ids=input_ids, **inputs)[0]                 out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...            with torch.no_grad():                 out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...f):         pass      @unittest.skip("Cannot set `output_attentions` for timm models.")     def test_attention_output...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...nsors="pt",             padding=True,             padding_side="left",         ).to(torch_device)          gener...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `perception_lm_test_images`

Occurrences: 1

Context: ... = hf_hub_download(             repo_id="shumingh/perception_lm_test_images",             filename="14496_0.PNG",            ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `perception_lm_test_videos`

Occurrences: 1

Context: ... = hf_hub_download(             repo_id="shumingh/perception_lm_test_videos",             filename="GUWR5TyiY-M_000012_000022...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `pixel_values`

Occurrences: 22

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `pixel_values_videos`

Occurrences: 7

Context: ...]["img_size"][1],             ]         )         pixel_values_videos = floats_tensor(             [                 se...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ings=self.tie_word_embeddings,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...onfig, pixel_values, pixel_values_videos      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_values...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `projector_pooling_ratio`

Occurrences: 1

Context: ...ngth=7,         tie_word_embeddings=True,         projector_pooling_ratio=1,         text_config={             "model_type"...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...ion.from_pretrained(             TEST_MODEL_PATH, quantization_config=BitsAndBytesConfig(load_in_4bit=True), cache_dir=...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `ref_feat_shape`

Occurrences: 1

Context: ...             "init_values": 0.1,                 "ref_feat_shape": (1, 1),             },         },     ):       ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...   self.image_file = hf_hub_download(             repo_id="shumingh/perception_lm_test_images",            ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...,             filename="14496_0.PNG",             repo_type="dataset",         )         self.video_file = hf...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_bitsandbytes,     require_read_token,     require_torch,     s...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...port (     cleanup,     require_bitsandbytes,     require_read_token,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_read_token,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...ompt=True,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...e=True,             return_dict=True,             return_tensors="pt",             padding=True,             paddi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # overwrite inputs_embeds tests because we...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...age_token_id=0,         video_token_id=2,         seq_length=7,         tie_word_embeddings=True,         proj...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... else ()     )      _is_composite = True      def setUp(self):         self.model_tester = PerceptionLMVi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ....processor.decode(generate_ids_without_inputs[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...              ],             }         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_attention_outputs(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_can_be_initialized_on_meta`

Occurrences: 1

Context: ...Model cannot be tested with meta device")     def test_can_be_initialized_on_meta(self):         pass      @unittest.skip("Specifyi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_can_init_all_missing_weights`

Occurrences: 1

Context: ...t be fully constructed in _init_weights")     def test_can_init_all_missing_weights(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._properties=common_properties,         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_eager_matches_fa2_generate`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_fa2_generate(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_eager_matches_sdpa_generate_with_dynamic_cache`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_eager_matches_sdpa_generate_with_dynamic_cache(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("ViT PE /...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attn_2_can_dispatch_composite_models`

Occurrences: 1

Context: ...n global attention implementation."     )     def test_flash_attn_2_can_dispatch_composite_models(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_fp32_ln(self):         pass      @unittest.skip("Flash at...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_from_config(self):         pass      @unittest.skip("SDPA tes...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_inference_equivalence(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...configure vision/timm model to 'eager'.")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip("SDPA tes...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_generate_compilation_all_outputs(self):         pass   TEST_MODEL_PATH = "facebook...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_generate_from_inputs_embeds_0_greedy`

Occurrences: 1

Context: ...lues are not supported for PerceptionLM")     def test_generate_from_inputs_embeds_0_greedy(self):         pass      @unittest.skip("Specifyi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_generate_from_inputs_embeds_1_beam_search`

Occurrences: 1

Context: ...lues are not supported for PerceptionLM")     def test_generate_from_inputs_embeds_1_beam_search(self):         pass      @unittest.skip("Specifyi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ...lues are not supported for PerceptionLM")     def test_generate_from_inputs_embeds_with_static_cache(self):         pass      ## Skip flash attention ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_generation_no_images`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_generation_no_images(self):         # model_id = "facebook/Perception-...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...e need to delete "pixel values" for LVLMs     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...models require pixel_values to be present     def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...esting.assert_close(out_embeds, out_ids)      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...et `output_attentions` for timm models.")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...sion_tower, multi_modal_projector."     )     def test_sdpa_can_dispatch_composite_models(self):         pass      @unittest.skip("Cannot s...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(self):         model = PerceptionLMForConditional...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_small_model_integration_test_batched`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batched(self):         model = PerceptionLMForConditional...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...ds=input_ids, pixel_values=pixel_values)      def test_training(self):         self.all_model_classes = (Percepti...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ... else ()         super().test_training()      def test_training_gradient_checkpointing(self):         self.all_model_classes = (Percepti...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...).test_training_gradient_checkpointing()      def test_training_gradient_checkpointing_use_reentrant(self):         self.all_model_classes = (Percepti...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...g_gradient_checkpointing_use_reentrant()      def test_training_gradient_checkpointing_use_reentrant_false(self):         self.all_model_classes = (Percepti...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...=True,         projector_pooling_ratio=1,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...  video_token_id=2,         seq_length=7,         tie_word_embeddings=True,         projector_pooling_ratio=1,         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `torch`

Occurrences: 8

Context: ... ids_tensor   if is_torch_available():     import torch   class PerceptionLMVisionText2TextModelTester:  ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...uire_read_token,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...PerceptionLMModel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `unittest`

Occurrences: 21

Context: ...te for the PyTorch PerceptionLM model."""  import unittest  from huggingface_hub import hf_hub_download  fro...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `use_post_transformer_norm`

Occurrences: 1

Context: ...              "global_pool": "",                 "use_post_transformer_norm": False,                 "init_values": 0.1,     ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `video_file`

Occurrences: 2

Context: ...      repo_type="dataset",         )         self.video_file = hf_hub_download(             repo_id="shumingh/...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `video_token_id`

Occurrences: 8

Context: ...        parent,         image_token_id=0,         video_token_id=2,         seq_length=7,         tie_word_embeddi...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...: 1,         },         is_training=True,         vision_config={             "architecture": "vit_pe_core_large_...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...nditionalGeneration does not have language_model, vision_tower, multi_modal_projector."     )     def test_sdpa_...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `vision_use_cls_token`

Occurrences: 1

Context: ...    vision_config=self.vision_config,             vision_use_cls_token=True,             image_token_id=self.image_token...

[View in documentation](test_modeling_perception_lm.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_perception_lm.py_docs.md)

