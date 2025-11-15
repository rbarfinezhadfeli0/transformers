# Keywords: test_modeling_whisper.py

**File**: `tests/models/whisper/test_modeling_whisper.py`
**Keywords extracted**: 493

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...in model.decoder.parameters()]             except AttributeError:                 encoder_grads = [param.requires_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `Audio`

Occurrences: 12

Context: ...e():     import datasets     from datasets import Audio, load_dataset  if is_torch_available():     impor...

[View in documentation](test_modeling_whisper.py_docs.md)

### `AudioClassificationPipelineTests`

Occurrences: 1

Context: ...aticSpeechRecognitionPipelineTests",             "AudioClassificationPipelineTests",         ]:             # RuntimeError: The size...

[View in documentation](test_modeling_whisper.py_docs.md)

### `AutomaticSpeechRecognitionPipelineTests`

Occurrences: 1

Context: ...     if pipeline_test_case_name in [             "AutomaticSpeechRecognitionPipelineTests",             "AudioClassificationPipelineTests",...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `DummyTimestampLogitProcessor`

Occurrences: 4

Context: ...sperDecoder, WhisperEncoder, sinusoids      class DummyTimestampLogitProcessor(LogitsProcessor):         """This processor fakes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...(self, input_ids: torch.LongTensor, scores: torch.FloatTensor) -> torch.FloatTensor:             # we don't wan...

[View in documentation](test_modeling_whisper.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 2

Context: ...    from transformers.generation import (         GenerateEncoderDecoderOutput,     )     from transformers.generation.logits_pr...

[View in documentation](test_modeling_whisper.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 5

Context: ...s_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_whisper.py_docs.md)

### `India`

Occurrences: 9

Context: ...ar the fire, any ornaments Fred brought home from India on the mantelboard. In fact, he is quite severe o...

[View in documentation](test_modeling_whisper.py_docs.md)

### `LogitsProcessor`

Occurrences: 2

Context: ...rom transformers.generation.logits_process import LogitsProcessor     from transformers.models.whisper.modeling_whi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ndex          def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor) -> torch.FloatTensor:...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_datasets_available():     import datasets...

[View in documentation](test_modeling_whisper.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Whisper model."""  import copy import inspect imp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ificationPipelineTests",         ]:             # RuntimeError: The size of tensor a (1500) must match the size ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `SpecAugment`

Occurrences: 2

Context: ...evice = "cpu"         set_seed(0)         # Apply SpecAugment         model = WhisperModel.from_pretrained("ope...

[View in documentation](test_modeling_whisper.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (WhisperModel, WhisperF...

[View in documentation](test_modeling_whisper.py_docs.md)

### `Utah`

Occurrences: 4

Context: ...oaxial cable out of an RV and elderly couple from Utah, Hank, and Mabel lovely folks. And use it to stit...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... torch.isinf(scores).all():                 raise ValueError("Dummy logit processor is incorrectly set up. Sco...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperConfig`

Occurrences: 7

Context: ...ed import parameterized  from transformers import WhisperConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperDecoder`

Occurrences: 5

Context: ...ansformers.models.whisper.modeling_whisper import WhisperDecoder, WhisperEncoder, sinusoids      class DummyTimest...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperEncoder`

Occurrences: 3

Context: ...s.whisper.modeling_whisper import WhisperDecoder, WhisperEncoder, sinusoids      class DummyTimestampLogitProcesso...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperEncoderModelTest`

Occurrences: 1

Context: ...dden_state.shape, (13, 2))   @require_torch class WhisperEncoderModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperEncoderModelTester`

Occurrences: 2

Context: ...atic_generated_ids).all())   @require_torch class WhisperEncoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 4

Context: ...ort torch      from transformers import (         WhisperFeatureExtractor,         WhisperForAudioClassification,         W...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperForAudioClassification`

Occurrences: 4

Context: ...import (         WhisperFeatureExtractor,         WhisperForAudioClassification,         WhisperForCausalLM,         WhisperForCo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 51

Context: ...assification,         WhisperForCausalLM,         WhisperForConditionalGeneration,         WhisperModel,         WhisperProcessor, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperModel`

Occurrences: 10

Context: ...         WhisperForConditionalGeneration,         WhisperModel,         WhisperProcessor,         set_seed,     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperModelIntegrationTests`

Occurrences: 1

Context: ...  pass   @require_torch @require_torchaudio class WhisperModelIntegrationTests(unittest.TestCase):     _dataset = None      @cla...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class WhisperModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperModelTester`

Occurrences: 2

Context: ...oder_attention_mask,     }   @require_torch class WhisperModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 41

Context: ...ditionalGeneration,         WhisperModel,         WhisperProcessor,         set_seed,     )     from transformers.ge...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperStandaloneDecoderModelTest`

Occurrences: 1

Context: ...no_past_slice, atol=1e-3))   @require_torch class WhisperStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_whisper.py_docs.md)

### `WhisperStandaloneDecoderModelTester`

Occurrences: 2

Context: ...ize_tokens_embeddings(self):         pass   class WhisperStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...      self.begin_index = begin_index          def __call__(self, input_ids: torch.LongTensor, scores: torch....

[View in documentation](test_modeling_whisper.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... [TIME_STAMP_TOK_2] [TOK_N+1] ..."""          def __init__(             self, timestamp_begin, vocab_size, b...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_check_longform_generate_multi_batch`

Occurrences: 3

Context: ...gle_batch(condition_on_prev_tokens=True)      def _check_longform_generate_multi_batch(self, condition_on_prev_tokens):         config, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_check_longform_generate_single_batch`

Occurrences: 3

Context: ...odel.generation_config.suppress_tokens))      def _check_longform_generate_single_batch(self, condition_on_prev_tokens):         config, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_get_beam_kwargs`

Occurrences: 2

Context: ...0         return logits_processor_kwargs      def _get_beam_kwargs(self, num_return_sequences=1):         # Overwrit...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_get_logits_processor_kwargs`

Occurrences: 2

Context: ...       return True          return False      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         # Ov...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_load_datasamples`

Occurrences: 20

Context: ...clean", split="validation"             )      def _load_datasamples(self, num_samples):         self._load_dataset() ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...e):     _dataset = None      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_modeling_whisper.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...      text="This part of the speech",             add_special_tokens=False,             return_tensors="pt",          ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 2             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `alignment_heads`

Occurrences: 3

Context: ....to(torch_device)         model.generation_config.alignment_heads = [[2, 2], [3, 0], [3, 2], [3, 3], [3, 4], [3, 5]...

[View in documentation](test_modeling_whisper.py_docs.md)

### `all_generative_model_classes`

Occurrences: 5

Context: ...else torch.Tensor         for model_class in self.all_generative_model_classes:             config, inputs = self.model_tester.p...

[View in documentation](test_modeling_whisper.py_docs.md)

### `all_model_classes`

Occurrences: 18

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (WhisperModel, WhisperForConditionalGeneration)...

[View in documentation](test_modeling_whisper.py_docs.md)

### `apply_spec_augment`

Occurrences: 1

Context: ...isperModel.from_pretrained("openai/whisper-tiny", apply_spec_augment=True)         # Set model to training mode to ena...

[View in documentation](test_modeling_whisper.py_docs.md)

### `arg_names`

Occurrences: 6

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_whisper.py_docs.md)

### `asr_dummy`

Occurrences: 3

Context: ...<|en|>")          audio = hf_hub_download("Narsil/asr_dummy", filename="hindi.ogg", repo_type="dataset")     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `assert_close`

Occurrences: 14

Context: ....embed_positions.weight             torch.testing.assert_close(embeds, sinusoids(*embeds.shape))      def test_d...

[View in documentation](test_modeling_whisper.py_docs.md)

### `assistant_model`

Occurrences: 12

Context: ...del_id = "distil-whisper/distil-large-v2"         assistant_model = WhisperForCausalLM.from_pretrained(assistant_mo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `assistant_model_id`

Occurrences: 4

Context: ...isperProcessor.from_pretrained(model_id)          assistant_model_id = "distil-whisper/distil-large-v2"         assist...

[View in documentation](test_modeling_whisper.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_whisper.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...g,     input_features,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 12

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_whisper.py_docs.md)

### `bang`

Occurrences: 3

Context: ...and a fine Dela main de voyage cognac Before from bang and basting them tables. I deserve for you the Ja...

[View in documentation](test_modeling_whisper.py_docs.md)

### `batch_decode`

Occurrences: 36

Context: ...ngth=20)         transcript = processor.tokenizer.batch_decode(generated_ids)[0]          EXPECTED_TRANSCRIPT = ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ..._(             self, timestamp_begin, vocab_size, batch_size, max_length, min_space=3, seed=0, is_length_ascen...

[View in documentation](test_modeling_whisper.py_docs.md)

### `beam_indices`

Occurrences: 5

Context: ... output_scores=True         )          # Check if beam_indices and sequences_scores are in the output         se...

[View in documentation](test_modeling_whisper.py_docs.md)

### `beam_kwargs`

Occurrences: 4

Context: ...quences` differs from the core `generate`         beam_kwargs = super()._get_beam_kwargs(num_return_sequences=n...

[View in documentation](test_modeling_whisper.py_docs.md)

### `begin_index`

Occurrences: 5

Context: ...ength             self.count = 0             self.begin_index = 0              self.let_pass = [[] for _ in ran...

[View in documentation](test_modeling_whisper.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...ions=30,         max_target_positions=40,         bos_token_id=98,         eos_token_id=98,         pad_token_id...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...    def test_offloaded_cache_implementation(self, cache_implementation):         pass      @require_torch_fp16     def t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cache_size_limit`

Occurrences: 1

Context: ...ned/not conditioned)         torch._dynamo.config.cache_size_limit = 4         torch._dynamo.reset()          proces...

[View in documentation](test_modeling_whisper.py_docs.md)

### `can_produce`

Occurrences: 2

Context: ...o_time_stamp_counter[prev_k] = 0                  can_produce = self.no_time_stamp_counter[prev_k] > self.min_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cast_column`

Occurrences: 11

Context: ...n", split="test", streaming=True)         ds = ds.cast_column("audio", datasets.Audio(sampling_rate=16_000))   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Whisp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `classifier_proj_size`

Occurrences: 5

Context: ...v_layers=1,         suppress_tokens=None,         classifier_proj_size=4,         num_labels=2,         is_encoder_decod...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cloned_embeddings`

Occurrences: 4

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_whisper.py_docs.md)

### `compression_ratio_threshold`

Occurrences: 11

Context: ... 0.2, 0.4, 0.6, 0.8, 1.0)             gen_kwargs["compression_ratio_threshold"] = 2.4             gen_kwargs["logprob_threshold...

[View in documentation](test_modeling_whisper.py_docs.md)

### `condition_on_prev_tokens`

Occurrences: 27

Context: ...       prompt_ids=prompt_ids,                     condition_on_prev_tokens=True,                 )                 for row i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...set())      def test_model_forward(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_whisper.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...el_tester = WhisperModelTester(self)         self.config_tester = ConfigTester(self, config_class=WhisperConfig) ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_whisper.py_docs.md)

### `correct_outlen`

Occurrences: 4

Context: ...)             out_len = len(outputs)              correct_outlen = 5              # loss is at first position     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(self, config, input_ids):         model = Whisper...

[View in documentation](test_modeling_whisper.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_id          return config, inputs_dict      def create_and_check_decoder_model_past(self, config, input_ids):         config.use_cach...

[View in documentation](test_modeling_whisper.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...ue(last_hidden_state.shape, (13, 7, 16))      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = Whisp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `create_and_check_model_forward`

Occurrences: 6

Context: ...) // 2 + 1          return input_lengths      def create_and_check_model_forward(self, config, inputs_dict, freeze_encoder=False):...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_whisper.py_docs.md)

### `cuda_expectation`

Occurrences: 2

Context: ...doned school bus and slap myself awake."]         cuda_expectation = [" Folks, I spend a lot of time right over ther...

[View in documentation](test_modeling_whisper.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_whisper.py_docs.md)

### `datasets`

Occurrences: 7

Context: ...terMixin   if is_datasets_available():     import datasets     from datasets import Audio, load_dataset  if ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decode_with_timestamps`

Occurrences: 1

Context: ...or.batch_decode(result, skip_special_tokens=True, decode_with_timestamps=True)          no_timestamp_matches = re.split(r"...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoded_all`

Occurrences: 18

Context: ...enerate(**inputs, return_timestamps=True)         decoded_all = processor.batch_decode(result, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoded_all_segments`

Occurrences: 3

Context: ... condition_on_prev_tokens=True,         )         decoded_all_segments = processor.batch_decode(result, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoded_first_segment`

Occurrences: 3

Context: ... condition_on_prev_tokens=True,         )         decoded_first_segment = processor.batch_decode(result, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoded_single`

Occurrences: 15

Context: ...0:])         audios.append(one_audio[:])          decoded_single = []         for audio in audios:             inp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoded_with_timestamps`

Occurrences: 3

Context: ...self.assertEqual(decoded, EXPECTED_TEXT)          decoded_with_timestamps = processor.batch_decode(result, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_attention_heads`

Occurrences: 3

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             input_chann...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_attention_mask`

Occurrences: 11

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if decoder_attention_mask is None:  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 3

Context: ...      pad_token_id=self.pad_token_id,             decoder_ffn_dim=self.hidden_size,             encoder_ffn_dim=sel...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_grads`

Occurrences: 3

Context: ...am in model.encoder.parameters()]                 decoder_grads = [param.requires_grad for param in model.decoder...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_input_ids`

Occurrences: 40

Context: ..._inputs_dict(     config,     input_features,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... model.get_input_embeddings()             inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_position_ids`

Occurrences: 2

Context: ...res=input_dict["input_features"],                 decoder_position_ids=position_ids,             ).logits             # ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_seq_length`

Occurrences: 7

Context: ...en_states), expected_num_layers)                  decoder_seq_length = getattr(self.model_tester, "decoder_seq_length"...

[View in documentation](test_modeling_whisper.py_docs.md)

### `decoder_start_token_id`

Occurrences: 14

Context: ... pad_token_id=0,         num_mel_bins=80,         decoder_start_token_id=85,         num_conv_layers=1,         suppress_t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `detect_language`

Occurrences: 2

Context: ...eatures.to(torch_device)          lang_id = model.detect_language(input_features)[0].item()          ids_to_lang = ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...Generation.from_pretrained("openai/whisper-tiny", device_map="auto")          ds = load_dataset("distil-whispe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `do_sample`

Occurrences: 11

Context: ...False      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         # Overwritten from `...

[View in documentation](test_modeling_whisper.py_docs.md)

### `eager`

Occurrences: 5

Context: ...       config.return_dict = True          # force eager attention to support output attentions         co...

[View in documentation](test_modeling_whisper.py_docs.md)

### `eager_generated_ids`

Occurrences: 6

Context: ...eatures = input_features.to(torch_device)         eager_generated_ids = model.generate(input_features, max_new_tokens=6...

[View in documentation](test_modeling_whisper.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...rate(input_features, num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_gene...

[View in documentation](test_modeling_whisper.py_docs.md)

### `eating`

Occurrences: 24

Context: ...oast beef looming before us, similarly drawn from eating and"                     " its results occur most...

[View in documentation](test_modeling_whisper.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...et_encoder()             self.assertFalse(encoder.embed_positions.weight.requires_grad)      def test_encoder_sinus...

[View in documentation](test_modeling_whisper.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...          head_logits = logits[0] @ model.decoder.embed_tokens.weight.T         torch.testing.assert_close(head_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_attention_heads`

Occurrences: 3

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 3

Context: ...    decoder_ffn_dim=self.hidden_size,             encoder_ffn_dim=self.hidden_size,             decoder_start_token...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_grads`

Occurrences: 3

Context: ...reeze_encoder()              try:                 encoder_grads = [param.requires_grad for param in model.encoder...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,         )[0]          ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_inputs`

Occurrences: 4

Context: ...             encoder = model.encoder              encoder_inputs = {"input_features": inputs["input_features"]}   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_key_length`

Occurrences: 2

Context: ...lf.model_tester, "decoder_key_length", 1)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 10

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_layers`

Occurrences: 3

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...        ]             expected_arg_names.extend(["encoder_outputs"])             self.assertListEqual(arg_names[: l...

[View in documentation](test_modeling_whisper.py_docs.md)

### `encoder_seq_length`

Occurrences: 8

Context: ...yers)              if hasattr(self.model_tester, "encoder_seq_length"):                 seq_length = self.model_tester...

[View in documentation](test_modeling_whisper.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ...et_positions=40,         bos_token_id=98,         eos_token_id=98,         pad_token_id=0,         num_mel_bins=...

[View in documentation](test_modeling_whisper.py_docs.md)

### `exp_segment`

Occurrences: 2

Context: ...        ]         # fmt: on          for segment, exp_segment in zip(generate_outputs["segments"][0], EXPECTED_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_arg_names`

Occurrences: 7

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "input_features",            ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_output`

Occurrences: 7

Context: ...          },         ]         # fmt: on          expected_output = Expectations(             {("xpu", None): EXPEC...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_output_type`

Occurrences: 3

Context: ...tput_type(self, return_dict_in_generate):         expected_output_type = GenerateEncoderDecoderOutput if return_dict_in_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_with_prompt`

Occurrences: 2

Context: ...scover in it but little of Rocky Ithaca."         expected_with_prompt = " He has grave doubts whether Sir Frederick Lei...

[View in documentation](test_modeling_whisper.py_docs.md)

### `expected_without_prompt`

Occurrences: 2

Context: ...e(input_features, prompt_ids=prompt_ids)          expected_without_prompt = " He has grave doubts whether Sir Frederick Lay...

[View in documentation](test_modeling_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 7

Context: ... input_speech = self._load_datasamples(1)         feature_extractor = WhisperFeatureExtractor()         input_feature...

[View in documentation](test_modeling_whisper.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_whisper.py_docs.md)

### `first_text`

Occurrences: 4

Context: ...for x in ds["audio"]], dtype=np.float32)          first_text = ds[0]["text"].lower()         last_text = ds[-1...

[View in documentation](test_modeling_whisper.py_docs.md)

### `fixtures_common_voice`

Occurrences: 1

Context: ... = load_dataset(             "hf-internal-testing/fixtures_common_voice",             "ja",             split="test",    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `force_unique_generate_call`

Occurrences: 1

Context: ...erate(batch_size=batch_size)         inputs_dict["force_unique_generate_call"] = True         return config, inputs_dict      ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `forced_decoder_ids`

Occurrences: 3

Context: ...atures = input_features.to(torch_device)          forced_decoder_ids = processor.get_decoder_prompt_ids(             t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `freeze_encoder`

Occurrences: 5

Context: ...nd_check_model_forward(self, config, inputs_dict, freeze_encoder=False):         model = WhisperModel(config=confi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `from_pretrained`

Occurrences: 88

Context: ...(tmpdirname)             encoder = WhisperEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_whisper.py_docs.md)

### `gen_kwargs`

Occurrences: 36

Context: ....prev_bos_token_id = timestamp_begin - 3          gen_kwargs = {             "logits_processor": logits_proces...

[View in documentation](test_modeling_whisper.py_docs.md)

### `generate_outputs`

Occurrences: 14

Context: ...atures = input_features.to(torch_device)          generate_outputs = model.generate(             input_features, max...

[View in documentation](test_modeling_whisper.py_docs.md)

### `generated_ids`

Occurrences: 33

Context: ...atures = input_features.to(torch_device)          generated_ids = model.generate(input_features, num_beams=5, max...

[View in documentation](test_modeling_whisper.py_docs.md)

### `generated_ids_forced`

Occurrences: 2

Context: ...se, language="<|de|>", task="transcribe")         generated_ids_forced = model.generate(input_features, do_sample=False,...

[View in documentation](test_modeling_whisper.py_docs.md)

### `generation_config`

Occurrences: 28

Context: ...t fast and not require downloading a model with a generation_config         model.generation_config.__setattr__("lang...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_config`

Occurrences: 9

Context: ...id]], device=torch_device)          config = self.get_config()         inputs_dict = prepare_whisper_inputs_di...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...ict):         model = WhisperModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 1

Context: ...h_device)          forced_decoder_ids = processor.get_decoder_prompt_ids(             task="transcribe",             langu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_expectation`

Occurrences: 4

Context: ..._CUDA, ("rocm", (9, 4)): EXPECTED_ROCM}         ).get_expectation()          transcript = processor.batch_decode(ge...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...r_attention_mask", None)              wte = model.get_input_embeddings()             inputs["decoder_inputs_embeds"] = w...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_output_embeddings`

Occurrences: 4

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 3

Context: ...te(input_features)         prompt_ids = processor.get_prompt_ids("Leighton", return_tensors="pt").to(torch_device)...

[View in documentation](test_modeling_whisper.py_docs.md)

### `get_subsampled_output_lengths`

Occurrences: 3

Context: ...uts()         return config, inputs_dict      def get_subsampled_output_lengths(self, input_lengths):         """         Compute...

[View in documentation](test_modeling_whisper.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_whisper.py_docs.md)

### `head_logits`

Occurrences: 2

Context: ...           ]         )         # fmt: on          head_logits = logits[0] @ model.decoder.embed_tokens.weight.T...

[View in documentation](test_modeling_whisper.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...y as np import pytest from huggingface_hub import hf_hub_download from parameterized import parameterized  from tra...

[View in documentation](test_modeling_whisper.py_docs.md)

### `hidden_act`

Occurrences: 9

Context: ...ention_heads=4,         input_channels=1,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 12

Context: ...ut_channels=1,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...use_labels=False,         vocab_size=200,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_whisper.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_whisper.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t unittest  import numpy as np import pytest from huggingface_hub import hf_hub_download from parameterized import ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ids_tensor`

Occurrences: 10

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ids_to_lang`

Occurrences: 3

Context: ...etect_language(input_features)[0].item()          ids_to_lang = {v: k for k, v in model.generation_config.lang_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ..., is_torchaudio_available from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_channels`

Occurrences: 15

Context: ..._layers=2,         num_attention_heads=4,         input_channels=1,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_dict`

Occurrences: 29

Context: ...ef test_beam_search_output(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_features`

Occurrences: 274

Context: ... def prepare_whisper_inputs_dict(     config,     input_features,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ...n_index = begin_index          def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor) -> ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ... input_ids,             position_ids,             input_ids_shared_prefix,             mask_shared_prefix,             posi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_lengths`

Occurrences: 8

Context: ...dict      def get_subsampled_output_lengths(self, input_lengths):         """         Computes the output length ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `input_speech`

Occurrences: 56

Context: ...per-tiny")         model.to(torch_device)         input_speech = self._load_datasamples(1)         feature_extra...

[View in documentation](test_modeling_whisper.py_docs.md)

### `inputs_dict`

Occurrences: 70

Context: ...vice)          config = self.get_config()         inputs_dict = prepare_whisper_inputs_dict(             config...

[View in documentation](test_modeling_whisper.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...the PyTorch Whisper model."""  import copy import inspect import os import random import re import tempfile...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...lf):         dtype = torch.float16 if (torch.cuda.is_available() or is_torch_xpu_available()) else torch.float32...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...lable from transformers.utils.import_utils import is_datasets_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...bels=2,         is_encoder_decoder=False,         is_decoder=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_encoder_decoder`

Occurrences: 14

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = False     # Needs...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     is_flaky,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_increasing`

Occurrences: 2

Context: ...oat(t[2:-2]) for t in timestamp_matches]          is_increasing = all(timestamp_floats[i] <= timestamp_floats[i +...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_length_ascending`

Occurrences: 4

Context: ...ize, batch_size, max_length, min_space=3, seed=0, is_length_ascending=True         ):             self.timestamp_begin ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...8, 0.9]      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_torch_xpu_available, is_torchaudio_available ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_torch_xpu_available, is_torchaudio_available from transformers.utils....

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...mport is_torch_available, is_torch_xpu_available, is_torchaudio_available from transformers.utils.import_utils import is_da...

[View in documentation](test_modeling_whisper.py_docs.md)

### `is_training`

Occurrences: 11

Context: ... num_hidden_layers         seq_length=60,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_whisper.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_whisper.py_docs.md)

### `labels_length`

Occurrences: 8

Context: ...tures = input_dict["input_features"]              labels_length = config.max_target_positions             labels ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `lang_id`

Occurrences: 6

Context: ...t_features"]          language = "<|de|>"         lang_id = 6          input_features = input_features.repe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `lang_to_id`

Occurrences: 3

Context: ...nfig         model.generation_config.__setattr__("lang_to_id", {"<|en|>": 1})         model.generation_config....

[View in documentation](test_modeling_whisper.py_docs.md)

### `last_hidden_state`

Occurrences: 16

Context: ...input_ids"]          # first forward pass         last_hidden_state = model(input_features, decoder_input_ids=decoder...

[View in documentation](test_modeling_whisper.py_docs.md)

### `last_text`

Occurrences: 4

Context: ...       first_text = ds[0]["text"].lower()         last_text = ds[-1]["text"].lower()          input_features ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `let_pass`

Occurrences: 3

Context: ...           self.begin_index = 0              self.let_pass = [[] for _ in range(batch_size)]             for...

[View in documentation](test_modeling_whisper.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 11

Context: ...oad_dataset(                 "hf-internal-testing/librispeech_asr_dummy", "clean", split="validation"             )      ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `librispeech_long`

Occurrences: 2

Context: ...)          dataset = load_dataset("distil-whisper/librispeech_long", "clean", split="validation")         sample = d...

[View in documentation](test_modeling_whisper.py_docs.md)

### `load_dataset`

Occurrences: 24

Context: ...  import datasets     from datasets import Audio, load_dataset  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_whisper.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...derOutput,     )     from transformers.generation.logits_process import LogitsProcessor     from transformers.mode...

[View in documentation](test_modeling_whisper.py_docs.md)

### `logits_processor`

Occurrences: 13

Context: ...stamp_tokens = 20         max_length = 16         logits_processor = [             DummyTimestampLogitProcessor(    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `logits_processor_kwargs`

Occurrences: 3

Context: ...ature": 0.0` to be able to do beam search         logits_processor_kwargs = super()._get_logits_processor_kwargs(do_sample=...

[View in documentation](test_modeling_whisper.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 decoder_input_ids=input_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `logprob_threshold`

Occurrences: 14

Context: ...n_ratio_threshold"] = 2.4             gen_kwargs["logprob_threshold"] = -1.0          outputs = model.generate(long_i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `long_input_features`

Occurrences: 10

Context: ...   # len = 250 with num_input_frames = 60         long_input_features = torch.cat([input_features.repeat(1, 1, 4), inpu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `long_input_speech`

Occurrences: 2

Context: ... input_speech = self._load_datasamples(5)         long_input_speech = np.concatenate(input_speech, dtype=np.float32) ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `manual_seed`

Occurrences: 7

Context: ...ogprob_threshold": -1.0,         }          torch.manual_seed(0)         result = model.generate(input_features...

[View in documentation](test_modeling_whisper.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...    config.mask_feature_prob = 0.2         config.mask_feature_length = 2          for model_class in self.all_model_cl...

[View in documentation](test_modeling_whisper.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.mask_feature_prob = 0.2         config.mask_feature_length = 2     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...             input_ids_shared_prefix,             mask_shared_prefix,             position_ids_shared_prefix,         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...       config.mask_time_prob = 0.2         config.mask_time_length = 2          for model_class in self.all_model_cl...

[View in documentation](test_modeling_whisper.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.mask_time_prob = 0.2         config.mask_time_length = 2        ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_initial_timestamp_index`

Occurrences: 2

Context: ... same begin token         model.generation_config.max_initial_timestamp_index = 0         model.generation_config.prev_bos_toke...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_length`

Occurrences: 28

Context: ...   self, timestamp_begin, vocab_size, batch_size, max_length, min_space=3, seed=0, is_length_ascending=True   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_new_tokens`

Occurrences: 22

Context: ...       prompt_ids = decoder_input_ids[:4]         max_new_tokens = 8          with self.assertRaisesRegex(        ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_position_embeddings`

Occurrences: 15

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=20,         max_source_positions=30,         max_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_source_positions`

Occurrences: 15

Context: ...=0.1,         max_position_embeddings=20,         max_source_positions=30,         max_target_positions=40,         bos_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `max_target_positions`

Occurrences: 22

Context: ...ings=20,         max_source_positions=30,         max_target_positions=40,         bos_token_id=98,         eos_token_id...

[View in documentation](test_modeling_whisper.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `min_space`

Occurrences: 5

Context: ...estamp_begin, vocab_size, batch_size, max_length, min_space=3, seed=0, is_length_ascending=True         ):   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `min_space_between_timestamps`

Occurrences: 2

Context: ...   self.vocab_size = vocab_size              self.min_space_between_timestamps = min_space             self.timestamp_tokens = t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_model_forward(self):     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_class`

Occurrences: 56

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_embed`

Occurrences: 7

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...torch_xpu_available()) else torch.float32         model_id = "openai/whisper-large-v2"         model = Whisp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...hich also works for `test_model_parallelism`)     model_split_percents = [0.5, 0.8, 0.9]      # TODO: Fix the failed tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_tester`

Occurrences: 70

Context: ...rn beam_kwargs      def setUp(self):         self.model_tester = WhisperModelTester(self)         self.config_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `model_vocab_size`

Occurrences: 17

Context: ... False:                 model.eval()              model_vocab_size = config.vocab_size             # Retrieve the em...

[View in documentation](test_modeling_whisper.py_docs.md)

### `modeling_whisper`

Occurrences: 1

Context: ...itsProcessor     from transformers.models.whisper.modeling_whisper import WhisperDecoder, WhisperEncoder, sinusoids ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `models_equal`

Occurrences: 3

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_whisper.py_docs.md)

### `multilingual_librispeech`

Occurrences: 2

Context: ...orch_device)          ds = load_dataset("facebook/multilingual_librispeech", "german", split="test", streaming=True)        ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `must_produce`

Occurrences: 2

Context: ...self.min_space_between_timestamps                 must_produce = (                     input_ids[k][2:].le(self....

[View in documentation](test_modeling_whisper.py_docs.md)

### `new_max_length`

Occurrences: 4

Context: ... dtype=torch.int64).to(torch_device)              new_max_length = config.max_target_positions + 100             m...

[View in documentation](test_modeling_whisper.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_whisper.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...tch_size, 3), config.vocab_size).clamp(2)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_whisper.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `no_grad`

Occurrences: 11

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      def te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `no_speech_threshold`

Occurrences: 13

Context: ...condition_on_prev_tokens:             gen_kwargs["no_speech_threshold"] = 0.6             gen_kwargs["temperature"] = (...

[View in documentation](test_modeling_whisper.py_docs.md)

### `no_time_stamp_counter`

Occurrences: 6

Context: ...ascending = is_length_ascending              self.no_time_stamp_counter = batch_size * [0]             self.prev_highest_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `no_timestamp_matches`

Occurrences: 2

Context: ...okens=True, decode_with_timestamps=True)          no_timestamp_matches = re.split(r"<\|[\d\.]+\|>", decoded_with_timesta...

[View in documentation](test_modeling_whisper.py_docs.md)

### `no_timestamps_token_id`

Occurrences: 3

Context: ....to(torch_device)         model.generation_config.no_timestamps_token_id = 11         model.generation_config.pad_token_id...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_attention_heads`

Occurrences: 19

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         input_channels=1,         hidden_act="...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_beams`

Occurrences: 12

Context: ...eam_kwargs["num_return_sequences"] = beam_kwargs["num_beams"]         return beam_kwargs      def setUp(self)...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_conv_layers`

Occurrences: 11

Context: ...ns=80,         decoder_start_token_id=85,         num_conv_layers=1,         suppress_tokens=None,     ):         s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_hidden`

Occurrences: 2

Context: ...rent,         batch_size=3,  # need batch_size != num_hidden layers         seq_length=60,         is_training...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_hidden_layers`

Occurrences: 22

Context: ...rent,         batch_size=3,  # need batch_size != num_hidden_layers         seq_length=60,         is_training=True, ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_input_frames`

Occurrences: 2

Context: ..._dict["input_features"]          # len = 250 with num_input_frames = 60         long_input_features = torch.cat([inp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...ens=None,         classifier_proj_size=4,         num_labels=2,         is_encoder_decoder=False,         is_d...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_mel_bins`

Occurrences: 12

Context: ... eos_token_id=98,         pad_token_id=0,         num_mel_bins=80,         decoder_start_token_id=85,         nu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_return_sequences`

Occurrences: 11

Context: ..._processor_kwargs      def _get_beam_kwargs(self, num_return_sequences=1):         # Overwritten from `GenerationTesterM...

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_samples`

Occurrences: 17

Context: ...n"             )      def _load_datasamples(self, num_samples):         self._load_dataset()         ds = self....

[View in documentation](test_modeling_whisper.py_docs.md)

### `num_timestamp_tokens`

Occurrences: 7

Context: ...config.vocab_size          batch_size = 1         num_timestamp_tokens = 20         max_length = 16         logits_proce...

[View in documentation](test_modeling_whisper.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...port tempfile import time import unittest  import numpy as np import pytest from huggingface_hub import h...

[View in documentation](test_modeling_whisper.py_docs.md)

### `one_audio`

Occurrences: 20

Context: ...-testing/librispeech_asr_dummy", "clean")         one_audio = np.concatenate([x["array"] for x in ds["validat...

[View in documentation](test_modeling_whisper.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...s.repeat(1, 1, 50)         attention_mask = torch.ones_like(input_features, dtype=torch.long)[:, 0]          ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `original_config`

Occurrences: 6

Context: ...ze_tokens_embeddings(self):         (             original_config,             inputs_dict,         ) = self.model_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ..._prefix.shape == torch.Size([1, 6, ...])          out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_whisper.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ed_encoder_key_length],             )             out_len = len(outputs)              correct_outlen = 5   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... -1, :]  # last tokens in each batch line         out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_attentions`

Occurrences: 12

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_embeds`

Occurrences: 8

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_offsets`

Occurrences: 4

Context: ...h_decode(generated_ids, skip_special_tokens=True, output_offsets=True)         self.assertEqual(transcript, EXPECT...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...return_sequences=3, return_dict_in_generate=True, output_scores=True         )          # Check if beam_indices a...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_with_prompt`

Occurrences: 4

Context: ...n", return_tensors="pt").to(torch_device)         output_with_prompt = model.generate(input_features, prompt_ids=promp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `output_without_prompt`

Occurrences: 4

Context: ...atures = input_features.to(torch_device)          output_without_prompt = model.generate(input_features)         prompt_i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `outputs_embeds`

Occurrences: 2

Context: ...uts"] = encoder(**encoder_inputs)                 outputs_embeds = model(**inputs)[0]              self.assertTrue...

[View in documentation](test_modeling_whisper.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_whisper.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_whisper.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...oder_attention_mask = decoder_input_ids.ne(config.pad_token_id)     return {         # "input_ids": input_featur...

[View in documentation](test_modeling_whisper.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ... from huggingface_hub import hf_hub_download from parameterized import parameterized  from transformers import Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_whisper.py_docs.md)

### `permutation_idx`

Occurrences: 7

Context: ...everse the ordering of the input features         permutation_idx = (             torch.arange(input_features.shape...

[View in documentation](test_modeling_whisper.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_whisper.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_whisper.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...l()          (             input_ids,             position_ids,             input_ids_shared_prefix,            ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 2

Context: ...efix,             mask_shared_prefix,             position_ids_shared_prefix,         ) = self._get_custom_4d_mask_test_data()...

[View in documentation](test_modeling_whisper.py_docs.md)

### `pred_ids`

Occurrences: 4

Context: ...hort-form generation without fallback             pred_ids = model.generate(**inputs, return_dict_in_generat...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 18

Context: ...  self.suppress_tokens = suppress_tokens      def prepare_config_and_inputs(self):         input_features = floats_tensor([se...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 24

Context: ...s_tokens=self.suppress_tokens,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...isperConfig)         self.maxDiff = 3000      def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs_dict ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prepare_whisper_inputs_dict`

Occurrences: 3

Context: ...rchaudio_available():     import torchaudio   def prepare_whisper_inputs_dict(     config,     input_features,     decoder_inpu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prev_bos_token_id`

Occurrences: 2

Context: ...mestamp_index = 0         model.generation_config.prev_bos_token_id = timestamp_begin - 3          gen_kwargs = {    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prev_highest_timestamp`

Occurrences: 3

Context: ...stamp_counter = batch_size * [0]             self.prev_highest_timestamp = batch_size * [0]             self.batch_size = ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prev_k`

Occurrences: 8

Context: ...s.shape[0] < self.batch_size:                     prev_k = k + self.batch_size - input_ids.shape[0]       ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `processed_inputs`

Occurrences: 3

Context: ...r.from_pretrained("openai/whisper-large")         processed_inputs = processor(             audio=input_speech,     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name in [  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prompt_condition_type`

Occurrences: 3

Context: ...ttention_mask=attention_mask,                     prompt_condition_type=prompt_type,                     max_new_tokens=5...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prompt_ids`

Occurrences: 19

Context: ...ut_ids = torch.arange(5).to(torch_device)         prompt_ids = decoder_input_ids[:4]         max_new_tokens = ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `prompt_type`

Occurrences: 2

Context: ...ut_features, dtype=torch.long)[:, 0]          for prompt_type in ["first-segment", "all-segments"]:            ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...t time import unittest  import numpy as np import pytest from huggingface_hub import hf_hub_download from ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `random`

Occurrences: 8

Context: ...."""  import copy import inspect import os import random import re import tempfile import time import unit...

[View in documentation](test_modeling_whisper.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_whisper.py_docs.md)

### `raw_audio`

Occurrences: 6

Context: ...lename="hindi.ogg", repo_type="dataset")          raw_audio, sr = torchaudio.load(audio)         input_speech...

[View in documentation](test_modeling_whisper.py_docs.md)

### `raw_speech`

Occurrences: 1

Context: ...     input_features = processor.feature_extractor(raw_speech=input_speech, return_tensors="pt").input_features...

[View in documentation](test_modeling_whisper.py_docs.md)

### `renormalize_logits`

Occurrences: 2

Context: ...          "logprob_threshold": -1.0,             "renormalize_logits": True,  # necessary to match OAI beam search imp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...ownload("Narsil/asr_dummy", filename="hindi.ogg", repo_type="dataset")          raw_audio, sr = torchaudio.lo...

[View in documentation](test_modeling_whisper.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...tils import (     Expectations,     is_flaky,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_whisper.py_docs.md)

### `require_torch`

Occurrences: 7

Context: ...ations,     is_flaky,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_whisper.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...y,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_accelerator,     require_torchaudio,     slow,     torch_devi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ...ch_fp16,     require_torch_multi_accelerator,     require_torchaudio,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_whisper.py_docs.md)

### `requires_grad`

Occurrences: 5

Context: ...      try:                 encoder_grads = [param.requires_grad for param in model.encoder.parameters()]         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `resize_token_embeddings`

Occurrences: 5

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_attention_mask`

Occurrences: 9

Context: ...ngest",             truncation=False,             return_attention_mask=True,             return_tensors="pt",         )....

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          # force eager attention to suppor...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_dict_in_generate`

Occurrences: 7

Context: ...ut_features, num_beams=3, num_return_sequences=3, return_dict_in_generate=True, output_scores=True         )          # Che...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_segments`

Occurrences: 7

Context: ...logits_processor": logits_processor,             "return_segments": True,             "condition_on_prev_tokens": c...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_tensors`

Occurrences: 49

Context: ... input_features = feature_extractor(input_speech, return_tensors="pt", sampling_rate=16_000).input_features       ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_timestamps`

Occurrences: 32

Context: ...h          # if input features are long can't set return_timestamps to False         with self.assertRaises(ValueErro...

[View in documentation](test_modeling_whisper.py_docs.md)

### `return_token_timestamps`

Occurrences: 6

Context: ...features, max_length=448, return_timestamps=True, return_token_timestamps=True, return_segments=True         )      @slow  ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `rocm_expectation`

Occurrences: 3

Context: ...doned school bus and slap myself a wig."]         rocm_expectation = [" Folks, I spend a lot of time right over ther...

[View in documentation](test_modeling_whisper.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 60

Context: ...ture_extractor(input_speech, return_tensors="pt", sampling_rate=16_000).input_features          with torch.no_gra...

[View in documentation](test_modeling_whisper.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = WhisperEncoder....

[View in documentation](test_modeling_whisper.py_docs.md)

### `segment_list`

Occurrences: 4

Context: ...[segment["token_timestamps"].shape for segment in segment_list]             for segment_list in generate_outputs...

[View in documentation](test_modeling_whisper.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_whisper.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...   config._attn_implementation = "eager"          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...,  # need batch_size != num_hidden_layers         seq_length=60,         is_training=True,         use_labels=...

[View in documentation](test_modeling_whisper.py_docs.md)

### `sequences_scores`

Occurrences: 5

Context: ...ue         )          # Check if beam_indices and sequences_scores are in the output         self.assertIn("beam_ind...

[View in documentation](test_modeling_whisper.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...["num_beams"]         return beam_kwargs      def setUp(self):         self.model_tester = WhisperModelTe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `set_begin_index`

Occurrences: 1

Context: ...].append(random.randint(1, 10) <= 3)          def set_begin_index(self, begin_index: int):             self.begin_i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(), (torch.nn.Conv1d))             model.set_input_embeddings(torch.nn.Conv1d(10, 10, 3))             x = model...

[View in documentation](test_modeling_whisper.py_docs.md)

### `set_seed`

Occurrences: 19

Context: ...  WhisperModel,         WhisperProcessor,         set_seed,     )     from transformers.generation import ( ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `skip_special_tokens`

Occurrences: 36

Context: ...ranscript = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]          EXPECTED_TRANSCRIPT = " Mr. Qui...

[View in documentation](test_modeling_whisper.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...load_dataset()         ds = self._dataset         speech_samples = ds.sort("id")[:num_samples]["audio"]         re...

[View in documentation](test_modeling_whisper.py_docs.md)

### `start_time`

Occurrences: 8

Context: ...ut_features)          # assisted decoding         start_time = time.time()         tokens = model.generate(inp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `static_generated_ids`

Occurrences: 8

Context: ...e the forward pass and assert equivalence         static_generated_ids = model.generate(input_features, max_new_tokens=6...

[View in documentation](test_modeling_whisper.py_docs.md)

### `subsampled_encoder_key_length`

Occurrences: 4

Context: ...ct_output_lengths(encoder_seq_length)             subsampled_encoder_key_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `subsampled_encoder_seq_length`

Occurrences: 3

Context: ...rch_device)             model.eval()              subsampled_encoder_seq_length = model._get_feat_extract_output_lengths(encoder_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `subsampled_seq_length`

Occurrences: 2

Context: ...ength = self.model_tester.seq_length              subsampled_seq_length = model._get_feat_extract_output_lengths(seq_leng...

[View in documentation](test_modeling_whisper.py_docs.md)

### `suppress_tokens`

Occurrences: 17

Context: ...t_token_id=85,         num_conv_layers=1,         suppress_tokens=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `task_id`

Occurrences: 4

Context: ..."first-segment", "all-segments"]:             for task_id, task in enumerate(["translate", "transcribe"]): ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `task_to_id`

Occurrences: 2

Context: ... 1})         model.generation_config.__setattr__("task_to_id", {"transcribe": 2})          # test language cod...

[View in documentation](test_modeling_whisper.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... inspect import os import random import re import tempfile import time import unittest  import numpy as np i...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_beam_search_output`

Occurrences: 1

Context: ...ad():                 model(**inputs)[0]      def test_beam_search_output(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_config`

Occurrences: 3

Context: ... True         return config, inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...es the original test have the same issue?     def test_custom_4d_attention_mask(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...fig, input_ids=inputs_dict["input_ids"])      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._close(embeds, sinusoids(*embeds.shape))      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_default_multilingual_transcription_long_form`

Occurrences: 1

Context: ...ifference between the girls?")      @slow     def test_default_multilingual_transcription_long_form(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_default_multilingual_transcription_short_form`

Occurrences: 1

Context: ...ds_to_lang[lang_id], "<|hi|>")      @slow     def test_default_multilingual_transcription_short_form(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_disk_offload`

Occurrences: 1

Context: ...is changed to 200 (PR #21222)     # `0.5` is for `test_disk_offload` (which also works for `test_model_parallelism`) ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_distil_token_timestamp_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_distil_token_timestamp_generation(self):         # we actually just want to check t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_encoder_outputs`

Occurrences: 1

Context: ...the encoder outputs directly to the model     def test_encoder_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_encoder_sinusoidal_embed_positions`

Occurrences: 1

Context: ...er.embed_positions.weight.requires_grad)      def test_encoder_sinusoidal_embed_positions(self):         config = self.model_tester.get_con...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_forward_pass`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_forward_pass(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_forward_pass_weighted_layer_sum`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_forward_pass_weighted_layer_sum(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...=["en"] * (input_features.shape[0] + 1))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...on is thrown when storing extra outputs")     def test_generate_compilation_all_outputs(self):         pass   @require_torch @require_tor...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 1

Context: ...pes")     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullgraph(self):         pass      # TODO (joao, eustache):...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...n):         pass      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_language`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_generate_language(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_longform_with_prompt_ids`

Occurrences: 1

Context: ...max_new_tokens=1, prompt_ids=prompt_ids)      def test_generate_longform_with_prompt_ids(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_output_type`

Occurrences: 1

Context: ...parameterized.expand([(True,), (False,)])     def test_generate_output_type(self, return_dict_in_generate):         expected_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_with_forced_decoder_ids`

Occurrences: 1

Context: ..._prompt, expected_with_prompt)      @slow     def test_generate_with_forced_decoder_ids(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_with_prompt_ids`

Occurrences: 1

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_generate_with_prompt_ids(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_with_prompt_ids_max_length`

Occurrences: 1

Context: ...r_last_hidden_state.shape, (13, 30, 16))      def test_generate_with_prompt_ids_max_length(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_with_prompt_ids_task_language`

Occurrences: 1

Context: ...erated_ids_forced.tolist()[0])      @slow     def test_generate_with_prompt_ids_task_language(self):         EXPECTED_TEXT = " Mr. Kilter is th...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ... directly and can not work on ids only.")     def test_generate_without_input_ids(self):         pass      def test_mask_feature_pr...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...der_model_standalone(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_labels_sequence_max_length_correct`

Occurrences: 1

Context: ...Instance(pred_ids, expected_output_type)      def test_labels_sequence_max_length_correct(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_labels_sequence_max_length_correct_after_changing_config`

Occurrences: 1

Context: ..._features=input_features, labels=labels)      def test_labels_sequence_max_length_correct_after_changing_config(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_labels_sequence_max_length_error`

Occurrences: 1

Context: ..._features=input_features, labels=labels)      def test_labels_sequence_max_length_error(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_labels_sequence_max_length_error_after_changing_config`

Occurrences: 1

Context: ..._features=input_features, labels=labels)      def test_labels_sequence_max_length_error_after_changing_config(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_language_detection`

Occurrences: 1

Context: ...(transcription, EXPECTED_TEXT)      @slow     def test_language_detection(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_batched_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_large_batched_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_batched_generation_multilingual`

Occurrences: 1

Context: ...CRIPT)      @require_read_token     @slow     def test_large_batched_generation_multilingual(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_large_generation(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_generation_multilingual`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_large_generation_multilingual(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_logits_librispeech`

Occurrences: 1

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_large_logits_librispeech(self):         set_seed(0)          torch_device ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_large_timestamp_generation`

Occurrences: 1

Context: ...ipt_segments, expected_output)      @slow     def test_large_timestamp_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_longform_generate_multi_batch`

Occurrences: 1

Context: ...ens"].tolist(), seg2["tokens"].tolist())      def test_longform_generate_multi_batch(self):         self._check_longform_generate_mult...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_longform_generate_multi_batch_cond_prev`

Occurrences: 1

Context: ...ti_batch(condition_on_prev_tokens=False)      def test_longform_generate_multi_batch_cond_prev(self):         self._check_longform_generate_mult...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_longform_generate_single_batch`

Occurrences: 1

Context: ...an max generation length",             )      def test_longform_generate_single_batch(self):         self._check_longform_generate_sing...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_longform_generate_single_batch_cond_prev`

Occurrences: 1

Context: ...le_batch(condition_on_prev_tokens=False)      def test_longform_generate_single_batch_cond_prev(self):         self._check_longform_generate_sing...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_mask_feature_prob`

Occurrences: 1

Context: ...te_without_input_ids(self):         pass      def test_mask_feature_prob(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_mask_time_prob`

Occurrences: 1

Context: ...r_last_hidden_state.shape, (13, 30, 16))      def test_mask_time_prob(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_missing_keys`

Occurrences: 3

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = False     # Needs higher percentages after mode...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_model_forward`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_model_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_model_forward_with_frozen_encoder`

Occurrences: 1

Context: ..._check_model_forward(*config_and_inputs)      def test_model_forward_with_frozen_encoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...s the encoder input embedding is a Conv1d     def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...is for `test_disk_offload` (which also works for `test_model_parallelism`)     model_split_percents = [0.5, 0.8, 0.9]     ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_offloaded_cache_implementation`

Occurrences: 1

Context: ...with offloaded cache implementation yet")     def test_offloaded_cache_implementation(self, cache_implementation):         pass      @r...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_datasets_avail...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_requires_grad_encoder_embed_positions`

Occurrences: 1

Context: ...     self.assertTrue(all(decoder_grads))      def test_requires_grad_encoder_embed_positions(self):         config = self.model_tester.get_con...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_requires_grad_with_frozen_encoder`

Occurrences: 1

Context: ...*config_and_inputs, freeze_encoder=True)      def test_requires_grad_with_frozen_encoder(self):         config = self.model_tester.get_con...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_resize_embeddings`

Occurrences: 4

Context: ...onfig_and_inputs_for_common()         if not self.test_resize_embeddings:             self.skipTest(reason="test_resize_em...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...           self.assertTrue(models_equal)      def test_resize_embeddings_untied(self):         (             original_config,    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...mpled_encoder_key_length],             )      def test_resize_tokens_embeddings(self):         (             original_config,    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...son="Decoder can't keep attention grads")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_small_en_logits_librispeech`

Occurrences: 1

Context: ...ERATION, rtol=1e-4, atol=1e-4)      @slow     def test_small_en_logits_librispeech(self):         set_seed(0)         torch_device =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_small_longform_timestamps_generation`

Occurrences: 1

Context: ...ffsets"], EXPECTED_TRANSCRIPT)      @slow     def test_small_longform_timestamps_generation(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_small_token_timestamp_generation`

Occurrences: 1

Context: ..."].to("cpu"), EXPECTED_OUTPUT)      @slow     def test_small_token_timestamp_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_speculative_decoding_distil`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_speculative_decoding_distil(self):         dtype = torch.float16 if (torch.cu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_speculative_decoding_non_distil`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_speculative_decoding_non_distil(self):         dtype = torch.float16 if torch_dev...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_`

Occurrences: 1

Context: ...est may fail if it is run with other tests (say, `test_tiny_*`). It's unclear         # why other tests may af...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_en_batched_generation`

Occurrences: 1

Context: ...scripts, EXPECTED_TRANSCRIPTS)      @slow     def test_tiny_en_batched_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_en_generation`

Occurrences: 1

Context: ..._LOGITS, rtol=1e-4, atol=1e-4)      @slow     def test_tiny_en_generation(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_tiny_generation(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_logits_librispeech`

Occurrences: 1

Context: ...ray"] for x in speech_samples]      @slow     def test_tiny_logits_librispeech(self):         torch_device = "cpu"         set_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_longform_timestamps_generation`

Occurrences: 1

Context: ...return_segments=True         )      @slow     def test_tiny_longform_timestamps_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_specaugment_librispeech`

Occurrences: 1

Context: ...ken_timestamps"], exp_segment)      @slow     def test_tiny_specaugment_librispeech(self):         torch_device = "cpu"         set_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_static_generation`

Occurrences: 1

Context: ...nerate(**inputs, **gen_kwargs)      @slow     def test_tiny_static_generation(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_static_generation_long_form`

Occurrences: 1

Context: ...= static_generated_ids).all())      @slow     def test_tiny_static_generation_long_form(self):         import torch._dynamo.config       ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_timestamp_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_tiny_timestamp_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_token_timestamp_batch_generation`

Occurrences: 1

Context: ..."].to("cpu"), EXPECTED_OUTPUT)      @slow     def test_tiny_token_timestamp_batch_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_token_timestamp_generation`

Occurrences: 1

Context: ...anscript, EXPECTED_TRANSCRIPT)      @slow     def test_tiny_token_timestamp_generation(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_tiny_token_timestamp_generation_longform`

Occurrences: 1

Context: ...eturn_sequences * num_samples)      @slow     def test_tiny_token_timestamp_generation_longform(self):         set_seed(0)         processor = Wh...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...p(reason="Training is not supported yet")     def test_training(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...p(reason="Training is not supported yet")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ... import is_datasets_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_empty_longform`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_whisper_empty_longform(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_empty_longform_multi_gpu`

Occurrences: 1

Context: ...require_torch_multi_accelerator     @slow     def test_whisper_empty_longform_multi_gpu(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_multi_batch`

Occurrences: 1

Context: ...tEqual(decoded, EXPECTED_TEXT)      @slow     def test_whisper_longform_multi_batch(self):         # fmt: off         EXPECTED_TEXT_1...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_multi_batch_hard`

Occurrences: 1

Context: ...ed_single[3], EXPECTED_TEXT_4)      @slow     def test_whisper_longform_multi_batch_hard(self):         # fmt: off         EXPECTED_XPU = ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_multi_batch_hard_prev_cond`

Occurrences: 1

Context: ...(decoded_all, expected_output)      @slow     def test_whisper_longform_multi_batch_hard_prev_cond(self):         # fmt: off         EXPECTED_TEXT =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_multi_batch_prev_cond`

Occurrences: 1

Context: ...ded_all[3:4], EXPECTED_TEXT_4)      @slow     def test_whisper_longform_multi_batch_prev_cond(self):         # fmt: off         EXPECTED_TEXT_1...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_no_speech_detection`

Occurrences: 1

Context: ...al(decoded_all, EXPECTED_TEXT)      @slow     def test_whisper_longform_no_speech_detection(self):         # fmt: off         EXPECTED_TEXT =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_prompt_ids`

Occurrences: 1

Context: ...self.assertTrue(is_increasing)      @slow     def test_whisper_longform_prompt_ids(self):         processor = WhisperProcessor.from_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_single_batch`

Occurrences: 1

Context: ...assistant decoding is faster")      @slow     def test_whisper_longform_single_batch(self):         # fmt: off         EXPECTED_TEXT =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_single_batch_beam`

Occurrences: 1

Context: ...ual(decoded, expected_output2)      @slow     def test_whisper_longform_single_batch_beam(self):         # fmt: off         EXPECTED_TEXT =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_longform_single_batch_prev_cond`

Occurrences: 1

Context: ...0][-len(last_text) :].lower())      @slow     def test_whisper_longform_single_batch_prev_cond(self):         # fmt: off         EXPECTED_TEXT =...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_shortform_multi_batch_hard_prev_cond`

Occurrences: 1

Context: ...al(decoded_all, EXPECTED_TEXT)      @slow     def test_whisper_shortform_multi_batch_hard_prev_cond(self):         # Without this set here, this test...

[View in documentation](test_modeling_whisper.py_docs.md)

### `test_whisper_shortform_single_batch_prev_cond`

Occurrences: 1

Context: ...tEqual(decoded, EXPECTED_TEXT)      @slow     def test_whisper_shortform_single_batch_prev_cond(self):         # fmt: off         xpu_expectation...

[View in documentation](test_modeling_whisper.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ansformers import WhisperConfig from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `their`

Occurrences: 10

Context: ...alue of `max_new_tokens`, "             f"so that their combined length is less than {config.max_target_p...

[View in documentation](test_modeling_whisper.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ze_embeddings is False")          original_config.tie_word_embeddings = False          # if model cannot untied embeddi...

[View in documentation](test_modeling_whisper.py_docs.md)

### `time`

Occurrences: 81

Context: ...os import random import re import tempfile import time import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_whisper.py_docs.md)

### `timestamp_begin`

Occurrences: 14

Context: ...] ..."""          def __init__(             self, timestamp_begin, vocab_size, batch_size, max_length, min_space=3,...

[View in documentation](test_modeling_whisper.py_docs.md)

### `timestamp_floats`

Occurrences: 4

Context: ...[\d\.]+\|>", decoded_with_timestamps[0])          timestamp_floats = [float(t[2:-2]) for t in timestamp_matches]    ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `timestamp_matches`

Occurrences: 2

Context: ...n(no_timestamp_matches)], EXPECTED_TEXT)          timestamp_matches = re.findall(r"<\|[\d\.]+\|>", decoded_with_times...

[View in documentation](test_modeling_whisper.py_docs.md)

### `timestamp_tokens`

Occurrences: 5

Context: ...e_between_timestamps = min_space             self.timestamp_tokens = torch.arange(self.timestamp_begin, self.vocab_s...

[View in documentation](test_modeling_whisper.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_whisper.py_docs.md)

### `token_timestamps`

Occurrences: 6

Context: ...ate_outputs["sequences"].shape, generate_outputs["token_timestamps"].shape)          # fmt: off         EXPECTED_OUT...

[View in documentation](test_modeling_whisper.py_docs.md)

### `token_timestamps_shape`

Occurrences: 2

Context: ...s=True, return_timestamps=True         )          token_timestamps_shape = [             [segment["token_timestamps"].shap...

[View in documentation](test_modeling_whisper.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_whisper.py_docs.md)

### `tokens_shape`

Occurrences: 2

Context: ...in generate_outputs["segments"]         ]         tokens_shape = [             [segment["tokens"].shape for segm...

[View in documentation](test_modeling_whisper.py_docs.md)

### `torch`

Occurrences: 116

Context: ...load_dataset  if is_torch_available():     import torch      from transformers import (         WhisperFe...

[View in documentation](test_modeling_whisper.py_docs.md)

### `torch._dynamo.config`

Occurrences: 2

Context: ...static_generation_long_form(self):         import torch._dynamo.config          # only permit 4 compilations: 2 prefill ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...garding the cache return types")     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullg...

[View in documentation](test_modeling_whisper.py_docs.md)

### `torch_device`

Occurrences: 140

Context: ...ccelerator,     require_torchaudio,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_whisper.py_docs.md)

### `torchaudio`

Occurrences: 7

Context: ...scores   if is_torchaudio_available():     import torchaudio   def prepare_whisper_inputs_dict(     config,   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `total_time_assist`

Occurrences: 4

Context: ...eatures, assistant_model=assistant_model)         total_time_assist = time.time() - start_time          transcription...

[View in documentation](test_modeling_whisper.py_docs.md)

### `total_time_non_assist`

Occurrences: 4

Context: ...  tokens = model.generate(input_features)         total_time_non_assist = time.time() - start_time          transcription...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transcript_segments`

Occurrences: 2

Context: ...anscript[0]["offsets"], expected_output)          transcript_segments = [             {                 "text": process...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transcription_ass`

Occurrences: 6

Context: ...l_time_assist = time.time() - start_time          transcription_ass = processor.batch_decode(tokens, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transcription_non_ass`

Occurrences: 4

Context: ...me_non_assist = time.time() - start_time          transcription_non_ass = processor.batch_decode(tokens, skip_special_tok...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...oad from parameterized import parameterized  from transformers import WhisperConfig from transformers.testing_ut...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.generation`

Occurrences: 2

Context: ...hisperProcessor,         set_seed,     )     from transformers.generation import (         GenerateEncoderDecoderOutput,   ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.generation.logits_process`

Occurrences: 1

Context: ...     GenerateEncoderDecoderOutput,     )     from transformers.generation.logits_process import LogitsProcessor     from transformers.mode...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.models.whisper.modeling_whisper`

Occurrences: 1

Context: ...on.logits_process import LogitsProcessor     from transformers.models.whisper.modeling_whisper import WhisperDecoder, WhisperEncoder, sinusoids ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ized  from transformers import WhisperConfig from transformers.testing_utils import (     Expectations,     is_flaky,     requ...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...re_torchaudio,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_torch_xpu_available...

[View in documentation](test_modeling_whisper.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...torch_xpu_available, is_torchaudio_available from transformers.utils.import_utils import is_datasets_available  from ...generation....

[View in documentation](test_modeling_whisper.py_docs.md)

### `unittest`

Occurrences: 17

Context: ...ndom import re import tempfile import time import unittest  import numpy as np import pytest from huggingfac...

[View in documentation](test_modeling_whisper.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_whisper.py_docs.md)

### `use_labels`

Occurrences: 9

Context: ... seq_length=60,         is_training=True,         use_labels=False,         vocab_size=200,         hidden_siz...

[View in documentation](test_modeling_whisper.py_docs.md)

### `use_safetensors`

Occurrences: 4

Context: ...Generation.from_pretrained(model_id, dtype=dtype, use_safetensors=True)         model.to(torch_device)          pro...

[View in documentation](test_modeling_whisper.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 4

Context: ...nd_check_model_forward(self, config, inputs_dict, use_weighted_layer_sum=False):         config.use_weighted_layer_sum = u...

[View in documentation](test_modeling_whisper.py_docs.md)

### `vocab_size`

Occurrences: 39

Context: ... def __init__(             self, timestamp_begin, vocab_size, batch_size, max_length, min_space=3, seed=0, is_...

[View in documentation](test_modeling_whisper.py_docs.md)

### `xpu_expectation`

Occurrences: 3

Context: ...batch_prev_cond(self):         # fmt: off         xpu_expectation = [" Folks, I spend a lot of time right over ther...

[View in documentation](test_modeling_whisper.py_docs.md)

