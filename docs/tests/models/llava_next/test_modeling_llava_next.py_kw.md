# Keywords: test_modeling_llava_next.py

**File**: `tests/models/llava_next/test_modeling_llava_next.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...ort parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextConfig,    ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 7

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextConfig,     LlavaNextForConditional...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...oad_is_safe  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `Image`

Occurrences: 7

Context: ...s   if is_vision_available():     from PIL import Image   class LlavaNextVisionText2TextModelTester:     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextConfig`

Occurrences: 3

Context: ... (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextConfig,     LlavaNextForConditionalGeneration,     Llava...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextForConditionalGeneration`

Occurrences: 11

Context: ...     BitsAndBytesConfig,     LlavaNextConfig,     LlavaNextForConditionalGeneration,     LlavaNextModel,     is_torch_available,     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class LlavaNextForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LlavaNextForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextModel`

Occurrences: 2

Context: ...onfig,     LlavaNextForConditionalGeneration,     LlavaNextModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `LlavaNextVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class LlavaNextVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Llava-NeXT model."""  import copy import unittest...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `LlavaNextForCondi...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass LlavaNextVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...`LlavaNextForConditionalGeneration`.     """      all_model_classes = (         (             LlavaNextModel,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = 3         self.im...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `cats_image`

Occurrences: 6

Context: ...cocodataset.org/val2017/000000039769.jpg"         cats_image = Image.open(requests.get(url, stream=True).raw) ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 3

Context: ...   torch_device, ) from transformers.utils import check_torch_load_is_safe  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...LlavaNextVisionText2TextModelTester(self)         common_properties = ["image_token_index", "vision_feature_layer", "...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=LlavaNextConfig, has_text_modality=False, common_...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._feature_layer", "image_seq_length"]         self.config_tester = ConfigTester(             self, config_class=Ll...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `curr_input_dict`

Occurrences: 10

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...= seq_length + self.num_image_tokens         self.encoder_seq_length = self.seq_length      def get_config(self):     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("llava-hf/llava-v1.6-mistral-7b-hf")         url ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...elf.encoder_seq_length = self.seq_length      def get_config(self):         return LlavaNextConfig(           ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `granite_model_path`

Occurrences: 3

Context: ...encoder with no CLS (siglip).         """         granite_model_path = "ibm-granite/granite-vision-3.1-2b-preview"    ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `grid_pinpoints`

Occurrences: 1

Context: ...               image_size=imsize,                 grid_pinpoints=model.config.image_grid_pinpoints,               ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...(             self, config_class=LlavaNextConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...test  import requests from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import copy import unittest  import requests from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 4

Context: ...els = 3         self.image_size = 30         self.image_grid_pinpoints = [[16, 16]]         self.num_image_tokens = 24  ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_num_patches`

Occurrences: 2

Context: ...image has more num_patches than the other         image_num_patches = [             image_size_to_num_patches(       ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_seq_length`

Occurrences: 3

Context: ..._pinpoints=self.image_grid_pinpoints,             image_seq_length=self.num_image_tokens,         )      def prepare...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...aining=True,         vision_config={             "image_size": 8,             "patch_size": 4,             "nu...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_size_to_num_patches`

Occurrences: 2

Context: ...mers.models.llava_next.modeling_llava_next import image_size_to_num_patches   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_sizes`

Occurrences: 14

Context: ...       "pixel_values": pixel_values,             "image_sizes": torch.tensor(                 [[self.vision_con...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `image_token_index`

Occurrences: 11

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `inputs_batched`

Occurrences: 2

Context: ...quests.get(lowres_url, stream=True).raw)          inputs_batched = self.processor(             images=[lowres_img,...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...image_tokens] = config.image_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `inputs_single`

Occurrences: 2

Context: ... padding=True         ).to(torch_device)          inputs_single = self.processor(images=lowres_img, text=self.pro...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ForConditionalGeneration,     LlavaNextModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...,     LlavaNextModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ...):     import torch      from transformers.models.llava_next.modeling_llava_next import image_size_to_num_patc...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `lowres_img`

Occurrences: 5

Context: ....open(requests.get(url, stream=True).raw)         lowres_img = Image.open(requests.get(lowres_url, stream=True...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `lowres_url`

Occurrences: 4

Context: ...cocodataset.org/val2017/000000039769.jpg"         lowres_url = "https://4.img-dpreview.com/files/p/TS560x560~f...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...        original_input_ids = torch.load(filepath, map_location="cpu", weights_only=True)         # replace -200 ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...eration         output = model.generate(**inputs, max_new_tokens=100)         EXPECTED_DECODED_TEXT = '[INST]  \nW...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...mposite = True      def setUp(self):         self.model_tester = LlavaNextVisionText2TextModelTester(self)      ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ture_layer=-1,         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `modeling_llava_next`

Occurrences: 1

Context: ...rt torch      from transformers.models.llava_next.modeling_llava_next import image_size_to_num_patches   if is_vision_a...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...puts = inputs.to(torch_device)         with torch.no_grad():             output = model(**inputs)          ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ze": 8,             "patch_size": 4,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ion_feature_layer = vision_feature_layer          num_feature_layers = 1 if isinstance(vision_feature_layer, int) else...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...lf.image_grid_pinpoints = [[16, 16]]         self.num_image_tokens = 24         self.seq_length = seq_length + self....

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_patch`

Occurrences: 3

Context: ...uts["image_sizes"]         ]         for pix_val, num_patch in zip(pixel_values, image_num_patches):         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...e padded correctly with 0 when one image has more num_patches than the other         image_num_patches = [     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `observed_input_ids`

Occurrences: 2

Context: ...nal_input_ids[original_input_ids != -200]         observed_input_ids = inputs.input_ids[inputs.input_ids != model.conf...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `original_input_ids`

Occurrences: 5

Context: ...     )         check_torch_load_is_safe()         original_input_ids = torch.load(filepath, map_location="cpu", weight...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `original_pixel_values`

Occurrences: 3

Context: ...     )         check_torch_load_is_safe()         original_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `output_batched`

Occurrences: 2

Context: ...ce         )          # verify generation         output_batched = model.generate(**inputs_batched, max_new_tokens...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `output_single`

Occurrences: 2

Context: ...rate(**inputs_batched, max_new_tokens=50)         output_single = model.generate(**inputs_single, max_new_tokens=...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...onfig={             "image_size": 8,             "patch_size": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": LlavaNextForConditionalG...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `pix_val`

Occurrences: 3

Context: ...ze in inputs["image_sizes"]         ]         for pix_val, num_patch in zip(pixel_values, image_num_patches...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._length=self.num_image_tokens,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `prompt_with_unk`

Occurrences: 2

Context: ...ytesConfig(load_in_4bit=True),         )          prompt_with_unk = "[INST] <image>\nWhat is shown in this <unk> im...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ... "llava-hf/llava-v1.6-mistral-7b-hf",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),         ) ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...n         filepath = hf_hub_download(             repo_id="nielsr/test-image",             filename="llava_...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...   filename="llava_1_6_input_ids.pt",             repo_type="dataset",         )         check_torch_load_is_...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `requests`

Occurrences: 7

Context: ...XT model."""  import copy import unittest  import requests from huggingface_hub import hf_hub_download from ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `require_bitsandbytes`

Occurrences: 7

Context: ...nsformers.testing_utils import (     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...port (     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_llava_next.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...lf.processor(images=self.image, text=self.prompt, return_tensors="pt").to(torch_device)          # verify inputs a...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="defaul...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...able() else {}      _is_composite = True      def setUp(self):         self.model_tester = LlavaNextVisio...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...>\nWhat is shown in this image? [/INST]"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class LlavaN...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_granite_vision`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_granite_vision(self):         """         Check the expected out...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_odd_sized_image`

Occurrences: 1

Context: ...s=pixel_values, image_sizes=image_sizes)      def test_odd_sized_image(self):         # prepare model configuration     ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         model = LlavaNextForConditionalGen...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch(self):         model = LlavaNextForConditionalGen...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_different_resolutions(self):         model = LlavaNextForConditionalGen...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test_batch_matches_single`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_matches_single(self):         model = LlavaNextForConditionalGen...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test_full_vision_state_selection`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_full_vision_state_selection(self):         model = LlavaNextForConditionalGen...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_small_model_integration_test_unk_token`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_unk_token(self):         # related to (#29835)         mode...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...port check_torch_load_is_safe  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layer):         """         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...efault",         vision_feature_layer=-1,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `torch`

Occurrences: 16

Context: ...s_tensor, )   if is_torch_available():     import torch      from transformers.models.llava_next.modeling...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, ) from transformers.utils import check_torch_loa...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...oad from parameterized import parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `transformers.models.llava_next.modeling_llava_next`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.llava_next.modeling_llava_next import image_size_to_num_patches   if is_vision_a...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_bitsandbytes,  ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import check_torch_load_is_safe  from ...generati...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 580,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `unittest`

Occurrences: 7

Context: ... PyTorch Llava-NeXT model."""  import copy import unittest  import requests from huggingface_hub import hf_h...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...: 1,         },         is_training=True,         vision_config={             "image_size": 8,             "patch...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `vision_feature_layer`

Occurrences: 11

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         text_config={             "model_type...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 6

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_llava_next.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...ut_ids = torch.load(filepath, map_location="cpu", weights_only=True)         # replace -200 by image_token_index...

[View in documentation](test_modeling_llava_next.py_docs.md)

