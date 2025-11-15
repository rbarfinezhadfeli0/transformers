# Keywords: test_modeling_aria.py

**File**: `tests/models/aria/test_modeling_aria.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AriaConfig`

Occurrences: 3

Context: ...  import requests  from transformers import (     AriaConfig,     AriaForConditionalGeneration,     AriaModel,...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaForConditionalGeneration`

Occurrences: 10

Context: ...s  from transformers import (     AriaConfig,     AriaForConditionalGeneration,     AriaModel,     AriaTextConfig,     AutoProce...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ... GPU memory for this tests") @require_torch class AriaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AriaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaModel`

Occurrences: 2

Context: ...AriaConfig,     AriaForConditionalGeneration,     AriaModel,     AriaTextConfig,     AutoProcessor,     AutoT...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaTextConfig`

Occurrences: 2

Context: ... AriaForConditionalGeneration,     AriaModel,     AriaTextConfig,     AutoProcessor,     AutoTokenizer,     BitsAn...

[View in documentation](test_modeling_aria.py_docs.md)

### `AriaVisionText2TextModelTester`

Occurrences: 2

Context: ...lava-vl.github.io/static/images/view.jpg"   class AriaVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_aria.py_docs.md)

### `AutoProcessor`

Occurrences: 7

Context: ...eneration,     AriaModel,     AriaTextConfig,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     i...

[View in documentation](test_modeling_aria.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...Model,     AriaTextConfig,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     is_torch_available, ...

[View in documentation](test_modeling_aria.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 8

Context: ...Config,     AutoProcessor,     AutoTokenizer,     BitsAndBytesConfig,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_aria.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_aria.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_aria.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_aria.py_docs.md)

### `Idefics3VisionConfig`

Occurrences: 2

Context: ...lable, ) from transformers.models.idefics3 import Idefics3VisionConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_aria.py_docs.md)

### `Image`

Occurrences: 11

Context: ...h   if is_vision_available():     from PIL import Image  # Used to be https://aria-vl.github.io/static/im...

[View in documentation](test_modeling_aria.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_aria.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Aria model."""  import unittest  import requests ...

[View in documentation](test_modeling_aria.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `AriaForConditiona...

[View in documentation](test_modeling_aria.py_docs.md)

### `__init__`

Occurrences: 1

Context: ..."   class AriaVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_aria.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ompts = [processor.apply_chat_template([message], add_generation_prompt=True) for message in messages]         images = [...

[View in documentation](test_modeling_aria.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ..., use_fast=False         )         slow_tokenizer.add_tokens("<image>", True)          fast_tokenizer = AutoTo...

[View in documentation](test_modeling_aria.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ... for `AriaForConditionalGeneration`.     """      all_model_classes = (AriaModel, AriaForConditionalGeneration) if is...

[View in documentation](test_modeling_aria.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...       },         ]          prompts = [processor.apply_chat_template([message], add_generation_prompt=True) for messag...

[View in documentation](test_modeling_aria.py_docs.md)

### `aria_moe_lm`

Occurrences: 1

Context: ...x_position_embeddings=60,             model_type="aria_moe_lm",             moe_intermediate_size=4,           ...

[View in documentation](test_modeling_aria.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...iate_size=4,             dropout=0.1,             attention_dropout=0.1,             initializer_range=0.02,         ...

[View in documentation](test_modeling_aria.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(1).to(torch_device)         input_...

[View in documentation](test_modeling_aria.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...             hidden_dropout_prob=0.1,             attention_probs_dropout_prob=0.1,             type_vocab_size=16,             ...

[View in documentation](test_modeling_aria.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...expectation()          decoded_output = processor.batch_decode(output, skip_special_tokens=True)         self.as...

[View in documentation](test_modeling_aria.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=13,         num_channels=3,         image_size=16...

[View in documentation](test_modeling_aria.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...oTokenizer.from_pretrained(             model_id, bos_token="<|startoftext|>", eos_token="<|endoftext|>", use...

[View in documentation](test_modeling_aria.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...essor.decode(output[0], skip_special_tokens=True, clean_up_tokenization_spaces=False)         self.assertEqual(             deco...

[View in documentation](test_modeling_aria.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_aria.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=AriaConfig, has_text_modality=False)      @unitte...

[View in documentation](test_modeling_aria.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...AriaVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=AriaConfig, has...

[View in documentation](test_modeling_aria.py_docs.md)

### `decoded_output`

Occurrences: 11

Context: ...del.generate(**inputs, max_new_tokens=20)         decoded_output = self.processor.decode(output[0], skip_special_t...

[View in documentation](test_modeling_aria.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=90, do_sample=False)         EXPECTED_DECODED_TEXT = Expectatio...

[View in documentation](test_modeling_aria.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...           model_id, bos_token="<|startoftext|>", eos_token="<|endoftext|>", use_fast=False         )        ...

[View in documentation](test_modeling_aria.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...a=5000000,             vocab_size=99,             eos_token_id=2,             head_dim=4,         ),         is_...

[View in documentation](test_modeling_aria.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...ode(output[0], skip_special_tokens=True)          expected_output = Expectations(             {                 (  ...

[View in documentation](test_modeling_aria.py_docs.md)

### `fast_tokenizer`

Occurrences: 3

Context: ...ow_tokenizer.add_tokens("<image>", True)          fast_tokenizer = AutoTokenizer.from_pretrained(             mode...

[View in documentation](test_modeling_aria.py_docs.md)

### `fim_prefix`

Occurrences: 12

Context: ... None): [                     "<|im_start|>user\n<fim_prefix><fim_suffix> <image>\n <image>\n USER: What's the...

[View in documentation](test_modeling_aria.py_docs.md)

### `fim_suffix`

Occurrences: 12

Context: ...                  "<|im_start|>user\n<fim_prefix><fim_suffix> <image>\n <image>\n USER: What's the difference ...

[View in documentation](test_modeling_aria.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_aria.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("rhymes-ai/Aria")         cleanup(torch_device, g...

[View in documentation](test_modeling_aria.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...           eos_token="<|endoftext|>",             from_slow=True,             legacy=False,         )        ...

[View in documentation](test_modeling_aria.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...d("rhymes-ai/Aria")         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_aria.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...TPUT = EXPECTED_OUTPUTS.get_expectation()         generate_ids = model.generate(**inputs, max_new_tokens=20)    ...

[View in documentation](test_modeling_aria.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...: vision_config.projection_dim         }      def get_config(self):         return AriaConfig(             tex...

[View in documentation](test_modeling_aria.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...on T4 / A10 if hasattr(torch_accelerator_module, "get_device_properties"):     if torch_accelerator_module.get_device_pro...

[View in documentation](test_modeling_aria.py_docs.md)

### `get_expectation`

Occurrences: 6

Context: ...lowing things:\n\n- The",             }         ).get_expectation()         self.assertEqual(decoded_output, expect...

[View in documentation](test_modeling_aria.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=AriaConfig, has_text_modality=False)      @unittest.skip(         reason="This ...

[View in documentation](test_modeling_aria.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ..._size=99,             eos_token_id=2,             head_dim=4,         ),         is_training=True,         v...

[View in documentation](test_modeling_aria.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...s=False,             use_labels=True,             hidden_act="gelu",             hidden_dropout_prob=0.1,     ...

[View in documentation](test_modeling_aria.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...=True,             hidden_act="gelu",             hidden_dropout_prob=0.1,             attention_probs_dropout_prob=0.1...

[View in documentation](test_modeling_aria.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...hoices=4,             pad_token_id=1,             hidden_size=32,             intermediate_size=16,            ...

[View in documentation](test_modeling_aria.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_aria.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...mage_size=16,         num_image_tokens=4,         ignore_index=-100,         image_token_index=9,         projec...

[View in documentation](test_modeling_aria.py_docs.md)

### `im_end`

Occurrences: 10

Context: ...<image>\n USER: Describe the image.\n ASSISTANT:<|im_end|>\n <|im_start|>assistant\n The first image featu...

[View in documentation](test_modeling_aria.py_docs.md)

### `im_start`

Occurrences: 18

Context: ...          ("cpu", None): [                     "<|im_start|>user\n<fim_prefix><fim_suffix> <image>\n <image>...

[View in documentation](test_modeling_aria.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...   batch_size=13,         num_channels=3,         image_size=16,         num_image_tokens=4,         ignore_in...

[View in documentation](test_modeling_aria.py_docs.md)

### `image_token_index`

Occurrences: 7

Context: ...mage_tokens=4,         ignore_index=-100,         image_token_index=9,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_aria.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...          type_sequence_label_size=2,             initializer_range=0.02,             num_labels=3,             num_c...

[View in documentation](test_modeling_aria.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_aria.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..._image_tokens] = config.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_aria.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...ken_id=1,             hidden_size=32,             intermediate_size=16,             max_position_embeddings=60,      ...

[View in documentation](test_modeling_aria.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...r,     AutoTokenizer,     BitsAndBytesConfig,     is_torch_available,     is_vision_available, ) from transformers.mod...

[View in documentation](test_modeling_aria.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...TextConfig(             seq_length=7,             is_training=True,             use_input_mask=True,           ...

[View in documentation](test_modeling_aria.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  BitsAndBytesConfig,     is_torch_available,     is_vision_available, ) from transformers.models.idefics3 import Idefi...

[View in documentation](test_modeling_aria.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ..._IDS))          output = model.generate(**inputs, max_new_tokens=20)         decoded_output = self.processor.decod...

[View in documentation](test_modeling_aria.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...32,             intermediate_size=16,             max_position_embeddings=60,             model_type="aria_moe_lm",        ...

[View in documentation](test_modeling_aria.py_docs.md)

### `model_id`

Occurrences: 15

Context: ...the preprocessing to replace what is used         model_id = "rhymes-ai/Aria"          model = AriaForCondit...

[View in documentation](test_modeling_aria.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = AriaVisionText2TextModelTester(self)         se...

[View in documentation](test_modeling_aria.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...          max_position_embeddings=60,             model_type="aria_moe_lm",             moe_intermediate_size=...

[View in documentation](test_modeling_aria.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...            model_type="aria_moe_lm",             moe_intermediate_size=4,             moe_num_experts=3,             moe...

[View in documentation](test_modeling_aria.py_docs.md)

### `moe_num_experts`

Occurrences: 1

Context: ...             moe_intermediate_size=4,             moe_num_experts=3,             moe_topk=2,             num_attent...

[View in documentation](test_modeling_aria.py_docs.md)

### `moe_topk`

Occurrences: 1

Context: ...ize=4,             moe_num_experts=3,             moe_topk=2,             num_attention_heads=2,            ...

[View in documentation](test_modeling_aria.py_docs.md)

### `multihead_attn`

Occurrences: 8

Context: ...Config(load_in_4bit=True, llm_int8_skip_modules=["multihead_attn"]),         )          prompt = "<|img|>\nUSER: W...

[View in documentation](test_modeling_aria.py_docs.md)

### `non_img_tokens`

Occurrences: 2

Context: ...sors="pt").to(model.device, model.dtype)          non_img_tokens = [             109, 3905, 2000, 93415, 4551, 116...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...um_experts=3,             moe_topk=2,             num_attention_heads=2,             num_experts_per_tok=3,            ...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...f,         parent,         batch_size=13,         num_channels=3,         image_size=16,         num_image_token...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...range=0.02,             num_labels=3,             num_choices=4,             pad_token_id=1,             hidden...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...2,             num_attention_heads=2,             num_experts_per_tok=3,             num_hidden_layers=2,             n...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...2,             num_experts_per_tok=3,             num_hidden_layers=2,             num_key_value_heads=2,            ...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...   num_channels=3,         image_size=16,         num_image_tokens=4,         ignore_index=-100,         image_token...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...k=3,             num_hidden_layers=2,             num_key_value_heads=2,             rope_theta=5000000,             vo...

[View in documentation](test_modeling_aria.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...,             initializer_range=0.02,             num_labels=3,             num_choices=4,             pad_tok...

[View in documentation](test_modeling_aria.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ocessor = AutoProcessor.from_pretrained(model_id, pad_token="<pad>")          prompts = [             "USER: ...

[View in documentation](test_modeling_aria.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ..._labels=3,             num_choices=4,             pad_token_id=1,             hidden_size=32,             interm...

[View in documentation](test_modeling_aria.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...ionConfig(             image_size=16,             patch_size=8,             num_channels=3,             is_tra...

[View in documentation](test_modeling_aria.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_aria.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...projector_patch_to_query_dict,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_aria.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_aria.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ...ing=True,             hidden_size=32,             projection_dim=4,             num_hidden_layers=2,             n...

[View in documentation](test_modeling_aria.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=9,         projector_hidden_act="gelu",         seq_length=7,         vision_feat...

[View in documentation](test_modeling_aria.py_docs.md)

### `projector_patch_to_query_dict`

Occurrences: 3

Context: ...= seq_length + self.num_image_tokens         self.projector_patch_to_query_dict = {             vision_config.image_size**2 // vi...

[View in documentation](test_modeling_aria.py_docs.md)

### `quantization_config`

Occurrences: 7

Context: ...rained(             "rhymes-ai/Aria",             quantization_config=BitsAndBytesConfig(load_in_4bit=True, llm_int8_sk...

[View in documentation](test_modeling_aria.py_docs.md)

### `raw_image`

Occurrences: 4

Context: ...out when I visit this place?\nASSISTANT:"         raw_image = Image.open(requests.get(IMAGE_OF_VIEW_URL, stre...

[View in documentation](test_modeling_aria.py_docs.md)

### `requests`

Occurrences: 11

Context: ...e PyTorch Aria model."""  import unittest  import requests  from transformers import (     AriaConfig,     A...

[View in documentation](test_modeling_aria.py_docs.md)

### `require_bitsandbytes`

Occurrences: 8

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_aria.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tions,     cleanup,     require_bitsandbytes,     require_torch,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_aria.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 8

Context: ...     require_bitsandbytes,     require_torch,     require_torch_large_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_aria.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...e_torch,     require_torch_large_accelerator,     require_vision,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_aria.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...s = self.processor(images=raw_image, text=prompt, return_tensors="pt").to(model.device, model.dtype)          non_...

[View in documentation](test_modeling_aria.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...2,             num_key_value_heads=2,             rope_theta=5000000,             vocab_size=99,             e...

[View in documentation](test_modeling_aria.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...x=9,         projector_hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="defaul...

[View in documentation](test_modeling_aria.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...able() else ()      _is_composite = True      def setUp(self):         self.model_tester = AriaVisionText...

[View in documentation](test_modeling_aria.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...decoded_output = self.processor.decode(output[0], skip_special_tokens=True)          expected_output = Expectations(   ...

[View in documentation](test_modeling_aria.py_docs.md)

### `slow_tokenizer`

Occurrences: 3

Context: ...elf):         model_id = "rhymes-ai/Aria"         slow_tokenizer = AutoTokenizer.from_pretrained(             mode...

[View in documentation](test_modeling_aria.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_batched_generation`

Occurrences: 1

Context: ...@require_vision     @require_bitsandbytes     def test_batched_generation(self):         # Skip multihead_attn for 4bit bec...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_generation_no_images`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_generation_no_images(self):         model_id = "rhymes-ai/Aria"       ...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_small_model_integration_test(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_small_model_integration_test_batch(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_small_model_integration_test_llama_batched`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_small_model_integration_test_llama_batched(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_small_model_integration_test_llama_batched_regression`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_small_model_integration_test_llama_batched_regression(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_small_model_integration_test_llama_single`

Occurrences: 1

Context: ...rge_accelerator     @require_bitsandbytes     def test_small_model_integration_test_llama_single(self):         # Let's make sure we test the prep...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_tokenizer_integration`

Occurrences: 1

Context: ...ssertListEqual(outputs, EXPECTED_OUTPUT)      def test_tokenizer_integration(self):         model_id = "rhymes-ai/Aria"       ...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ... model uses hidden states pre-norm"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ... model uses hidden states pre-norm"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ... model uses hidden states pre-norm"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   SKIP = False torch_accelera...

[View in documentation](test_modeling_aria.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_aria.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...cs3 import Idefics3VisionConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_aria.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...efault",         vision_feature_layer=-1,         text_config=AriaTextConfig(             seq_length=7,        ...

[View in documentation](test_modeling_aria.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...aConfig(             text_config=self.text_config.to_dict(),             vision_config=self.vision_config.t...

[View in documentation](test_modeling_aria.py_docs.md)

### `torch`

Occurrences: 4

Context: ... ids_tensor   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_aria.py_docs.md)

### `torch_accelerator_module`

Occurrences: 3

Context: ...eentrant_false(self):         pass   SKIP = False torch_accelerator_module = getattr(torch, torch_device) memory = 23  # ski...

[View in documentation](test_modeling_aria.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...ge_accelerator,     require_vision,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_aria.py_docs.md)

### `total_memory`

Occurrences: 1

Context: ...torch_accelerator_module.get_device_properties(0).total_memory / 1024**3 < memory:         SKIP = True   @unitte...

[View in documentation](test_modeling_aria.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...model."""  import unittest  import requests  from transformers import (     AriaConfig,     AriaForConditionalGe...

[View in documentation](test_modeling_aria.py_docs.md)

### `transformers.models.idefics3`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.models.idefics3 import Idefics3VisionConfig from transformers.tes...

[View in documentation](test_modeling_aria.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....models.idefics3 import Idefics3VisionConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_aria.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...=0.1,             type_vocab_size=16,             type_sequence_label_size=2,             initializer_range=0.02,           ...

[View in documentation](test_modeling_aria.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...    attention_probs_dropout_prob=0.1,             type_vocab_size=16,             type_sequence_label_size=2,      ...

[View in documentation](test_modeling_aria.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ting suite for the PyTorch Aria model."""  import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_aria.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...ken="<|startoftext|>", eos_token="<|endoftext|>", use_fast=False         )         slow_tokenizer.add_tokens...

[View in documentation](test_modeling_aria.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ...ngth=7,             is_training=True,             use_input_mask=True,             use_token_type_ids=False,      ...

[View in documentation](test_modeling_aria.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...            use_token_type_ids=False,             use_labels=True,             hidden_act="gelu",             ...

[View in documentation](test_modeling_aria.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...rue,             use_input_mask=True,             use_token_type_ids=False,             use_labels=True,             h...

[View in documentation](test_modeling_aria.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...m=4,         ),         is_training=True,         vision_config=Idefics3VisionConfig(             image_size=16, ...

[View in documentation](test_modeling_aria.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         text_config=AriaTextConfig(          ...

[View in documentation](test_modeling_aria.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ..._hidden_act="gelu",         seq_length=7,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_aria.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ds=2,             rope_theta=5000000,             vocab_size=99,             eos_token_id=2,             head_...

[View in documentation](test_modeling_aria.py_docs.md)

