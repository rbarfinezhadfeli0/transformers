# Keywords: test_modeling_paligemma.py

**File**: `tests/models/paligemma/test_modeling_paligemma.py`
**Keywords extracted**: 156

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `Image`

Occurrences: 12

Context: ...h   if is_vision_available():     from PIL import Image   class PaliGemmaVisionText2TextModelTester:     ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `LlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...opied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemma`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch PaliGemma model."""  import copy import unittest  import re...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 3

Context: ...  import requests  from transformers import (     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     PaliG...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 14

Context: ...om transformers import (     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaliGemmaProcessor,     ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...   @slow @require_torch @require_read_token class PaliGemmaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PaliGemmaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaModel`

Occurrences: 2

Context: ...onfig,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaliGemmaProcessor,     is_torch_available, ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 3

Context: ...ForConditionalGeneration,     PaliGemmaModel,     PaliGemmaProcessor,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PaliGemmaVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class PaliGemmaVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PaliGemma model."""  import copy import unittest ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `PaliGemmaForCondi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass PaliGemmaVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...-to-text": PaliGemmaForConditionalGeneration}     additional_model_inputs = ["token_type_ids"]      _is_composite = True   ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...`PaliGemmaForConditionalGeneration`.     """      all_model_classes = (         (             PaliGemmaModel,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(self.pad_token_id).to(torch_device...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attention_outputs_no_types`

Occurrences: 2

Context: ...types = outputs_with_types.attentions             attention_outputs_no_types = outputs_no_types.attentions              # Veri...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attention_outputs_with_types`

Occurrences: 2

Context: ...utput_attentions=True,             )              attention_outputs_with_types = outputs_with_types.attentions             atten...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...mt: skip          self.assertEqual(self.processor.batch_decode(output, skip_special_tokens=True), EXPECTED_DECOD...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...okens are properly masked                     for batch_idx in range(layer_attn.shape[0]):                   ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vision_config["nu...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=PaliGemmaConfig, has_text_modality=False)      # ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...emmaVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=PaliGemmaConfig...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ut = model.generate(**inputs, max_new_tokens=900, do_sample=False)         EXPECTED_DECODED_TEXT = "answer en...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...e_size = vision_config["image_size"]         self.encoder_seq_length = seq_length         self.use_cache = use_cache  ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `expected_decoded_texts`

Occurrences: 2

Context: ...el.generate(**inputs, max_new_tokens=20)          expected_decoded_texts = Expectations(             {                 ("r...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `expected_labels`

Occurrences: 2

Context: ...             .to(torch_device)         )          expected_labels = torch.tensor(             [266 * [-100] + [5490...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `expected_token_type_ids`

Occurrences: 2

Context: ...equal(inputs["labels"], expected_labels)          expected_token_type_ids = torch.tensor([266 * [0] + 2 * [1], 262 * [0] + ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...elf):         self.processor = PaliGemmaProcessor.from_pretrained("google/paligemma-3b-pt-224")      def tearDown(s...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...iate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ength         self.use_cache = use_cache      def get_config(self):         return PaliGemmaConfig(           ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...   EXPECTED_DECODED_TEXT = expected_decoded_texts.get_expectation()         self.assertEqual(self.processor.decode(...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=PaliGemmaConfig, has_text_modality=False)      # Copied from tests.models.llava.test...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...           "num_key_value_heads": 1,             "head_dim": 8,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropou...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...en_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `image_file`

Occurrences: 8

Context: ..._pretrained(model_id)         prompt = ""         image_file = (             "https://huggingface.co/datasets/...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ut_ids[:, :16] = config.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `inputs_no_types`

Occurrences: 2

Context: ...     # Case 2: Without token_type_ids             inputs_no_types = {k: v for k, v in inputs_dict.items() if k != "...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...eads": 1,             "head_dim": 8,             "intermediate_size": 37,             "hidden_activation": "gelu_pyto...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...,     PaliGemmaModel,     PaliGemmaProcessor,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...mma",             "seq_length": 128,             "is_training": True,             # "use_input_mask": True,    ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  PaliGemmaProcessor,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ..._positions = attention_mask == 0              for layer_attentions in [attention_outputs_with_types, attention_outpu...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `layer_attn`

Occurrences: 4

Context: ... attention_outputs_no_types]:                 for layer_attn in layer_attentions:                     # Check ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ..._IDS))          output = model.generate(**inputs, max_new_tokens=20)         EXPECTED_DECODED_TEXT = "\ncow on the...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `model_id`

Occurrences: 21

Context: ...the preprocessing to replace what is used         model_id = "google/paligemma-3b-pt-224"         model = Pa...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = PaliGemmaVisionText2TextModelTester(self)      ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ection_dim=32,         text_config={             "model_type": "gemma",             "seq_length": 128,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 1,       ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...,             "num_image_tokens": 4,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...e": 20,             "patch_size": 5,             "num_image_tokens": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 1,             "head_dim": 8,             "inte...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...l(                 **inputs_dict,                 output_attentions=True,             )              # Case 2: Withou...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `outputs_no_types`

Occurrences: 2

Context: ...ict.items() if k != "token_type_ids"}             outputs_no_types = model(                 **inputs_no_types,      ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `outputs_with_types`

Occurrences: 2

Context: ...        # Case 1: With token_type_ids             outputs_with_types = model(                 **inputs_dict,          ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `pad_positions`

Occurrences: 2

Context: ..._mask = inputs_dict["attention_mask"]             pad_positions = attention_mask == 0              for layer_atte...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_image_tokens": 4,          ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": PaliGemmaForConditionalG...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...yer=self.vision_feature_layer,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...efault",         vision_feature_layer=-1,         projection_dim=32,         text_config={             "model_type...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=25,         vision_fea...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `raw_image`

Occurrences: 8

Context: ...g/resolve/main/cow_beach_1.png"         )         raw_image = Image.open(requests.get(image_file, stream=True...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `requests`

Occurrences: 12

Context: ...ma model."""  import copy import unittest  import requests  from transformers import (     PaliGemmaConfig, ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_read_token,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tations,     cleanup,     require_read_token,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.image_token_ind...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...s = self.processor(images=raw_image, text=prompt, return_tensors="pt")         EXPECTED_INPUT_IDS = torch.tensor([...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `seq_idx`

Occurrences: 4

Context: ...layer_attn.shape[0]):                         for seq_idx in range(layer_attn.shape[-1]):                  ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="defau...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ken_type_ids"]      _is_composite = True      def setUp(self):         self.model_tester = PaliGemmaVisio...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `snow_image`

Occurrences: 4

Context: ... stream=True,             ).raw         )         snow_image = Image.open(             requests.get(          ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `stop_sign_image`

Occurrences: 2

Context: ...ny of the images. Is this true or false?"         stop_sign_image = Image.open(             requests.get(          ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...pretrained("google/paligemma-3b-pt-224")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_attention_mask_with_token_types`

Occurrences: 1

Context: ...ee_with_position_ids(self):         pass      def test_attention_mask_with_token_types(self):         """Test that attention masking wor...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_cpu_offload(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...ss nan values in testing configuration.")     def test_determinism(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...p("Paligemma position ids are 1 indexed")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Paloigem...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...emma does not use feedforward chunking.")     def test_feed_forward_chunking(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Paligemm...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_integration_detection_bug`

Occurrences: 1

Context: ...ial_tokens=True), EXPECTED_DECODED_TEXT)      def test_integration_detection_bug(self):         # this is a reproducer of https://...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 2

Context: ...ling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...iGemma has currently one output format.")     def test_model_outputs_equivalence(self):         pass      # TODO fix the loss = na...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_model_parallelism(self):         pass      # TODO extend valid outp...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_modeling_llava`

Occurrences: 1

Context: ...lity=False)      # Copied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_misma...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_paligemma_finetuning_with_suffixes_bf16`

Occurrences: 1

Context: ...el.generate(**inputs, max_new_tokens=20)      def test_paligemma_finetuning_with_suffixes_bf16(self):         # this is a supplementary test to ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_paligemma_index_error_bug`

Occurrences: 1

Context: ...ial_tokens=True), EXPECTED_DECODED_TEXT)      def test_paligemma_index_error_bug(self):         # This is a reproducer of https://...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...("Paloigemma position ids are 1 indexed")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      def test_attention_mask_...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_multiimage`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_multiimage(self):         model_id = "google/paligemma-3b-ft...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_paligemma_VQA`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_paligemma_VQA(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_paligemma_batched`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_paligemma_batched(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_paligemma_batched_bf16`

Occurrences: 1

Context: ...ial_tokens=True), EXPECTED_DECODED_TEXT)      def test_small_model_integration_test_paligemma_batched_bf16(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_paligemma_batched_f16`

Occurrences: 1

Context: ...ial_tokens=True), EXPECTED_DECODED_TEXT)      def test_small_model_integration_test_paligemma_batched_f16(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_small_model_integration_test_paligemma_empty_prompt`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_paligemma_empty_prompt(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...nfig, has_text_modality=False)      # Copied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...ture_layer=-1,         projection_dim=32,         text_config={             "model_type": "gemma",             ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `token_type_ids`

Occurrences: 7

Context: ...sk,             "labels": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `torch`

Occurrences: 22

Context: ... ids_tensor   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...uire_read_token,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...mport copy import unittest  import requests  from transformers import (     PaliGemmaConfig,     PaliGemmaForCon...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `unittest`

Occurrences: 16

Context: ...e PyTorch PaliGemma model."""  import copy import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...    "initializer_range": 0.02,         },         use_cache=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ...,             "is_training": True,             # "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `use_labels`

Occurrences: 2

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...           # "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...: 1,         },         is_training=True,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         projection_dim=32,         text_confi...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ...hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_paligemma.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         return config, inpu...

[View in documentation](test_modeling_paligemma.py_docs.md)

