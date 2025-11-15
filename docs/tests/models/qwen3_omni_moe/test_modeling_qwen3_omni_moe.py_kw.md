# Keywords: test_modeling_qwen3_omni_moe.py

**File**: `tests/models/qwen3_omni_moe/test_modeling_qwen3_omni_moe.py`
**Keywords extracted**: 243

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...t import requests  from transformers import (     AutoProcessor,     Qwen3OmniMoeForConditionalGeneration,     Qw...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `BytesIO`

Occurrences: 4

Context: ..."  import tempfile import unittest from io import BytesIO from urllib.request import urlopen  import libros...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ch  if is_vision_available():     from PIL import Image   class Qwen3OmniMoeThinkerForConditionalGenerati...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...       ]         )         pixel_grid_thw = torch.LongTensor(             [[1, self.image_size / patch_size, s...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_tor...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Qwen2.5-Omni model."""  import tempfile import un...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniModelIntegrationTest`

Occurrences: 1

Context: ...s, expected_position_ids))   @require_torch class Qwen3OmniModelIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerForConditionalGenerationModelTest`

Occurrences: 1

Context: ...snan(logits).any().item())   @require_torch class Qwen3OmniMoeThinkerForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerForConditionalGenerationTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Qwen3OmniMoeThinkerForConditionalGenerationTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `QwenOmniThinker`

Occurrences: 7

Context: ...est.skip(reason="Cpu not yet supported because in QwenOmniThinker models")     def test_disk_offload_bin(self):    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Qwen3OmniMoeThink...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...MoeThinkerForConditionalGenerationTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 5

Context: ...pply_chat_template(self.messages, tokenize=False, add_generation_prompt=True)         inputs = self.processor(           ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...lGeneration,) if is_torch_available() else ()     all_generative_model_classes = (Qwen3OmniMoeThinkerForConditionalGeneration,) ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...MoeThinkerForConditionalGeneration`.     """      all_model_classes = (Qwen3OmniMoeThinkerForConditionalGeneration,) ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 5

Context: ...p="auto"         )          text = self.processor.apply_chat_template(self.messages, tokenize=False, add_generation_pro...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...             "max_window_layers": 3,             "attention_dropout": 0.0,             "pad_token_id": 0,            ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...fig.get_text_config().vocab_size - 3) + 3         attention_mask = torch.ones(input_ids.shape, dtype=torch.long).t...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... should not have SDPA attention layers")      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_attn`

Occurrences: 2

Context: ...model._supports_sdpa else "eager"                 audio_attn = "sdpa" if model.audio_tower._supports_sdpa else...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_bos`

Occurrences: 3

Context: ... 1, # text                  2,  2, # vision_bos + audio_bos                  # video chunk                   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_config`

Occurrences: 4

Context: ...tack_visual_indexes": [1],         }         self.audio_config = {             "model_type": "qwen_omni_thinker_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_end_token_id`

Occurrences: 8

Context: ..._chunk=2,         audio_start_token_id=4,         audio_end_token_id=5,         user_token_id=6,         vision_start_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_eos`

Occurrences: 3

Context: ...2, 73, 74, 75, 76, 77,                  78, 78, # audio_eos + vision_eos                 79, 80, # text      ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_feat_length`

Occurrences: 3

Context: ...uld be wrapped in start and end token ids         audio_feat_length = (((self.feat_seq_length - 1) // 2 + 1 - 1) // 2...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_seqlen`

Occurrences: 2

Context: ...dtype=torch.long)          # num_audio_tokens = ((audio_seqlen - 1) // 2 + 1 - 2) // 2 + 1         # i.e.: 300 a...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_seqlens`

Occurrences: 4

Context: ...nputs_dict["attention_mask"],                     audio_seqlens=torch.sum(inputs_dict["feature_attention_mask"], ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_start_token_id`

Occurrences: 8

Context: ..._seconds=13,         seconds_per_chunk=2,         audio_start_token_id=4,         audio_end_token_id=5,         user_tok...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_token_id`

Occurrences: 9

Context: ...    image_size=16,         seq_length=39,         audio_token_id=1,         image_token_id=2,         video_token_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_tower`

Occurrences: 3

Context: ...ger"                 audio_attn = "sdpa" if model.audio_tower._supports_sdpa else "eager"                 visio...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_url`

Occurrences: 8

Context: ...8 * 28, max_pixels=56 * 56         )         self.audio_url = "https://qianwen-res.oss-cn-beijing.aliyuncs.co...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `audio_url_additional`

Occurrences: 3

Context: ...dio/audio/glass-breaking-151256.mp3"         self.audio_url_additional = (             "https://qianwen-res.oss-cn-beiji...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...fmt: skip          decoded_texts = self.processor.batch_decode(output, skip_special_tokens=True)         self.as...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=3,         feat_seq_length=30,         num_channe...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Qwen3OmniMoeThinkerConfig, has_text_modality=Fals...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...ForConditionalGenerationTester(self)         self.config_tester = ConfigTester(self, config_class=Qwen3OmniMoeThi...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `create_and_check_qwenomnithinker_model_fp16_forward`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def create_and_check_qwenomnithinker_model_fp16_forward(self, config, input_ids, pixel_values, attention_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `cu_seq_lens`

Occurrences: 6

Context: ...                if fa_kwargs:                     cu_seq_lens = [0] + dummy_attention_mask.sum(1).tolist()     ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "cu_seq_lens_k": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...                   {                             "cu_seq_lens_q": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...: "qwen_omni_thinker_audio_encoder",             "d_model": 32,             "encoder_attention_heads": 4,  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `decoded_text`

Occurrences: 2

Context: ...       }).get_expectation()  # fmt: skip          decoded_text = self.processor.decode(output[0], skip_special_t...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `decoded_texts`

Occurrences: 5

Context: ...        ).get_expectation()  # fmt: skip          decoded_texts = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...k": 2,             "num_experts": 8,             "decoder_sparse_step": 1,         }         self.audio_token_id = audi...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "deepstack_visual_indexes": [1],         }         self.audio_config = {   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `demo_small`

Occurrences: 1

Context: ...res.oss-accelerate-overseas.aliyuncs.com/Qwen2-VL/demo_small.jpg"         self.messages = [             {     ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `device_map`

Occurrences: 5

Context: ...en3-Omni-30B-A3B-Instruct", dtype=torch.bfloat16, device_map="auto"         )          text = self.processor.a...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...         model.eval()         with torch.autocast(device_type=torch_device, dtype=torch.float16):             l...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 i...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...n_config = {             "depth": 2,             "embed_dim": 32,             "hidden_act": "quick_gelu",    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...encoder",             "d_model": 32,             "encoder_attention_heads": 4,             "encoder_ffn_dim": 32,          ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...       "encoder_attention_heads": 4,             "encoder_ffn_dim": 32,             "encoder_layers": 2,           ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...,             "encoder_ffn_dim": 32,             "encoder_layers": 2,             "num_mel_bins": 20,             ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ...adding=True         ).to(torch.bfloat16)          expected_input_ids = torch.tensor(             [                 151...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ...ds, inputs.input_ids[0][:17], atol=3e-3)          expected_pixel_slice = torch.tensor(             [                 [0....

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `expected_position_ids`

Occurrences: 2

Context: ...audio_in_video = True          # fmt: off         expected_position_ids = torch.tensor([             [[                  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `fa_kwargs`

Occurrences: 2

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_new_tokens = 30 ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `feat_seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=3,         feat_seq_length=30,         num_channels=3,         image_size=16...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `feature_attention_mask`

Occurrences: 8

Context: ...l_bins"], self.feat_seq_length]         )         feature_attention_mask = torch.ones([self.batch_size, self.feat_seq_leng...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...rlopen(self.audio_url).read()), sr=self.processor.feature_extractor.sampling_rate         )         self.raw_audio_ad...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_f...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     def test_small_model_integra...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ab_size = self.text_config["vocab_size"]      def get_config(self):         return Qwen3OmniMoeThinkerConfig( ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `get_expectation`

Occurrences: 4

Context: ...and the dog is a Labrador Retriever.",         }).get_expectation()  # fmt: skip          decoded_text = self.proce...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `get_rope_index`

Occurrences: 2

Context: ...              vision_position_ids, deltas = model.get_rope_index(                     input_ids=inputs_dict["input...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...tensor([self.batch_size, self.seq_length], config.get_text_config().vocab_size - 3) + 3         attention_mask = to...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `guess_age_gender`

Occurrences: 1

Context: ...res.oss-cn-beijing.aliyuncs.com/Qwen2-Audio/audio/guess_age_gender.wav"          messages = [             {         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...+text model (not vision+text)         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter(self, config_class=Qwen3OmniMoeThinkerConfig, has_text_modality=False)      @unittest.skip(reason="Cpu not yet su...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...th": 2,             "embed_dim": 32,             "hidden_act": "quick_gelu",             "hidden_size": 32,   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...         "hidden_act": "quick_gelu",             "hidden_size": 32,             "out_hidden_size": 32,         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor, )   if is_torch_available():     import torch  i...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 8

Context: ...   "attention_mask": attention_mask,             "image_grid_thw": pixel_grid_thw,             "pixel_values": pix...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...at_seq_length=30,         num_channels=3,         image_size=16,         seq_length=39,         audio_token_id...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ... seq_length=39,         audio_token_id=1,         image_token_id=2,         video_token_id=3,         position_id_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `image_url`

Occurrences: 4

Context: ...2641_0_throatclearing.wav"         )         self.image_url = "https://qianwen-res.oss-accelerate-overseas.al...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...oken_id=7,         vision_end_token_id=8,         initializer_range=0.02,     ):         self.parent = parent        ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...d]         )         inputs_dict = {             "input_features": input_features_values,             "feature_att...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `input_features_values`

Occurrences: 4

Context: ...ch_size         ).to(pixel_values.device)         input_features_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...eature_attention_mask = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `inputs`

Occurrences: 19

Context: ...   pass      @unittest.skip("Cannot generate from inputs embeds")     def test_generate_from_inputs_embeds...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ...id, config.vision_end_token_id]         )         inputs_dict = {             "input_features": input_features_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...,             "out_hidden_size": 32,             "intermediate_size": 24,             "mlp_ratio": 4,             "nu...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... Qwen3OmniMoeThinkerForConditionalGeneration,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...        self.seq_length = seq_length         self.is_training = False          # Used from `self.model_tester` ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...onditionalGeneration,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `librosa`

Occurrences: 4

Context: ...ytesIO from urllib.request import urlopen  import librosa import pytest import requests  from transformers ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[inputs_dict["attention_mask"]...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...ts_dict["attention_mask"].bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]             if dummy_input.dtype in [torch.float...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...eq_lens, device=torch_device)                     max_length = cu_seq_lens.diff().max().item()                ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...ngth_q": max_length,                             "max_length_k": max_length,                         }          ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "max_length_q": max_length,                             "max_le...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...tion: str, fa_kwargs: bool = False     ):         max_new_tokens = 30         for model_class in self.all_generati...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_pixels`

Occurrences: 1

Context: ...Qwen3-Omni-30B-A3B-Instruct", min_pixels=28 * 28, max_pixels=56 * 56         )         self.audio_url = "https...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...2,             "hidden_act": "silu",             "max_position_embeddings": 1024,             "rms_norm_eps": 1e-06,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...: 2,             "num_mel_bins": 20,             "max_source_positions": 1500,             "initializer_range": 0.02,   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...e,             "sliding_window": 50,             "max_window_layers": 3,             "attention_dropout": 0.0,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `min_pixels`

Occurrences: 1

Context: ...(             "Qwen/Qwen3-Omni-30B-A3B-Instruct", min_pixels=28 * 28, max_pixels=56 * 56         )         sel...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...            "intermediate_size": 24,             "mlp_ratio": 4,             "num_heads": 4,             "pat...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...0].__name__} does not support SDPA")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_eager`

Occurrences: 8

Context: ...n_implementation == vision_attn)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_sdpa`

Occurrences: 4

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...available() else ()      _is_composite = True     model_split_percents = [0.5, 0.9]      def setUp(self):         self.m...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...lf.is_training = False          # Used from `self.model_tester` by common model tests         self.num_hidden_la...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     }         self.audio_config = {             "model_type": "qwen_omni_thinker_audio_encoder",             ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "moe_intermediate_size": 32,             "num_experts_per_tok": 2,      ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `mrope_position_deltas`

Occurrences: 1

Context: ... = model_class(config)              position_ids, mrope_position_deltas = model.get_rope_index(                 input_ids...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...            "rope_parameters": {                 "mrope_section": [1, 1, 2],                 "rope_type": "defaul...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `n_window`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "n_window": 50,             "output_dim": 32,             "...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `n_window_infer`

Occurrences: 1

Context: ...": 50,             "output_dim": 32,             "n_window_infer": 100,         }         self.text_config = {    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "num_hidden_layers": 4,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_audio_tokens`

Occurrences: 1

Context: ....tensor([[3, 2, 2]], dtype=torch.long)          # num_audio_tokens = ((audio_seqlen - 1) // 2 + 1 - 2) // 2 + 1     ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...batch_size=3,         feat_seq_length=30,         num_channels=3,         image_size=16,         seq_length=39, ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...           "num_experts_per_tok": 2,             "num_experts": 8,             "decoder_sparse_step": 1,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 1

Context: ...        "moe_intermediate_size": 32,             "num_experts_per_tok": 2,             "num_experts": 8,             "d...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...ze": 24,             "mlp_ratio": 4,             "num_heads": 4,             "patch_size": 16,             "s...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...            "intermediate_size": 37,             "num_hidden_layers": 4,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...32,             "encoder_layers": 2,             "num_mel_bins": 20,             "max_source_positions": 1500,  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...elu",             "hidden_size": 32,             "out_hidden_size": 32,             "intermediate_size": 24,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...": 0.02,             "n_window": 50,             "output_dim": 32,             "n_window_infer": 100,         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...est.skip(reason="QwenOmniThinker does not support output_hidden_states test")     def test_model_outputs_equivalence(sel...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...           "attention_dropout": 0.0,             "pad_token_id": 0,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 4

Context: ...     )                  # flatten                 padfree_inputs_dict = {                     "input_features": inputs_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...tio": 4,             "num_heads": 4,             "patch_size": 16,             "spatial_merge_size": 1,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `pixel_grid_thw`

Occurrences: 4

Context: ...poral_patch_size,             ]         )         pixel_grid_thw = torch.LongTensor(             [[1, self.image_s...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ... config.vision_config.temporal_patch_size         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `position_id_per_seconds`

Occurrences: 5

Context: ...age_token_id=2,         video_token_id=3,         position_id_per_seconds=13,         seconds_per_chunk=2,         audio_st...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...eeze(0),                 }                  # add position_ids                 vision_position_ids, deltas = mod...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ..._features_values, feature_attention_mask      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...lib.request import urlopen  import librosa import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...      "embed_dim": 32,             "hidden_act": "quick_gelu",             "hidden_size": 32,             "out...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `qwen_omni_thinker_audio_encoder`

Occurrences: 1

Context: ... self.audio_config = {             "model_type": "qwen_omni_thinker_audio_encoder",             "d_model": 32,             "encoder...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `raw_audio`

Occurrences: 7

Context: ...         ],             }         ]          self.raw_audio, _ = librosa.load(             BytesIO(urlopen(se...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `raw_audio_additional`

Occurrences: 2

Context: ...re_extractor.sampling_rate         )         self.raw_audio_additional, _ = librosa.load(             BytesIO(urlopen(se...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `raw_image`

Occurrences: 7

Context: ...re_extractor.sampling_rate         )         self.raw_image = Image.open(requests.get(self.image_url, stream=...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port urlopen  import librosa import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tations,     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...         }                     )                  res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `return_audio`

Occurrences: 4

Context: ..., thinker_temperature=0, thinker_do_sample=False, return_audio=False, thinker_max_new_tokens=20         )       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=pixel_values.to(torch.bfloat16),                 return_dict=True,             )["logits"]         self.parent...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... audio=[self.raw_audio], images=[self.raw_image], return_tensors="pt", padding=True         ).to(torch.bfloat16)  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...    "max_position_embeddings": 1024,             "rms_norm_eps": 1e-06,             "use_cache": True,          ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...      }         self.text_config = {             "rope_parameters": {                 "mrope_section": [1, 1, 2],  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       "tie_word_embeddings": False,             "rope_theta": 1000000.0,             "use_sliding_window": Fa...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...     "mrope_section": [1, 1, 2],                 "rope_type": "default",                 "type": "default",  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...url).read()), sr=self.processor.feature_extractor.sampling_rate         )         self.raw_audio_additional, _ = ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `second_per_grids`

Occurrences: 3

Context: ... = torch.tensor([300], dtype=torch.long)          second_per_grids = torch.tensor([1.0], dtype=torch.float)         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `seconds_per_chunk`

Occurrences: 5

Context: ...id=3,         position_id_per_seconds=13,         seconds_per_chunk=2,         audio_start_token_id=4,         audio_...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...   num_channels=3,         image_size=16,         seq_length=39,         audio_token_id=1,         image_token...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...ue     model_split_percents = [0.5, 0.9]      def setUp(self):         self.model_tester = Qwen3OmniMoeTh...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...  decoded_text = self.processor.decode(output[0], skip_special_tokens=True)         self.assertEqual(decoded_text, EXPE...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...        "use_sliding_window": False,             "sliding_window": 50,             "max_window_layers": 3,        ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...s": 4,             "patch_size": 16,             "spatial_merge_size": 1,             "temporal_patch_size": 2,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `talker_max_new_tokens`

Occurrences: 1

Context: ...           thinker_max_new_tokens=20,             talker_max_new_tokens=10,         )          EXPECTED_DECODED_TEXTS = E...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ts.get(self.image_url, stream=True).raw)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...te for the PyTorch Qwen2.5-Omni model."""  import tempfile import unittest from io import BytesIO from urlli...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...            "spatial_merge_size": 1,             "temporal_patch_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_contrastive_generate`

Occurrences: 1

Context: ...ive generation, has custom `generate()`")     def test_contrastive_generate(self):         pass      @unittest.skip("Cannot d...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_contrastive_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...ive generation, has custom `generate()`")     def test_contrastive_generate_dict_outputs_use_cache(self):         pass      @unittest.skip("Cannot d...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_contrastive_generate_low_memory`

Occurrences: 1

Context: ...ive generation, has custom `generate()`")     def test_contrastive_generate_low_memory(self):         pass      @unittest.skip("Cannot g...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_correct_missing_keys`

Occurrences: 1

Context: ...orted because in QwenOmniThinker models")     def test_correct_missing_keys(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...orted because in QwenOmniThinker models")     def test_cpu_offload(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...t.skip("Cannot handle 4D attention mask")     def test_custom_4d_attention_mask(self):         pass      @unittest.skip("We don't...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...orted because in QwenOmniThinker models")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...orted because in QwenOmniThinker models")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ve time to investigate at time of merge")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      def test_sdpa_can_dispat...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...t.skip("Cannot handle 4D attention mask")     def test_generate_compilation_all_outputs(self):         pass      @unittest.skip("In a rus...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 1

Context: ...ask")     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullgraph(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ...kip("Cannot generate from inputs embeds")     def test_generate_from_inputs_embeds_with_static_cache(self):         pass      # TODO (joao, raushan): ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...t.skip("Cannot handle 4D attention mask")     def test_generate_with_static_cache(self):         pass      @unittest.skip("Cannot h...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_get_rope_index_video_with_audio`

Occurrences: 1

Context: ...a rush to merge, cannot investigate now")     def test_get_rope_index_video_with_audio(self):         image_grid_thw = torch.empty((0, 3...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_model_is_small`

Occurrences: 1

Context: ...e about this one, test is not that slow")     def test_model_is_small(self):         pass      @unittest.skip("FIXME th...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...s not support output_hidden_states test")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...y well with this test. TODO fix me"     )     def test_save_load(self):         pass      @unittest.skip("Cannot h...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...ee_with_position_ids(self):         pass      def test_sdpa_can_dispatch_composite_models(self):         # overwrite because Qwen2 is audio...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...orted because in QwenOmniThinker models")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="Q...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...a rush to merge, cannot investigate now")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Cannot h...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_small_model_integration_test(self):         model = Qwen3OmniMoeForConditional...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...d_text, EXPECTED_DECODED_TEXT)      @slow     def test_small_model_integration_test_batch(self):         model = Qwen3OmniMoeForConditional...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_flashatt2(self):         model = Qwen3OmniMoeForConditional...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_small_model_integration_test_multiturn`

Occurrences: 1

Context: ...texts, EXPECTED_DECODED_TEXTS)      @slow     def test_small_model_integration_test_multiturn(self):         model = Qwen3OmniMoeForConditional...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_small_model_integration_test_w_audio`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_small_model_integration_test_w_audio(self):         model = Qwen3OmniMoeForConditional...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...del_sdpa.eval().to(torch_device)                  text_attn = "sdpa" if model.model._supports_sdpa else "eage...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...    "n_window_infer": 100,         }         self.text_config = {             "rope_parameters": {             ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `text_padfree_positions`

Occurrences: 4

Context: ...         )  # [3, bs*padfree-len]                 text_padfree_positions = torch.cat(                     [torch.arange(le...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `thinker_do_sample`

Occurrences: 5

Context: ...ate(             **inputs, thinker_temperature=0, thinker_do_sample=False, return_audio=False, thinker_max_new_tokens...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `thinker_max_new_tokens`

Occurrences: 4

Context: ...e=0, thinker_do_sample=False, return_audio=False, thinker_max_new_tokens=20         )          EXPECTED_DECODED_TEXT = Exp...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `thinker_temperature`

Occurrences: 5

Context: ...   output = model.generate(             **inputs, thinker_temperature=0, thinker_do_sample=False, return_audio=False, t...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...e-06,             "use_cache": True,             "tie_word_embeddings": False,             "rope_theta": 1000000.0,    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `tokens_to_replace`

Occurrences: 2

Context: ... are set to special, to prevetn flakiness         tokens_to_replace = torch.tensor(             [                 con...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `torch`

Occurrences: 55

Context: ...s_tensor, )   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...ause in QwenOmniThinker models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport librosa import pytest import requests  from transformers import (     AutoProcessor,     Qwen3OmniMoeForCo...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `unittest`

Occurrences: 23

Context: ...ch Qwen2.5-Omni model."""  import tempfile import unittest from io import BytesIO from urllib.request import...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `urllib.request`

Occurrences: 1

Context: ...pfile import unittest from io import BytesIO from urllib.request import urlopen  import librosa import pytest impo...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `urlopen`

Occurrences: 4

Context: ...from io import BytesIO from urllib.request import urlopen  import librosa import pytest import requests  fr...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `use_audio_in_video`

Occurrences: 3

Context: ...= torch.tensor([1.0], dtype=torch.float)          use_audio_in_video = True          # fmt: off         expected_posit...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...,             "rms_norm_eps": 1e-06,             "use_cache": True,             "tie_word_embeddings": False,...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...            "rope_theta": 1000000.0,             "use_sliding_window": False,             "sliding_window": 50,       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `user_token_id`

Occurrences: 5

Context: ...token_id=4,         audio_end_token_id=5,         user_token_id=6,         vision_start_token_id=7,         visio...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 3

Context: ...g)          # 3 * 2 * 2 = 12 video tokens         video_grid_thw = torch.tensor([[3, 2, 2]], dtype=torch.long)    ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `video_token_id`

Occurrences: 7

Context: ...dio_token_id=1,         image_token_id=2,         video_token_id=3,         position_id_per_seconds=13,         se...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ...tower._supports_sdpa else "eager"                 vision_attn = "sdpa" if model.visual._supports_sdpa else "eag...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_bos`

Occurrences: 3

Context: ...          0,  1, # text                  2,  2, # vision_bos + audio_bos                  # video chunk       ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...     ):         self.parent = parent         self.vision_config = {             "depth": 2,             "embed_di...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_end_token_id`

Occurrences: 8

Context: ...en_id=6,         vision_start_token_id=7,         vision_end_token_id=8,         initializer_range=0.02,     ):        ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_eos`

Occurrences: 3

Context: ...5, 76, 77,                  78, 78, # audio_eos + vision_eos                 79, 80, # text             ]],   ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_padfree_positions`

Occurrences: 2

Context: ...     )  # [3, bs, padded-seq-len]                 vision_padfree_positions = vision_position_ids[:, dummy_attention_mask.boo...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_position_ids`

Occurrences: 2

Context: ...               # add position_ids                 vision_position_ids, deltas = model.get_rope_index(                  ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 8

Context: ..._end_token_id=5,         user_token_id=6,         vision_start_token_id=7,         vision_end_token_id=8,         initial...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... "interleaved": True,             },             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_qwen3_omni_moe.py_docs.md)

