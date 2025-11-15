# Keywords: test_modeling_ovis2.py

**File**: `tests/models/ovis2/test_modeling_ovis2.py`
**Keywords extracted**: 107

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...  import requests  from transformers import (     AutoProcessor,     Ovis2Config,     Ovis2ForConditionalGenerati...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `Image`

Occurrences: 5

Context: ...h   if is_vision_available():     from PIL import Image   class Ovis2VisionText2TextModelTester:     def ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `Ovis2IntegrationTest`

Occurrences: 1

Context: ...out_embeds, out_ids)   @require_torch @slow class Ovis2IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `Ovis2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Ovis2ModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `Ovis2VisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Ovis2VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Ovis2ForCondition...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class Ovis2VisionText2TextModelTester:     def __init__(         self,         parent,         seq_length...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...self.processor.apply_chat_template(self.messages, add_generation_prompt=True, tokenize=False)      def tearDown(self):   ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...for `Ovis2ForConditionalGeneration`.     """      all_model_classes = (         (             Ovis2Model,            ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...   }         ]         self.text = self.processor.apply_chat_template(self.messages, add_generation_prompt=True, tokeni...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ts_embeds, **inputs)[0]             torch.testing.assert_close(out_embeds, out_ids)   @require_torch @slow class...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...            "intermediate_size": 54,             "attention_dropout": 0.0,             "hidden_act": "silu",         ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...mage_seq_length] = config.image_token_id          attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...         self.ignore_id = ignore_id          self.batch_size = 3         self.num_channels = 3      def get_co...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Ovis2Config, has_text_modality=False)      def te...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...vis2VisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Ovis2Config, ha...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `device_map`

Occurrences: 5

Context: ...      "thisisiron/Ovis2-2B-hf", dtype="bfloat16", device_map=torch_device         )          inputs = self.pro...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained(             "thisisiron/Ovis2-2B-hf",         ) ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size = 3         self.num_channels = 3      def get_config(self):         return Ovis2Config(             te...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...l inputs["pixel_values"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er = ConfigTester(self, config_class=Ovis2Config, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...            "intermediate_size": 54,             "hidden_act": "gelu",             "max_position_embeddings": ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ... True,             "vocab_size": 99,             "hidden_size": 64,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `hidden_stride`

Occurrences: 2

Context: ...ilu",             "qkv_bias": False,             "hidden_stride": 2,             "tokenize_function": "softmax", ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `ignore_id`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=64,         ignore_id=-100,     ):         self.parent = parent        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `image_seq_length`

Occurrences: 4

Context: ...      self.hidden_size = hidden_size         self.image_seq_length = (             vision_config["image_size"] // (v...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...aining=True,         vision_config={             "image_size": 32,             "patch_size": 8,             "n...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...tokenize_function": "softmax",         },         image_token_id=1,         visual_indicator_token_ids=[],        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...     "max_position_embeddings": 580,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...        vocab_range = self.vocab_size - 2         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `inputs_batched`

Occurrences: 2

Context: ...quests.get(lowres_url, stream=True).raw)          inputs_batched = self.processor(             text=[self.text, se...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... self.image_seq_length] = self.ignore_id          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ... model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input_ids)              with torch.no_gra...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `inputs_single`

Occurrences: 2

Context: ...      ).to(torch_device, torch.bfloat16)          inputs_single = self.processor(text=self.text, images=self.imag...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_key_value_heads": 4,             "intermediate_size": 54,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...vis2ForConditionalGeneration,     Ovis2Model,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...qwen2",             "seq_length": 7,             "is_training": True,             "use_labels": True,          ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...tion,     Ovis2Model,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `lowres_img`

Occurrences: 4

Context: ...rg/val2014/COCO_val2014_000000537955.jpg"         lowres_img = Image.open(requests.get(lowres_url, stream=True...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `lowres_url`

Occurrences: 4

Context: ...at16", device_map=torch_device         )          lowres_url = "http://images.cocodataset.org/val2014/COCO_val...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=64)         EXPECTED_DECODED_TEXT = 'system\nYou ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...4,             "hidden_act": "gelu",             "max_position_embeddings": 580,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...mposite = True      def setUp(self):         self.model_tester = Ovis2VisionText2TextModelTester(self)         s...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... seq_length=7,         text_config={             "model_type": "qwen2",             "seq_length": 7,          ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)      # overwri...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 4,       ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...e": 32,             "patch_size": 8,             "num_channels": 3,             "hidden_size": 64,             "...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 64,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 4,             "intermediate_size": 54,        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "pad_token_id": 0,         },   ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...input_ids=input_ids, **inputs)[0]                 out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...            with torch.no_grad():                 out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `output_batched`

Occurrences: 2

Context: ...  torch_device, torch.bfloat16         )          output_batched = model.generate(**inputs_batched, max_new_tokens...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `output_single`

Occurrences: 2

Context: ...rate(**inputs_batched, max_new_tokens=50)         output_single = model.generate(**inputs_single, max_new_tokens=...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...: 0.02,             "num_labels": 3,             "pad_token_id": 0,         },         is_training=True,        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...nfig={             "image_size": 32,             "patch_size": 8,             "num_channels": 3,             "...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": Ovis2ForConditionalGener...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ... hidden_size=self.hidden_size,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `prompt_image`

Occurrences: 1

Context: ...(requests.get(url, stream=True).raw)         self.prompt_image = ""         self.messages = [             {     ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ...0,             "hidden_act": "silu",             "qkv_bias": False,             "hidden_stride": 2,         ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `requests`

Occurrences: 5

Context: ...tions under the License.  import unittest  import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...self.processor(images=self.image, text=self.text, return_tensors="pt").to(             torch_device, torch.bfloat1...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_inputs_embeds(self):         conf...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f __init__(         self,         parent,         seq_length=7,         text_config={             "model_type"...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...lable() else {}     _is_composite = True      def setUp(self):         self.model_tester = Ovis2VisionTex...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ..._generation_prompt=True, tokenize=False)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ss=Ovis2Config, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...models require pixel_values to be present     def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(self):         model = Ovis2ForConditionalGenerat...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch(self):         model = Ovis2ForConditionalGenerat...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch_different_resolutions(self):         model = Ovis2ForConditionalGenerat...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_small_model_integration_test_batch_matches_single`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch_matches_single(self):         model = Ovis2ForConditionalGenerat...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_small_model_integration_test_multi_image`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_multi_image(self):         # related to (#29835)         mode...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...lf,         parent,         seq_length=7,         text_config={             "model_type": "qwen2",             ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `tokenize_function`

Occurrences: 1

Context: ...lse,             "hidden_stride": 2,             "tokenize_function": "softmax",         },         image_token_id=1,...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `torch`

Occurrences: 15

Context: ...s_tensor, )   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... License.  import unittest  import requests  from transformers import (     AutoProcessor,     Ovis2Config,     ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...: 0,         },         is_training=True,         vision_config={             "image_size": 32,             "patc...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `visual_indicator_token_ids`

Occurrences: 5

Context: ...ax",         },         image_token_id=1,         visual_indicator_token_ids=[],         vocab_size=99,         hidden_size=64...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `vocab_range`

Occurrences: 2

Context: ...config, pixel_values = config_and_inputs          vocab_range = self.vocab_size - 2         input_ids = ids_ten...

[View in documentation](test_modeling_ovis2.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...rue,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 64,             ...

[View in documentation](test_modeling_ovis2.py_docs.md)

