# Keywords: test_modeling_glm4v_moe.py

**File**: `tests/models/glm4v_moe/test_modeling_glm4v_moe.py`
**Keywords extracted**: 146

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...y import unittest  from transformers import (     AutoProcessor,     Glm4vMoeConfig,     Glm4vMoeForConditionalGe...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `Glm4vMoeIntegrationTest`

Occurrences: 1

Context: ...out_embeds, out_ids)   @require_torch @slow class Glm4vMoeIntegrationTest(unittest.TestCase):     model = None      @classm...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `Glm4vMoeModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Glm4vMoeModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `Glm4vMoeVisionText2TextModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class Glm4vMoeVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GLM-4.1V model."""  import copy import unittest  ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (Glm4vMoeModel, Glm4vMo...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class Glm4vMoeVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ...emplate(             self.message, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt"      ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (Glm4vMoeModel, Glm4vMoeForConditionalGeneratio...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 4

Context: ...ation_test(self):         inputs = self.processor.apply_chat_template(             self.message, tokenize=True, add_gen...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ts_embeds, **inputs)[0]             torch.testing.assert_close(out_embeds, out_ids)   @require_torch @slow class...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...V",             dtype=torch.bfloat16,             attn_implementation="flash_attention_2",             device_map="auto...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...  ]  # fmt: skip         decoded = self.processor.batch_decode(output, skip_special_tokens=True)         decoded...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `batch_messages`

Occurrences: 6

Context: ...h(self):         model = self.get_model()         batch_messages = [self.message, self.message2, self.message_wo_i...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         num_channels=3, ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...        "tie_word_embeddings": True,             "bos_token_id": 0,             "eos_token_id": 0,             "...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `coco_sample`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/coco_sample.png",                     },                     ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Glm4vMoeConfig, has_text_modality=False)      def...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...vMoeVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Glm4vMoeConfig,...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...ids             "decoder_input_ids",             "decoder_attention_mask",             # we'll set cache use in each test ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...els to start from filled decoder ids             "decoder_input_ids",             "decoder_attention_mask",          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...                "zai-org/GLM-4.5V", dtype="auto", device_map="auto"             )         return cls.model    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...True,             "bos_token_id": 0,             "eos_token_id": 0,             "pad_token_id": 0,             "...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ..._dict=True, return_tensors="pt"         )         expected_input_ids = [151331, 151333, 151336, 198, 151339, 151363, 1...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ...ids == inputs.input_ids[0].tolist()[:17]          expected_pixel_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `filled`

Occurrences: 1

Context: ...e don't want encoder-decoder models to start from filled decoder ids             "decoder_input_ids",     ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `filtered_image_length`

Occurrences: 2

Context: ...ch_size = config.vision_config.patch_size         filtered_image_length = batch_size * (self.model_tester.image_size**2) ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `filtered_inputs_dict`

Occurrences: 3

Context: ..._tester.image_size**2) // (patch_size**2)         filtered_inputs_dict = {             k: v[:batch_size, ...] if isinsta...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `fixtures_videos`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4"         self.video_messa...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...onfig.eos_token_id = None         text_gen_config.forced_eos_token_id = None          return config, filtered_inputs_di...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...     cls.model = Glm4vMoeForConditionalGeneration.from_pretrained(                 "zai-org/GLM-4.5V", dtype="auto"...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `gc_collect`

Occurrences: 3

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def setUp(self):         cleanup(torch...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...f.topk_group = text_config["topk_group"]      def get_config(self):         return Glm4vMoeConfig(            ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inputs["image_grid_thw"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `get_model`

Occurrences: 3

Context: ...Case):     model = None      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...th-based checks)         text_gen_config = config.get_text_config(decoder=True)         if text_gen_config.eos_toke...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=Glm4vMoeConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...,             "output_channels": 64,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...nfig={             "vocab_size": 99,             "hidden_size": 16,             "intermediate_size": 22,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...    seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=112,         video_start...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `image_end_token_id`

Occurrences: 7

Context: ...ken_id=4,         image_start_token_id=5,         image_end_token_id=6,         image_token_id=7,         video_token_...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 3

Context: ...       "pixel_values": pixel_values,             "image_grid_thw": torch.tensor(                 [[1, patches_per_...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...um_channels=3,         ignore_index=-100,         image_size=112,         video_start_token_id=3,         vide...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `image_start_token_id`

Occurrences: 7

Context: ...token_id=3,         video_end_token_id=4,         image_start_token_id=5,         image_end_token_id=6,         image_to...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...token_id=5,         image_end_token_id=6,         image_token_id=7,         video_token_id=8,         is_training=...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `input_keys_to_ignore`

Occurrences: 2

Context: ...del input dictionary for generation tests         input_keys_to_ignore = [             # we don't want to mask attention...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...per_side = self.image_size // patch_size          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ... model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input_ids)             with torch.no_grad...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...: 99,             "hidden_size": 16,             "intermediate_size": 22,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...eForConditionalGeneration,     Glm4vMoeModel,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...age_token_id=7,         video_token_id=8,         is_training=True,         text_config={             "vocab_si...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...zai-org/GLM-4.5V", size={"shortest_edge": 10800, "longest_edge": 10800}         )         self.message = [      ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `max_image_size`

Occurrences: 1

Context: ...AutoProcessor.from_pretrained("zai-org/GLM-4.5V", max_image_size={"longest_edge": 50176})         model = self.get...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ... or not         output = model.generate(**inputs, max_new_tokens=10)          EXPECTED_DECODED_TEXT = [           ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...4,             "hidden_act": "silu",             "max_position_embeddings": 512,             "rope_parameters": {"type": "d...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `message_wo_image`

Occurrences: 3

Context: ...          ],             }         ]         self.message_wo_image = [             {"role": "user", "content": [{"ty...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...lGeneration) if is_torch_available() else ()      model_split_percents = [0.7, 0.9]  # model too big to split at 0.5    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...mposite = True      def setUp(self):         self.model_tester = Glm4vMoeVisionText2TextModelTester(self)       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...          "rope_parameters": {"type": "default", "mrope_section": [1, 1]},             "rope_theta": 10000,      ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `n_group`

Occurrences: 3

Context: ...,             "n_shared_experts": 1,             "n_group": 1,             "topk_group": 1,             "nu...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 3

Context: ...": 0,             "pad_token_id": 0,             "n_routed_experts": 8,             "n_shared_experts": 1,          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 3

Context: ...,             "n_routed_experts": 8,             "n_shared_experts": 1,             "n_group": 1,             "topk_...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._embeds"] = wte(input_ids)             with torch.no_grad():                 model(**inputs)[0]      def te...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 2,             "num_key_value_heads": 1,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ...up": 1,             "topk_group": 1,             "num_experts_per_tok": 8,         },         vision_config={          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...            "intermediate_size": 22,             "num_hidden_layers": 2,             "num_attention_heads": 2,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...cab_size = text_config["vocab_size"]         self.num_image_tokens = 64         self.seq_length = seq_length + self....

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 2,             "num_key_value_heads": 1,             "output_channels": 64,          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...input_ids=input_ids, **inputs)[0]                 out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...ilu",             "hidden_size": 48,             "out_hidden_size": 16,             "intermediate_size": 22,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...            with torch.no_grad():                 out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...           "num_key_value_heads": 1,             "output_channels": 64,             "hidden_act": "silu",          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...": 0,             "eos_token_id": 0,             "pad_token_id": 0,             "n_routed_experts": 8,          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `patch_len`

Occurrences: 1

Context: ..._tests()      # Glm4vMoe has images shaped as (bs*patch_len, dim) so we can't slice to batches in generate   ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...            "intermediate_size": 22,             "patch_size": 14,             "spatial_merge_size": 1,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `patches_per_side`

Occurrences: 3

Context: ...ch_size = config.vision_config.patch_size         patches_per_side = self.image_size // patch_size          inputs_d...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `pixel_values`

Occurrences: 10

Context: ... config.vision_config.temporal_patch_size         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...en_id=self.image_end_token_id,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...  )          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ... so we can't slice to batches in generate     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs_dict ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     ru...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     run_first,     slow, ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     run_first,     slow,     torch_device, )  fr...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...ssage, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt"         )         expec...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ue, add_generation_prompt=True, return_dict=True, return_tensors="pt"         )         expected_input_ids = [1513...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "rope_parameters": {"type": "default", "mrope_section": [1, 1]},  ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ..."default", "mrope_section": [1, 1]},             "rope_theta": 10000,             "tie_word_embeddings": True,...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      # Glm4vMoe has images shaped as (bs*patch_...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `run_first`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     run_first,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...to split at 0.5     _is_composite = True      def setUp(self):         self.model_tester = Glm4vMoeVision...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...retrained(             "zai-org/GLM-4.5V", size={"shortest_edge": 10800, "longest_edge": 10800}         )        ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...    decoded = self.processor.batch_decode(output, skip_special_tokens=True)         decoded = [x.replace("<|image|>", "...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...": 22,             "patch_size": 14,             "spatial_merge_size": 1,             "temporal_patch_size": 2,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...              ],             }         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       return cls.model      @classmethod     def tearDownClass(cls):         if hasattr(cls, "model"):          ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...            "spatial_merge_size": 1,             "temporal_patch_size": 2,         },     ):         self.parent = pare...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...Glm4vMoeConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...s, weight_indices = torch.where(mask)`.")     def test_generate_compilation_all_outputs(self):         pass      @unittest.skip("Error wi...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ... @unittest.skip("Error with compilation")     def test_generate_from_inputs_embeds_with_static_cache(self):         pass      def test_inputs_embeds(s...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ds_with_static_cache(self):         pass      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...ad():                 model(**inputs)[0]      def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...   @unittest.skip(reason="Size mismatch")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip("GLM4's m...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...n="No available kernels - not supported")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_small_model_integration_test(self):         inputs = self.processor.apply_chat...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...el_values[:6, :3], atol=1e-4, rtol=1e-4)      def test_small_model_integration_test_batch(self):         model = self.get_model()         b...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...require_flash_attn     @require_torch_gpu     def test_small_model_integration_test_batch_flashatt2(self):         model = Glm4vMoeForConditionalGene...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_small_model_integration_test_with_video`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_with_video(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `text_config`

Occurrences: 17

Context: ...deo_token_id=8,         is_training=True,         text_config={             "vocab_size": 99,             "hidd...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `text_gen_config`

Occurrences: 9

Context: ...ing (would break for length-based checks)         text_gen_config = config.get_text_config(decoder=True)         if...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...]},             "rope_theta": 10000,             "tie_word_embeddings": True,             "bos_token_id": 0,           ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `token_indices`

Occurrences: 1

Context: ...    @unittest.skip("GLM4's moe is not compatible `token_indices, weight_indices = torch.where(mask)`.")     def t...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `topk_group`

Occurrences: 3

Context: ...perts": 1,             "n_group": 1,             "topk_group": 1,             "num_experts_per_tok": 8,       ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `torch`

Occurrences: 13

Context: ...s_tensor, )   if is_torch_available():     import torch   class Glm4vMoeVisionText2TextModelTester:     d...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...  require_torch_gpu,     run_first,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...4.1V model."""  import copy import unittest  from transformers import (     AutoProcessor,     Glm4vMoeConfig,  ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...    Glm4vMoeModel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...he PyTorch GLM-4.1V model."""  import copy import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...t cache use in each test differently             "use_cache",             # Ignore labels if it is in the inp...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `video_end_token_id`

Occurrences: 6

Context: ...size=112,         video_start_token_id=3,         video_end_token_id=4,         image_start_token_id=5,         image_...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `video_messages`

Occurrences: 2

Context: ...ures_videos/resolve/main/tennis.mp4"         self.video_messages = [             {                 "role": "user",...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `video_start_token_id`

Occurrences: 6

Context: ...gnore_index=-100,         image_size=112,         video_start_token_id=3,         video_end_token_id=4,         image_st...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `video_token_id`

Occurrences: 6

Context: ...end_token_id=6,         image_token_id=7,         video_token_id=8,         is_training=True,         text_config=...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...        question = "Describe this video."         video_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...     "num_experts_per_tok": 8,         },         vision_config={             "depth": 2,             "hidden_act...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...training=True,         text_config={             "vocab_size": 99,             "hidden_size": 16,             ...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

### `weight_indices`

Occurrences: 1

Context: ...kip("GLM4's moe is not compatible `token_indices, weight_indices = torch.where(mask)`.")     def test_generate_com...

[View in documentation](test_modeling_glm4v_moe.py_docs.md)

