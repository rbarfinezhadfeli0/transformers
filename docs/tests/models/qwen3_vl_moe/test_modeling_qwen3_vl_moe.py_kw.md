# Keywords: test_modeling_qwen3_vl_moe.py

**File**: `tests/models/qwen3_vl_moe/test_modeling_qwen3_vl_moe.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...st  import pytest  from transformers import (     AutoProcessor,     Qwen3VLMoeConfig,     Qwen3VLMoeForCondition...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen3VLMoe model."""  import copy import unittest...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeIntegrationTest`

Occurrences: 1

Context: ...f.assertIsNotNone(outputs)   @require_torch class Qwen3VLMoeIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Qwen3VLMoeModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionText2TextModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class Qwen3VLMoeVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Qwen3VLMoeForCond...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...hw"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ass Qwen3VLMoeVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 9

Context: ...emplate(             self.message, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt"      ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...Qwen3VLMoeForConditionalGeneration`.     """      all_model_classes = (         (             Qwen3VLMoeModel,       ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 9

Context: ..."auto"         )          inputs = self.processor.apply_chat_template(             self.message, tokenize=True, add_gen...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...t",             dtype=torch.bfloat16,             attn_implementation="flash_attention_2",             device_map="auto...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `batch_messages`

Occurrences: 2

Context: ...dtype="auto", device_map="auto"         )         batch_messages = [self.message] * 2         inputs = self.proces...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         num_channels=3, ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `batched_messages`

Occurrences: 8

Context: ...xt", "text": "Who are you?"}]},         ]         batched_messages = [self.message, message_wo_image]         inputs...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...image_size=16,         text_config={             "bos_token_id": 0,             "eos_token_id": 1,             "...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `coco_sample`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/coco_sample.png",                     },                     ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Qwen3VLMoeConfig, has_text_modality=False)      d...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...LMoeVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Qwen3VLMoeConfi...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `curr_input_dict`

Occurrences: 9

Context: ...cessful forward with no modifications             curr_input_dict = copy.deepcopy(input_dict)              # remove...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 1

Context: ...      "num_position_embeddings": 16,             "deepstack_visual_indexes": [0, 1],         },         image_token_id=3,   ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `device_map`

Occurrences: 9

Context: ...  "Qwen/Qwen3-VL-30B-A3B-Instruct", dtype="auto", device_map="auto"         )          inputs = self.processor...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `do_sample`

Occurrences: 9

Context: ...put = model.generate(**inputs, max_new_tokens=30, do_sample=False)         EXPECTED_DECODED_TEXT = "user\nWha...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...fig={             "bos_token_id": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ..._dict=True, return_tensors="pt"         )         expected_input_ids = [151644, 872, 198, 151652, 151655, 151655, 1516...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ..._ids, inputs.input_ids[0].tolist()[:17])          expected_pixel_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `fixtures_videos`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4"]         messages = [   ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_f...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `frame_idx`

Occurrences: 4

Context: ...arated by a vision_start_token_id             for frame_idx in range(patch_T):                 input_ids[b, i...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...ect=True)          self.processor = AutoProcessor.from_pretrained("Qwen/Qwen3-VL-30B-A3B-Instruct")         self.pr...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)          self.processor = AutoProcessor.fro...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...        "in_chans": 3,             "hidden_act": "gelu_pytorch_tanh",             "intermediate_size": 32,           ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...gth = seq_length + self.num_image_tokens      def get_config(self):         return Qwen3VLMoeConfig(          ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ConfigTester(self, config_class=Qwen3VLMoeConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...": 1,             "pad_token_id": 2,             "hidden_act": "silu",             "hidden_size": 32,         ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...2,             "hidden_act": "silu",             "hidden_size": 32,             "vocab_size": 99,             "...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...    seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=16,         text_config=...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 12

Context: ...       "pixel_values": pixel_values,             "image_grid_thw": torch.tensor([[1, 1, 1]] * self.batch_size, dev...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...um_channels=3,         ignore_index=-100,         image_size=16,         text_config={             "bos_token_...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...stack_visual_indexes": [0, 1],         },         image_token_id=3,         video_token_id=4,         vision_start...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ... patches_per_video,                 # second dim: in_channels * temporal_patch_size * patch_size^2             ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ...ion_config={             "depth": 2,             "in_chans": 3,             "hidden_act": "gelu_pytorch_tanh...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ..._tokens - 1] = self.vision_start_token_id         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `insertion_point`

Occurrences: 5

Context: ...kens] = self.model_tester.video_token_id          insertion_point = self.model_tester.num_image_tokens          sel...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...": 32,             "vocab_size": 99,             "intermediate_size": 37,             "max_position_embeddings": 512,...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...orConditionalGeneration,     Qwen3VLMoeModel,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...n_id=6,         tie_word_embeddings=True,         is_training=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...Qwen/Qwen3-VL-30B-A3B-Instruct", max_image_size={"longest_edge": 50176}         )         model = Qwen3VLMoeForC...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `max_image_size`

Occurrences: 1

Context: ...ed(             "Qwen/Qwen3-VL-30B-A3B-Instruct", max_image_size={"longest_edge": 50176}         )         model =...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=30, do_sample=False)         EXPECTED_DECODED_TEX...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...            "intermediate_size": 37,             "max_position_embeddings": 512,             "model_type": "qwen3_vl_moe", ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `message_wo_image`

Occurrences: 4

Context: ...dtype="auto", device_map="auto"         )         message_wo_image = [             {"role": "user", "content": [{"ty...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `model_tester`

Occurrences: 22

Context: ... else ()     )      def setUp(self):         self.model_tester = Qwen3VLMoeVisionText2TextModelTester(self)     ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...     "max_position_embeddings": 512,             "model_type": "qwen3_vl_moe",             "num_attention_head...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "moe_intermediate_size": 16,             "num_experts_per_tok": 4,      ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...e_type": "default", "mrope_section": [16, 8, 8], "mrope_interleaved": True},         },         vision_config={      ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...     "rope_parameters": {"rope_type": "default", "mrope_section": [16, 8, 8], "mrope_interleaved": True},        ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...       "model_type": "qwen3_vl_moe",             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ate(**inputs, max_new_tokens=30, do_sample=False, num_beams=2, num_return_sequences=2)          EXPECTED_DECO...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...           "num_experts_per_tok": 4,             "num_experts": 8,             "rope_theta": 10000,            ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...        "moe_intermediate_size": 16,             "num_experts_per_tok": 4,             "num_experts": 8,             "r...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...: 32,             "hidden_size": 32,             "num_heads": 4,             "patch_size": 16,             "s...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...           "num_key_value_heads": 2,             "num_hidden_layers": 2,             "moe_intermediate_size": 16,    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...        self.image_size = image_size         self.num_image_tokens = 32         self.seq_length = seq_length + self....

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...      [                 # first dim: batch_size * num_patches                 B * patches_per_video,           ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_position_embeddings`

Occurrences: 1

Context: ...           "temporal_patch_size": 2,             "num_position_embeddings": 16,             "deepstack_visual_indexes": [0,...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ... max_new_tokens=30, do_sample=False, num_beams=2, num_return_sequences=2)          EXPECTED_DECODED_TEXT = [            ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `one_img_length`

Occurrences: 3

Context: ...ize = config.vision_config.patch_size             one_img_length = (self.model_tester.image_size**2) // (patch_siz...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...            "intermediate_size": 32,             "out_hidden_size": 32,             "hidden_size": 32,             ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...B-A3B-Instruct")         self.processor.tokenizer.padding_side = "left"         self.message = [             {  ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ...ze": 32,             "num_heads": 4,             "patch_size": 16,             "spatial_merge_size": 1,       ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `patches_per_video`

Occurrences: 3

Context: ....image_size // P         patch_T = F // T         patches_per_video = patch_T * patch_H * patch_W         pathed_per_...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `pathed_per_frame`

Occurrences: 4

Context: ...s_per_video = patch_T * patch_H * patch_W         pathed_per_frame = patch_H * patch_W         pixel_values_videos =...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ... config.vision_config.temporal_patch_size         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 4

Context: ...     pathed_per_frame = patch_H * patch_W         pixel_values_videos = floats_tensor(             [                 # ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ings=self.tie_word_embeddings,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...  )          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...oe model."""  import copy import unittest  import pytest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `return_dict`

Occurrences: 9

Context: ...ssage, tokenize=True, add_generation_prompt=True, return_dict=True, return_tensors="pt"         )         expec...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...ue, add_generation_prompt=True, return_dict=True, return_tensors="pt"         )         expected_input_ids = [1516...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...        "tie_word_embeddings": True,             "rope_parameters": {"rope_type": "default", "mrope_section": [16, ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...k": 4,             "num_experts": 8,             "rope_theta": 10000,             "tie_word_embeddings": True,...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...beddings": True,             "rope_parameters": {"rope_type": "default", "mrope_section": [16, 8, 8], "mrope_...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else ()     )      def setUp(self):         self.model_tester = Qwen3VLMoeVisi...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...s": 4,             "patch_size": 16,             "spatial_merge_size": 1,             "temporal_patch_size": 2,       ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...              ],             }         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 6

Context: ...            "spatial_merge_size": 1,             "temporal_patch_size": 2,             "num_position_embeddings": 16,  ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...en3VLMoeConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_small_model_integration_test(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_different_resolutions(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_flashatt2(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_batch_wo_image`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_wo_image(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_batch_wo_image_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_wo_image_flashatt2(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_expand`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_expand(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_expand_with_video`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_expand_with_video(self):         model = Qwen3VLMoeForConditionalGe...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_small_model_integration_test_with_video`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_with_video(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `test_video_forward`

Occurrences: 1

Context: ...e_grid_thw=image_grid_thw,             )      def test_video_forward(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `text_config`

Occurrences: 19

Context: ...ignore_index=-100,         image_size=16,         text_config={             "bos_token_id": 0,             "eos...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ... 8,             "rope_theta": 10000,             "tie_word_embeddings": True,             "rope_parameters": {"rope_typ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `torch`

Occurrences: 14

Context: ...s_tensor, )   if is_torch_available():     import torch   class Qwen3VLMoeVisionText2TextModelTester:    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... import copy import unittest  import pytest  from transformers import (     AutoProcessor,     Qwen3VLMoeConfig,...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...  Qwen3VLMoeModel,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... PyTorch Qwen3VLMoe model."""  import copy import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 4

Context: ...  C * T * (P**2),             ]         )         video_grid_thw = torch.tensor([[1, patch_H, patch_W] for _ in ra...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `video_token_id`

Occurrences: 9

Context: ... 1],         },         image_token_id=3,         video_token_id=4,         vision_start_token_id=5,         visio...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...e": "video",                             "video": video_url,                         },                      ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `video_urls`

Occurrences: 2

Context: ...is the video? Describe the it in short."]         video_urls = ["https://huggingface.co/datasets/hf-internal-t...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...], "mrope_interleaved": True},         },         vision_config={             "depth": 2,             "in_chans":...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `vision_end_token_id`

Occurrences: 5

Context: ...en_id=4,         vision_start_token_id=5,         vision_end_token_id=6,         tie_word_embeddings=True,         is_t...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 10

Context: ...age_token_id=3,         video_token_id=4,         vision_start_token_id=5,         vision_end_token_id=6,         tie_wor...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...ilu",             "hidden_size": 32,             "vocab_size": 99,             "intermediate_size": 37,       ...

[View in documentation](test_modeling_qwen3_vl_moe.py_docs.md)

