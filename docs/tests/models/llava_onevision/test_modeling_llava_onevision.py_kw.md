# Keywords: test_modeling_llava_onevision.py

**File**: `tests/models/llava_onevision/test_modeling_llava_onevision.py`
**Keywords extracted**: 152

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...ort parameterized  from transformers import (     AutoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionForC...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `Image`

Occurrences: 8

Context: ...h   if is_vision_available():     from PIL import Image   class LlavaOnevisionVisionText2TextModelTester:...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionForConditionalGeneration,     ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionForConditionalGeneration`

Occurrences: 12

Context: ...     AutoProcessor,     LlavaOnevisionConfig,     LlavaOnevisionForConditionalGeneration,     LlavaOnevisionModel,     is_torch_available,...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class LlavaOnevisionForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LlavaOnevisionForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionModel`

Occurrences: 2

Context: ...,     LlavaOnevisionForConditionalGeneration,     LlavaOnevisionModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `LlavaOnevisionVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class LlavaOnevisionVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...     # MP works but offload doesn't work when the MultiheadAttention is offloaded     # TODO: One potential solution w...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Llava-NeXT model."""  import unittest  import num...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `SiglipVisionModel`

Occurrences: 3

Context: ... to not compute gradients properly when using GC, SiglipVisionModel does not support standalone training"     )     d...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `LlavaOnevisionFor...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...LlavaOnevisionVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...aOnevisionForConditionalGeneration`.     """      all_model_classes = (         (             LlavaOnevisionModel,   ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = 3         self.im...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `cats_image`

Occurrences: 4

Context: ...6876524/03975b28741443319e9a94615e35667e"         cats_image = Image.open(requests.get(url, stream=True).raw) ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...OnevisionVisionText2TextModelTester(self)         common_properties = ["image_token_index", "video_token_index", "vis...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=LlavaOnevisionConfig, has_text_modality=False, co...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...oken_index", "vision_feature_layer"]         self.config_tester = ConfigTester(             self, config_class=Ll...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...ava-onevision-qwen2-0.5b-ov-hf", dtype="float16", device_map=torch_device         )          inputs = self.pro...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `dispatch_model`

Occurrences: 1

Context: ...glip2MultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_cpu_offload = False     test_di...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained(             "llava-hf/llava-onevision-qwen2-0.5b...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...  self.image_grid_pinpoints = [[16, 16]]      def get_config(self):         return LlavaOnevisionConfig(      ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...   EXPECTED_DECODED_TEXT = EXPECTED_DECODED_TEXTS.get_expectation()         DECODED_TEXT = self.processor.decode(ou...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         self, config_class=LlavaOnevisionConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...as np import requests from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...unittest  import numpy as np import requests from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `ignore_index`

Occurrences: 6

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=1,         video_...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `im_end`

Occurrences: 6

Context: ...= "user\n<image>\nWhat do you see in this image?<|im_end|>\n<|im_start|>assistant\n"         self.prompt_v...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...age>\nWhat do you see in this image?<|im_end|>\n<|im_start|>assistant\n"         self.prompt_video = "user\n...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `image_file`

Occurrences: 2

Context: ....5b-ov-hf", padding_side="left"         )         image_file = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...els = 3         self.image_size = 30         self.image_grid_pinpoints = [[16, 16]]      def get_config(self):         r...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...aining=True,         vision_config={             "image_size": 16,             "patch_size": 8,             "n...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...       "pixel_values": pixel_values,             "image_sizes": torch.tensor([[45, 45]] * self.batch_size),    ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `image_token_index`

Occurrences: 9

Context: ...       parent,         ignore_index=-100,         image_token_index=1,         video_token_index=2,         projector...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `images_nested`

Occurrences: 2

Context: ...             self.prompt_image,         ]         images_nested = [[], [image, self.image], [self.image]]        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `images_test`

Occurrences: 1

Context: ...download(             repo_id="raushan-testing-hf/images_test", filename="llava_v1_5_radar.jpg", repo_type="dat...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...ision feature layers.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `inputs_batched`

Occurrences: 2

Context: ...quests.get(lowres_url, stream=True).raw)          inputs_batched = self.processor(             text=[self.prompt_i...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...f.num_image_tokens] == self.ignore_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `inputs_single`

Occurrences: 2

Context: ...       ).to(torch_device, torch.float16)          inputs_single = self.processor(             text=self.prompt_im...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_key_value_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...nditionalGeneration,     LlavaOnevisionModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...qwen2",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... LlavaOnevisionModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `lowres_img`

Occurrences: 5

Context: ....open(requests.get(url, stream=True).raw)         lowres_img = Image.open(requests.get(lowres_url, stream=True...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `lowres_url`

Occurrences: 4

Context: ...cocodataset.org/val2017/000000039769.jpg"         lowres_url = "https://4.img-dpreview.com/files/p/TS560x560~f...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ...eration         output = model.generate(**inputs, max_new_tokens=100)          EXPECTED_DECODED_TEXTS = Expectatio...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `model_class`

Occurrences: 4

Context: ... # forward with odd-sized image input         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = LlavaOnevisionVisionText2TextModelTester(self) ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ture_layer=-1,         text_config={             "model_type": "qwen2",             "seq_length": 7,          ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 4,       ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...e": 16,             "patch_size": 8,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 0,         },   ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ion_feature_layer = vision_feature_layer          num_feature_layers = 1 if isinstance(vision_feature_layer, int) else...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...ken_id = text_config["pad_token_id"]         self.num_image_tokens = 10         self.seq_length = seq_length + self....

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rch Llava-NeXT model."""  import unittest  import numpy as np import requests from huggingface_hub import...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `output_batched`

Occurrences: 2

Context: ...rch.float16)          # verify generation         output_batched = model.generate(**inputs_batched, max_new_tokens...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `output_single`

Occurrences: 2

Context: ...rate(**inputs_batched, max_new_tokens=50)         output_single = model.generate(**inputs_single, max_new_tokens=...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...del.generate(**inputs, max_new_tokens=40)         output_text = self.processor.decode(output[0], skip_special_t...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 0,         },         is_training=True,        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...     "llava-hf/llava-onevision-qwen2-0.5b-ov-hf", padding_side="left"         )         image_file = hf_hub_down...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...nfig={             "image_size": 16,             "patch_size": 8,             "num_channels": 3,             "...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-text-to-text": LlavaOnevision...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `preload_module_classes`

Occurrences: 1

Context: ...DO: One potential solution would be to add to set preload_module_classes = ["Siglip2MultiheadAttentionPoolingHead"]     # ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...nts=self.image_grid_pinpoints,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ...ken_index=1,         video_token_index=2,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `prompt_image`

Occurrences: 9

Context: ...    self.video = np.load(video_file)         self.prompt_image = "user\n<image>\nWhat do you see in this image?<...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `prompt_video`

Occurrences: 3

Context: ...<|im_end|>\n<|im_start|>assistant\n"         self.prompt_video = "user\n<video>\nWhat do you see in this video?<...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...        image_file = hf_hub_download(             repo_id="raushan-testing-hf/images_test", filename="llava...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...hf/images_test", filename="llava_v1_5_radar.jpg", repo_type="dataset"         )         video_file = hf_hub_d...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `requests`

Occurrences: 7

Context: ...l."""  import unittest  import numpy as np import requests from huggingface_hub import hf_hub_download from ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `require_bitsandbytes`

Occurrences: 9

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tions,     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...cessor(images=self.image, text=self.prompt_image, return_tensors="pt").to(             torch_device, torch.float16...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_odd_sized_image(self):         # ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=2,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="full",...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...oad_bin = False     _is_composite = True      def setUp(self):         self.model_tester = LlavaOnevision...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...  DECODED_TEXT = self.processor.decode(output[0], skip_special_tokens=True)          self.assertEqual(DECODED_TEXT, EXP...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...deo?<|im_end|>\n<|im_start|>assistant\n"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ngHead"]     # in the dispatch_model function     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...h_model function     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False     _is...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class LlavaO...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_odd_sized_image`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_odd_sized_image(self):         # prepare model configuration     ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         model = LlavaOnevisionForCondition...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch(self):         model = LlavaOnevisionForCondition...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_different_resolutions(self):         model = LlavaOnevisionForCondition...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_batch_matches_single`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_matches_single(self):         model = LlavaOnevisionForCondition...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_multi_image`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_multi_image(self):         # related to (#29835)         mode...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_multi_image_nested`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_multi_image_nested(self):         # related to (#34585)         mode...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_multi_video`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_multi_video(self):         # related to (#29835)         mode...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_small_model_integration_test_video`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_video(self):         # related to (#29835)         mode...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...es not support standalone training"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...es not support standalone training"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...es not support standalone training"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layer):         """         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...="full",         vision_feature_layer=-1,         text_config={             "model_type": "qwen2",             ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `torch`

Occurrences: 19

Context: ...s_tensor, )   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...oad from parameterized import parameterized  from transformers import (     AutoProcessor,     LlavaOnevisionCon...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 580,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...uite for the PyTorch Llava-NeXT model."""  import unittest  import numpy as np import requests from huggingf...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `video_demo`

Occurrences: 1

Context: ...po_id="raushan-testing-hf/videos-test", filename="video_demo.npy", repo_type="dataset"         )         self....

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `video_file`

Occurrences: 2

Context: ...radar.jpg", repo_type="dataset"         )         video_file = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `video_token_index`

Occurrences: 6

Context: ..._index=-100,         image_token_index=1,         video_token_index=2,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...: 0,         },         is_training=True,         vision_config={             "image_size": 16,             "patc...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `vision_feature_layer`

Occurrences: 11

Context: ...   vision_feature_select_strategy="full",         vision_feature_layer=-1,         text_config={             "model_type...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="full",         vision_feature_layer=-1,         ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_llava_onevision.py_docs.md)

