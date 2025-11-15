# Keywords: test_modeling_qwen2_5_vl.py

**File**: `tests/models/qwen2_5_vl/test_modeling_qwen2_5_vl.py`
**Keywords extracted**: 189

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...t import requests  from transformers import (     AutoProcessor,     Qwen2_5_VLConfig,     Qwen2_5_VLForCondition...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...2_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `Image`

Occurrences: 3

Context: ...h   if is_vision_available():     from PIL import Image   class Qwen2_5_VLVisionText2TextModelTester:    ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...tes...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ...dd_generation_prompt=True)          with tempfile.NamedTemporaryFile(suffix=".mp4") as f:             f.write(requests...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch Qwen2.5-VL model."""  import copy import tempfile...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLIntegrationTest`

Occurrences: 1

Context: ...orward(self):         pass   @require_torch class Qwen2_5_VLIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Qwen2_5_VLModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Qwen2_5_VLVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ....model_type, "qwen2_5_vl")          with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Qwen2_5_VLForCond...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...hw"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `VideoCapture`

Occurrences: 1

Context: ...tent)             f.flush()             cap = cv2.VideoCapture(f.name)              frames = []             whil...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ass Qwen2_5_VLVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 11

Context: ...pply_chat_template(self.messages, tokenize=False, add_generation_prompt=True)         inputs = self.processor(text=[text]...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...x_new_tokens = 30         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...Qwen2_5_VLForConditionalGeneration`.     """      all_model_classes = (         (             Qwen2_5_VLModel,       ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 11

Context: ...p="auto"         )          text = self.processor.apply_chat_template(self.messages, tokenize=False, add_generation_pro...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...           self.assertIsNotNone(outputs)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `base_config`

Occurrences: 9

Context: ...      base_config_dict = config.to_dict()         base_config = Qwen2_5_VLConfig(**base_config_dict)          #...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `base_config_dict`

Occurrences: 4

Context: ...er.prepare_config_and_inputs_for_common()         base_config_dict = config.to_dict()         base_config = Qwen2_5_...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         num_channels=3, ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ignore_index=-100,         image_size=14,         bos_token_id=0,         eos_token_id=1,         pad_token_id=2...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Qwen2_5_VLConfig, has_text_modality=False)      d...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `config_from_flat_dict`

Occurrences: 4

Context: ... {**text_config_dict, **base_config_dict}         config_from_flat_dict = Qwen2_5_VLConfig(**flat_config_dict)         co...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...5_VLVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Qwen2_5_VLConfi...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `cu_seq_lens`

Occurrences: 6

Context: ...                if fa_kwargs:                     cu_seq_lens = [0] + dummy_attention_mask.sum(1).tolist()     ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "cu_seq_lens_k": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...                   {                             "cu_seq_lens_q": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `curr_input_dict`

Occurrences: 9

Context: ...cessful forward with no modifications             curr_input_dict = copy.deepcopy(input_dict)              # remove...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `decoded_text`

Occurrences: 2

Context: ...       }).get_expectation()  # fmt: skip          decoded_text = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `decoded_texts`

Occurrences: 5

Context: ...        ).get_expectation()  # fmt: skip          decoded_texts = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `demo_small`

Occurrences: 1

Context: ...res.oss-accelerate-overseas.aliyuncs.com/Qwen2-VL/demo_small.jpg")         self.image = load_image(img_url).co...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `device_map`

Occurrences: 8

Context: ...     "Qwen/Qwen2.5-VL-7B-Instruct", dtype="auto", device_map="auto"         )          text = self.processor.a...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 i...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...   image_size=14,         bos_token_id=0,         eos_token_id=1,         pad_token_id=2,         hidden_act="si...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `expected_decoded_text`

Occurrences: 3

Context: ...el.generate(**inputs, max_new_tokens=30)          expected_decoded_text = Expectations({             ("cuda", None): "sys...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `expected_decoded_texts`

Occurrences: 2

Context: ...el.generate(**inputs, max_new_tokens=30)          expected_decoded_texts = Expectations(             {                 (No...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ...mages=[self.image], return_tensors="pt")          expected_input_ids = [151644, 8948, 198, 2610, 525, 264, 10950, 1784...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ..._ids, inputs.input_ids[0].tolist()[:17])          expected_pixel_slice = torch.tensor(             [                 [0....

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `fa_kwargs`

Occurrences: 2

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_new_tokens = 30 ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `fixtures_videos`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4"         messages2 = [   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_f...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `flat_config_dict`

Occurrences: 2

Context: ...ict = base_config_dict.pop("text_config")         flat_config_dict = {**text_config_dict, **base_config_dict}       ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_processing_common...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `frame_rgb`

Occurrences: 2

Context: ...ot ret:                     break                 frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)         ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...ir)              loaded_config = Qwen2_5_VLConfig.from_pretrained(tmp_dir)             self.assertEqual(loaded_conf...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...rl).convert("RGB")          cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..., "mrope_section": [2, 1, 1]},         }      def get_config(self):         return Qwen2_5_VLConfig(          ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...h is',                 ],             }         ).get_expectation()  # fmt: skip          decoded_texts = self.proc...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...        vision_position_ids, deltas = model.model.get_rope_index(                     input_ids=inputs_dict["input...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...nput_ids"][~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  model = (        ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ConfigTester(self, config_class=Qwen2_5_VLConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...  eos_token_id=1,         pad_token_id=2,         hidden_act="silu",         hidden_size=32,         vocab_siz...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ad_token_id=2,         hidden_act="silu",         hidden_size=32,         vocab_size=99,         intermediate_s...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_processing_common import url_to_l...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...    seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=14,         bos_token_id...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 16

Context: ...       "pixel_values": pixel_values,             "image_grid_thw": torch.tensor([[1, 1, 1]] * self.batch_size, dev...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...um_channels=3,         ignore_index=-100,         image_size=14,         bos_token_id=0,         eos_token_id=...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...rs=None,         vision_start_token_id=3,         image_token_id=4,         video_token_id=5,     ):         self....

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...               ],             }         ]         img_url = url_to_local_path("https://qianwen-res.oss-acce...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ... patches_per_video,                 # second dim: in_channels * temporal_patch_size * patch_size^2             ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ... = {                 "depth": 2,                 "in_chans": 3,                 "hidden_act": "silu",       ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ..._tokens - 1] = self.vision_start_token_id         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `insertion_point`

Occurrences: 5

Context: ...kens] = self.model_tester.video_token_id          insertion_point = self.model_tester.num_image_tokens          ass...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...   hidden_size=32,         vocab_size=99,         intermediate_size=37,         max_position_embeddings=512,         ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `is_cv2_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_cv2_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...orConditionalGeneration,     Qwen2_5_VLModel,     is_torch_available,     is_vision_available, ) from transformers.ima...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...=10000,         tie_word_embeddings=True,         is_training=True,         vision_config=None,         rope_pa...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...     Qwen2_5_VLModel,     is_torch_available,     is_vision_available, ) from transformers.image_utils import load_imag...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...available, ) from transformers.image_utils import load_image from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `loaded_config`

Occurrences: 2

Context: ...     config.save_pretrained(tmp_dir)              loaded_config = Qwen2_5_VLConfig.from_pretrained(tmp_dir)      ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[inputs_dict["attention_mask"]...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...ts_dict["attention_mask"].bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]             if dummy_input.dtype in [torch.float...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...eq_lens, device=torch_device)                     max_length = cu_seq_lens.diff().max().item()                ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...ngth_q": max_length,                             "max_length_k": max_length,                         }          ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "max_length_q": max_length,                             "max_le...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 10

Context: ...tion: str, fa_kwargs: bool = False     ):         max_new_tokens = 30         for model_class in self.all_generati...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ab_size=99,         intermediate_size=37,         max_position_embeddings=512,         max_window_layers=3,         num_att...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `max_window_layers`

Occurrences: 3

Context: ...=37,         max_position_embeddings=512,         max_window_layers=3,         num_attention_heads=4,         num_hid...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `model_tester`

Occurrences: 25

Context: ... else ()     )      def setUp(self):         self.model_tester = Qwen2_5_VLVisionText2TextModelTester(self)     ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...uts_for_common()          self.assertEqual(config.model_type, "qwen2_5_vl")          with tempfile.TemporaryDi...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...            "rope_parameters": {"type": "mrope", "mrope_section": [2, 1, 1]},         }      def get_config(self)...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...eddings=512,         max_window_layers=3,         num_attention_heads=4,         num_hidden_layers=2,         num_key_v...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...              "hidden_size": 32,                 "num_heads": 4,                 "patch_size": 14,           ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ..._layers=3,         num_attention_heads=4,         num_hidden_layers=2,         num_key_value_heads=2,         rope_th...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...        self.vocab_size = vocab_size         self.num_image_tokens = 32         self.seq_length = seq_length + self....

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...ion_heads=4,         num_hidden_layers=2,         num_key_value_heads=2,         rope_theta=10000,         tie_word_emb...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...      [                 # first dim: batch_size * num_patches                 B * patches_per_video,           ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=30, num_return_sequences=3)          EXPECTED_DECODED_TEXT = [            ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `one_img_length`

Occurrences: 3

Context: ...ize = config.vision_config.patch_size             one_img_length = (self.model_tester.image_size**2) // (patch_siz...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...        "intermediate_size": 32,                 "out_hidden_size": 32,                 "hidden_size": 32,         ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `pad_token_id`

Occurrences: 14

Context: ...  bos_token_id=0,         eos_token_id=1,         pad_token_id=2,         hidden_act="silu",         hidden_size...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 4

Context: ...     )                  # flatten                 padfree_inputs_dict = {                     "pixel_values": inputs_di...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...                 "num_heads": 4,                 "patch_size": 14,                 "spatial_patch_size": 14,  ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `patches_per_video`

Occurrences: 4

Context: ....image_size // P         patch_T = F // T         patches_per_video = patch_T * patch_H * patch_W         pixel_value...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ... config.vision_config.temporal_patch_size         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 4

Context: ...s_per_video = patch_T * patch_H * patch_W         pixel_values_videos = floats_tensor(             [                 # ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...eeze(0),                 }                  # add position_ids                 vision_position_ids, deltas = mod...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._token_id=self.video_token_id,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...  )          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...port copy import tempfile import unittest  import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `requests`

Occurrences: 2

Context: ...rt tempfile import unittest  import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...  Expectations,     cleanup,     require_cv2,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nup,     require_cv2,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...2,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...         }                     )                  res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ... self.processor(text=[text], images=[self.image], return_tensors="pt")          expected_input_ids = [151644, 8948...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...raining=True,         vision_config=None,         rope_parameters=None,         vision_start_token_id=3,         im...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ..._layers=2,         num_key_value_heads=2,         rope_theta=10000,         tie_word_embeddings=True,         ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_text_config(self):         config...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...mporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir)              loaded_config = Qwen2_5_VLC...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `second_per_grid_ts`

Occurrences: 3

Context: ...odel_class in self.all_model_classes:             second_per_grid_ts = torch.tensor([1.0] * B, device=torch_device)   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else ()     )      def setUp(self):         self.model_tester = Qwen2_5_VLVisi...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...       "spatial_patch_size": 14,                 "spatial_merge_size": 1,                 "temporal_patch_size": 2,   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `spatial_patch_size`

Occurrences: 1

Context: ...               "patch_size": 14,                 "spatial_patch_size": 14,                 "spatial_merge_size": 1,   ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... PyTorch Qwen2.5-VL model."""  import copy import tempfile import unittest  import pytest import requests  f...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 6

Context: ...        "spatial_merge_size": 1,                 "temporal_patch_size": 2,             }         self.vision_config = v...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...en2_5_VLConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...eason="CPU offload is not yet supported")     def test_cpu_offload(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...edforward chunking is not yet supported")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...(loaded_config.model_type, "qwen2_5_vl")      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_model_parallelism(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...misaligned address` with PyTorch 2.0.0.")     def test_multi_gpu_data_parallel_forward(self):         pass   @require_torch class Qwen2_...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...xin,     floats_tensor,     ids_tensor, ) from ...test_processing_common import url_to_local_path   if is_cv2_available():...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ... supported because in Qwen2_5_VL models")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="G...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_small_model_integration_test(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_different_resolutions(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_flashatt2(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_batch_wo_image`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_batch_wo_image(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_batch_wo_image_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_wo_image_flashatt2(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_expand`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_expand(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_small_model_integration_test_with_video`

Occurrences: 1

Context: ...DECODED_TEXT)      @slow     @require_cv2     def test_small_model_integration_test_with_video(self):         model = Qwen2_5_VLForConditionalGe...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_text_config`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_text_config(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...utils import is_cv2_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `test_video_forward`

Occurrences: 1

Context: ...e_grid_thw=image_grid_thw,             )      def test_video_forward(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.image_utils import load_image from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...  self.vision_config = vision_config         self.text_config = {             "bos_token_id": bos_token_id,    ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `text_config_dict`

Occurrences: 2

Context: ...from old-format json, i.e. flat structure         text_config_dict = base_config_dict.pop("text_config")         fla...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `text_padfree_positions`

Occurrences: 4

Context: ...         )  # [3, bs*padfree-len]                 text_padfree_positions = torch.cat(                     [torch.arange(le...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `text_vocab_size`

Occurrences: 2

Context: ...      vocab_size = base_config.vocab_size         text_vocab_size = base_config.text_config.vocab_size         self...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ..._value_heads=2,         rope_theta=10000,         tie_word_embeddings=True,         is_training=True,         vision_co...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...")          with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir)     ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ts_for_common()         base_config_dict = config.to_dict()         base_config = Qwen2_5_VLConfig(**base_c...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `torch`

Occurrences: 28

Context: ...  import cv2  if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, ) from transformers.utils import is_cv2_availabl...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort unittest  import pytest import requests  from transformers import (     AutoProcessor,     Qwen2_5_VLConfig,...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.image_utils import load_image from transformers.testing_utils...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.image_utils import load_image from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ire_torch_gpu,     slow,     torch_device, ) from transformers.utils import is_cv2_available  from ...generation.test_...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...-VL model."""  import copy import tempfile import unittest  import pytest import requests  from transformers...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `url_to_local_path`

Occurrences: 2

Context: ...s_tensor, ) from ...test_processing_common import url_to_local_path   if is_cv2_available():     import cv2  if is_to...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...                res_padded = model(**inputs_dict, use_cache=False)                 res_padfree = model(**padf...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 4

Context: ...  C * T * (P**2),             ]         )         video_grid_thw = torch.tensor([[patch_T, patch_H, patch_W]] * B)...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `video_token_id`

Occurrences: 9

Context: ...art_token_id=3,         image_token_id=4,         video_token_id=5,     ):         self.parent = parent         se...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...type="auto", device_map="auto"         )          video_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...mbeddings=True,         is_training=True,         vision_config=None,         rope_parameters=None,         visio...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `vision_padfree_positions`

Occurrences: 2

Context: ...     )  # [3, bs, padded-seq-len]                 vision_padfree_positions = vision_position_ids[:, dummy_attention_mask.boo...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `vision_position_ids`

Occurrences: 2

Context: ...               # add position_ids                 vision_position_ids, deltas = model.model.get_rope_index(            ...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 9

Context: ...onfig=None,         rope_parameters=None,         vision_start_token_id=3,         image_token_id=4,         video_token_...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

### `vocab_size`

Occurrences: 17

Context: ...idden_act="silu",         hidden_size=32,         vocab_size=99,         intermediate_size=37,         max_pos...

[View in documentation](test_modeling_qwen2_5_vl.py_docs.md)

