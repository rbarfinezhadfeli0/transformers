# Keywords: test_modeling_qwen2_vl.py

**File**: `tests/models/qwen2_vl/test_modeling_qwen2_vl.py`
**Keywords extracted**: 169

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...t import requests  from transformers import (     AutoProcessor,     Qwen2VLConfig,     Qwen2VLForConditionalGene...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `Image`

Occurrences: 2

Context: ...h   if is_vision_available():     from PIL import Image   class Qwen2VLVisionText2TextModelTester:     de...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch Qwen2-VL model."""  import copy import gc import ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `Qwen2VLIntegrationTest`

Occurrences: 1

Context: ...orward(self):         pass   @require_torch class Qwen2VLIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `Qwen2VLModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Qwen2VLModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `Qwen2VLVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Qwen2VLVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ig.model_type, "qwen2_vl")          with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Qwen2VLForConditi...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...hw"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... class Qwen2VLVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 10

Context: ...pply_chat_template(self.messages, tokenize=False, add_generation_prompt=True)         inputs = self.processor(text=[text]...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...puts_for_common()         for model_class in self.all_generative_model_classes:             model = model_class(config).to(torch...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...r `Qwen2VLForConditionalGeneration`.     """      all_model_classes = (         (             Qwen2VLModel,          ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 10

Context: ...p="auto"         )          text = self.processor.apply_chat_template(self.messages, tokenize=False, add_generation_pro...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...t = model(**input_dict)             torch.testing.assert_close(                 generation_output.logits[0], for...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ..., :], rtol=1e-4, atol=1e-4             )      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     backend_empty_cache,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `base_config`

Occurrences: 9

Context: ...      base_config_dict = config.to_dict()         base_config = Qwen2VLConfig(**base_config_dict)          # Tr...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `base_config_dict`

Occurrences: 4

Context: ...er.prepare_config_and_inputs_for_common()         base_config_dict = config.to_dict()         base_config = Qwen2VLC...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         num_channels=3, ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...image_size=14,         text_config={             "bos_token_id": 0,             "eos_token_id": 1,             "...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Qwen2VLConfig, has_text_modality=False)      def ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `config_from_flat_dict`

Occurrences: 4

Context: ... {**text_config_dict, **base_config_dict}         config_from_flat_dict = Qwen2VLConfig(**flat_config_dict)         confi...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...n2VLVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Qwen2VLConfig, ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `cu_seq_lens`

Occurrences: 6

Context: ...                if fa_kwargs:                     cu_seq_lens = [0] + dummy_attention_mask.sum(1).tolist()     ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "cu_seq_lens_k": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...                   {                             "cu_seq_lens_q": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `curr_input_dict`

Occurrences: 10

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)             _ = model...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `demo_small`

Occurrences: 1

Context: ...res.oss-accelerate-overseas.aliyuncs.com/Qwen2-VL/demo_small.jpg"         self.image = Image.open(requests.get...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `device_map`

Occurrences: 7

Context: ...       "Qwen/Qwen2-VL-7B-Instruct", dtype="auto", device_map="auto"         )          text = self.processor.a...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 i...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ion_config={             "depth": 2,             "embed_dim": 32,             "hidden_act": "quick_gelu",    ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...fig={             "bos_token_id": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ...mages=[self.image], return_tensors="pt")          expected_input_ids = [151644, 8948, 198, 2610, 525, 264, 10950, 1784...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ...ids == inputs.input_ids[0].tolist()[:17]          expected_pixel_slice = torch.tensor(             [                 [0....

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `fa_kwargs`

Occurrences: 2

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_new_tokens = 30 ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_f...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `flat_config_dict`

Occurrences: 2

Context: ...ict = base_config_dict.pop("text_config")         flat_config_dict = {**text_config_dict, **base_config_dict}       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `forward_output`

Occurrences: 2

Context: ...e logits, because cache is not passed             forward_output = model(**input_dict)             torch.testing.a...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...p_dir)              loaded_config = Qwen2VLConfig.from_pretrained(tmp_dir)             self.assertEqual(loaded_conf...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `generation_output`

Occurrences: 2

Context: ...True(model.model.rope_deltas is None)             generation_output = model.generate(                 **input_dict, m...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...gth = seq_length + self.num_image_tokens      def get_config(self):         return Qwen2VLConfig(             ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...   EXPECTED_DECODED_TEXT = EXPECTED_DECODED_TEXTS.get_expectation()          self.assertEqual(DECODED_TEXT, EXPECTE...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...        vision_position_ids, deltas = model.model.get_rope_index(                     input_ids=inputs_dict["input...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...nput_ids"][~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  model = (        ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=Qwen2VLConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...": 1,             "pad_token_id": 2,             "hidden_act": "silu",             "hidden_size": 32,         ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...2,             "hidden_act": "silu",             "hidden_size": 32,             "vocab_size": 99,             "...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...    seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=14,         text_config=...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 16

Context: ...       "pixel_values": pixel_values,             "image_grid_thw": torch.tensor([[1, 1, 1]] * self.batch_size, dev...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...um_channels=3,         ignore_index=-100,         image_size=14,         text_config={             "bos_token_...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...      },         vision_start_token_id=3,         image_token_id=4,         video_token_id=5,         is_training=...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `input_dict`

Occurrences: 5

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...tokens - 1] = self.vision_start_token_id          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...": 32,             "vocab_size": 99,             "intermediate_size": 37,             "max_position_embeddings": 512,...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...VLForConditionalGeneration,     Qwen2VLModel,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...age_token_id=4,         video_token_id=5,         is_training=True,         vision_config={             "depth"...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...on,     Qwen2VLModel,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `loaded_config`

Occurrences: 2

Context: ...     config.save_pretrained(tmp_dir)              loaded_config = Qwen2VLConfig.from_pretrained(tmp_dir)         ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[inputs_dict["attention_mask"]...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...ts_dict["attention_mask"].bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]             if dummy_input.dtype in [torch.float...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...eq_lens, device=torch_device)                     max_length = cu_seq_lens.diff().max().item()                ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...ngth_q": max_length,                             "max_length_k": max_length,                         }          ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "max_length_q": max_length,                             "max_le...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...t = model.generate(                 **input_dict, max_new_tokens=4, return_dict_in_generate=True, output_logits=Tr...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...            "intermediate_size": 37,             "max_position_embeddings": 512,             "max_window_layers": 3,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "max_window_layers": 3,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...elu",             "hidden_size": 32,             "mlp_ratio": 4,             "num_heads": 4,             "pat...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `model_tester`

Occurrences: 7

Context: ...mposite = True      def setUp(self):         self.model_tester = Qwen2VLVisionText2TextModelTester(self)        ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...uts_for_common()          self.assertEqual(config.model_type, "qwen2_vl")          with tempfile.TemporaryDire...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...            "rope_parameters": {"type": "mrope", "mrope_section": [2, 1, 1]},         },         vision_start_tok...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "max_window_layers": 3,             "num_attention_heads": 4,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...ze": 32,             "mlp_ratio": 4,             "num_heads": 4,             "patch_size": 14,             "s...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...           "num_attention_heads": 4,             "num_hidden_layers": 2,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...cab_size = text_config["vocab_size"]         self.num_image_tokens = 32         self.seq_length = seq_length + self....

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "num_key_value_heads": 2,             "rope_theta": 10000,            ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=30, num_return_sequences=3)          EXPECTED_DECODED_TEXT = [            ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `one_img_length`

Occurrences: 3

Context: ...ize = config.vision_config.patch_size             one_img_length = (self.model_tester.image_size**2) // (patch_siz...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `output_logits`

Occurrences: 1

Context: ..., max_new_tokens=4, return_dict_in_generate=True, output_logits=True             )             self.assertTrue(mo...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 4

Context: ...     )                  # flatten                 padfree_inputs_dict = {                     "pixel_values": inputs_di...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...tio": 4,             "num_heads": 4,             "patch_size": 14,             "spatial_merge_size": 1,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": Qwen2VLForConditionalGen...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ... config.vision_config.temporal_patch_size         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...eeze(0),                 }                  # add position_ids                 vision_position_ids, deltas = mod...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._token_id=self.video_token_id,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...  )          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...import gc import tempfile import unittest  import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...      "embed_dim": 32,             "hidden_act": "quick_gelu",             "hidden_size": 32,             "mlp...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `requests`

Occurrences: 2

Context: ...rt tempfile import unittest  import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ... (     Expectations,     backend_empty_cache,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... backend_empty_cache,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...e,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...igger packed SDPA/FLEX/EAGER path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...(                 **input_dict, max_new_tokens=4, return_dict_in_generate=True, output_logits=True             )           ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ... self.processor(text=[text], images=[self.image], return_tensors="pt")          expected_input_ids = [151644, 8948...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `rope_deltas`

Occurrences: 3

Context: ...rch_device)              # Generate and make sure rope_deltas are not `None`             self.assertTrue(model....

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...        "tie_word_embeddings": True,             "rope_parameters": {"type": "mrope", "mrope_section": [2, 1, 1]}, ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "rope_theta": 10000,             "tie_word_embeddings": True,...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_text_config(self):         config...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...mporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir)              loaded_config = Qwen2VLConf...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...nalGeneration}      _is_composite = True      def setUp(self):         self.model_tester = Qwen2VLVisionT...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...s": 4,             "patch_size": 14,             "spatial_merge_size": 1,             "temporal_patch_size": 2,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...open(requests.get(url, stream=True).raw)      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ... Qwen2-VL model."""  import copy import gc import tempfile import unittest  import pytest import requests  f...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...            "spatial_merge_size": 1,             "temporal_patch_size": 2,         },     ):         self.parent = pare...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...=Qwen2VLConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...eason="CPU offload is not yet supported")     def test_cpu_offload(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...edforward chunking is not yet supported")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_forward_with_rope_deltas_cached`

Occurrences: 1

Context: ...l_values, image_grid_thw=image_grid_thw)      def test_forward_with_rope_deltas_cached(self):         """         Tests that Qwen2-VL co...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...al(loaded_config.model_type, "qwen2_vl")      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_model_parallelism(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass   @require_torch class Qwen2V...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...yet supported because in Qwen2VL models")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="G...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...kend_empty_cache(torch_device)      @slow     def test_small_model_integration_test(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_different_resolutions(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_flashatt2(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_batch_wo_image`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_wo_image(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_batch_wo_image_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_wo_image_flashatt2(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_small_model_integration_test_expand`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_expand(self):         model = Qwen2VLForConditionalGener...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_text_config`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_text_config(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...ignore_index=-100,         image_size=14,         text_config={             "bos_token_id": 0,             "eos...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `text_config_dict`

Occurrences: 2

Context: ...from old-format json, i.e. flat structure         text_config_dict = base_config_dict.pop("text_config")         fla...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `text_padfree_positions`

Occurrences: 4

Context: ...         )  # [3, bs*padfree-len]                 text_padfree_positions = torch.cat(                     [torch.arange(le...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `text_vocab_size`

Occurrences: 2

Context: ...      vocab_size = base_config.vocab_size         text_vocab_size = base_config.text_config.vocab_size         self...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ... 2,             "rope_theta": 10000,             "tie_word_embeddings": True,             "rope_parameters": {"type": "...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...")          with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir)     ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ts_for_common()         base_config_dict = config.to_dict()         base_config = Qwen2VLConfig(**base_conf...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `torch`

Occurrences: 26

Context: ...s_tensor, )   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort unittest  import pytest import requests  from transformers import (     AutoProcessor,     Qwen2VLConfig,   ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `unittest`

Occurrences: 10

Context: ..."""  import copy import gc import tempfile import unittest  import pytest import requests  from transformers...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...                res_padded = model(**inputs_dict, use_cache=False)                 res_padfree = model(**padf...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `video_token_id`

Occurrences: 6

Context: ...art_token_id=3,         image_token_id=4,         video_token_id=5,         is_training=True,         vision_confi...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...deo_token_id=5,         is_training=True,         vision_config={             "depth": 2,             "embed_dim"...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `vision_padfree_positions`

Occurrences: 2

Context: ...     )  # [3, bs, padded-seq-len]                 vision_padfree_positions = vision_position_ids[:, dummy_attention_mask.boo...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `vision_position_ids`

Occurrences: 2

Context: ...               # add position_ids                 vision_position_ids, deltas = model.model.get_rope_index(            ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 7

Context: ..., "mrope_section": [2, 1, 1]},         },         vision_start_token_id=3,         image_token_id=4,         video_token_...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...ilu",             "hidden_size": 32,             "vocab_size": 99,             "intermediate_size": 37,       ...

[View in documentation](test_modeling_qwen2_vl.py_docs.md)

