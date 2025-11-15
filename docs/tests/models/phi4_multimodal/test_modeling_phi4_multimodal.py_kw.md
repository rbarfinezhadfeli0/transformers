# Keywords: test_modeling_phi4_multimodal.py

**File**: `tests/models/phi4_multimodal/test_modeling_phi4_multimodal.py`
**Keywords extracted**: 123

---

## Keyword Index

### `AudioDecoder`

Occurrences: 1

Context: ...e).raw.data         samples = torchcodec.decoders.AudioDecoder(audio_bytes).get_all_samples()         self.audio...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoProcessor,     GenerationConfig,     Phi4MultimodalAudioCon...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoProcessor,     GenerationConfig,     Phi4MultimodalAudioConfig,     Phi4Multimoda...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...c_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `Image`

Occurrences: 3

Context: ...h   if is_vision_available():     from PIL import Image   if is_torchcodec_available():     import torchc...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalIntegrationTest`

Occurrences: 1

Context: ...(self):         pass   @require_torch @slow class Phi4MultimodalIntegrationTest(unittest.TestCase):     checkpoint_path = "micros...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Phi4MultimodalModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalModelTester`

Occurrences: 2

Context: ...hcodec_available():     import torchcodec   class Phi4MultimodalModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Phi4Multimodal`. ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...hcodec   class Phi4MultimodalModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...  Model tester for `Phi4Multimodal`.     """      all_model_classes = (Phi4MultimodalForCausalLM, Phi4MultimodalModel...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `assistant_token`

Occurrences: 5

Context: ...        self.user_token = "<|user|>"         self.assistant_token = "<|assistant|>"         self.end_token = "<|end...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `assistant_type`

Occurrences: 1

Context: ...est_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @unittest.skip(reason="`image...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...udio_seq_length :] = self.audio_token_id          attention_mask = torch.ones_like(input_ids)         attention_ma...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_bytes`

Occurrences: 2

Context: ...sts.get(self.image_url, stream=True).raw)         audio_bytes = requests.get(self.audio_url, stream=True).raw.d...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_config`

Occurrences: 5

Context: ...    image_size=16,         audio_size=12,         audio_config=Phi4MultimodalAudioConfig(             num_blocks...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_embed_sizes`

Occurrences: 5

Context: ... floats_tensor([self.batch_size, 61, 80])         audio_embed_sizes = torch.tensor([self.audio_seq_length] * self.bat...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_input_features`

Occurrences: 5

Context: ... sizes returned by an audio of size 10000         audio_input_features = floats_tensor([self.batch_size, 61, 80])       ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_seq_length`

Occurrences: 8

Context: ..._length=12,         image_seq_length=275,         audio_seq_length=8,         is_training=True,         num_hidden_l...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_size`

Occurrences: 3

Context: ... audio_token_id=2,         image_size=16,         audio_size=12,         audio_config=Phi4MultimodalAudioConfi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...pad_token_id=0,         image_token_id=1,         audio_token_id=2,         image_size=16,         audio_size=12, ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...esolve/main/transformers/tasks/australia.jpg"     audio_url = "https://huggingface.co/datasets/raushan-testin...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...s"].shape[1] :]         response = self.processor.batch_decode(output, skip_special_tokens=True, clean_up_tokeni...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=12,         image_seq_lengt...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...n_heads=8,         num_key_value_heads=4,         bos_token_id=0,         eos_token_id=0,         pad_token_id=0...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...MultimodalIntegrationTest(unittest.TestCase):     checkpoint_path = "microsoft/Phi-4-multimodal-instruct"     revis...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 4

Context: ...or.batch_decode(output, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]          EXPECTED_RESPONSE = "The answe...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Phi4MultimodalConfig)      @unittest.skip(reason=...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...er = Phi4MultimodalModelTester(self)         self.config_tester = ConfigTester(self, config_class=Phi4MultimodalC...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...4,             num_attention_heads=8,             crop_size=16,             initializer_range=1e-5,         )...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `depthwise_separable_out_channel`

Occurrences: 1

Context: ...=8,             intermediate_size=48,             depthwise_separable_out_channel=128,             nemo_conv_channels=128,         ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...ath, revision=self.revision, dtype=torch.float16, device_map=torch_device         )          prompt = f"{self....

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tion_config = GenerationConfig(max_new_tokens=20, do_sample=False)         self.user_token = "<|user|>"      ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `end_token`

Occurrences: 5

Context: ...lf.assistant_token = "<|assistant|>"         self.end_token = "<|end|>"         self.image = Image.open(reque...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ey_value_heads=4,         bos_token_id=0,         eos_token_id=0,         pad_token_id=0,         image_token_id...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...efs/pr/70)         self.processor = AutoProcessor.from_pretrained(self.checkpoint_path, revision=self.revision)    ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...amples.sample_rate          cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `generation_config`

Occurrences: 9

Context: ...kpoint_path, revision=self.revision)         self.generation_config = GenerationConfig(max_new_tokens=20, do_sample=F...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `get_all_samples`

Occurrences: 1

Context: ...s = torchcodec.decoders.AudioDecoder(audio_bytes).get_all_samples()         self.audio, self.sampling_rate = sample...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...audio_size         self.num_channels = 3      def get_config(self):         return Phi4MultimodalConfig(      ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...ip         EXPECTED_RESPONSE = EXPECTED_RESPONSES.get_expectation()          self.assertEqual(response, EXPECTED_RE...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...m_hidden_layers=2,         vocab_size=49,         hidden_size=32,         intermediate_size=64,         num_att...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_attention_mask`

Occurrences: 8

Context: ...nnels, self.image_size, self.image_size])         image_attention_mask = torch.ones(self.batch_size, 2, 1, 1)         im...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_pixel_values`

Occurrences: 5

Context: ...nds to the inputs for image of size 16x16         image_pixel_values = floats_tensor([self.batch_size, 2, self.num_cha...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_seq_length`

Occurrences: 5

Context: ...     batch_size=2,         seq_length=12,         image_seq_length=275,         audio_seq_length=8,         is_train...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...age_token_id=1,         audio_token_id=2,         image_size=16,         audio_size=12,         audio_config=P...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_sizes`

Occurrences: 5

Context: ...sk = torch.ones(self.batch_size, 2, 1, 1)         image_sizes = torch.tensor(             [[self.image_size, se...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...  eos_token_id=0,         pad_token_id=0,         image_token_id=1,         audio_token_id=2,         image_size=1...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `image_url`

Occurrences: 2

Context: ...timodal-instruct"     revision = "refs/pr/70"     image_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...,             nemo_conv_channels=128,             initializer_range=1e-5,         ),         vision_config=Phi4Multim...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...     ) = self.prepare_config_and_inputs()         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...   vocab_size=49,         hidden_size=32,         intermediate_size=64,         num_attention_heads=8,         num_ke...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...timodalModel,     Phi4MultimodalVisionConfig,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torchcodec_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...q_length=275,         audio_seq_length=8,         is_training=True,         num_hidden_layers=2,         vocab_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ltimodalVisionConfig,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        self.generation_config = GenerationConfig(max_new_tokens=20, do_sample=False)         self.user_token = "<...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = Phi4MultimodalModelTester(self)         self.co...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `nemo_conv_channels`

Occurrences: 1

Context: ... depthwise_separable_out_channel=128,             nemo_conv_channels=128,             initializer_range=1e-5,         ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...en_size=32,         intermediate_size=64,         num_attention_heads=8,         num_key_value_heads=4,         bos_tok...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...dio_config=Phi4MultimodalAudioConfig(             num_blocks=2,             hidden_size=32,             num_at...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...        self.audio_size = audio_size         self.num_channels = 3      def get_config(self):         return Phi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...o_seq_length=8,         is_training=True,         num_hidden_layers=2,         vocab_size=49,         hidden_size=32,...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...e_size=64,         num_attention_heads=8,         num_key_value_heads=4,         bos_token_id=0,         eos_token_id=0...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...lf.audio_token_id          attention_mask = torch.ones_like(input_ids)         attention_mask[-1, 0] = 0  # m...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...  bos_token_id=0,         eos_token_id=0,         pad_token_id=0,         image_token_id=1,         audio_token_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port unittest  import pytest import requests from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...udio_config=self.audio_config,         )      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...            audio_embed_sizes,         )      def prepare_config_and_inputs_for_common(self):         (             config,             ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...tions under the License.  import unittest  import pytest import requests from parameterized import paramet...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `requests`

Occurrences: 4

Context: ...e License.  import unittest  import pytest import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...utils import (     Expectations,     cleanup,     require_torch,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...Expectations,     cleanup,     require_torch,     require_torch_large_accelerator,     require_torchcodec,     slow,     torch_devi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ...e_torch,     require_torch_large_accelerator,     require_torchcodec,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...     inputs = self.processor(prompt, images=None, return_tensors="pt").to(torch_device)          output = model.ge...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ...audio, self.sampling_rate = samples.data, samples.sample_rate          cleanup(torch_device, gc_collect=True)  ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `sampling_rate`

Occurrences: 3

Context: ...bytes).get_all_samples()         self.audio, self.sampling_rate = samples.data, samples.sample_rate          clea...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         seq_length=12,         image_seq_length=275,         audio_s...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...able() else ()      _is_composite = True      def setUp(self):         self.model_tester = Phi4Multimodal...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...   response = self.processor.batch_decode(output, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...ge_attention_mask` has a specific shape")     def test_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      @unittes...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...ge_attention_mask` has a specific shape")     def test_assisted_decoding_sample(self):         pass      @unittest.skip(reason="`...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_audio_text_generation`

Occurrences: 1

Context: ...PECTED_RESPONSE)      @require_torchcodec     def test_audio_text_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...pad inputs for all modalities so easily")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...    @unittest.skip(reason="Dynamo error")     def test_flex_attention_with_grads(self):         pass   @require_torch @slow class ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...ntrol flows for multimodal inputs)"     )     def test_generate_compilation_all_outputs(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 1

Context: ...    )     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullgraph(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ...text-only inputs (not images or audios)")     def test_generate_from_inputs_embeds_with_static_cache(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...text-only inputs (not images or audios)")     def test_generate_with_static_cache(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...o instantiate dynamic cache with an arg")     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_multi_image_vision_text_generation`

Occurrences: 1

Context: ...SE)      @require_torch_large_accelerator     def test_multi_image_vision_text_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...ge_attention_mask` has a specific shape")     def test_prompt_lookup_decoding_matches_greedy_search(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...="Test is only for old attention format")     def test_sdpa_can_dispatch_composite_models(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_text_only_generation`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_text_only_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...ies, some params may not have gradients")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...ies, some params may not have gradients")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...ies, some params may not have gradients")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...mport is_torchcodec_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `test_vision_text_generation`

Occurrences: 1

Context: ...assertEqual(response, EXPECTED_RESPONSE)      def test_vision_text_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 11

Context: ... ids_tensor   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ws for multimodal inputs)"     )     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullg...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...ccelerator,     require_torchcodec,     slow,     torch_device, ) from transformers.utils import is_torchcodec_a...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `torchcodec`

Occurrences: 2

Context: ... Image   if is_torchcodec_available():     import torchcodec   class Phi4MultimodalModelTester:     def __init...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...sts from parameterized import parameterized  from transformers import (     AutoModelForCausalLM,     AutoProces...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torchcodec,     slow,     torch_device, ) from transformers.utils import is_torchcodec_available  from ...generatio...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `unittest`

Occurrences: 17

Context: ...ions and # limitations under the License.  import unittest  import pytest import requests from parameterized...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `user_token`

Occurrences: 5

Context: ...(max_new_tokens=20, do_sample=False)         self.user_token = "<|user|>"         self.assistant_token = "<|as...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...       initializer_range=1e-5,         ),         vision_config=Phi4MultimodalVisionConfig(             num_hidde...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...aining=True,         num_hidden_layers=2,         vocab_size=49,         hidden_size=32,         intermediate_...

[View in documentation](test_modeling_phi4_multimodal.py_docs.md)

