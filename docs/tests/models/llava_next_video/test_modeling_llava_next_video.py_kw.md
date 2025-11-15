# Keywords: test_modeling_llava_next_video.py

**File**: `tests/models/llava_next_video/test_modeling_llava_next_video.py`
**Keywords extracted**: 145

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...ort parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextVideoConfig...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 5

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextVideoConfig,     LlavaNextVideoForC...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `FlashAttention`

Occurrences: 1

Context: ...nt_false(self):         pass      @unittest.skip("FlashAttention only support fp16 and bf16 data type")     def te...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image   class LlavaNextVideoVisionText2TextModelTester:...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoConfig`

Occurrences: 3

Context: ... (     AutoProcessor,     BitsAndBytesConfig,     LlavaNextVideoConfig,     LlavaNextVideoForConditionalGeneration,     ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 7

Context: ...BitsAndBytesConfig,     LlavaNextVideoConfig,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoModel,     is_torch_available,...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class LlavaNextVideoForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LlavaNextVideoForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoModel`

Occurrences: 2

Context: ...,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `LlavaNextVideoVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class LlavaNextVideoVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Llava-NeXT-Video model."""  import copy import un...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `LlavaNextVideoFor...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...LlavaNextVideoVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...aNextVideoForConditionalGeneration`.     """      all_model_classes = (         (             LlavaNextVideoModel,   ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._tokens=20)         decoded_text = self.processor.batch_decode(output, skip_special_tokens=True)          expect...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = 3         self.im...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ...itsAndBytesConfig(load_in_4bit=True),             cache_dir="./",         )          inputs = self.processor(...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...NextVideoVisionText2TextModelTester(self)         common_properties = ["image_token_index", "video_token_index", "vis...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=LlavaNextVideoConfig, has_text_modality=False, co...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._feature_layer", "image_seq_length"]         self.config_tester = ConfigTester(             self, config_class=Ll...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `curr_input_dict`

Occurrences: 10

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `decoded_text`

Occurrences: 6

Context: ...         ).get_expectation()  # fmt: off          decoded_text = self.processor.decode(output[0], skip_special_t...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...eration         output = model.generate(**inputs, do_sample=False, max_new_tokens=40)         expected_decode...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `expected_decoded_text`

Occurrences: 5

Context: ...puts, do_sample=False, max_new_tokens=40)         expected_decoded_text = Expectations(             {                 ("c...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("llava-hf/LLaVA-NeXT-Video-7B-hf")         image_...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...num_image_tokens + self.num_video_tokens      def get_config(self):         return LlavaNextVideoConfig(      ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...ould typically do, they",             }         ).get_expectation()  # fmt: off          decoded_text = self.proces...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         self, config_class=LlavaNextVideoConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort copy import unittest  import numpy as np from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         video_...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_file`

Occurrences: 2

Context: ...rained("llava-hf/LLaVA-NeXT-Video-7B-hf")         image_file = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 3

Context: ...ls = 3         self.image_size = 30          self.image_grid_pinpoints = [[16, 16]]         self.num_image_tokens = 24  ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...deo_seq_length=self.num_video_tokens,             image_seq_length=self.num_image_tokens,         )      def prepare...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...aining=True,         vision_config={             "image_size": 8,             "patch_size": 4,             "nu...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_sizes`

Occurrences: 13

Context: ...values_videos": pixel_values_videos,             "image_sizes": torch.tensor(                 [[self.vision_con...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `image_token_index`

Occurrences: 9

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         video_token_index=1,         projector...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `images_test`

Occurrences: 1

Context: ...download(             repo_id="raushan-testing-hf/images_test", filename="llava_v1_5_radar.jpg", repo_type="dat...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...videos = self.prepare_config_and_inputs()         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `inputs_batched`

Occurrences: 2

Context: ...),             cache_dir="./",         )          inputs_batched = self.processor(             text=[self.prompt_v...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...image_tokens] = config.video_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `inputs_single`

Occurrences: 2

Context: ...padding=True,         ).to(torch_device)          inputs_single = self.processor(text=self.prompt_video, videos=[...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nditionalGeneration,     LlavaNextVideoModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... LlavaNextVideoModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...utput = model.generate(**inputs, do_sample=False, max_new_tokens=40)         expected_decoded_text = Expectations(...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 580,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...mposite = True      def setUp(self):         self.model_tester = LlavaNextVideoVisionText2TextModelTester(self) ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ture_layer=-1,         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...puts = inputs.to(torch_device)         with torch.no_grad():             output = model(**inputs)          ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...ze": 8,             "patch_size": 4,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 3,         },   ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ion_feature_layer = vision_feature_layer          num_feature_layers = 1 if isinstance(vision_feature_layer, int) else...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_image_tokens`

Occurrences: 8

Context: ...lf.image_grid_pinpoints = [[16, 16]]         self.num_image_tokens = 24         self.num_video_tokens = 8         se...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `num_video_tokens`

Occurrences: 4

Context: ...]         self.num_image_tokens = 24         self.num_video_tokens = 8         self.seq_length = seq_length + self.n...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...eo model."""  import copy import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `output_batched`

Occurrences: 2

Context: ...ce         )          # verify generation         output_batched = model.generate(**inputs_batched, do_sample=Fals...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `output_single`

Occurrences: 2

Context: ...ched, do_sample=False, max_new_tokens=50)         output_single = model.generate(**inputs_single, do_sample=False...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 3,         },         is_training=True,        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...onfig={             "image_size": 8,             "patch_size": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 5

Context: ...ig["image_size"],             ]         )         pixel_values_videos = floats_tensor(             [                 se...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._length=self.num_image_tokens,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...onfig, pixel_values, pixel_values_videos      def prepare_config_and_inputs_for_common(self):         config, pixel_values, pixel_values...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ...ken_index=0,         video_token_index=1,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `prompt_image`

Occurrences: 3

Context: ...    self.video = np.load(video_file)         self.prompt_image = "USER: <image>\nWhat is shown in this image? AS...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `prompt_video`

Occurrences: 7

Context: ... is shown in this image? ASSISTANT:"         self.prompt_video = "USER: <video>\nWhy is this video funny? ASSIST...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...   "llava-hf/LLaVA-NeXT-Video-7B-hf",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...        image_file = hf_hub_download(             repo_id="raushan-testing-hf/images_test", filename="llava...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...hf/images_test", filename="llava_v1_5_radar.jpg", repo_type="dataset"         )         video_file = hf_hub_d...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `require_bitsandbytes`

Occurrences: 5

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tions,     cleanup,     require_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...cessor(text=self.prompt_video, videos=self.video, return_tensors="pt")         # verify single forward pass       ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...x=1,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="defaul...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... else ()     )      _is_composite = True      def setUp(self):         self.model_tester = LlavaNextVideo...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...  decoded_text = self.processor.decode(output[0], skip_special_tokens=True)         self.assertEqual(decoded_text, expe...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...o>\nWhy is this video funny? ASSISTANT:"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class LlavaN...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...on only support fp16 and bf16 data type")     def test_flash_attn_2_fp32_ln(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_odd_sized_image`

Occurrences: 1

Context: ...s=pixel_values, image_sizes=image_sizes)      def test_odd_sized_image(self):         # prepare model configuration     ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         model = LlavaNextVideoForCondition...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...ext)      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch(self):         model = LlavaNextVideoForCondition...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_small_model_integration_test_batch_different_vision_types`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_different_vision_types(self):         model = LlavaNextVideoForCondition...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_small_model_integration_test_batch_matches_single`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch_matches_single(self):         model = LlavaNextVideoForCondition...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip("FlashAtt...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layer):         """         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...efault",         vision_feature_layer=-1,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `torch`

Occurrences: 12

Context: ...s_tensor, )   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...oad from parameterized import parameterized  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 580,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...ch Llava-NeXT-Video model."""  import copy import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `video_demo`

Occurrences: 1

Context: ...po_id="raushan-testing-hf/videos-test", filename="video_demo.npy", repo_type="dataset"         )         self....

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `video_file`

Occurrences: 2

Context: ...radar.jpg", repo_type="dataset"         )         video_file = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `video_seq_length`

Occurrences: 1

Context: ..._pinpoints=self.image_grid_pinpoints,             video_seq_length=self.num_video_tokens,             image_seq_leng...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `video_token_index`

Occurrences: 8

Context: ..._index=-100,         image_token_index=0,         video_token_index=1,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...: 3,         },         is_training=True,         vision_config={             "image_size": 8,             "patch...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `vision_feature_layer`

Occurrences: 11

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         text_config={             "model_type...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_llava_next_video.py_docs.md)

