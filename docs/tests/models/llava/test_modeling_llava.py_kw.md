# Keywords: test_modeling_llava.py

**File**: `tests/models/llava/test_modeling_llava.py`
**Keywords extracted**: 152

---

## Keyword Index

### `AutoProcessor`

Occurrences: 11

Context: ...ort parameterized  from transformers import (     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     L...

[View in documentation](test_modeling_llava.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     LlavaConfig,     Lla...

[View in documentation](test_modeling_llava.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 9

Context: ...mport (     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     LlavaConfig,     LlavaForConditionalGenerati...

[View in documentation](test_modeling_llava.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_llava.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_llava.py_docs.md)

### `Image`

Occurrences: 19

Context: ...h   if is_vision_available():     from PIL import Image   class LlavaVisionText2TextModelTester:     def ...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaConfig`

Occurrences: 3

Context: ...r,     AutoTokenizer,     BitsAndBytesConfig,     LlavaConfig,     LlavaForConditionalGeneration,     LlavaMode...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 16

Context: ...zer,     BitsAndBytesConfig,     LlavaConfig,     LlavaForConditionalGeneration,     LlavaModel,     is_torch_available,     is_v...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class LlavaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LlavaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...avaConfig,     LlavaForConditionalGeneration,     LlavaModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_llava.py_docs.md)

### `LlavaVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class LlavaVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_llava.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_llava.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Llava model."""  import copy import unittest  imp...

[View in documentation](test_modeling_llava.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `LlavaForCondition...

[View in documentation](test_modeling_llava.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_llava.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class LlavaVisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_llava.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...v1.6-34b", use_fast=False)         slow_tokenizer.add_tokens("<image>", True)          fast_tokenizer = AutoTo...

[View in documentation](test_modeling_llava.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...for `LlavaForConditionalGeneration`.     """      all_model_classes = (         (             LlavaModel,            ...

[View in documentation](test_modeling_llava.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_llava.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 2) + 2         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_llava.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_llava.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="eager",         )         processor = AutoProces...

[View in documentation](test_modeling_llava.py_docs.md)

### `base_model`

Occurrences: 2

Context: ... run a forward pass without exploding             base_model = getattr(model, "model", model)             asse...

[View in documentation](test_modeling_llava.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...expectation()          decoded_output = processor.batch_decode(output, skip_special_tokens=True)         self.as...

[View in documentation](test_modeling_llava.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = 3         self.im...

[View in documentation](test_modeling_llava.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...         "liuhaotian/llava-v1.6-34b",             bos_token="<|startoftext|>",             eos_token="<|endof...

[View in documentation](test_modeling_llava.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)         self.assertEqual(outputs, EXPECTED...

[View in documentation](test_modeling_llava.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...r = LlavaVisionText2TextModelTester(self)         common_properties = ["image_token_index", "vision_feature_layer", "...

[View in documentation](test_modeling_llava.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_llava.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=LlavaConfig, has_text_modality=False, common_prop...

[View in documentation](test_modeling_llava.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._feature_layer", "image_seq_length"]         self.config_tester = ConfigTester(             self, config_class=Ll...

[View in documentation](test_modeling_llava.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_llava.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_llava.py_docs.md)

### `decoded_output`

Occurrences: 4

Context: ...expected_decoded_texts.get_expectation()          decoded_output = processor.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_llava.py_docs.md)

### `decoded_text`

Occurrences: 4

Context: ... EXPECTED_DECODED_TEXTS.get_expectation()         decoded_text = processor.decode(output[0], skip_special_tokens...

[View in documentation](test_modeling_llava.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...ation.from_pretrained("llava-hf/llava-1.5-7b-hf", device_map="auto")          processor = AutoProcessor.from_p...

[View in documentation](test_modeling_llava.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ut = model.generate(**inputs, max_new_tokens=900, do_sample=False)          EXPECTED_DECODED_TEXTS = Expectat...

[View in documentation](test_modeling_llava.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...= seq_length + self.num_image_tokens         self.encoder_seq_length = self.seq_length      def get_config(self):     ...

[View in documentation](test_modeling_llava.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...         bos_token="<|startoftext|>",             eos_token="<|endoftext|>",             from_slow=True,     ...

[View in documentation](test_modeling_llava.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ssor.tokenizer.pad_token_id = processor.tokenizer.eos_token_id          IMG_URLS = [             Image.open(requ...

[View in documentation](test_modeling_llava.py_docs.md)

### `expected_decoded_texts`

Occurrences: 6

Context: ...del.generate(**inputs, max_new_tokens=20)         expected_decoded_texts = Expectations({             ("xpu", 3): "\nUSER:...

[View in documentation](test_modeling_llava.py_docs.md)

### `expected_features`

Occurrences: 2

Context: ...n_size = config.vision_config.hidden_size         expected_features = hidden_size * num_feature_layers          for m...

[View in documentation](test_modeling_llava.py_docs.md)

### `fast_tokenizer`

Occurrences: 3

Context: ...ow_tokenizer.add_tokens("<image>", True)          fast_tokenizer = AutoTokenizer.from_pretrained(             "liu...

[View in documentation](test_modeling_llava.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_llava.py_docs.md)

### `from_pretrained`

Occurrences: 23

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("llava-hf/bakLlava-v1-hf")      def tearDown(self...

[View in documentation](test_modeling_llava.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...           eos_token="<|endoftext|>",             from_slow=True,             legacy=False,         )        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_bitsandbytes     de...

[View in documentation](test_modeling_llava.py_docs.md)

### `generate_ids`

Occurrences: 8

Context: ...PUT = EXPECTED_OUTPUTS.get_expectation()          generate_ids = model.generate(**inputs, max_new_tokens=20)    ...

[View in documentation](test_modeling_llava.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...elf.encoder_seq_length = self.seq_length      def get_config(self):         return LlavaConfig(             te...

[View in documentation](test_modeling_llava.py_docs.md)

### `get_expectation`

Occurrences: 9

Context: ...   EXPECTED_DECODED_TEXT = expected_decoded_texts.get_expectation()          self.assertEqual(             self.pro...

[View in documentation](test_modeling_llava.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster(             self, config_class=LlavaConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_llava.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_llava.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_llava.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_llava.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_llava.py_docs.md)

### `im_end`

Occurrences: 5

Context: ...mpt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_start|>user\n<image>\nWhat is shown in this...

[View in documentation](test_modeling_llava.py_docs.md)

### `im_start`

Occurrences: 8

Context: ....add_tokens("<image>", True)          prompt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_star...

[View in documentation](test_modeling_llava.py_docs.md)

### `image_file`

Occurrences: 6

Context: ...out when I visit this place?\nASSISTANT:"         image_file = "https://llava-vl.github.io/static/images/view....

[View in documentation](test_modeling_llava.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...ture_layer=self.vision_feature_layer,             image_seq_length=self.num_image_tokens,         )      def prepare...

[View in documentation](test_modeling_llava.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...aining=True,         vision_config={             "image_size": 8,             "patch_size": 2,             "nu...

[View in documentation](test_modeling_llava.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_llava.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... assert base_model.multi_modal_projector.linear_1.in_features == expected_features             model(**input_di...

[View in documentation](test_modeling_llava.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_llava.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_llava.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...config, pixel_values = config_and_inputs          input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_llava.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...image_tokens] = config.image_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_llava.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_llava.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...lavaForConditionalGeneration,     LlavaModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_llava.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_llava.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...tion,     LlavaModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_llava.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20)         expected_decoded_texts = Expectations...

[View in documentation](test_modeling_llava.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_llava.py_docs.md)

### `model_id`

Occurrences: 21

Context: ...the preprocessing to replace what is used         model_id = "llava-hf/llava-1.5-7b-hf"          model = Lla...

[View in documentation](test_modeling_llava.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = LlavaVisionText2TextModelTester(self)         c...

[View in documentation](test_modeling_llava.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ture_layer=-1,         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_llava.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...el, "model", model)             assert base_model.multi_modal_projector.linear_1.in_features == expected_features        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ze": 8,             "patch_size": 2,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_feature_layers`

Occurrences: 2

Context: ...ion_feature_layer = vision_feature_layer          num_feature_layers = 1 if isinstance(vision_feature_layer, int) else...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...ls = 3         self.image_size = 336         self.num_image_tokens = (self.vision_config["image_size"] // self.visio...

[View in documentation](test_modeling_llava.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_llava.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ocessor = AutoProcessor.from_pretrained(model_id, pad_token="<pad>")          prompts = [             "USER: ...

[View in documentation](test_modeling_llava.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...import copy import unittest  import requests from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_llava.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...onfig={             "image_size": 8,             "patch_size": 2,             "num_channels": 3,             "...

[View in documentation](test_modeling_llava.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-to-text": LlavaForConditional...

[View in documentation](test_modeling_llava.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_llava.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._length=self.num_image_tokens,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_llava.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_llava.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_llava.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...retrained(             "llava-hf/bakLlava-v1-hf", quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_llava.py_docs.md)

### `raw_image`

Occurrences: 6

Context: ...lava-vl.github.io/static/images/view.jpg"         raw_image = Image.open(requests.get(image_file, stream=True...

[View in documentation](test_modeling_llava.py_docs.md)

### `requests`

Occurrences: 19

Context: ...va model."""  import copy import unittest  import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_llava.py_docs.md)

### `require_bitsandbytes`

Occurrences: 11

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_llava.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...tions,     cleanup,     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_llava.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_llava.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...s = self.processor(images=raw_image, text=prompt, return_tensors="pt").to(torch_device)          output = model.ge...

[View in documentation](test_modeling_llava.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self...

[View in documentation](test_modeling_llava.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="defaul...

[View in documentation](test_modeling_llava.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... else {}     )      _is_composite = True      def setUp(self):         self.model_tester = LlavaVisionTex...

[View in documentation](test_modeling_llava.py_docs.md)

### `skip_special_tokens`

Occurrences: 10

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_llava.py_docs.md)

### `slow_tokenizer`

Occurrences: 3

Context: ...    def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.from_pretrained("liuhaotian/llava...

[View in documentation](test_modeling_llava.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained("llava-hf/bakLlava-v1-hf")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_batched_generation`

Occurrences: 1

Context: ...@require_vision     @require_bitsandbytes     def test_batched_generation(self):         model = LlavaForConditionalGenerat...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class LlavaF...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_generation_no_images`

Occurrences: 1

Context: ...PUT)      @slow     @require_bitsandbytes     def test_generation_no_images(self):         model_id = "llava-hf/llava-1.5-7b-...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_generation_siglip_backbone`

Occurrences: 1

Context: ...=20)      @slow     @require_bitsandbytes     def test_generation_siglip_backbone(self):         model_id = "llava-hf/llava-interle...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_pixtral`

Occurrences: 1

Context: ...d_text, EXPECTED_DECODED_TEXT)      @slow     def test_pixtral(self):         model_id = "mistral-community/pixt...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_pixtral_4bit`

Occurrences: 1

Context: ...ION)      @slow     @require_bitsandbytes     def test_pixtral_4bit(self):         model_id = "mistral-community/pixt...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_pixtral_batched`

Occurrences: 1

Context: ...ION)      @slow     @require_bitsandbytes     def test_pixtral_batched(self):         model_id = "mistral-community/pixt...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rue)      @slow     @require_bitsandbytes     def test_small_model_integration_test(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_batch(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_small_model_integration_test_llama_batched`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_small_model_integration_test_llama_batched(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_small_model_integration_test_llama_batched_regression`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_llama_batched_regression(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_small_model_integration_test_llama_single`

Occurrences: 1

Context: ...   )      @slow     @require_bitsandbytes     def test_small_model_integration_test_llama_single(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...lf.assertEqual(outputs, EXPECTED_OUTPUT)      def test_tokenizer_integration(self):         slow_tokenizer = AutoTokenizer.fro...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_llava.py_docs.md)

### `test_vision_feature_layers`

Occurrences: 1

Context: ...            ([-1, -2],),         ],     )     def test_vision_feature_layers(self, vision_feature_layer):         """         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...efault",         vision_feature_layer=-1,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_llava.py_docs.md)

### `torch`

Occurrences: 9

Context: ... ids_tensor   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_llava.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ... require_torch,     require_vision,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_llava.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...sts from parameterized import parameterized  from transformers import (     AutoProcessor,     AutoTokenizer,   ...

[View in documentation](test_modeling_llava.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_llava.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_llava.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_llava.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...r the PyTorch Llava model."""  import copy import unittest  import requests from parameterized import parame...

[View in documentation](test_modeling_llava.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...izer.from_pretrained("liuhaotian/llava-v1.6-34b", use_fast=False)         slow_tokenizer.add_tokens("<image>...

[View in documentation](test_modeling_llava.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_llava.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_llava.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_llava.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...: 1,         },         is_training=True,         vision_config={             "image_size": 8,             "patch...

[View in documentation](test_modeling_llava.py_docs.md)

### `vision_feature_layer`

Occurrences: 11

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         text_config={             "model_type...

[View in documentation](test_modeling_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_llava.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_llava.py_docs.md)

