# Keywords: test_modeling_video_llava.py

**File**: `tests/models/video_llava/test_modeling_video_llava.py`
**Keywords extracted**: 160

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 5

Context: ...ort parameterized  from transformers import (     BitsAndBytesConfig,     VideoLlavaConfig,     VideoLlavaForCondition...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ClipModelTester`

Occurrences: 1

Context: ... to as it is a CLIP model and can be tested from `ClipModelTester` class                 if key == "video_hidden_st...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ch  if is_vision_available():     from PIL import Image   class VideoLlavaVisionText2TextModelTester:    ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `LanguageBind`

Occurrences: 7

Context: ....processor = VideoLlavaProcessor.from_pretrained("LanguageBind/Video-LLaVA-7B-hf")      def tearDown(self):     ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch VideoLlava model."""  import copy import unittest...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `VideoLlavaForCond...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...s_images"][:1]             with self.assertRaises(ValueError):                 _ = model(**curr_inputs)      d...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlava`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch VideoLlava model."""  import copy import unittest  import nu...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaConfig`

Occurrences: 3

Context: ...transformers import (     BitsAndBytesConfig,     VideoLlavaConfig,     VideoLlavaForConditionalGeneration,     Vide...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaForConditionalGeneration`

Occurrences: 7

Context: ...    BitsAndBytesConfig,     VideoLlavaConfig,     VideoLlavaForConditionalGeneration,     VideoLlavaModel,     VideoLlavaProcessor,   ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...       model(**input_dict)   @require_torch class VideoLlavaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VideoLlavaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaModel`

Occurrences: 2

Context: ...nfig,     VideoLlavaForConditionalGeneration,     VideoLlavaModel,     VideoLlavaProcessor,     is_torch_available,...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaProcessor`

Occurrences: 4

Context: ...orConditionalGeneration,     VideoLlavaModel,     VideoLlavaProcessor,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `VideoLlavaVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class VideoLlavaVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ass VideoLlavaVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...VideoLlavaForConditionalGeneration`.     """      all_model_classes = (         (             VideoLlavaModel,       ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(1).to(torch_device)          input...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 204...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...  "model_type": "clip_vision_model",             "batch_size": 12,             "image_size": 8,             "p...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batched_input`

Occurrences: 2

Context: ...            ),                 )          config, batched_input = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batched_input_prepared`

Occurrences: 3

Context: ...    model_name = model_class.__name__             batched_input_prepared = self._prepare_for_class(batched_input, model_cl...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batched_object`

Occurrences: 7

Context: ...ng_equivalence(self):         def recursive_check(batched_object, single_row_object, model_name, key):            ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batched_object_value`

Occurrences: 2

Context: ...tched_object, (list, tuple)):                 for batched_object_value, single_row_object_value in zip(batched_object, s...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `batched_row`

Occurrences: 5

Context: ...         return             else:                 batched_row = batched_object[:1]                 self.assertF...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `clip_vision_model`

Occurrences: 1

Context: ...       vision_config={             "model_type": "clip_vision_model",             "batch_size": 12,             "imag...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...ideoLlavaVisionText2TextModelTester(self)         common_properties = ["image_token_index", "video_token_index", "vis...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=VideoLlavaConfig, has_text_modality=False, common...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._feature_layer", "image_seq_length"]         self.config_tester = ConfigTester(             self, config_class=Vi...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)             _ = model...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `curr_inputs`

Occurrences: 15

Context: ...odel_class in self.all_model_classes:             curr_inputs = copy.deepcopy(inputs)             model = model...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ..._IDS))          output = model.generate(**inputs, do_sample=False, max_new_tokens=20)         EXPECTED_DECODE...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...lf):         self.processor = VideoLlavaProcessor.from_pretrained("LanguageBind/Video-LLaVA-7B-hf")      def tearDo...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...num_image_tokens + self.num_video_tokens      def get_config(self):         return VideoLlavaConfig(          ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...             self, config_class=VideoLlavaConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `hf_hub_download`

Occurrences: 6

Context: ...as np import requests from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...unittest  import numpy as np import requests from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch  if i...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         video_...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...ture_layer=self.vision_feature_layer,             image_seq_length=self.num_image_tokens,             video_seq_leng...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...odel",             "batch_size": 12,             "image_size": 8,             "patch_size": 6,             "nu...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         video_token_index=1,         projector...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ..., pixel_values_videos = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `inputs`

Occurrences: 19

Context: ... to prepare images/mask correctly to get pad-free inputs. Can be tested as part of LLM test"     )     def...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..._image_tokens] = config.video_token_index         inputs_dict = {             "pixel_values_videos": pixel_valu...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...    VideoLlavaModel,     VideoLlavaProcessor,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...lama",             "seq_length": 13,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... VideoLlavaProcessor,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...utput = model.generate(**inputs, do_sample=False, max_new_tokens=20)         EXPECTED_DECODED_TEXT = "USER: \nWhy ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 2048,  # we need it high because videos are 8 f...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_batched_output`

Occurrences: 3

Context: ...            with torch.no_grad():                 model_batched_output = model(**batched_input_prepared)                ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_class`

Occurrences: 14

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             curr_input...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...ecursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batched_object, ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_row_output`

Occurrences: 2

Context: ...= model(**batched_input_prepared)                 model_row_output = model(**single_row_input)              for key ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...mposite = True      def setUp(self):         self.model_tester = VideoLlavaVisionText2TextModelTester(self)     ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...ture_layer=-1,         text_config={             "model_type": "llama",             "seq_length": 13,         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... the forward does not fail             with torch.no_grad():                 _ = model(**curr_inputs)      ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `non_video_inputs`

Occurrences: 2

Context: ...29901], device=torch_device)  # fmt: skip         non_video_inputs = inputs["input_ids"][inputs["input_ids"] != 3200...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ze": 8,             "patch_size": 6,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 3,         },   ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ion_feature_layer = vision_feature_layer          num_feature_layers = 1 if isinstance(vision_feature_layer, int) else...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ..._hidden_act="gelu",         seq_length=3,         num_frames=2,         vision_feature_select_strategy="defaul...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_image_tokens`

Occurrences: 10

Context: ...s = 3         self.image_size = 224          self.num_image_tokens = (vision_config["image_size"] // vision_config["...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `num_video_tokens`

Occurrences: 5

Context: ...// vision_config["patch_size"]) ** 2         self.num_video_tokens = (self.num_image_tokens + 1) * self.num_frames  ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...va model."""  import copy import unittest  import numpy as np import requests from huggingface_hub import...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...ass in self.all_model_classes:             config.output_hidden_states = True              model_name = model_class.__na...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 3,         },         is_training=True,        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...d/Video-LLaVA-7B-hf")         processor.tokenizer.padding_side = "left"          prompts = [             "USER: ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...e": 12,             "image_size": 8,             "patch_size": 6,             "num_channels": 3,             "...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ds = curr_input_dict["input_ids"][:1]             pixel_values = curr_input_dict["pixel_values_images"][:1]     ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `pixel_values_images`

Occurrences: 13

Context: ...g["image_size"],             ]         )          pixel_values_images = floats_tensor(             [                 se...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `pixel_values_videos`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         pixel_values_videos = floats_tensor(             [                 se...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._length=self.num_video_tokens,         )      def prepare_config_and_inputs(self):         pixel_values_videos = floats_tenso...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...pixel_values_images, pixel_values_videos      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ...ken_index=0,         video_token_index=1,         projector_hidden_act="gelu",         seq_length=3,         num_frames=...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...ed(             "LanguageBind/Video-LLaVA-7B-hf", quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `recursive_check`

Occurrences: 3

Context: ... def test_batching_equivalence(self):         def recursive_check(batched_object, single_row_object, model_name, ke...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...        video_file = hf_hub_download(             repo_id="raushan-testing-hf/videos-test", filename="video...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `repo_type`

Occurrences: 5

Context: ...sting-hf/videos-test", filename="video_demo.npy", repo_type="dataset"         )         video_file = np.load(...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `requests`

Occurrences: 2

Context: ...t copy import unittest  import numpy as np import requests from huggingface_hub import hf_hub_download from ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `require_bitsandbytes`

Occurrences: 5

Context: ...nsformers.testing_utils import (     cleanup,     require_bitsandbytes,     require_torch,     run_test_using_subprocess...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...port (     cleanup,     require_bitsandbytes,     require_torch,     run_test_using_subprocess,     slow,     tor...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... = self.processor(text=prompt, videos=video_file, return_tensors="pt").to(torch_device)          EXPECTED_INPUT_ID...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(         reason="This archi...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     run_test_using_subprocess,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...x=1,         projector_hidden_act="gelu",         seq_length=3,         num_frames=2,         vision_feature_s...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...beddings = True     _is_composite = True      def setUp(self):         self.model_tester = VideoLlavaVisi...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `single_row_input`

Occurrences: 3

Context: ...lass(config).to(torch_device).eval()              single_row_input = {}             for key, value in batched_input_...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `single_row_object`

Occurrences: 6

Context: ...elf):         def recursive_check(batched_object, single_row_object, model_name, key):             if isinstance(batc...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `single_row_object_value`

Occurrences: 2

Context: ...uple)):                 for batched_object_value, single_row_object_value in zip(batched_object, single_row_object):       ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...rained("LanguageBind/Video-LLaVA-7B-hf")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...one             _ = model(**curr_inputs)      def test_batching_equivalence(self):         def recursive_check(batched_object...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @run_test_using_subproce...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_image_only_input`

Occurrences: 1

Context: ...one             _ = model(**curr_inputs)      def test_image_only_input(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ... model_row_output[key], model_name, key)      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_mixed_input`

Occurrences: 1

Context: ...     pass      @run_test_using_subprocess     def test_mixed_input(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else ()     )      test_resize_embeddings = True     _is_composite = True      def setUp(se...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_small_model_integration_test_llama`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_llama(self):         model = VideoLlavaForConditionalGe...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_small_model_integration_test_llama_batched`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_llama_batched(self):         model = VideoLlavaForConditionalGe...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_small_model_integration_test_mixed_inputs`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_mixed_inputs(self):         model = VideoLlavaForConditionalGe...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_video_only_input`

Occurrences: 1

Context: ...                _ = model(**curr_inputs)      def test_video_only_input(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layer):         """         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...efault",         vision_feature_layer=-1,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `torch`

Occurrences: 17

Context: ... ids_tensor   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...rch,     run_test_using_subprocess,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...oad from parameterized import parameterized  from transformers import (     BitsAndBytesConfig,     VideoLlavaCo...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...s             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... it high because videos are 8 frames             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `unittest`

Occurrences: 7

Context: ... PyTorch VideoLlava model."""  import copy import unittest  import numpy as np import requests from huggingf...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ...13,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `video_demo`

Occurrences: 4

Context: ...po_id="raushan-testing-hf/videos-test", filename="video_demo.npy", repo_type="dataset"         )         video...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `video_file`

Occurrences: 12

Context: ...eo>\nWhy is this video funny? ASSISTANT:"         video_file = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `video_hidden_states`

Occurrences: 1

Context: ...ClipModelTester` class                 if key == "video_hidden_states":                     continue                 re...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `video_seq_length`

Occurrences: 1

Context: ...age_seq_length=self.num_image_tokens,             video_seq_length=self.num_video_tokens,         )      def prepare...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `video_token_index`

Occurrences: 8

Context: ..._index=-100,         image_token_index=0,         video_token_index=1,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...: 3,         },         is_training=True,         vision_config={             "model_type": "clip_vision_model", ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `vision_feature_layer`

Occurrences: 11

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         text_config={             "model_type...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ...      seq_length=3,         num_frames=2,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_video_llava.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_video_llava.py_docs.md)

