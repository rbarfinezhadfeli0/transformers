# Keywords: test_modeling_dia.py

**File**: `tests/models/dia/test_modeling_dia.py`
**Keywords extracted**: 203

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...is_datasets_available():     from datasets import Audio, load_dataset  if is_torch_available():     impor...

[View in documentation](test_modeling_dia.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaConfig`

Occurrences: 5

Context: ...mport pytest  from transformers.models.dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from transfor...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaDecoder`

Occurrences: 2

Context: ... from transformers.models.dia.modeling_dia import DiaDecoder, DiaEncoder  if is_torchaudio_available():     im...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaDecoderConfig`

Occurrences: 2

Context: ...t  from transformers.models.dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from transformers.testing_utils...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaEncoder`

Occurrences: 2

Context: ...ormers.models.dia.modeling_dia import DiaDecoder, DiaEncoder  if is_torchaudio_available():     import torchau...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaEncoderConfig`

Occurrences: 2

Context: ...rs.models.dia import DiaConfig, DiaDecoderConfig, DiaEncoderConfig from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaForConditionalGeneration`

Occurrences: 6

Context: ...ort torch      from transformers import (         DiaForConditionalGeneration,         DiaModel,         DiaProcessor,         ...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...data_parallel_forward(self):         pass   class DiaForConditionalGenerationIntegrationTest(unittest.TestCase):     """     See https://gist....

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaModel`

Occurrences: 4

Context: ...rt (         DiaForConditionalGeneration,         DiaModel,         DiaProcessor,         PreTrainedConfig, ...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaModelTest`

Occurrences: 1

Context: ...abs().max().item() < 3e-3)   @require_torch class DiaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaModelTester`

Occurrences: 2

Context: ...    import soundfile as sf   @require_torch class DiaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 3

Context: ...rConditionalGeneration,         DiaModel,         DiaProcessor,         PreTrainedConfig,         PreTrainedMode...

[View in documentation](test_modeling_dia.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...s_available  from ...generation.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_config...

[View in documentation](test_modeling_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dia.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_dia.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_datasets_available():     from datasets i...

[View in documentation](test_modeling_dia.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...,         DiaModel,         DiaProcessor,         PreTrainedConfig,         PreTrainedModel,     )     from transfor...

[View in documentation](test_modeling_dia.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...  DiaProcessor,         PreTrainedConfig,         PreTrainedModel,     )     from transformers.cache_utils import (...

[View in documentation](test_modeling_dia.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Dia model."""  import copy import pathlib import ...

[View in documentation](test_modeling_dia.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...   from transformers.cache_utils import (         StaticCache,     )     from transformers.models.dia.modeling_...

[View in documentation](test_modeling_dia.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_dia.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DiaModel, DiaForCondit...

[View in documentation](test_modeling_dia.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...dules:                     with self.assertRaises(ValueError):                         model_sdpa = model_clas...

[View in documentation](test_modeling_dia.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...sf   @require_torch class DiaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 1

Context: ... in logits], [vocab_diff] * len(logits))      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 1

Context: ...pe] * len(iter_attentions)             )      def _check_encoder_attention_for_generate(self, attentions, batch_size, config, prompt_leng...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_encoder_hidden_states_for_generate`

Occurrences: 1

Context: ... * len(iter_hidden_states)             )      def _check_encoder_hidden_states_for_generate(self, hidden_states, batch_size, config, prompt_l...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 1

Context: ...cted_shape] * len(attentions),         )      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_logits`

Occurrences: 1

Context: ...3D x 2D meshes confuse the expected shape     def _check_logits(self, batch_size, logits, config):         batch_...

[View in documentation](test_modeling_dia.py_docs.md)

### `_check_scores`

Occurrences: 1

Context: ...d_shape] * len(hidden_states),         )      def _check_scores(self, batch_size, scores, generated_length, confi...

[View in documentation](test_modeling_dia.py_docs.md)

### `_prepare_for_class`

Occurrences: 1

Context: ...y search / sampling with one sequence.")      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_dia.py_docs.md)

### `all_generative_model_classes`

Occurrences: 2

Context: ... one sequence; see `skip_non_greedy_generate`     all_generative_model_classes = (DiaForConditionalGeneration,)     # TODO: supp...

[View in documentation](test_modeling_dia.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (DiaModel, DiaForConditionalGeneration) if is_t...

[View in documentation](test_modeling_dia.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...1024]]])         # fmt: on          torch.testing.assert_close(outputs.cpu(), EXPECTED_OUTPUT_TOKENS)      @slow...

[View in documentation](test_modeling_dia.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = input_ids.ne(self.pad_token_id)          decode...

[View in documentation](test_modeling_dia.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...el_sdpa = model_class.from_pretrained(tmpdirname, attn_implementation="sdpa")                 else:                    ...

[View in documentation](test_modeling_dia.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=3,  # need batch_size != num_hidden_layers       ...

[View in documentation](test_modeling_dia.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ... occur after eos         pad_token_id=98,         bos_token_id=99,         delay_pattern=None,     ):         se...

[View in documentation](test_modeling_dia.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...     PreTrainedModel,     )     from transformers.cache_utils import (         StaticCache,     )     from tran...

[View in documentation](test_modeling_dia.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...n")         librispeech_dummy = librispeech_dummy.cast_column("audio", Audio(sampling_rate=self.sampling_rate))...

[View in documentation](test_modeling_dia.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...        torchaudio.load(self.audio_prompt_1_path, channels_first=True, backend="soundfile")[0].squeeze().numpy()  ...

[View in documentation](test_modeling_dia.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ...ig.decoder_config.hidden_size)         )      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = DiaMo...

[View in documentation](test_modeling_dia.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...xist")      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_dia.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(self, has_text_modality=False, config_class=DiaConfig)         self.skip_non_greedy_generate(...

[View in documentation](test_modeling_dia.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ity` but manually testing down below         self.config_tester = ConfigTester(self, has_text_modality=False, con...

[View in documentation](test_modeling_dia.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_dia.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_model_forward(self, config, inputs_dict):         model = DiaMo...

[View in documentation](test_modeling_dia.py_docs.md)

### `cross_head_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             cross_head_dim=self.head_dim,             cross_num_key_value_he...

[View in documentation](test_modeling_dia.py_docs.md)

### `cross_hidden_size`

Occurrences: 1

Context: ...  cross_num_key_value_heads=1,  # GQA             cross_hidden_size=self.hidden_size,  # match encoder hidden size   ...

[View in documentation](test_modeling_dia.py_docs.md)

### `cross_num_attention_heads`

Occurrences: 1

Context: ...A             head_dim=self.head_dim,             cross_num_attention_heads=self.num_attention_heads,             cross_head_...

[View in documentation](test_modeling_dia.py_docs.md)

### `cross_num_key_value_heads`

Occurrences: 1

Context: ...        cross_head_dim=self.head_dim,             cross_num_key_value_heads=1,  # GQA             cross_hidden_size=self.hidd...

[View in documentation](test_modeling_dia.py_docs.md)

### `dac_chunk_len`

Occurrences: 3

Context: ...as we need wav files for the original Dia         dac_chunk_len = 512         self.audio_prompt_1_path = "/tmp/di...

[View in documentation](test_modeling_dia.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...esterMixin   if is_datasets_available():     from datasets import Audio, load_dataset  if is_torch_available...

[View in documentation](test_modeling_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ...gth, self.num_channels], self.vocab_size)         decoder_attention_mask = decoder_input_ids[..., 0].ne(self.pad_token_id)...

[View in documentation](test_modeling_dia.py_docs.md)

### `decoder_config`

Occurrences: 9

Context: ...   hidden_act=self.hidden_act,         )          decoder_config = DiaDecoderConfig(             max_position_embe...

[View in documentation](test_modeling_dia.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...um_attention_heads=2,         head_dim=8,         decoder_hidden_size=32,  # typically larger than encoder         hidd...

[View in documentation](test_modeling_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...n_mask = input_ids.ne(self.pad_token_id)          decoder_input_ids = ids_tensor([self.batch_size, self.seq_length, s...

[View in documentation](test_modeling_dia.py_docs.md)

### `decoder_past_key_values`

Occurrences: 4

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         self.assertIsInstance(attentions, ...

[View in documentation](test_modeling_dia.py_docs.md)

### `delay_pattern`

Occurrences: 9

Context: ...pad_token_id=98,         bos_token_id=99,         delay_pattern=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_dia.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...              "use_cache": True,                 "do_sample": False,                 "return_dict_in_generate...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_config`

Occurrences: 7

Context: ...delay_pattern)      def get_config(self):         encoder_config = DiaEncoderConfig(             max_position_embe...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_expected_shape`

Occurrences: 4

Context: ... prompt_length):         # Encoder config         encoder_expected_shape = (batch_size, config.encoder_config.num_attentio...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,         )[0]          ...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...y default on some models             # 5. ignore `encoder_no_repeat_ngram_size`, which is set by default in some encoder-decoder...

[View in documentation](test_modeling_dia.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...est_prepare_inputs_for_generation_kwargs_forwards(encoder_outputs=torch.randn(2, 2, 32))      @unittest.skip(reason...

[View in documentation](test_modeling_dia.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...r than encoder         hidden_act="silu",         eos_token_id=97,  # special tokens all occur after eos        ...

[View in documentation](test_modeling_dia.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ....get_max_cache_shape()             )              expected_shape = (                 batch_size,                 c...

[View in documentation](test_modeling_dia.py_docs.md)

### `expected_shape_decoder`

Occurrences: 2

Context: ...h, config.encoder_config.hidden_size)             expected_shape_decoder = (batch_size, model_input_length, config.decoder...

[View in documentation](test_modeling_dia.py_docs.md)

### `expected_shape_encoder`

Occurrences: 2

Context: ...en encoder and decoder --> check both             expected_shape_encoder = (batch_size, model_input_length, config.encoder...

[View in documentation](test_modeling_dia.py_docs.md)

### `first_caches_scores`

Occurrences: 2

Context: ...          value=1,                 )              first_caches_scores = outputs_cached.scores             outputs_cache...

[View in documentation](test_modeling_dia.py_docs.md)

### `forced_eos_token_id`

Occurrences: 2

Context: ...type_ids` for simplicity             # 4. ignore `forced_eos_token_id`, which requires further manipulation of the cont...

[View in documentation](test_modeling_dia.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...ined(tmpdirname)             encoder = DiaEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_dia.py_docs.md)

### `full_cached_scores`

Occurrences: 2

Context: ... **generate_kwargs, max_new_tokens=1)             full_cached_scores = first_caches_scores + outputs_cached.scores    ...

[View in documentation](test_modeling_dia.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...pt_2_path).unlink()         cleanup(torch_device, gc_collect=True)      @slow     @require_torch_accelerator  ...

[View in documentation](test_modeling_dia.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ...rch_device)             model.eval()              generate_kwargs = {                 "pad_token_id": -1,          ...

[View in documentation](test_modeling_dia.py_docs.md)

### `generated_length`

Occurrences: 9

Context: ...ponding to the new         # token(s)         for generated_length, iter_attentions in enumerate(attentions):       ...

[View in documentation](test_modeling_dia.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...f.num_channels = len(self.delay_pattern)      def get_config(self):         encoder_config = DiaEncoderConfig(...

[View in documentation](test_modeling_dia.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             decoder = model.get_decoder()             decoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_dia.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_dia.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache                 else decoder_past_key_values.get_max_cache_shape()             )              expected_shape = (  ...

[View in documentation](test_modeling_dia.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 2

Context: ...neration.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_dia.py_docs.md)

### `has_static_cache`

Occurrences: 2

Context: ...che = decoder_past_key_values is not None         has_static_cache = isinstance(decoder_past_key_values, StaticCache...

[View in documentation](test_modeling_dia.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...tester = DiaModelTester(self)         # Skipping `has_text_modality` but manually testing down below         self.con...

[View in documentation](test_modeling_dia.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ..._layers=2,         num_attention_heads=2,         head_dim=8,         decoder_hidden_size=32,  # typically l...

[View in documentation](test_modeling_dia.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...size=32,  # typically larger than encoder         hidden_act="silu",         eos_token_id=97,  # special token...

[View in documentation](test_modeling_dia.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...is_training=True,         vocab_size=100,         hidden_size=16,         intermediate_size=37,         num_hid...

[View in documentation](test_modeling_dia.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...en_states_for_generate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=...

[View in documentation](test_modeling_dia.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dia.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ..., is_torchaudio_available from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_dia.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...d_inputs(self) -> tuple[DiaConfig, dict]:         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_dia.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...n_id)          config = self.get_config()         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_dia.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...  vocab_size=100,         hidden_size=16,         intermediate_size=37,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...lable from transformers.utils.import_utils import is_datasets_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     is_encoder_decoder = True     # Indicates VLMs usually but there are...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     is_flaky,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_soundfile_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_soundfile_available, is_torch_available, is_torchaudio_available from...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...transformers.utils import is_soundfile_available, is_torch_available, is_torchaudio_available from transformers.utils....

[View in documentation](test_modeling_dia.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...mport is_soundfile_available, is_torch_available, is_torchaudio_available from transformers.utils.import_utils import is_da...

[View in documentation](test_modeling_dia.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=7,         max_length=50,         is_training=True,         vocab_size=100,         hidden_size...

[View in documentation](test_modeling_dia.py_docs.md)

### `iter_attentions`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, tuple) for iter_attentions in attentions], [True...

[View in documentation](test_modeling_dia.py_docs.md)

### `iter_hidden_states`

Occurrences: 7

Context: ...    self.assertListEqual(             [isinstance(iter_hidden_states, tuple) for iter_hidden_states in hidden_states],...

[View in documentation](test_modeling_dia.py_docs.md)

### `iter_logits`

Occurrences: 2

Context: ...ance(logits, tuple)         self.assertListEqual([iter_logits.shape[0] for iter_logits in logits], [batch_size]...

[View in documentation](test_modeling_dia.py_docs.md)

### `iter_scores`

Occurrences: 2

Context: ..., generated_length)         self.assertListEqual([iter_scores.shape for iter_scores in scores], [expected_shape...

[View in documentation](test_modeling_dia.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...input_ids"]          # first forward pass         last_hidden_state = model(input_ids=input_ids, decoder_input_ids=de...

[View in documentation](test_modeling_dia.py_docs.md)

### `layer_attention`

Occurrences: 2

Context: ...           self.assertListEqual(                 [layer_attention.shape for layer_attention in iter_attentions], [e...

[View in documentation](test_modeling_dia.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_attentions.shape for layer_attentions in attentions],       ...

[View in documentation](test_modeling_dia.py_docs.md)

### `layer_hidden_states`

Occurrences: 6

Context: ...ze)             self.assertTrue(                 [layer_hidden_states.shape for layer_hidden_states in iter_hidden_stat...

[View in documentation](test_modeling_dia.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         librispeec...

[View in documentation](test_modeling_dia.py_docs.md)

### `librispeech_dummy`

Occurrences: 5

Context: ...ing_rate = 44100          # prepare audio         librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](test_modeling_dia.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...sets_available():     from datasets import Audio, load_dataset  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_dia.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...= num_hidden_layers         seq_length=7,         max_length=50,         is_training=True,         vocab_size=...

[View in documentation](test_modeling_dia.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...uts = model.generate(**inputs, **generate_kwargs, max_new_tokens=4)              # Let's generate again, but passi...

[View in documentation](test_modeling_dia.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   encoder_config = DiaEncoderConfig(             max_position_embeddings=self.max_length,             num_hidden_layers=se...

[View in documentation](test_modeling_dia.py_docs.md)

### `model_checkpoint`

Occurrences: 5

Context: ... should suffice for testing purposes         self.model_checkpoint = "AntonV/Dia-1.6B"         self.sampling_rate = ...

[View in documentation](test_modeling_dia.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...")      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         """Overridden to a...

[View in documentation](test_modeling_dia.py_docs.md)

### `model_input_length`

Occurrences: 7

Context: ...e_cache and generated_length > 0:                 model_input_length = 1             else:                 model_input...

[View in documentation](test_modeling_dia.py_docs.md)

### `model_sdpa`

Occurrences: 5

Context: ...assertRaises(ValueError):                         model_sdpa = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_dia.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...mposite = True      def setUp(self):         self.model_tester = DiaModelTester(self)         # Skipping `has_te...

[View in documentation](test_modeling_dia.py_docs.md)

### `modeling_dia`

Occurrences: 1

Context: ...aticCache,     )     from transformers.models.dia.modeling_dia import DiaDecoder, DiaEncoder  if is_torchaudio_a...

[View in documentation](test_modeling_dia.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...nd)                     for name, module in model.named_modules()                     if isinstance(module, PreTr...

[View in documentation](test_modeling_dia.py_docs.md)

### `new_attention_len`

Occurrences: 2

Context: ...es"] = outputs_cached.past_key_values             new_attention_len = outputs_cached.sequences.shape[1]  # the only r...

[View in documentation](test_modeling_dia.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...ate_size=37,         num_hidden_layers=2,         num_attention_heads=2,         head_dim=8,         decoder_hidden_siz...

[View in documentation](test_modeling_dia.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...y_pattern is not None else [0, 1, 2]         self.num_channels = len(self.delay_pattern)      def get_config(sel...

[View in documentation](test_modeling_dia.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...rent,         batch_size=3,  # need batch_size != num_hidden_layers         seq_length=7,         max_length=50,     ...

[View in documentation](test_modeling_dia.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...ntion_heads=self.num_attention_heads,             num_key_value_heads=self.num_attention_heads,  # same as num_attentio...

[View in documentation](test_modeling_dia.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...er_past_key_values, StaticCache)          # When `output_attentions=True`, each iteration of generate appends the att...

[View in documentation](test_modeling_dia.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...(output_length - prompt_length))          # When `output_hidden_states=True`, each iteration of generate appends the hid...

[View in documentation](test_modeling_dia.py_docs.md)

### `output_length`

Occurrences: 4

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         s...

[View in documentation](test_modeling_dia.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ..."return_dict_in_generate": True,                 "output_scores": True,             }              # Traditional ...

[View in documentation](test_modeling_dia.py_docs.md)

### `outputs_cached`

Occurrences: 10

Context: ...ate` calls (like the attention mask).             outputs_cached = model.generate(**inputs, **generate_kwargs, max...

[View in documentation](test_modeling_dia.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...97,  # special tokens all occur after eos         pad_token_id=98,         bos_token_id=99,         delay_patter...

[View in documentation](test_modeling_dia.py_docs.md)

### `past`

Occurrences: 4

Context: ...     # Tests that we can continue generating from past key values, returned from a previous `generate` c...

[View in documentation](test_modeling_dia.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...paring the inputs accordingly             inputs["past_key_values"] = outputs_cached.past_key_values             ne...

[View in documentation](test_modeling_dia.py_docs.md)

### `pathlib`

Occurrences: 3

Context: ...for the PyTorch Dia model."""  import copy import pathlib import tempfile import unittest  import pytest  f...

[View in documentation](test_modeling_dia.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ... TODO: support new pipeline behavior in tests     pipeline_model_mapping = {}     # pipeline_model_mapping = {"text-to-aud...

[View in documentation](test_modeling_dia.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...attern,         )          return config      def prepare_config_and_inputs(self) -> tuple[DiaConfig, dict]:         input_id...

[View in documentation](test_modeling_dia.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...    }         return config, inputs_dict      def prepare_config_and_inputs_for_common(self) -> tuple[DiaConfig, dict]:         config, ...

[View in documentation](test_modeling_dia.py_docs.md)

### `prompt_length`

Occurrences: 12

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_dia.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...t pathlib import tempfile import unittest  import pytest  from transformers.models.dia import DiaConfig, D...

[View in documentation](test_modeling_dia.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...th = prompt_length + generated_length             query_length = (                 prompt_length + generated_len...

[View in documentation](test_modeling_dia.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ing_utils import (     cleanup,     is_flaky,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_dia.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...    cleanup,     is_flaky,     require_torch,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_dia.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...             "do_sample": False,                 "return_dict_in_generate": True,                 "output_scores": True,   ...

[View in documentation](test_modeling_dia.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         """Overridden to account for the ...

[View in documentation](test_modeling_dia.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...      inputs = processor(text=text, padding=True, return_tensors="pt").to(torch_device)          model = DiaForCon...

[View in documentation](test_modeling_dia.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()          # Manual testing because of composite ...

[View in documentation](test_modeling_dia.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...model_checkpoint = "AntonV/Dia-1.6B"         self.sampling_rate = 44100          # prepare audio         librispe...

[View in documentation](test_modeling_dia.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = DiaEncoder.from...

[View in documentation](test_modeling_dia.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...,  # need batch_size != num_hidden_layers         seq_length=7,         max_length=50,         is_training=Tru...

[View in documentation](test_modeling_dia.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... also composite     _is_composite = True      def setUp(self):         self.model_tester = DiaModelTester...

[View in documentation](test_modeling_dia.py_docs.md)

### `skip_non_greedy_generate`

Occurrences: 3

Context: ... greedy search / sampling with one sequence; see `skip_non_greedy_generate`     all_generative_model_classes = (DiaForCondit...

[View in documentation](test_modeling_dia.py_docs.md)

### `skippable_tests`

Occurrences: 2

Context: ...      def skip_non_greedy_generate(self):         skippable_tests = [             "test_sample_generate_dict_output...

[View in documentation](test_modeling_dia.py_docs.md)

### `soundfile`

Occurrences: 3

Context: ...rchaudio  if is_soundfile_available():     import soundfile as sf   @require_torch class DiaModelTester:     ...

[View in documentation](test_modeling_dia.py_docs.md)

### `sub_config`

Occurrences: 2

Context: ...), PreTrainedConfig):                             sub_config = getattr(model_sdpa.config, key)                ...

[View in documentation](test_modeling_dia.py_docs.md)

### `sub_models_supporting_sdpa`

Occurrences: 3

Context: ...lass.from_pretrained(tmpdirname)                  sub_models_supporting_sdpa = [                     (module._supports_sdpa or...

[View in documentation](test_modeling_dia.py_docs.md)

### `supports_sdpa_all_modules`

Occurrences: 2

Context: ... and name != ""                 ]                 supports_sdpa_all_modules = (                     all(sub_models_supporting...

[View in documentation](test_modeling_dia.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...dac_chunk_len * 5)], self.sampling_rate)      def tearDown(self):         pathlib.Path(self.audio_prompt_1_p...

[View in documentation](test_modeling_dia.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... Dia model."""  import copy import pathlib import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_assisted`

Occurrences: 1

Context: ...am",             "test_contrastive",             "test_assisted",             "test_prompt_lookup",             "...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_beam`

Occurrences: 1

Context: ...ict_output",  # return sequences > 1             "test_beam",             "test_contrastive",             "te...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...TesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_contrastive`

Occurrences: 1

Context: ...quences > 1             "test_beam",             "test_contrastive",             "test_assisted",             "test_...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_dia_model_integration_generate_audio_context`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_dia_model_integration_generate_audio_context(self):         text = ["[S1] Dia is an open weigh...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_dia_model_integration_generate_tts`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_dia_model_integration_generate_tts(self):         text = ["[S1] Dia is an open weigh...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...orward(*config_and_inputs)      @is_flaky     def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...tternLogitsProcessor` forces eos token.")     def test_generate_continue_from_past_key_values(self):         """Only a small change due to the ...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...  "test_model_parallel_beam_search",             "test_generate_without_input_ids",         ]          for test in skippable_tests:...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ed in Dia through the generate methods.")     def test_hidden_states_output(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...g="Decoder `vocab_size` does not exist")      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ... e.g. attempts at tying embeddings"     )     def test_model_get_set_embeddings(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_model_parallel_beam_search`

Occurrences: 1

Context: ...",             "test_prompt_lookup",             "test_model_parallel_beam_search",             "test_generate_without_input_ids", ...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...r-Decoder cache can not be initialized.")     def test_multi_gpu_data_parallel_forward(self):         pass   class DiaForConditionalGene...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_datasets_avail...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_prepare_inputs_for_generation_kwargs_forwards`

Occurrences: 2

Context: ...st_key_values)      @pytest.mark.generate     def test_prepare_inputs_for_generation_kwargs_forwards(self):         super().test_prepare_inputs_for_ge...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_prompt_lookup`

Occurrences: 1

Context: ...stive",             "test_assisted",             "test_prompt_lookup",             "test_model_parallel_beam_search", ...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...lGeneration} if is_torch_available() else {}      test_resize_embeddings = False     is_encoder_decoder = True     # Indic...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_sample_generate_dict_output`

Occurrences: 1

Context: ...e(self):         skippable_tests = [             "test_sample_generate_dict_output",  # return sequences > 1             "test_beam"...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...scores], [expected_shape] * len(scores))      def test_sdpa_can_dispatch_composite_models(self):         """         Overwritten as it reli...

[View in documentation](test_modeling_dia.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ... import is_datasets_available  from ...generation.test_utils import GenerationTesterMixin, has_similar_generat...

[View in documentation](test_modeling_dia.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...DecoderConfig, DiaEncoderConfig from transformers.testing_utils import (     cleanup,     is_flaky,     require_t...

[View in documentation](test_modeling_dia.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...ate beyond an EOS token)             # 3. ignore `token_type_ids` for simplicity             # 4. ignore `forced_e...

[View in documentation](test_modeling_dia.py_docs.md)

### `torch`

Occurrences: 11

Context: ...load_dataset  if is_torch_available():     import torch      from transformers import (         DiaForCon...

[View in documentation](test_modeling_dia.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils import is_soundfile_av...

[View in documentation](test_modeling_dia.py_docs.md)

### `torchaudio`

Occurrences: 3

Context: ...Encoder  if is_torchaudio_available():     import torchaudio  if is_soundfile_available():     import soundfil...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ort tempfile import unittest  import pytest  from transformers.models.dia import DiaConfig, DiaDecoderConfig, Di...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...edConfig,         PreTrainedModel,     )     from transformers.cache_utils import (         StaticCache,     )     from tran...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.models.dia`

Occurrences: 2

Context: ...ort tempfile import unittest  import pytest  from transformers.models.dia import DiaConfig, DiaDecoderConfig, DiaEncoderCon...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.models.dia.modeling_dia`

Occurrences: 1

Context: ...tils import (         StaticCache,     )     from transformers.models.dia.modeling_dia import DiaDecoder, DiaEncoder  if is_torchaudio_a...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...iaConfig, DiaDecoderConfig, DiaEncoderConfig from transformers.testing_utils import (     cleanup,     is_flaky,     require_t...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils import is_soundfile_available, is_torch_available...

[View in documentation](test_modeling_dia.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ... is_torch_available, is_torchaudio_available from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_dia.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...import copy import pathlib import tempfile import unittest  import pytest  from transformers.models.dia impo...

[View in documentation](test_modeling_dia.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...tions), (output_length - prompt_length))          use_cache = decoder_past_key_values is not None         has...

[View in documentation](test_modeling_dia.py_docs.md)

### `vocab_diff`

Occurrences: 3

Context: ...magegptmodel?) or zero (all other models)         vocab_diff = vocab_size - logits[0].shape[-1]         self.a...

[View in documentation](test_modeling_dia.py_docs.md)

### `vocab_size`

Occurrences: 20

Context: ... max_length=50,         is_training=True,         vocab_size=100,         hidden_size=16,         intermediate...

[View in documentation](test_modeling_dia.py_docs.md)

