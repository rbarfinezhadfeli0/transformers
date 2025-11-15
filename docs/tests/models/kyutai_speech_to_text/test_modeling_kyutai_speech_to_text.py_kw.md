# Keywords: test_modeling_kyutai_speech_to_text.py

**File**: `tests/models/kyutai_speech_to_text/test_modeling_kyutai_speech_to_text.py`
**Keywords extracted**: 200

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ..._close(out.cpu(), EXPECTED_TOKENS)         except AssertionError:             torch.testing.assert_close(out.cpu()...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_config...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...k                 else:                     raise ImportError             return orig_import(name, *args, **kwa...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextBf16Test`

Occurrences: 1

Context: ...   @require_torch @require_accelerate @slow class KyutaiSpeechToTextBf16Test(unittest.TestCase):     def test_bf16_fp32_conver...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextConfig`

Occurrences: 3

Context: ...ort parameterized  from transformers import (     KyutaiSpeechToTextConfig,     KyutaiSpeechToTextForConditionalGeneration, ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextForConditionalGeneration`

Occurrences: 12

Context: ...ormers import (     KyutaiSpeechToTextConfig,     KyutaiSpeechToTextForConditionalGeneration,     KyutaiSpeechToTextProcessor,     is_torch_av...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextForConditionalGenerationIntegrationTests`

Occurrences: 1

Context: ..._head.weight.data.dtype == torch.float16)   class KyutaiSpeechToTextForConditionalGenerationIntegrationTests(unittest.TestCase):     _dataset = None      def ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextModel`

Occurrences: 4

Context: ...utaiSpeechToTextForConditionalGeneration,         KyutaiSpeechToTextModel,     )   class KyutaiSpeechToTextModelTester:    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class KyutaiSpeechToTextModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextModelTester`

Occurrences: 2

Context: ...n,         KyutaiSpeechToTextModel,     )   class KyutaiSpeechToTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `KyutaiSpeechToTextProcessor`

Occurrences: 3

Context: ...  KyutaiSpeechToTextForConditionalGeneration,     KyutaiSpeechToTextProcessor,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...tes...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... ids_tensor, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Moshi ASR model."""  import gc import tempfile im...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... )   class KyutaiSpeechToTextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...o", datasets.Audio(sampling_rate=24000))      def _load_datasamples(self, num_samples):         self._load_dataset() ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...evice, gc_collect=True)      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `_test_attention_implementation`

Occurrences: 1

Context: ... to avoid casting input_values to float16     def _test_attention_implementation(self, attn_implementation):         """         C...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `accelerate_available`

Occurrences: 2

Context: ...      if name == "accelerate":                 if accelerate_available:                     return accelerate_mock      ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `accelerate_mock`

Occurrences: 2

Context: ...en-trfs"         orig_import = __import__         accelerate_mock = unittest.mock.Mock()          # mock import of ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ...s `generate` call         for model_class in self.all_generative_model_classes:             if any(model_name in model_class.__n...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             KyutaiSpeechToTextModel...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...       )         # fmt: on          torch.testing.assert_close(out.cpu(), EXPECTED_TOKENS)      @slow     @requi...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...e_cache=True,         sliding_window=512,         attention_dropout=0.1,         ffn_dim=38,         rms_norm_eps=1e-...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ...at16     def _test_attention_implementation(self, attn_implementation):         """         Compares the output of gene...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `audio_bos_token_id`

Occurrences: 5

Context: ...frame_size=64,         delay_in_tokens=5,         audio_bos_token_id=2048,         audio_pad_token_id=2048,         ti...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `audio_channels`

Occurrences: 1

Context: ...i",             "num_quantizers": 8,             "audio_channels": 1,             "chunk_in_sec": None,           ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `audio_pad_token_id`

Occurrences: 5

Context: ...okens=5,         audio_bos_token_id=2048,         audio_pad_token_id=2048,         tie_word_embeddings=False,         ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         text_seq_length...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...embeddings=False,         pad_token_id=0,         bos_token_id=1,         codec_config={             "model_type...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...ling_rate             cls._dataset = cls._dataset.cast_column("audio", datasets.Audio(sampling_rate=24000))    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `chunk_in_sec`

Occurrences: 1

Context: ... 8,             "audio_channels": 1,             "chunk_in_sec": None,             "hidden_size": 16,           ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ... 2,             "sliding_window": 4,             "codebook_dim": 16,             "use_cache": False,         }, ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codebook_input_ids`

Occurrences: 2

Context: ...elf.seq_length], self.vocab_size - 1) + 1         codebook_input_ids = (             ids_tensor([self.batch_size, self...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ...        "upsampling_ratios": [8, 4],             "codebook_size": 16,             "vector_quantization_hidden_dim...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codebook_vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         codebook_vocab_size=2049,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codec_config`

Occurrences: 5

Context: ...  pad_token_id=0,         bos_token_id=1,         codec_config={             "model_type": "mimi",             "...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `codec_model`

Occurrences: 6

Context: ...=torch.float16)             self.assertTrue(model.codec_model.dtype == torch.float32)             self.assertTr...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=KyutaiSpeechToTextConfig, hidden_size=37)      de...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ... KyutaiSpeechToTextModelTester(self)         self.config_tester = ConfigTester(self, config_class=KyutaiSpeechToT...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...odec_config=self.codec_config,         )      def create_and_check_model(self, config, input_ids, input_mask):         mod...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...import gc import tempfile import unittest  import datasets import pytest from parameterized import parameter...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ..."] = outputs_cached.sequences                 if "decoder_attention_mask" in inputs:                     inputs["decoder_a...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...onfig.is_encoder_decoder:                 inputs["decoder_input_ids"] = outputs_cached.sequences                 if "...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `delay_in_tokens`

Occurrences: 5

Context: ...  num_codebooks=8,         frame_size=64,         delay_in_tokens=5,         audio_bos_token_id=2048,         audio...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...          model_checkpoint, dtype=torch.bfloat16, device_map="auto"         )         self.assertTrue(model.co...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...              "use_cache": True,                 "do_sample": False,                 "return_dict_in_generate...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `enable_kernels`

Occurrences: 1

Context: ...ding_side, use_attention_mask, output_attentions, enable_kernels     ):         if use_attention_mask or (not use_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ... in ("attention_mask", "decoder_attention_mask", "encoder_attention_mask"):                     if input_name in inputs_di...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...y default on some models             # 5. ignore `encoder_no_repeat_ngram_size`, which is set by default in some encoder-decoder...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...             "pad_token_id": -1,                 "eos_token_id": -1,                 "forced_eos_token_id": None...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...0 here for simplicity, should rather be processor.feature_extractor.sampling_rate             cls._dataset = cls._dat...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ffn_dim`

Occurrences: 5

Context: ...indow=512,         attention_dropout=0.1,         ffn_dim=38,         rms_norm_eps=1e-6,         num_codebo...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `filtered_inputs_dict`

Occurrences: 2

Context: ...l_tester.batch_size = batch_size          config, filtered_inputs_dict = super().prepare_config_and_inputs_for_generate(...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `first_caches_scores`

Occurrences: 2

Context: ...       value=1,                     )             first_caches_scores = outputs_cached.scores             outputs_cache...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin im...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `forced_eos_token_id`

Occurrences: 2

Context: ...type_ids` for simplicity             # 4. ignore `forced_eos_token_id`, which requires further manipulation of the cont...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `frame_size`

Occurrences: 5

Context: ...s_norm_eps=1e-6,         num_codebooks=8,         frame_size=64,         delay_in_tokens=5,         audio_bos_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...     }                  model_eager = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `full_cached_scores`

Occurrences: 2

Context: ... **generate_kwargs, max_new_tokens=1)             full_cached_scores = first_caches_scores + outputs_cached.scores    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @classmethod     def _load_dataset(cls...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `generate_kwargs`

Occurrences: 7

Context: ...l doesn't return `past_key_values`")              generate_kwargs = {                 "pad_token_id": -1,          ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...nput_values_length = input_values_length      def get_config(self):         return KyutaiSpeechToTextConfig(  ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...s_for_common()              if not hasattr(config.get_text_config(), "use_cache"):                 self.skipTest(re...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 3

Context: ...neration.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...theta=10000.0,         hidden_act="silu",         head_dim=None,         initializer_range=0.02,         use...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...beddings=512,         rope_theta=10000.0,         hidden_act="silu",         head_dim=None,         initialize...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...k_vocab_size=2049,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `import_accelerate_mock`

Occurrences: 2

Context: ...          # mock import of accelerate         def import_accelerate_mock(name, *args, **kwargs):             if name == "a...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...hidden_act="silu",         head_dim=None,         initializer_range=0.02,         use_cache=True,         sliding_win...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_data`

Occurrences: 5

Context: ...     inputs_dict = {}             for input_name, input_data in original_inputs_dict.items():                 ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...  )      def create_and_check_model(self, config, input_ids, input_mask):         model = KyutaiSpeechToTextM...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...f create_and_check_model(self, config, input_ids, input_mask):         model = KyutaiSpeechToTextModel(config=...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_name`

Occurrences: 8

Context: ...te()             inputs_dict = {}             for input_name, input_data in original_inputs_dict.items():     ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_values`

Occurrences: 10

Context: ...], dtype=torch.long, device=torch_device)         input_values = floats_tensor([self.batch_size, 1, self.input_v...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `input_values_length`

Occurrences: 4

Context: ... seq_length=7,         text_seq_length=1,         input_values_length=192,  # gives 3 audio tokens, corresponding to th...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ...ntion_mask,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ..._cached.sequences.shape[-1]             if config.is_encoder_decoder:                 inputs["decoder_input_ids"] = ou...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...lGeneration,     KyutaiSpeechToTextProcessor,     is_torch_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...g to the default in GenerationTesterMixin         is_training=False,         use_input_mask=True,         use_t...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...oad_dataset(                 "hf-internal-testing/librispeech_asr_dummy", "clean", split="validation"             )      ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ... torch.float16)             self.assertTrue(model.lm_head.weight.data.dtype == torch.float16)              ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...aset is None:             cls._dataset = datasets.load_dataset(                 "hf-internal-testing/librispeech...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `main_input`

Occurrences: 2

Context: ... inputs_dict[input_name] = input_data             main_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...             main_input = inputs_dict[model_class.main_input_name]              # FA2 doesn't accept masking in the...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `max_new_tokens`

Occurrences: 7

Context: ...uts = model.generate(**inputs, **generate_kwargs, max_new_tokens=3)              # Let's generate again, but passi...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...eads=4,         num_key_value_heads=None,         max_position_embeddings=512,         rope_theta=10000.0,         hidden_a...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_attn`

Occurrences: 3

Context: ...ger                 gc.collect()                  model_attn = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_checkpoint`

Occurrences: 12

Context: ...dules` correctly does its job         """         model_checkpoint = "kyutai/stt-2.6b-en-trfs"         orig_import =...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_class`

Occurrences: 14

Context: ...s)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_eager`

Occurrences: 3

Context: ..._cache": True,                 }                  model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_name`

Occurrences: 4

Context: ....all_generative_model_classes:             if any(model_name in model_class.__name__.lower() for model_name in...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         s...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = KyutaiSpeechToTextModelTester(self)         sel...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...s_token_id=1,         codec_config={             "model_type": "mimi",             "num_quantizers": 8,       ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `new_attention_len`

Occurrences: 3

Context: ...es"] = outputs_cached.past_key_values             new_attention_len = outputs_cached.sequences.shape[-1]             ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=None,         max_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_codebooks`

Occurrences: 6

Context: ...   ffn_dim=38,         rms_norm_eps=1e-6,         num_codebooks=8,         frame_size=64,         delay_in_tokens...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_filters`

Occurrences: 1

Context: ...None,             "hidden_size": 16,             "num_filters": 8,             "num_residual_layers": 1,       ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=None,         max_position_embeddings=512,       ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_quantizers`

Occurrences: 1

Context: ...={             "model_type": "mimi",             "num_quantizers": 8,             "audio_channels": 1,            ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_residual_layers`

Occurrences: 1

Context: ...": 16,             "num_filters": 8,             "num_residual_layers": 1,             "upsampling_ratios": [8, 4],    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...ing_rate=24000))      def _load_datasamples(self, num_samples):         self._load_dataset()         ds = self....

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...nput_values_length])         padding_mask = torch.ones_like(input_values, dtype=torch.int32, device=torch_dev...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `orig_import`

Occurrences: 2

Context: ...el_checkpoint = "kyutai/stt-2.6b-en-trfs"         orig_import = __import__         accelerate_mock = unittest.m...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `original_batch_size`

Occurrences: 2

Context: ...ster.prepare_config_and_inputs_for_common         original_batch_size = self.model_tester.batch_size          self.mode...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `original_inputs_dict`

Occurrences: 2

Context: ...ion={attn_implementation}`")              config, original_inputs_dict = self.prepare_config_and_inputs_for_generate()  ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...f, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):         if use_attention_m...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ..."return_dict_in_generate": True,                 "output_scores": True,             }              # Traditional ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `outputs_cached`

Occurrences: 11

Context: ...ate` calls (like the attention mask).             outputs_cached = model.generate(**inputs, **generate_kwargs, max...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...=2048,         tie_word_embeddings=False,         pad_token_id=0,         bos_token_id=1,         codec_config={...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...batch_size, 1, self.input_values_length])         padding_mask = torch.ones_like(input_values, dtype=torch.int32...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...atches_sdpa_inference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_ke...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port unittest  import datasets import pytest from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `parent_parameterized_test`

Occurrences: 2

Context: ...f.skipTest("Test is failing, fix me :) ")         parent_parameterized_test = getattr(ModelTesterMixin, self._testMethodName)...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `past`

Occurrences: 4

Context: ...     # Tests that we can continue generating from past key values, returned from a previous `generate` c...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...vice)             model.eval()              # If "past_key_values" is not returned, skip the test (e.g. RWKV uses a...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": K...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...g, input_ids, input_values, padding_mask      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_config_and_inputs_for_common_generate`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def prepare_config_and_inputs_for_common_generate(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 5

Context: ...turn_labels)          return inputs_dict      def prepare_config_and_inputs_for_generate(self, batch_size=2):         # monkey patch prepa...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `prepare_config_and_inputs_generate`

Occurrences: 2

Context: ...return config, input_ids, attention_mask      def prepare_config_and_inputs_generate(self):         config = self.get_config()        ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `pytest`

Occurrences: 8

Context: ... tempfile import unittest  import datasets import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_accelerate,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_accelerate,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...p,     require_accelerate,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `res_attn`

Occurrences: 2

Context: ...               ).to(torch_device)                 res_attn = model_attn.generate(**inputs_dict, **generate_k...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `res_eager`

Occurrences: 2

Context: ...               ).to(torch_device)                 res_eager = model_eager.generate(**inputs_dict, **generate_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `return_dict_in_generate`

Occurrences: 3

Context: ...             "do_sample": False,                 "return_dict_in_generate": True,                 "output_scores": True,   ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...ttention_dropout=0.1,         ffn_dim=38,         rms_norm_eps=1e-6,         num_codebooks=8,         frame_size...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...one,         max_position_embeddings=512,         rope_theta=10000.0,         hidden_act="silu",         head_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...ity, should rather be processor.feature_extractor.sampling_rate             cls._dataset = cls._dataset.cast_colu...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 del model            ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=7,         text_seq_length=1,         input_value...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = KyutaiSpeechTo...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...  with unittest.mock.patch("builtins.__import__", side_effect=import_accelerate_mock):             accelerate_a...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `sliding_window`

Occurrences: 6

Context: ...lizer_range=0.02,         use_cache=True,         sliding_window=512,         attention_dropout=0.1,         ffn_d...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...load_dataset()         ds = self._dataset         speech_samples = ds.sort("id")[:num_samples]["audio"]         re...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ....         """         max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...l_checkpoint = "kyutai/stt-2.6b-en-trfs"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...the PyTorch Moshi ASR model."""  import gc import tempfile import unittest  import datasets import pytest fr...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_bf16_fp32_conversion`

Occurrences: 1

Context: ...iSpeechToTextBf16Test(unittest.TestCase):     def test_bf16_fp32_conversion(self):         r"""         A test to check wheth...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...yutaiSpeechToTextConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...TesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_cpu_offload`

Occurrences: 2

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...ed_custom_inputs=unpadded_custom_inputs)      def test_generate_continue_from_past_key_values(self):         # Tests that we can continue gener...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...o Moshi ASR that requires input_values.")     def test_generate_without_input_ids(self):         pass      @parameterized.expand(TE...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_generation(self):         """         reproduce test expecte...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_generation_batched`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_generation_batched(self):         """         reproduce test expecte...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...:         pass      @pytest.mark.generate     def test_left_padding_compatibility(self):         # TODO: this tester has non-standa...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...g approach (text and audio embeddings).")     def test_model_get_set_embeddings(self):         pass      @pytest.mark.skip(reason...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...xin,     floats_tensor,     ids_tensor, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...g approach (text and audio embeddings).")     def test_resize_embeddings_untied(self):         pass      @pytest.mark.skip(reason...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...g approach (text and audio embeddings).")     def test_resize_tokens_embeddings(self):         pass      @pytest.mark.skip(reason...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ...g approach (text and audio embeddings).")     def test_tied_weights_keys(self):         pass      @pytest.mark.skip(reason...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generat...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssor,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_accelerate,    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `text_input_ids`

Occurrences: 3

Context: ...elf):         config = self.get_config()          text_input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `text_seq_length`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         text_seq_length=1,         input_values_length=192,  # gives 3 au...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...id=2048,         audio_pad_token_id=2048,         tie_word_embeddings=False,         pad_token_id=0,         bos_token_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...ate beyond an EOS token)             # 3. ignore `token_type_ids` for simplicity             # 4. ignore `forced_e...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `torch`

Occurrences: 46

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         KyutaiSpe...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...est from parameterized import parameterized  from transformers import (     KyutaiSpeechToTextConfig,     Kyutai...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...chToTextProcessor,     is_torch_available, ) from transformers.testing_utils import (     cleanup,     require_accelerate,    ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...i ASR model."""  import gc import tempfile import unittest  import datasets import pytest from parameterized...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... base inputs work         # fine, though.         unpadded_custom_inputs = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `upsample_groups`

Occurrences: 1

Context: ..._quantization_hidden_dimension": 16,             "upsample_groups": 16,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `upsampling_ratios`

Occurrences: 1

Context: ...           "num_residual_layers": 1,             "upsampling_ratios": [8, 4],             "codebook_size": 16,       ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `use_attention_mask`

Occurrences: 3

Context: ...ference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):        ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...dim=None,         initializer_range=0.02,         use_cache=True,         sliding_window=512,         attenti...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `use_input_mask`

Occurrences: 3

Context: ...ionTesterMixin         is_training=False,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         codebook_vocab_size=2049,         v...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...ining=False,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         codebook_...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 1

Context: ...4],             "codebook_size": 16,             "vector_quantization_hidden_dimension": 16,             "upsample_groups": 16,         ...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...s=True,         codebook_vocab_size=2049,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_kyutai_speech_to_text.py_docs.md)

