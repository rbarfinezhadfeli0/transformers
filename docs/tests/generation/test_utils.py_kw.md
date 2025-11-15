# Keywords: test_utils.py

**File**: `tests/generation/test_utils.py`
**Keywords extracted**: 753

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...device),         )         with self.assertRaises(AssertionError):             self.assertListEqual(outputs_tti.to...

[View in documentation](test_utils.py_docs.md)

### `AssistedCandidateGenerator`

Occurrences: 2

Context: ...s.generation.candidate_generator import (         AssistedCandidateGenerator,         AssistedCandidateGeneratorDifferentToken...

[View in documentation](test_utils.py_docs.md)

### `AssistedCandidateGeneratorDifferentTokenizers`

Occurrences: 5

Context: ...ort (         AssistedCandidateGenerator,         AssistedCandidateGeneratorDifferentTokenizers,     )     from transformers.generation.utils imp...

[View in documentation](test_utils.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...e).past_key_values         with self.assertRaises(AttributeError):  # past_key_values + no cache_position -> excep...

[View in documentation](test_utils.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ort parameterized  from transformers import (     AutoConfig,     AutoProcessor,     AutoTokenizer,     PreTra...

[View in documentation](test_utils.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 3

Context: ...rs import (         AutoModelForCausalLM,         AutoModelForImageTextToText,         AutoModelForSeq2SeqLM,         AutoModel...

[View in documentation](test_utils.py_docs.md)

### `AutoProcessor`

Occurrences: 3

Context: ...d  from transformers import (     AutoConfig,     AutoProcessor,     AutoTokenizer,     PreTrainedModel,     is_t...

[View in documentation](test_utils.py_docs.md)

### `AutoTokenizer`

Occurrences: 55

Context: ...s import (     AutoConfig,     AutoProcessor,     AutoTokenizer,     PreTrainedModel,     is_torch_available,    ...

[View in documentation](test_utils.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 9

Context: ...hSeq2Seq,         AutoModelForVision2Seq,         BartForConditionalGeneration,         BartTokenizer,         DataCollatorWithF...

[View in documentation](test_utils.py_docs.md)

### `BartTokenizer`

Occurrences: 5

Context: ...eq,         BartForConditionalGeneration,         BartTokenizer,         DataCollatorWithFlattening,         GPT2...

[View in documentation](test_utils.py_docs.md)

### `CaptureLogger`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     CaptureLogger,     require_accelerate,     require_flash_attn, ...

[View in documentation](test_utils.py_docs.md)

### `CompileConfig`

Occurrences: 3

Context: ...    from transformers.generation import (         CompileConfig,         GenerateBeamDecoderOnlyOutput,         G...

[View in documentation](test_utils.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...itionalGeneration,         BartTokenizer,         DataCollatorWithFlattening,         GPT2LMHeadModel,         GPT2Tokenizer, ...

[View in documentation](test_utils.py_docs.md)

### `DummyCriteria`

Occurrences: 2

Context: ...s="pt").input_ids.to(torch_device)          class DummyCriteria(StoppingCriteria):             def __call__(self,...

[View in documentation](test_utils.py_docs.md)

### `DynamicCache`

Occurrences: 6

Context: ...rmers.cache_utils import (         Cache,         DynamicCache,         EncoderDecoderCache,         QuantoQuant...

[View in documentation](test_utils.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...rt (         Cache,         DynamicCache,         EncoderDecoderCache,         QuantoQuantizedLayer,         StaticCach...

[View in documentation](test_utils.py_docs.md)

### `FakeBart`

Occurrences: 2

Context: ...cks in and         # saves the day.         class FakeBart(BartForConditionalGeneration):             def fo...

[View in documentation](test_utils.py_docs.md)

### `FakeEncoder`

Occurrences: 3

Context: ... it doesn't do signature filtering.         class FakeEncoder(bart_model.model.encoder.__class__):             ...

[View in documentation](test_utils.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...(self, input_ids: torch.LongTensor, scores: torch.FloatTensor, **kwargs) -> bool:                 return input_...

[View in documentation](test_utils.py_docs.md)

### `GenerateBeamDecoderOnlyOutput`

Occurrences: 3

Context: ...eneration import (         CompileConfig,         GenerateBeamDecoderOnlyOutput,         GenerateBeamEncoderDecoderOutput,       ...

[View in documentation](test_utils.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 3

Context: ...g,         GenerateBeamDecoderOnlyOutput,         GenerateBeamEncoderDecoderOutput,         GenerateDecoderOnlyOutput,         Gener...

[View in documentation](test_utils.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 4

Context: ...        GenerateBeamEncoderDecoderOutput,         GenerateDecoderOnlyOutput,         GenerateEncoderDecoderOutput,         Ge...

[View in documentation](test_utils.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 4

Context: ...utput,         GenerateDecoderOnlyOutput,         GenerateEncoderDecoderOutput,         GenerationConfig,         GenerationMixi...

[View in documentation](test_utils.py_docs.md)

### `GenerateOutput`

Occurrences: 2

Context: ...re nearly identical      Args:         output_1 (`GenerateOutput`): The first `generate` call output.         outp...

[View in documentation](test_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 12

Context: ...ut,         GenerateEncoderDecoderOutput,         GenerationConfig,         GenerationMixin,         LogitsProcessor...

[View in documentation](test_utils.py_docs.md)

### `GenerationIntegrationTests`

Occurrences: 1

Context: ...us()   @pytest.mark.generate @require_torch class GenerationIntegrationTests(unittest.TestCase):     # TODO joao, manuel: remo...

[View in documentation](test_utils.py_docs.md)

### `GenerationMixin`

Occurrences: 16

Context: ...rDecoderOutput,         GenerationConfig,         GenerationMixin,         LogitsProcessorList,         MaxLengthCr...

[View in documentation](test_utils.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 1

Context: ...formers.utils import is_sklearn_available   class GenerationTesterMixin:     input_name = "input_ids"     model_tester = ...

[View in documentation](test_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_utils.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...).to(model.device)         with self.assertRaises(ImportError):             # Note: `transformers-community/cus...

[View in documentation](test_utils.py_docs.md)

### `LogitsProcessorList`

Occurrences: 2

Context: ...enerationConfig,         GenerationMixin,         LogitsProcessorList,         MaxLengthCriteria,         MinLengthLogi...

[View in documentation](test_utils.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...:             def __call__(self, input_ids: torch.LongTensor, scores: torch.FloatTensor, **kwargs) -> bool:   ...

[View in documentation](test_utils.py_docs.md)

### `MaxLengthCriteria`

Occurrences: 2

Context: ...rationMixin,         LogitsProcessorList,         MaxLengthCriteria,         MinLengthLogitsProcessor,         Prompt...

[View in documentation](test_utils.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 2

Context: ...ProcessorList,         MaxLengthCriteria,         MinLengthLogitsProcessor,         PromptLookupCandidateGenerator,         ...

[View in documentation](test_utils.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 1

Context: ...put lm head uses `vocab_size - 1` tokens, so the `NoBadWordsLogitsProcessor` used                 # by prompt lookup may fail...

[View in documentation](test_utils.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port unittest import warnings from pathlib import Path  import numpy as np import pytest from packaging ...

[View in documentation](test_utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...Config,     AutoProcessor,     AutoTokenizer,     PreTrainedModel,     is_torch_available,     logging,     pipelin...

[View in documentation](test_utils.py_docs.md)

### `PromptLookupCandidateGenerator`

Occurrences: 2

Context: ...iteria,         MinLengthLogitsProcessor,         PromptLookupCandidateGenerator,         StoppingCriteria,         StoppingCriter...

[View in documentation](test_utils.py_docs.md)

### `QuantoQuantizedLayer`

Occurrences: 2

Context: ...ynamicCache,         EncoderDecoderCache,         QuantoQuantizedLayer,         StaticCache,     )     from transformers...

[View in documentation](test_utils.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...yers and has_recompilation:                 raise RuntimeError(                     f"`torch.compile` recompiled...

[View in documentation](test_utils.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 2

Context: ...,         ImageGPTForCausalImageModeling,         SpeechEncoderDecoderModel,     )     from transformers.cache_utils import (...

[View in documentation](test_utils.py_docs.md)

### `StaticCache`

Occurrences: 11

Context: ...coderCache,         QuantoQuantizedLayer,         StaticCache,     )     from transformers.generation import ( ...

[View in documentation](test_utils.py_docs.md)

### `StoppingCriteria`

Occurrences: 2

Context: ...,         PromptLookupCandidateGenerator,         StoppingCriteria,         StoppingCriteriaList,         SynthIDTex...

[View in documentation](test_utils.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 3

Context: ...idateGenerator,         StoppingCriteria,         StoppingCriteriaList,         SynthIDTextWatermarkingConfig,         W...

[View in documentation](test_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 5

Context: ...el_class(config).eval()             with tempfile.TemporaryDirectory() as tmp_dir:                 model.cpu().save_pr...

[View in documentation](test_utils.py_docs.md)

### `TestAssistedCandidateGeneratorDifferentTokenizers`

Occurrences: 1

Context: ...enerate(max_length=20, bos_token_id=None)   class TestAssistedCandidateGeneratorDifferentTokenizers(unittest.TestCase):     def test_no_intersection(...

[View in documentation](test_utils.py_docs.md)

### `TestAssistedCandidateGeneratorUpdateStrategy`

Occurrences: 1

Context: ...array_equal(discrep_only, np.array([[]]))   class TestAssistedCandidateGeneratorUpdateStrategy(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_utils.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ... @require_torch class UtilsFunctionsTest(unittest.TestCase):     def test_speculative_sampling(self):       ...

[View in documentation](test_utils.py_docs.md)

### `TokenHealingTestCase`

Occurrences: 1

Context: ...t.sequences.shape, (1, 9))   @require_torch class TokenHealingTestCase(unittest.TestCase):     @parameterized.expand(   ...

[View in documentation](test_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ids).cpu().numpy()         with self.assertRaises(TypeError):             # FakeEncoder.forward() accepts **k...

[View in documentation](test_utils.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...20 -> emits warning         with self.assertWarns(UserWarning):             model.generate(input_ids)          ...

[View in documentation](test_utils.py_docs.md)

### `UtilsFunctionsTest`

Occurrences: 1

Context: ...cache2.layers[idx].values)   @require_torch class UtilsFunctionsTest(unittest.TestCase):     def test_speculative_samp...

[View in documentation](test_utils.py_docs.md)

### `ValueError`

Occurrences: 19

Context: ...ld raise Error             with self.assertRaises(ValueError):                 model.generate(past_key_valyes=...

[View in documentation](test_utils.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 1

Context: ...ned(             "hf-internal-testing/tiny-random-VisionEncoderDecoderModel-vit-gpt2"         )         pixel_values = pixel_...

[View in documentation](test_utils.py_docs.md)

### `WatermarkDetector`

Occurrences: 2

Context: ...t,         SynthIDTextWatermarkingConfig,         WatermarkDetector,         WatermarkingConfig,     )     from trans...

[View in documentation](test_utils.py_docs.md)

### `WatermarkingConfig`

Occurrences: 4

Context: ...markingConfig,         WatermarkDetector,         WatermarkingConfig,     )     from transformers.generation.candidate...

[View in documentation](test_utils.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 2

Context: ...ned(             "hf-internal-testing/tiny-random-WhisperForConditionalGeneration"         )         input_features.to(torch_device...

[View in documentation](test_utils.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... DummyCriteria(StoppingCriteria):             def __call__(self, input_ids: torch.LongTensor, scores: torch....

[View in documentation](test_utils.py_docs.md)

### `_beam_sample_generate`

Occurrences: 3

Context: ...       )          return output_generate      def _beam_sample_generate(         self,         model,         inputs_dict...

[View in documentation](test_utils.py_docs.md)

### `_beam_search_generate`

Occurrences: 4

Context: ...       )          return output_generate      def _beam_search_generate(         self,         model,         inputs_dict...

[View in documentation](test_utils.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 3

Context: ... )                 # decoder                 self._check_attentions_for_generate(                     batch_size=internal_batch_si...

[View in documentation](test_utils.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 6

Context: ...utputs(outputs, outputs_cached))             self._check_caches_are_equal(outputs.past_key_values, outputs_cached.past_key_...

[View in documentation](test_utils.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 2

Context: ...r:                 # encoder                 self._check_encoder_attention_for_generate(                     attentions=output.encoder_at...

[View in documentation](test_utils.py_docs.md)

### `_check_encoder_hidden_states_for_generate`

Occurrences: 2

Context: ...r_decoder:             # encoder             self._check_encoder_hidden_states_for_generate(                 hidden_states=output.encoder_hid...

[View in documentation](test_utils.py_docs.md)

### `_check_generate_outputs`

Occurrences: 11

Context: ...ate, GenerateDecoderOnlyOutput)              self._check_generate_outputs(output_generate, model.config)      @pytest.mark....

[View in documentation](test_utils.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 3

Context: ...         )             # decoder             self._check_hidden_states_for_generate(                 batch_size=internal_batch_size, ...

[View in documentation](test_utils.py_docs.md)

### `_check_logits`

Occurrences: 2

Context: ...     )          # unprocessed logits         self._check_logits(batch_size=internal_batch_size, logits=output.log...

[View in documentation](test_utils.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 6

Context: ...              # Check the format             self._check_past_key_values_for_generate(batch_size, cache, seq_length, decoder_config)   ...

[View in documentation](test_utils.py_docs.md)

### `_check_scores`

Occurrences: 2

Context: ...ths(prompt_length)          # scores         self._check_scores(             batch_size=internal_batch_size, scor...

[View in documentation](test_utils.py_docs.md)

### `_check_sequence_inside_sequence`

Occurrences: 1

Context: ...ssertEqual(values.shape, expected_shape)      def _check_sequence_inside_sequence(self, tensor_1, tensor_2):         # check if ten...

[View in documentation](test_utils.py_docs.md)

### `_get_beam_kwargs`

Occurrences: 6

Context: ...          return logits_processor_kwargs      def _get_beam_kwargs(self, num_return_sequences=1):         beam_kwarg...

[View in documentation](test_utils.py_docs.md)

### `_get_custom_4d_mask_test_data`

Occurrences: 2

Context: ...h_attention_3", fa_kwargs=True         )      def _get_custom_4d_mask_test_data(self):         # Sequence in which all but the la...

[View in documentation](test_utils.py_docs.md)

### `_get_logits_processor_kwargs`

Occurrences: 9

Context: ...     return config, filtered_inputs_dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logi...

[View in documentation](test_utils.py_docs.md)

### `_greedy_generate`

Occurrences: 4

Context: ...es,         }         return beam_kwargs      def _greedy_generate(         self,         model,         inputs_dict...

[View in documentation](test_utils.py_docs.md)

### `_prepare_model_kwargs`

Occurrences: 3

Context: ..._inputs = padded_custom_inputs or {}          def _prepare_model_kwargs(model_inputs, signature):             model_kwarg...

[View in documentation](test_utils.py_docs.md)

### `_sample_generate`

Occurrences: 3

Context: ...       )          return output_generate      def _sample_generate(         self,         model,         inputs_dict...

[View in documentation](test_utils.py_docs.md)

### `_speculative_sampling`

Occurrences: 3

Context: ...  )     from transformers.generation.utils import _speculative_sampling  from unittest.mock import patch  from transforme...

[View in documentation](test_utils.py_docs.md)

### `_test_attention_implementation`

Occurrences: 4

Context: ...f.assertTrue(model_inputs[key] == value)      def _test_attention_implementation(self, attn_implementation):         """         C...

[View in documentation](test_utils.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...t_template(             question, tokenize=False, add_generation_prompt=True, return_tensors="pt"         )         input...

[View in documentation](test_utils.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...zer(text, return_tensors="pt", padding="longest", add_special_tokens=False).input_ids.to(             torch_device    ...

[View in documentation](test_utils.py_docs.md)

### `aggressive_healing`

Occurrences: 2

Context: ...', 'The link is <a href="http://'),             # aggressive_healing: "http" shouldn't be replaced with "https"       ...

[View in documentation](test_utils.py_docs.md)

### `all_generative_model_classes`

Occurrences: 34

Context: ...y_generate(self):         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.prepare_c...

[View in documentation](test_utils.py_docs.md)

### `all_logits`

Occurrences: 3

Context: ...pecial case meaning "keep all logits"             all_logits = model(**inputs, logits_to_keep=0).logits       ...

[View in documentation](test_utils.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...t": "What is 3+5?"}]         question = tokenizer.apply_chat_template(             question, tokenize=False, add_genera...

[View in documentation](test_utils.py_docs.md)

### `arbitrary_kwargs`

Occurrences: 3

Context: ... 2]]).to(torch_device),             }             arbitrary_kwargs = {                 "output_attentions": True,   ...

[View in documentation](test_utils.py_docs.md)

### `arbitrary_ngram`

Occurrences: 6

Context: ...ce)  # generate inputs in range from 1-50         arbitrary_ngram = 51  # this is the arbitrary ngram, specifically...

[View in documentation](test_utils.py_docs.md)

### `array_equal`

Occurrences: 7

Context: ...o="bar").cpu().numpy()         self.assertTrue(np.array_equal(output, fake_output))          # Encoder signatur...

[View in documentation](test_utils.py_docs.md)

### `assert_allclose`

Occurrences: 1

Context: ... as those from modal eval()         torch.testing.assert_allclose(logits_fwd.tolist(), logits_gen.tolist())      de...

[View in documentation](test_utils.py_docs.md)

### `assert_array_equal`

Occurrences: 6

Context: ...assertEqual(discrep_length, 0)         np.testing.assert_array_equal(new_tokens_only, np.array([[4, 5]]))         np.t...

[View in documentation](test_utils.py_docs.md)

### `assert_close`

Occurrences: 20

Context: ... in very similar logits             torch.testing.assert_close(next_logits_wo_padding, next_logits_with_padding,...

[View in documentation](test_utils.py_docs.md)

### `assert_no_sklearn`

Occurrences: 7

Context: ...on_config.assistant_confidence_threshold      def assert_no_sklearn(self):         with patch("transformers.generatio...

[View in documentation](test_utils.py_docs.md)

### `assistant_causal_lm`

Occurrences: 4

Context: ...         # Load its decoder only version:         assistant_causal_lm = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_utils.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 10

Context: ...dule, "constant")         self.assertEqual(config.assistant_confidence_threshold, 0.4)         self.assertEqual(config.is_assistan...

[View in documentation](test_utils.py_docs.md)

### `assistant_distil_model_id`

Occurrences: 8

Context: ...tant with same encoder as the main model:         assistant_distil_model_id = "distil-whisper/distil-large-v2"         assist...

[View in documentation](test_utils.py_docs.md)

### `assistant_early_exit`

Occurrences: 1

Context: ...      outputs_assisted = model.generate(**inputs, assistant_early_exit=4, do_sample=False, max_new_tokens=20)         de...

[View in documentation](test_utils.py_docs.md)

### `assistant_model`

Occurrences: 52

Context: ...   if assistant_type == "random":                 assistant_model = model_class(config).to(torch_device).eval()    ...

[View in documentation](test_utils.py_docs.md)

### `assistant_seq_to_seq`

Occurrences: 6

Context: ...del_id = "distil-whisper/distil-large-v2"         assistant_seq_to_seq = AutoModelForSpeechSeq2Seq.from_pretrained(     ...

[View in documentation](test_utils.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ...ForCausalLM.from_pretrained(target_name)          assistant_tokenizer = AutoTokenizer.from_pretrained(draft_name)      ...

[View in documentation](test_utils.py_docs.md)

### `assistant_type`

Occurrences: 2

Context: ...est_assisted_decoding_matches_greedy_search(self, assistant_type):         # This test ensures that the assisted g...

[View in documentation](test_utils.py_docs.md)

### `assisted_decoding`

Occurrences: 3

Context: ...he tests above, for multiple reasons:         # - assisted_decoding, contrarily to the other methods, can't be called...

[View in documentation](test_utils.py_docs.md)

### `attention_mask`

Occurrences: 60

Context: ...wargs = {"input_ids": model_inputs["input_ids"], "attention_mask": model_inputs["attention_mask"]}             if ...

[View in documentation](test_utils.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 7

Context: ..., next_token_logits, rtol=tol, atol=tol)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_utils.py_docs.md)

### `attn_implementation`

Occurrences: 28

Context: ...         model = model_class._from_config(config, attn_implementation="eager").to(torch_device).eval()             set_...

[View in documentation](test_utils.py_docs.md)

### `attr_name`

Occurrences: 4

Context: ...        has_encoder_attributes = any(             attr_name             for attr_name in config.to_dict()    ...

[View in documentation](test_utils.py_docs.md)

### `audio_end_token_id`

Occurrences: 1

Context: ...         "audio_start_token_id",                 "audio_end_token_id",                 "vision_end_token_id",         ...

[View in documentation](test_utils.py_docs.md)

### `audio_start_token_id`

Occurrences: 1

Context: ...        "vision_start_token_id",                 "audio_start_token_id",                 "audio_end_token_id",          ...

[View in documentation](test_utils.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...               "video_token_id",                 "audio_token_id",                 "vision_start_token_id",       ...

[View in documentation](test_utils.py_docs.md)

### `bad_words_ids`

Occurrences: 2

Context: ...         logits_processor_kwargs = {             "bad_words_ids": [[1, 0]],             "repetition_penalty": 1.2...

[View in documentation](test_utils.py_docs.md)

### `bart_model`

Occurrences: 32

Context: ...rom_pretrained("facebook/bart-large-cnn")         bart_model = BartForConditionalGeneration.from_pretrained("f...

[View in documentation](test_utils.py_docs.md)

### `bart_tokenizer`

Occurrences: 15

Context: ... post. It is the first baby for both."""          bart_tokenizer = BartTokenizer.from_pretrained("facebook/bart-la...

[View in documentation](test_utils.py_docs.md)

### `batch_decode`

Occurrences: 13

Context: ...       )          generated_text = bart_tokenizer.batch_decode(outputs, skip_special_tokens=True)          self....

[View in documentation](test_utils.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...None     if not has_matching_outputs:         for batch_idx in range(output_1.sequences.shape[0]):           ...

[View in documentation](test_utils.py_docs.md)

### `batch_matches`

Occurrences: 3

Context: ...n range(output_1.sequences.shape[0]):             batch_matches = output_matches[batch_idx]             if batch_...

[View in documentation](test_utils.py_docs.md)

### `batch_size`

Occurrences: 48

Context: ... def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs_dict = self.model_test...

[View in documentation](test_utils.py_docs.md)

### `batched_out`

Occurrences: 4

Context: ...(input_ids=input_ids, **generate_kwargs)          batched_out = output_sequences_batched.sequences_scores      ...

[View in documentation](test_utils.py_docs.md)

### `beam_indices`

Occurrences: 6

Context: ...scores(outputs.sequences, outputs.scores, outputs.beam_indices)         transition_scores_sum = transition_score...

[View in documentation](test_utils.py_docs.md)

### `beam_kwargs`

Occurrences: 27

Context: ...eam_kwargs(self, num_return_sequences=1):         beam_kwargs = {             "early_stopping": False,         ...

[View in documentation](test_utils.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ... This is an aggressive test that makes sure that `beam_search's`         transition scores are computed correct...

[View in documentation](test_utils.py_docs.md)

### `being`

Occurrences: 5

Context: ...mpiler.reset()  # prevent cached compilation from being used in the test             has_defined_cache_im...

[View in documentation](test_utils.py_docs.md)

### `bos_token_id`

Occurrences: 19

Context: ...id => cannot generate from None         if config.bos_token_id is None:             self.skipTest(reason="bos_to...

[View in documentation](test_utils.py_docs.md)

### `cache_config`

Occurrences: 3

Context: ...e divisor of model's hidden size                 "cache_config": {"backend": "quanto", "nbits": 2, "q_group_size...

[View in documentation](test_utils.py_docs.md)

### `cache_implementation`

Occurrences: 13

Context: ...              "use_cache": True,                 "cache_implementation": "dynamic_full",  # see d)             }        ...

[View in documentation](test_utils.py_docs.md)

### `cache_length`

Occurrences: 2

Context: ...the cache shape         if use_cache:             cache_length = output.sequences.shape[1] - 1             self....

[View in documentation](test_utils.py_docs.md)

### `cache_position`

Occurrences: 33

Context: ...gs["position_ids"] = position_ids             if "cache_position" in signature:                 cache_position = t...

[View in documentation](test_utils.py_docs.md)

### `cache_positions`

Occurrences: 1

Context: ...so         # forced to pass a correctly prepared `cache_positions` to slice the data accordingly.         init_inpu...

[View in documentation](test_utils.py_docs.md)

### `cache_shape`

Occurrences: 4

Context: ...w_tokens + inputs_embeds.shape[1] - 1             cache_shape = [batch_size, num_key_value_heads, max_length, h...

[View in documentation](test_utils.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...hEncoderDecoderModel,     )     from transformers.cache_utils import (         Cache,         DynamicCache,    ...

[View in documentation](test_utils.py_docs.md)

### `cached_output`

Occurrences: 3

Context: ...()(initial_output.sequences)], dim=1)             cached_output = model.generate(                 inputs_embeds=c...

[View in documentation](test_utils.py_docs.md)

### `callable_success`

Occurrences: 2

Context: ...gth == input_ids.shape[1] + 3             return "callable_success"          value = model.generate(             **m...

[View in documentation](test_utils.py_docs.md)

### `candidate_generator`

Occurrences: 34

Context: ...ingConfig,     )     from transformers.generation.candidate_generator import (         AssistedCandidateGenerator,     ...

[View in documentation](test_utils.py_docs.md)

### `candidate_input_ids`

Occurrences: 4

Context: ..., input length 5 + 3 generated candidates         candidate_input_ids = torch.tensor([[8, 0, 3, 9, 8, 1, 4, 5]])  # inp...

[View in documentation](test_utils.py_docs.md)

### `candidate_length`

Occurrences: 4

Context: ...                ]             ]         )         candidate_length = 3         inf = float("inf")         new_logits...

[View in documentation](test_utils.py_docs.md)

### `candidate_logits`

Occurrences: 4

Context: ...8, 0, 3, 9, 8, 1, 4, 5]])  # input tokens         candidate_logits = torch.tensor(             [                 [  ...

[View in documentation](test_utils.py_docs.md)

### `catch_warnings`

Occurrences: 3

Context: ..._length to 20 -> no warning         with warnings.catch_warnings(record=True) as warning_list:             model.g...

[View in documentation](test_utils.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...ggered whenever a bacthed input is used, so that `causal_mask` is actually prepared instead of         being `N...

[View in documentation](test_utils.py_docs.md)

### `chunk_idx`

Occurrences: 3

Context: ...lse         chunk_size = len(shorter)         for chunk_idx in range(len(longer) - chunk_size + 1):          ...

[View in documentation](test_utils.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ...order else tensor_2          flag = False         chunk_size = len(shorter)         for chunk_idx in range(len...

[View in documentation](test_utils.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ons and # limitations under the License.   import collections import copy import datetime import gc import insp...

[View in documentation](test_utils.py_docs.md)

### `combined_output_sequences`

Occurrences: 2

Context: ...rify it matches with full generation.             combined_output_sequences = torch.concat([initial_output.sequences, cached_...

[View in documentation](test_utils.py_docs.md)

### `compile_config`

Occurrences: 10

Context: ...nfig.cache_implementation is not None             compile_config = CompileConfig(fullgraph=True, dynamic=False)  #...

[View in documentation](test_utils.py_docs.md)

### `compiled_generate`

Occurrences: 2

Context: ...ForCausalLM")          # compile generate         compiled_generate = torch.compile(model.generate, fullgraph=True, m...

[View in documentation](test_utils.py_docs.md)

### `compiled_outputs`

Occurrences: 3

Context: ...s["cache_implementation"] = "static"              compiled_outputs = []             # Uses a context manager to catc...

[View in documentation](test_utils.py_docs.md)

### `compiled_result`

Occurrences: 2

Context: ...               )              for dynamic_result, compiled_result in zip(dynamic_outputs, compiled_outputs):       ...

[View in documentation](test_utils.py_docs.md)

### `completion_model`

Occurrences: 3

Context: ...rained(model_name_or_path, use_fast=True)         completion_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_utils.py_docs.md)

### `compute_context_repetition_mask`

Occurrences: 1

Context: ...       context_repetition_mask = logits_processor.compute_context_repetition_mask(                 input_ids=output[:, input_len:],...

[View in documentation](test_utils.py_docs.md)

### `compute_g_values`

Occurrences: 1

Context: ...        )             g_values = logits_processor.compute_g_values(input_ids=output[:, input_len:])             cont...

[View in documentation](test_utils.py_docs.md)

### `compute_transition_scores`

Occurrences: 13

Context: ...ch",         )          transition_scores = model.compute_transition_scores(outputs.sequences, outputs.scores, outputs.beam_i...

[View in documentation](test_utils.py_docs.md)

### `conditioning_input`

Occurrences: 8

Context: ...el_values = floats_tensor((2, 3, 30, 30))         conditioning_input = torch.tensor([[10], [10]])  # this should be th...

[View in documentation](test_utils.py_docs.md)

### `constraint_str`

Occurrences: 2

Context: ...()(encoder_input_ids, return_dict=True)}          constraint_str = "sind"         constraint_token_ids = tokenizer...

[View in documentation](test_utils.py_docs.md)

### `constraint_token_ids`

Occurrences: 2

Context: ...t=True)}          constraint_str = "sind"         constraint_token_ids = tokenizer.encode(constraint_str)[:-1]  # remove...

[View in documentation](test_utils.py_docs.md)

### `construct_processor`

Occurrences: 1

Context: ...True)         logits_processor = watermark_config.construct_processor(model.config.vocab_size, torch_device)         me...

[View in documentation](test_utils.py_docs.md)

### `context_repetition_mask`

Occurrences: 2

Context: ...lues(input_ids=output[:, input_len:])             context_repetition_mask = logits_processor.compute_context_repetition_mas...

[View in documentation](test_utils.py_docs.md)

### `context_width`

Occurrences: 1

Context: ...   args = {             "bias": 2.0,             "context_width": 1,             "seeding_scheme": "selfhash",   ...

[View in documentation](test_utils.py_docs.md)

### `continued_embeds`

Occurrences: 2

Context: ...ax_new_tokens=3, **generation_kwargs)             continued_embeds = torch.cat([input_embeds, model.get_input_embedd...

[View in documentation](test_utils.py_docs.md)

### `copy`

Occurrences: 7

Context: ...ns under the License.   import collections import copy import datetime import gc import inspect import r...

[View in documentation](test_utils.py_docs.md)

### `cot_question`

Occurrences: 4

Context: ...ole": "user", "content": "What is 3+5?"}]         cot_question = [             {                 "role": "user",...

[View in documentation](test_utils.py_docs.md)

### `cross_attention_cache`

Occurrences: 4

Context: ...y_values_for_generate(batch_size, past_key_values.cross_attention_cache, None, config)             return          # Use ...

[View in documentation](test_utils.py_docs.md)

### `custom`

Occurrences: 11

Context: ...gits as the original input. Exposes arguments for custom         inputs for overwrites, to prevent full re...

[View in documentation](test_utils.py_docs.md)

### `custom_arg`

Occurrences: 1

Context: ...   "output_hidden_states": True,                 "custom_arg": "test_value",                 "numeric_arg": 42...

[View in documentation](test_utils.py_docs.md)

### `custom_generate`

Occurrences: 17

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/group-beam-search",      ...

[View in documentation](test_utils.py_docs.md)

### `custom_generate_bad_requirements`

Occurrences: 2

Context: ...ror):             # Note: `transformers-community/custom_generate_bad_requirements` has a `requirements.txt` with             # impo...

[View in documentation](test_utils.py_docs.md)

### `custom_generate_dir`

Occurrences: 4

Context: ...file.TemporaryDirectory() as tmp_dir:             custom_generate_dir = Path(tmp_dir) / "custom_generate"             c...

[View in documentation](test_utils.py_docs.md)

### `custom_generate_example`

Occurrences: 5

Context: ...l.device)         # Note: `transformers-community/custom_generate_example` has a custom decoding method with a `left_paddin...

[View in documentation](test_utils.py_docs.md)

### `custom_loop`

Occurrences: 2

Context: ...eturn_tensors="pt").to(model.device)          def custom_loop(model, input_ids, logits_processor, stopping_crit...

[View in documentation](test_utils.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...ion_heads)         hidden_size = getattr(config, "d_model", config.hidden_size)         head_dim = getattr(...

[View in documentation](test_utils.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_utils.py_docs.md)

### `datetime`

Occurrences: 24

Context: ... License.   import collections import copy import datetime import gc import inspect import random import tem...

[View in documentation](test_utils.py_docs.md)

### `debug_mode`

Occurrences: 1

Context: ...extWatermarkingConfig(keys=[10, 20], ngram_len=5, debug_mode=True)         logits_processor = watermark_config...

[View in documentation](test_utils.py_docs.md)

### `decoded_assisted`

Occurrences: 2

Context: ...it=4, do_sample=False, max_new_tokens=20)         decoded_assisted = tokenizer.batch_decode(outputs_assisted, skip_s...

[View in documentation](test_utils.py_docs.md)

### `decoder_attention_mask`

Occurrences: 11

Context: ...ids             "decoder_input_ids",             "decoder_attention_mask",             # we'll set cache use in each test ...

[View in documentation](test_utils.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...batch_size,                     attentions=output.decoder_attentions,                     prompt_length=1,  # the BOS ...

[View in documentation](test_utils.py_docs.md)

### `decoder_cache`

Occurrences: 7

Context: ...ned_cache_implementation:                         decoder_cache = (                             gen_out.past_key_...

[View in documentation](test_utils.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ... doesn't support cache, skip the test             decoder_config = config.get_text_config(decoder=True)           ...

[View in documentation](test_utils.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._batch_size,                 hidden_states=output.decoder_hidden_states,                 prompt_length=1,  # the BOS toke...

[View in documentation](test_utils.py_docs.md)

### `decoder_input_ids`

Occurrences: 15

Context: ...els to start from filled decoder ids             "decoder_input_ids",             "decoder_attention_mask",          ...

[View in documentation](test_utils.py_docs.md)

### `decoder_input_length`

Occurrences: 2

Context: ...t include data regarding decoder input tokens     decoder_input_length = output_1.sequences.shape[1] - len(output_1.scor...

[View in documentation](test_utils.py_docs.md)

### `decoder_only_classes`

Occurrences: 4

Context: ... we can test padding the decoder inputs.]         decoder_only_classes = []         for model_class in self.all_generati...

[View in documentation](test_utils.py_docs.md)

### `decoder_past_key_values`

Occurrences: 9

Context: ... getattr(output, "past_key_values", None)         decoder_past_key_values = cache.self_attention_cache if isinstance(cache,...

[View in documentation](test_utils.py_docs.md)

### `decoder_start_token_id`

Occurrences: 15

Context: ...ong)         input_ids = input_ids * model.config.decoder_start_token_id          # add encoder_outputs to model keyword a...

[View in documentation](test_utils.py_docs.md)

### `decoder_start_token_id_batch`

Occurrences: 2

Context: ....generation_config.decoder_start_token_id         decoder_start_token_id_batch = [decoder_start_token_id] * input_ids.shape[0]  ...

[View in documentation](test_utils.py_docs.md)

### `detection_out`

Occurrences: 2

Context: ...elfhash[:, input_len:], return_dict=True)         detection_out = detector(output[:, input_len:], return_dict=Tru...

[View in documentation](test_utils.py_docs.md)

### `detection_out_watermarked`

Occurrences: 2

Context: ...e=torch_device, watermarking_config=args)         detection_out_watermarked = detector(output_selfhash[:, input_len:], return...

[View in documentation](test_utils.py_docs.md)

### `device_map`

Occurrences: 29

Context: ...se("2.6")):                 self.skipTest(reason="device_map='auto' does not work with XPU devices")          ...

[View in documentation](test_utils.py_docs.md)

### `directly`

Occurrences: 2

Context: ...):         """         Tests that the model class directly inherits `GenerationMixin`, as opposed to relying...

[View in documentation](test_utils.py_docs.md)

### `discrep_length`

Occurrences: 6

Context: ..._new_tokens = np.array([[1, 2, 3, 4, 5]])         discrep_length, new_tokens_only, discrep_only = AssistedCandidat...

[View in documentation](test_utils.py_docs.md)

### `discrep_only`

Occurrences: 6

Context: ... 4, 5]])         discrep_length, new_tokens_only, discrep_only = AssistedCandidateGeneratorDifferentTokenizers._...

[View in documentation](test_utils.py_docs.md)

### `diversity_penalty`

Occurrences: 3

Context: ...ces=2,             num_beam_groups=4,             diversity_penalty=2.0,             remove_invalid_values=True,     ...

[View in documentation](test_utils.py_docs.md)

### `do_sample`

Occurrences: 54

Context: ..._dict      def _get_logits_processor_kwargs(self, do_sample=False, config=None):         logits_processor_kwa...

[View in documentation](test_utils.py_docs.md)

### `do_samples`

Occurrences: 2

Context: ...         with self.assertRaisesRegex(ValueError, "do_samples"):             model.generate(input_ids, do_sampl...

[View in documentation](test_utils.py_docs.md)

### `dola_layers`

Occurrences: 1

Context: ...  [             ("transformers-community/dola", {"dola_layers": "low"}),             ("transformers-community/c...

[View in documentation](test_utils.py_docs.md)

### `draft_model`

Occurrences: 2

Context: ...target_name = "Qwen/Qwen2-0.5B-Instruct"          draft_model = AutoModelForCausalLM.from_pretrained(draft_name...

[View in documentation](test_utils.py_docs.md)

### `draft_name`

Occurrences: 3

Context: ...e_decoding_equals_regular_decoding(self):         draft_name = "double7/vicuna-68m"         target_name = "Qwe...

[View in documentation](test_utils.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_utils.py_docs.md)

### `dummy_input_ids`

Occurrences: 13

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_utils.py_docs.md)

### `dummy_position_ids`

Occurrences: 4

Context: ...ut_ids = inputs_dict["input_ids"]                 dummy_position_ids = torch.arange(dummy_input_ids.shape[1], device=t...

[View in documentation](test_utils.py_docs.md)

### `dynamic_cache`

Occurrences: 7

Context: ...        init_input_ids = input_ids[:, :2]         dynamic_cache = DynamicCache(config=config)         dynamic_cac...

[View in documentation](test_utils.py_docs.md)

### `dynamic_cache_generation`

Occurrences: 2

Context: ...ar to the case with dynamic cache                 dynamic_cache_generation = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_utils.py_docs.md)

### `dynamic_full`

Occurrences: 3

Context: ...": True,                 "cache_implementation": "dynamic_full",  # see d)             }             logits_proc...

[View in documentation](test_utils.py_docs.md)

### `dynamic_outputs`

Occurrences: 3

Context: ...c cache results for future comparison             dynamic_outputs = []             # Ignores all `torch.compile` us...

[View in documentation](test_utils.py_docs.md)

### `dynamic_result`

Occurrences: 2

Context: ...more details."                 )              for dynamic_result, compiled_result in zip(dynamic_outputs, compiled...

[View in documentation](test_utils.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...equences=1):         beam_kwargs = {             "early_stopping": False,             "length_penalty": 2.0,      ...

[View in documentation](test_utils.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...ith unbalanced model         device_map = {"model.embed_tokens": 0, "model.layers.0": 0, "model.layers.1": 1, "m...

[View in documentation](test_utils.py_docs.md)

### `embeds_length`

Occurrences: 1

Context: ... get `max_length - 1` in shape, not `max_length - embeds_length`.             # -1 because the last generated tok...

[View in documentation](test_utils.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ...e[-1], dtype=torch.long).to(torch_device)         empty_cache = DynamicCache(config=config)          # Prompt p...

[View in documentation](test_utils.py_docs.md)

### `empty_prompt`

Occurrences: 1

Context: ...        ("single_token", "I", "I"),             ("empty_prompt", "", ""),         ]     )     def test_prompts(s...

[View in documentation](test_utils.py_docs.md)

### `encoder`

Occurrences: 68

Context: ...ut_keys_to_ignore = [             # we don't want encoder-decoder models to start from filled decoder ids  ...

[View in documentation](test_utils.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ... in ("attention_mask", "decoder_attention_mask", "encoder_attention_mask"):                     if input_name in inputs_di...

[View in documentation](test_utils.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...r_generate(                     attentions=output.encoder_attentions,                     batch_size=input_batch_size,...

[View in documentation](test_utils.py_docs.md)

### `encoder_expected_shape`

Occurrences: 4

Context: ...ions, batch_size, config, prompt_length):         encoder_expected_shape = (batch_size, config.num_attention_heads, prompt...

[View in documentation](test_utils.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...or_generate(                 hidden_states=output.encoder_hidden_states,                 batch_size=input_batch_size,    ...

[View in documentation](test_utils.py_docs.md)

### `encoder_input_ids`

Occurrences: 4

Context: ...late English to German: How old are you?"         encoder_input_ids = tokenizer(encoder_input_str, return_tensors="pt...

[View in documentation](test_utils.py_docs.md)

### `encoder_input_str`

Occurrences: 8

Context: ...fig.pad_token_id = tokenizer.pad_token_id         encoder_input_str = "Tell me a joke about a monkey."         input_...

[View in documentation](test_utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 4

Context: ...attr_name.startswith("encoder") and attr_name != "encoder_no_repeat_ngram_size"         )         if has_encoder_attributes:    ...

[View in documentation](test_utils.py_docs.md)

### `encoder_outputs`

Occurrences: 11

Context: ...odel.config.decoder_start_token_id          # add encoder_outputs to model keyword arguments         model_kwargs =...

[View in documentation](test_utils.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...      prompt_length = getattr(self.model_tester, "encoder_seq_length", prompt_length)         prompt_length = getattr(...

[View in documentation](test_utils.py_docs.md)

### `eos_token`

Occurrences: 6

Context: ...n2.5-3B")         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_token_id = tokenizer.pad...

[View in documentation](test_utils.py_docs.md)

### `eos_token_id`

Occurrences: 66

Context: ..._ignore         }          # It is important set `eos_token_id` to `None` to avoid early stopping (would break f...

[View in documentation](test_utils.py_docs.md)

### `expected_mean_g_value`

Occurrences: 3

Context: ...mean_g_values_repeats, dim=0).mean(dim=0)         expected_mean_g_value = logits_processor.expected_mean_g_value(        ...

[View in documentation](test_utils.py_docs.md)

### `expected_out`

Occurrences: 7

Context: ...   out_text = tokenizer.batch_decode(out)         expected_out = [             "They completed the challenging p...

[View in documentation](test_utils.py_docs.md)

### `expected_output`

Occurrences: 3

Context: ...f something goes wrong there.         """         expected_output = "Alice and Bob are playing a game of poker. Ali...

[View in documentation](test_utils.py_docs.md)

### `expected_scores`

Occurrences: 4

Context: ...scores = transition_scores.cpu().numpy()          expected_scores = np.array(             [                 [-57.88...

[View in documentation](test_utils.py_docs.md)

### `expected_shape`

Occurrences: 9

Context: ....get_text_config(decoder=True).vocab_size         expected_shape = (batch_size, vocab_size)         self.assertIsI...

[View in documentation](test_utils.py_docs.md)

### `extra_kwargs`

Occurrences: 4

Context: ...are_inputs_for_generation_kwargs_forwards(self, **extra_kwargs):         """Tests that prepare_inputs_for_genera...

[View in documentation](test_utils.py_docs.md)

### `fa_kwargs`

Occurrences: 6

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Tests th...

[View in documentation](test_utils.py_docs.md)

### `fail_on_recompile`

Occurrences: 1

Context: ...                # with torch.compiler.set_stance("fail_on_recompile"):                         gen_out = model.genera...

[View in documentation](test_utils.py_docs.md)

### `fake_encoder`

Occurrences: 2

Context: ...urn super().forward(input_ids, **kwargs)          fake_encoder = FakeEncoder(bart_model.config, bart_model.model...

[View in documentation](test_utils.py_docs.md)

### `fake_model_kwargs`

Occurrences: 2

Context: ...assertRaisesRegex(ValueError, "foo"):             fake_model_kwargs = {"foo": "bar"}             model.generate(input...

[View in documentation](test_utils.py_docs.md)

### `fake_output`

Occurrences: 3

Context: ...sting/tiny-random-bart").to(torch_device)         fake_output = bart_model.generate(input_ids, foo="bar").cpu()...

[View in documentation](test_utils.py_docs.md)

### `filled`

Occurrences: 4

Context: ...e don't want encoder-decoder models to start from filled decoder ids             "decoder_input_ids",     ...

[View in documentation](test_utils.py_docs.md)

### `filtered_inputs_dict`

Occurrences: 2

Context: ...verload/overwrite this function         ]         filtered_inputs_dict = {             k: v[:batch_size, ...] if isinsta...

[View in documentation](test_utils.py_docs.md)

### `first_caches_scores`

Occurrences: 2

Context: ...       value=1,                     )             first_caches_scores = outputs_cached.scores             outputs_cache...

[View in documentation](test_utils.py_docs.md)

### `first_mismatch_idx`

Occurrences: 4

Context: ...tches.all():                 continue             first_mismatch_idx = batch_matches.int().argmin()  # gets the index ...

[View in documentation](test_utils.py_docs.md)

### `flash_attn_test`

Occurrences: 4

Context: ...ttention_implementation("sdpa")      @pytest.mark.flash_attn_test     @require_flash_attn     @require_torch_gpu   ...

[View in documentation](test_utils.py_docs.md)

### `flash_fn`

Occurrences: 1

Context: ...  path here. It should now always enter the base `flash_fn`.         """          max_new_tokens = 2        ...

[View in documentation](test_utils.py_docs.md)

### `floats_tensor`

Occurrences: 6

Context: ...uous()   # Copied from tests.test_modeling_common.floats_tensor def floats_tensor(shape, scale=1.0, rng=None, nam...

[View in documentation](test_utils.py_docs.md)

### `force_eager`

Occurrences: 1

Context: ...tion)             with torch.compiler.set_stance("force_eager"):                 for model_inputs in model_inpu...

[View in documentation](test_utils.py_docs.md)

### `force_words_ids`

Occurrences: 2

Context: ...ids,             num_beams=num_beams,             force_words_ids=[constraint_token_ids],             min_length=5,...

[View in documentation](test_utils.py_docs.md)

### `forced_eos_token_id`

Occurrences: 6

Context: ...onfig.eos_token_id = None         text_gen_config.forced_eos_token_id = None          return config, filtered_inputs_di...

[View in documentation](test_utils.py_docs.md)

### `forward`

Occurrences: 24

Context: ...s correct             # c) there are at least two forward passes in the main model, to ensure the input pre...

[View in documentation](test_utils.py_docs.md)

### `from_pretrained`

Occurrences: 155

Context: ...(tmp_dir)                 new_model = model_class.from_pretrained(tmp_dir, device_map="auto")                  new_...

[View in documentation](test_utils.py_docs.md)

### `full_cached_scores`

Occurrences: 2

Context: ... **generate_kwargs, max_new_tokens=1)             full_cached_scores = first_caches_scores + outputs_cached.scores    ...

[View in documentation](test_utils.py_docs.md)

### `g_values`

Occurrences: 2

Context: ..._length=500, top_k=1000             )             g_values = logits_processor.compute_g_values(input_ids=out...

[View in documentation](test_utils.py_docs.md)

### `gen_out`

Occurrences: 12

Context: ...l_inputs in model_input_sets:                     gen_out = model.generate(**model_inputs, **generation_kwa...

[View in documentation](test_utils.py_docs.md)

### `gen_output`

Occurrences: 12

Context: ... the first generated token is a BOS token         gen_output = model.generate()         self.assertTrue(model....

[View in documentation](test_utils.py_docs.md)

### `generate`

Occurrences: 273

Context: ...s a band-aid for VLM models, to ensure they don't generate image/video tokens which would cause them        ...

[View in documentation](test_utils.py_docs.md)

### `generate_kwargs`

Occurrences: 20

Context: ...l doesn't return `past_key_values`")              generate_kwargs = {                 "pad_token_id": -1,          ...

[View in documentation](test_utils.py_docs.md)

### `generate_signature`

Occurrences: 2

Context: ...="auto", trust_remote_code=True         )         generate_signature = inspect.signature(model.generate)         # `le...

[View in documentation](test_utils.py_docs.md)

### `generated_length`

Occurrences: 12

Context: ...sattr(config, "text_config") else config          generated_length = (             output.sequences.shape[1] - 1 if ...

[View in documentation](test_utils.py_docs.md)

### `generated_text`

Occurrences: 8

Context: ...-community/group-beam-search",         )          generated_text = bart_tokenizer.batch_decode(outputs, skip_speci...

[View in documentation](test_utils.py_docs.md)

### `generated_tokens`

Occurrences: 8

Context: ...manual_seed(1)         eos_token_id = 846         generated_tokens = model.generate(**tokens, eos_token_id=eos_token...

[View in documentation](test_utils.py_docs.md)

### `generation_config`

Occurrences: 92

Context: ...lementation = "eager"             assistant_model.generation_config.num_assistant_tokens = 2  # see b)             as...

[View in documentation](test_utils.py_docs.md)

### `generation_kwargs`

Occurrences: 56

Context: ...ences vs model-specific default cache             generation_kwargs = {                 "eos_token_id": -1,  # see a)...

[View in documentation](test_utils.py_docs.md)

### `generation_out`

Occurrences: 2

Context: ...max_new_tokens,                 }                 generation_out = model.generate(dummy_input_ids, **generate_kwar...

[View in documentation](test_utils.py_docs.md)

### `get_candidates`

Occurrences: 1

Context: ...       output_prompt_lookup = candidate_generator.get_candidates(input_ids)[0]          # PLD shouldn't propose an...

[View in documentation](test_utils.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...         model_kwargs = {"encoder_outputs": model.get_encoder()(encoder_input_ids, return_dict=True)}          ...

[View in documentation](test_utils.py_docs.md)

### `get_input_embeddings`

Occurrences: 9

Context: ...op("input_ids")             inputs_embeds = model.get_input_embeddings()(input_ids)             outputs_from_embeds = mo...

[View in documentation](test_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...es_verbose=True)                 logger = logging.get_logger("torch._dynamo.guards")                 with Capt...

[View in documentation](test_utils.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache                 else decoder_past_key_values.get_max_cache_shape()             )              expected_shape = (  ...

[View in documentation](test_utils.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...    cache_position = cache_position[dynamic_cache.get_seq_length() :]         model_inputs = model.prepare_inputs_...

[View in documentation](test_utils.py_docs.md)

### `get_subsampled_output_lengths`

Occurrences: 2

Context: ...ner layers         if hasattr(self.model_tester, "get_subsampled_output_lengths"):             prompt_length = self.model_tester....

[View in documentation](test_utils.py_docs.md)

### `get_text_config`

Occurrences: 19

Context: ...th-based checks)         text_gen_config = config.get_text_config(decoder=True)         if text_gen_config.eos_toke...

[View in documentation](test_utils.py_docs.md)

### `given`

Occurrences: 2

Context: ... flash attention can continue its generation from given position ids.          NOTE: This serves as regre...

[View in documentation](test_utils.py_docs.md)

### `global_rng`

Occurrences: 3

Context: ...    torch.testing.assert_close(eager2, export2)   global_rng = random.Random()   # Copied from tests.test_mode...

[View in documentation](test_utils.py_docs.md)

### `gpt_oss`

Occurrences: 2

Context: ...           atol, rtol = 1e-5, 1e-5             # `gpt_oss` seems to have larger differences on CPU every ot...

[View in documentation](test_utils.py_docs.md)

### `greenlist_ratio`

Occurrences: 1

Context: ...       "seeding_scheme": "selfhash",             "greenlist_ratio": 0.25,             "hashing_key": 15485863,     ...

[View in documentation](test_utils.py_docs.md)

### `guidance_scale`

Occurrences: 2

Context: ...puts = model.generate(**input, max_new_tokens=32, guidance_scale=1.5)         generated_text = tokenizer.batch_dec...

[View in documentation](test_utils.py_docs.md)

### `half_batch_size`

Occurrences: 4

Context: ...del.main_input_name].to(torch_device)             half_batch_size = main_input.shape[0] // 2             input_1 = ...

[View in documentation](test_utils.py_docs.md)

### `has_attentions`

Occurrences: 23

Context: ...fig_and_inputs_for_generate()             if self.has_attentions:                 config._attn_implementation = "e...

[View in documentation](test_utils.py_docs.md)

### `has_complex_embeds_computation`

Occurrences: 4

Context: ...easy fix, let's skip the test for now             has_complex_embeds_computation = any(                 model_name in model_class....

[View in documentation](test_utils.py_docs.md)

### `has_defined_cache_implementation`

Occurrences: 6

Context: ...mpilation from being used in the test             has_defined_cache_implementation = model.generation_config.cache_implementation is...

[View in documentation](test_utils.py_docs.md)

### `has_encoder_attributes`

Occurrences: 2

Context: ...for it yet. We skip these models for now.         has_encoder_attributes = any(             attr_name             for attr...

[View in documentation](test_utils.py_docs.md)

### `has_matching_outputs`

Occurrences: 3

Context: ...es = output_1.sequences == output_2.sequences     has_matching_outputs = output_matches.all()     has_matching_scores = ...

[View in documentation](test_utils.py_docs.md)

### `has_matching_scores`

Occurrences: 4

Context: ...  has_matching_outputs = output_matches.all()     has_matching_scores = None     if not has_matching_outputs:         f...

[View in documentation](test_utils.py_docs.md)

### `has_recompilation`

Occurrences: 2

Context: ...ayers = any(decoder_cache.is_sliding)             has_recompilation = "Recompiling" in cl.out or ("guard" in cl.out a...

[View in documentation](test_utils.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 12

Context: ...ocessor_kwargs)              # default values of `has_similar_generate_outputs`             atol, rtol = 1e-5, 1e-5             ...

[View in documentation](test_utils.py_docs.md)

### `has_sliding_layers`

Occurrences: 2

Context: ... actually lead to too many recompiles             has_sliding_layers = any(decoder_cache.is_sliding)             has_r...

[View in documentation](test_utils.py_docs.md)

### `has_static_cache`

Occurrences: 2

Context: ...che = decoder_past_key_values is not None         has_static_cache = isinstance(decoder_past_key_values, StaticCache...

[View in documentation](test_utils.py_docs.md)

### `hashing_key`

Occurrences: 1

Context: ...            "greenlist_ratio": 0.25,             "hashing_key": 15485863,         }         output = model.gene...

[View in documentation](test_utils.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...nfig = model.config.get_text_config()             head_dim = (                 getattr(text_config, "head_di...

[View in documentation](test_utils.py_docs.md)

### `heal_tokens`

Occurrences: 1

Context: ...el.device)          healed_ids = completion_model.heal_tokens(input_ids, tokenizer=tokenizer)         predicted...

[View in documentation](test_utils.py_docs.md)

### `healed_ids`

Occurrences: 2

Context: ...").input_ids.to(completion_model.device)          healed_ids = completion_model.heal_tokens(input_ids, tokeniz...

[View in documentation](test_utils.py_docs.md)

### `heuristic_transient`

Occurrences: 1

Context: ...eneration_config.num_assistant_tokens_schedule = "heuristic_transient"         generation_kwargs = {             "eos_t...

[View in documentation](test_utils.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...ttr(text_config, "head_dim", None) or text_config.hidden_size // text_config.num_attention_heads             ) ...

[View in documentation](test_utils.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...coder_hidden_states_for_generate(                 hidden_states=output.encoder_hidden_states,                 bat...

[View in documentation](test_utils.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ndom()   # Copied from tests.test_modeling_common.ids_tensor def ids_tensor(shape, vocab_size, rng=None, name=...

[View in documentation](test_utils.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...t None:             for key in [                 "image_token_id",                 "video_token_id",              ...

[View in documentation](test_utils.py_docs.md)

### `in_order`

Occurrences: 3

Context: ...            tensor_2 = tensor_2.tolist()          in_order = len(tensor_1) <= len(tensor_2)         longer =...

[View in documentation](test_utils.py_docs.md)

### `incremental_outputs`

Occurrences: 3

Context: ..._2b, **generate_kwargs, max_new_tokens=2)         incremental_outputs = outputs_2b          # The two sets of generated...

[View in documentation](test_utils.py_docs.md)

### `init_cache_positions`

Occurrences: 2

Context: ...el.get_input_embeddings()(init_input_ids)         init_cache_positions = torch.arange(init_input_ids.shape[-1], dtype=to...

[View in documentation](test_utils.py_docs.md)

### `init_input_ids`

Occurrences: 7

Context: ...positions` to slice the data accordingly.         init_input_ids = input_ids[:, :2]         dynamic_cache = Dynami...

[View in documentation](test_utils.py_docs.md)

### `init_inputs_embeds`

Occurrences: 3

Context: ...`input_ids` after the prompt is processed         init_inputs_embeds = model.get_input_embeddings()(init_input_ids)   ...

[View in documentation](test_utils.py_docs.md)

### `initial_output`

Occurrences: 4

Context: ... values in between (3 + 1 = 4 tokens)             initial_output = model.generate(inputs_embeds=input_embeds, max_...

[View in documentation](test_utils.py_docs.md)

### `input`

Occurrences: 62

Context: ...  # We don't want a few model inputs in our model input dictionary for generation tests         input_key...

[View in documentation](test_utils.py_docs.md)

### `input_args`

Occurrences: 2

Context: ... 2, 3], [4, 5, 6]]).to(torch_device)              input_args = {                 "input_ids": input_ids,      ...

[View in documentation](test_utils.py_docs.md)

### `input_batch_size`

Occurrences: 5

Context: ...se, num_return_sequences=1, num_beams=1):         input_batch_size = int(output.sequences.shape[0] / num_return_sequ...

[View in documentation](test_utils.py_docs.md)

### `input_data`

Occurrences: 5

Context: ...     inputs_dict = {}             for input_name, input_data in original_inputs_dict.items():                 ...

[View in documentation](test_utils.py_docs.md)

### `input_embeds`

Occurrences: 4

Context: ...erate` to return the past key values.             input_embeds = model.get_input_embeddings()(input_ids)        ...

[View in documentation](test_utils.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...          # HACK - in the case of granite speech, input_features and inputs_embeds are mutually exclusive;        ...

[View in documentation](test_utils.py_docs.md)

### `input_ids`

Occurrences: 382

Context: ...   class GenerationTesterMixin:     input_name = "input_ids"     model_tester = None     max_new_tokens = 3  ...

[View in documentation](test_utils.py_docs.md)

### `input_ids_batched`

Occurrences: 4

Context: ...ticles[0], return_tensors="pt").input_ids         input_ids_batched = tokenizer(articles, padding=True, return_tensor...

[View in documentation](test_utils.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 4

Context: ...mon prefix with the unique ending tokens:         input_ids_shared_prefix = torch.cat([input_ids[0][:-1], input_ids[:, -1]]...

[View in documentation](test_utils.py_docs.md)

### `input_keys_to_ignore`

Occurrences: 2

Context: ...del input dictionary for generation tests         input_keys_to_ignore = [             # we don't want encoder-decoder m...

[View in documentation](test_utils.py_docs.md)

### `input_len`

Occurrences: 11

Context: ...ngs()(input_ids)          max_length = 20         input_len = input_ids.shape[-1]         out_gen = model.gen...

[View in documentation](test_utils.py_docs.md)

### `input_length`

Occurrences: 11

Context: ...kenized_inputs.input_ids.to(torch_device)         input_length = input_ids.shape[-1]          out = model.genera...

[View in documentation](test_utils.py_docs.md)

### `input_name`

Occurrences: 8

Context: ...earn_available   class GenerationTesterMixin:     input_name = "input_ids"     model_tester = None     max_new...

[View in documentation](test_utils.py_docs.md)

### `input_values`

Occurrences: 4

Context: ...rate_input_values_as_encoder_kwarg(self):         input_values = floats_tensor((2, 250))         model = SpeechE...

[View in documentation](test_utils.py_docs.md)

### `inputs`

Occurrences: 76

Context: ...for_common()          # We don't want a few model inputs in our model input dictionary for generation test...

[View in documentation](test_utils.py_docs.md)

### `inputs_dict`

Occurrences: 136

Context: ...for_generate(self, batch_size=2):         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_utils.py_docs.md)

### `inputs_embeds`

Occurrences: 63

Context: ...     """         Text-only: Tests that different `inputs_embeds` generate different outputs in models with `main_...

[View in documentation](test_utils.py_docs.md)

### `inspect`

Occurrences: 13

Context: ...ions import copy import datetime import gc import inspect import random import tempfile import unittest imp...

[View in documentation](test_utils.py_docs.md)

### `internal_batch_size`

Occurrences: 8

Context: ...equences.shape[0] / num_return_sequences)         internal_batch_size = (             input_batch_size * num_beams if n...

[View in documentation](test_utils.py_docs.md)

### `is_assistant`

Occurrences: 1

Context: ...e_threshold, 0.4)         self.assertEqual(config.is_assistant, False)      def test_generated_length_assisted_g...

[View in documentation](test_utils.py_docs.md)

### `is_close`

Occurrences: 2

Context: ...vocab_size,         )         atol = 0.03         is_close = torch.isclose(             mean_g_values,      ...

[View in documentation](test_utils.py_docs.md)

### `is_compileable`

Occurrences: 2

Context: ...                   self.assertFalse(decoder_cache.is_compileable)                         # our auto compile shoul...

[View in documentation](test_utils.py_docs.md)

### `is_decoder`

Occurrences: 12

Context: ...rd dictionary output shapes")              config.is_decoder = True             model = model_class(config).to...

[View in documentation](test_utils.py_docs.md)

### `is_encoder_decoder`

Occurrences: 28

Context: ...ts_dict=inputs_dict)              if model.config.is_encoder_decoder:                 self.assertTrue(output_generate....

[View in documentation](test_utils.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...o(dtype) if isinstance(v, torch.Tensor) and torch.is_floating_point(v) else v                     for k, v in inputs_...

[View in documentation](test_utils.py_docs.md)

### `is_ipex_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_ipex_available, is_torchdynamo_exporting   if is_torch_available...

[View in documentation](test_utils.py_docs.md)

### `is_sklearn_available`

Occurrences: 8

Context: ...mock import patch  from transformers.utils import is_sklearn_available   class GenerationTesterMixin:     input_name = "...

[View in documentation](test_utils.py_docs.md)

### `is_sliding`

Occurrences: 1

Context: ...           has_sliding_layers = any(decoder_cache.is_sliding)             has_recompilation = "Recompiling" in...

[View in documentation](test_utils.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ssor,     AutoTokenizer,     PreTrainedModel,     is_torch_available,     logging,     pipeline, ) from transformers.t...

[View in documentation](test_utils.py_docs.md)

### `is_torchdynamo_exporting`

Occurrences: 2

Context: ...from transformers.utils import is_ipex_available, is_torchdynamo_exporting   if is_torch_available():     import torch     i...

[View in documentation](test_utils.py_docs.md)

### `iter_attentions`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, tuple) for iter_attentions in attentions], [True...

[View in documentation](test_utils.py_docs.md)

### `iter_hidden_states`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_hidden_states, tuple) for iter_hidden_states in hidden_states],...

[View in documentation](test_utils.py_docs.md)

### `iter_logits`

Occurrences: 2

Context: ...ance(logits, tuple)         self.assertListEqual([iter_logits.shape[0] for iter_logits in logits], [batch_size]...

[View in documentation](test_utils.py_docs.md)

### `iter_scores`

Occurrences: 2

Context: ..., generated_length)         self.assertListEqual([iter_scores.shape for iter_scores in scores], [expected_shape...

[View in documentation](test_utils.py_docs.md)

### `language_model`

Occurrences: 5

Context: ...r():                 model_to_be_compiled = model.language_model             else:                 model_to_be_com...

[View in documentation](test_utils.py_docs.md)

### `last_assistant_token_is_eos`

Occurrences: 4

Context: ...                ]             ]         )         last_assistant_token_is_eos = False         validated_tokens, n_matches = _sp...

[View in documentation](test_utils.py_docs.md)

### `last_non_special_token_decoded`

Occurrences: 4

Context: ....decode(out[0], skip_special_tokens=True)         last_non_special_token_decoded = tokenizer.decode(out[out != tokenizer.pad_token...

[View in documentation](test_utils.py_docs.md)

### `last_token_counts`

Occurrences: 6

Context: ...cted more often than the less likely ones         last_token_counts = collections.Counter(last_validated_token)      ...

[View in documentation](test_utils.py_docs.md)

### `last_token_logits`

Occurrences: 3

Context: ...el(**inputs, logits_to_keep=0).logits             last_token_logits = model(**inputs, logits_to_keep=1).logits       ...

[View in documentation](test_utils.py_docs.md)

### `last_validated_token`

Occurrences: 3

Context: ...      last_assistant_token_is_eos = False         last_validated_token = []         for _ in range(10_000):             ...

[View in documentation](test_utils.py_docs.md)

### `layer_attention`

Occurrences: 2

Context: ...           self.assertListEqual(                 [layer_attention.shape for layer_attention in iter_attentions], [e...

[View in documentation](test_utils.py_docs.md)

### `layer_attentions`

Occurrences: 2

Context: ...tuple)         self.assertListEqual(             [layer_attentions.shape for layer_attentions in attentions],       ...

[View in documentation](test_utils.py_docs.md)

### `layer_hidden_states`

Occurrences: 4

Context: ...           self.assertListEqual(                 [layer_hidden_states.shape for layer_hidden_states in iter_hidden_stat...

[View in documentation](test_utils.py_docs.md)

### `left_padding`

Occurrences: 4

Context: ...ate_example` has a custom decoding method with a `left_padding`         # argument (int), which prepends as many...

[View in documentation](test_utils.py_docs.md)

### `length_penalty`

Occurrences: 9

Context: ...            "early_stopping": False,             "length_penalty": 2.0,             "num_beams": 2,             "n...

[View in documentation](test_utils.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ers.0": 0, "model.layers.1": 1, "model.norm": 1, "lm_head": 0}         model = AutoModelForCausalLM.from_pr...

[View in documentation](test_utils.py_docs.md)

### `logits_fwd`

Occurrences: 2

Context: ...gits for the next token from fwd pass             logits_fwd = model(input_ids).logits[:, -1, :][0]          #...

[View in documentation](test_utils.py_docs.md)

### `logits_gen`

Occurrences: 2

Context: ...=1,             do_sample=True,         )         logits_gen = outputs.logits[0][0]          # assert that unp...

[View in documentation](test_utils.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_utils.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_utils.py_docs.md)

### `logits_processor`

Occurrences: 12

Context: ...s=[10, 20], ngram_len=5, debug_mode=True)         logits_processor = watermark_config.construct_processor(model.conf...

[View in documentation](test_utils.py_docs.md)

### `logits_processor_kwargs`

Occurrences: 22

Context: ...args(self, do_sample=False, config=None):         logits_processor_kwargs = {             "bad_words_ids": [[1, 0]],       ...

[View in documentation](test_utils.py_docs.md)

### `logits_processors`

Occurrences: 1

Context: ...not check watermarked text, since we check it in `logits_processors` tests         # Checking if generated ids are as...

[View in documentation](test_utils.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids_shared_prefix,...

[View in documentation](test_utils.py_docs.md)

### `logits_to_keep`

Occurrences: 11

Context: ...elf.all_generative_model_classes:             if "logits_to_keep" not in set(inspect.signature(model_class.forward...

[View in documentation](test_utils.py_docs.md)

### `main_input`

Occurrences: 7

Context: ...mbeds` generate different outputs in models with `main_input=="input_ids"`.         Some models have 'images' ...

[View in documentation](test_utils.py_docs.md)

### `main_input_name`

Occurrences: 6

Context: ...moshi"]             )              if model_class.main_input_name != "input_ids" or has_complex_embeds_computation:...

[View in documentation](test_utils.py_docs.md)

### `manual_seed`

Occurrences: 7

Context: ...lse,         use_cache=True,     ):         torch.manual_seed(0)         logits_processor_kwargs = self._get_lo...

[View in documentation](test_utils.py_docs.md)

### `mask_dtype`

Occurrences: 3

Context: ... )         # inverting the attention mask         mask_dtype = torch.float32         min_dtype = torch.finfo(m...

[View in documentation](test_utils.py_docs.md)

### `mask_shared_prefix`

Occurrences: 6

Context: ...ast 3 tokens do not attend to each other.         mask_shared_prefix = torch.tensor(             [                 [  ...

[View in documentation](test_utils.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ..._mask"], dim=-1) - 1                 position_ids.masked_fill_(model_inputs["attention_mask"] == 0, 1)          ...

[View in documentation](test_utils.py_docs.md)

### `max_batch_size`

Occurrences: 1

Context: ...aticCache(         #         config=model.config, max_batch_size=1, max_cache_len=30, device=torch_device, dtype=m...

[View in documentation](test_utils.py_docs.md)

### `max_cache_len`

Occurrences: 8

Context: ...es must match the expected shapes                 max_cache_len = seq_length + max_new_tokens - 1  # cache len = ...

[View in documentation](test_utils.py_docs.md)

### `max_cache_length`

Occurrences: 1

Context: ...he can generate from inputs_embeds and calculates max_cache_length         correctly in `generate()`. We force the m...

[View in documentation](test_utils.py_docs.md)

### `max_length`

Occurrences: 49

Context: ...rgs, **inputs_dict)              # we should get `max_length - 1` in shape, not `max_length - embeds_length`. ...

[View in documentation](test_utils.py_docs.md)

### `max_matching_ngram_size`

Occurrences: 2

Context: ...itrary_ngram          # init cand geenerator with max_matching_ngram_size=1 to match per-token         candidate_generator ...

[View in documentation](test_utils.py_docs.md)

### `max_new_tokens`

Occurrences: 108

Context: ...ut_name = "input_ids"     model_tester = None     max_new_tokens = 3      def prepare_config_and_inputs_for_genera...

[View in documentation](test_utils.py_docs.md)

### `max_new_tokens_item`

Occurrences: 3

Context: ...d(1, prompt_size[0]) * 100).to(int) + 50          max_new_tokens_item = max_new_tokens[0].item()         expected_out =...

[View in documentation](test_utils.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...ns for generation             if hasattr(config, "max_position_embeddings"):                 config.max_position_embeddings...

[View in documentation](test_utils.py_docs.md)

### `max_time`

Occurrences: 4

Context: ...        model.generate(input_ids, do_sample=True, max_time=MAX_TIME, max_length=MAX_LENGTH)         duration...

[View in documentation](test_utils.py_docs.md)

### `mean_g_values`

Occurrences: 4

Context: ...en:],             ).unsqueeze(dim=2)              mean_g_values = torch.masked.mean(                 g_values,   ...

[View in documentation](test_utils.py_docs.md)

### `mean_g_values_repeats`

Occurrences: 3

Context: ...or(model.config.vocab_size, torch_device)         mean_g_values_repeats = []         for _ in range(40):             inpu...

[View in documentation](test_utils.py_docs.md)

### `min_dtype`

Occurrences: 2

Context: ...n mask         mask_dtype = torch.float32         min_dtype = torch.finfo(mask_dtype).min         mask_shared...

[View in documentation](test_utils.py_docs.md)

### `min_length`

Occurrences: 11

Context: ... model.get_input_embeddings()(input_ids)          min_length = 10         input_len = input_ids.shape[-1]     ...

[View in documentation](test_utils.py_docs.md)

### `min_new_tokens`

Occurrences: 10

Context: ...  max_new_tokens=self.max_new_tokens,             min_new_tokens=self.max_new_tokens,             output_attention...

[View in documentation](test_utils.py_docs.md)

### `missing_attention_mask`

Occurrences: 2

Context: ...is a pad token in the original input.             missing_attention_mask = "attention_mask" not in inputs_dict            ...

[View in documentation](test_utils.py_docs.md)

### `modal`

Occurrences: 2

Context: ...sed logits from generate() are same as those from modal eval()          # tell model to generate text and...

[View in documentation](test_utils.py_docs.md)

### `model`

Occurrences: 603

Context: ...nputs_for_common()          # We don't want a few model inputs in our model input dictionary for generati...

[View in documentation](test_utils.py_docs.md)

### `model_attn`

Occurrences: 4

Context: ...ger                 gc.collect()                  model_attn = model_class.from_pretrained(                   ...

[View in documentation](test_utils.py_docs.md)

### `model_class`

Occurrences: 129

Context: ...e     def test_greedy_generate(self):         for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_utils.py_docs.md)

### `model_config`

Occurrences: 1

Context: ...rmarked text         detector = WatermarkDetector(model_config=model.config, device=torch_device, watermarking_c...

[View in documentation](test_utils.py_docs.md)

### `model_cpu`

Occurrences: 4

Context: ...cpu",             "lm_head": 0,         }         model_cpu = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_utils.py_docs.md)

### `model_eager`

Occurrences: 4

Context: ..._cache": True,                 }                  model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_utils.py_docs.md)

### `model_gpu`

Occurrences: 4

Context: ...a device map, the model will get compiled         model_gpu = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_utils.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...     # Load a main encoder-decoder model:         model_id = "openai/whisper-large-v2"         processor = A...

[View in documentation](test_utils.py_docs.md)

### `model_input_length`

Occurrences: 6

Context: ...e_cache and generated_length > 0:                 model_input_length = 1             else:                 model_input...

[View in documentation](test_utils.py_docs.md)

### `model_input_sets`

Occurrences: 5

Context: ...                 input_2[key] = value             model_input_sets = [input_1, input_2]             self.assertTrue(...

[View in documentation](test_utils.py_docs.md)

### `model_inputs`

Occurrences: 82

Context: ...m_inputs or {}          def _prepare_model_kwargs(model_inputs, signature):             model_kwargs = {"input_i...

[View in documentation](test_utils.py_docs.md)

### `model_kwargs`

Occurrences: 16

Context: ...odel_kwargs(model_inputs, signature):             model_kwargs = {"input_ids": model_inputs["input_ids"], "atten...

[View in documentation](test_utils.py_docs.md)

### `model_kwargs_with_padding`

Occurrences: 2

Context: ...ts_dict.update(padded_custom_inputs)              model_kwargs_with_padding = _prepare_model_kwargs(padded_inputs_dict, signa...

[View in documentation](test_utils.py_docs.md)

### `model_kwargs_wo_padding`

Occurrences: 2

Context: ...ut logits from inputs without padding             model_kwargs_wo_padding = _prepare_model_kwargs(inputs_dict, signature)  ...

[View in documentation](test_utils.py_docs.md)

### `model_name`

Occurrences: 28

Context: ...e__} doesn't support caching")             if any(model_name in model_class.__name__.lower() for model_name in...

[View in documentation](test_utils.py_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...est_prompts(self, name, input, expected):         model_name_or_path = "distilbert/distilgpt2"         tokenizer = Aut...

[View in documentation](test_utils.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...tionTesterMixin:     input_name = "input_ids"     model_tester = None     max_new_tokens = 3      def prepare_co...

[View in documentation](test_utils.py_docs.md)

### `model_to_be_compiled`

Occurrences: 4

Context: ...model.__class__.__name__.lower():                 model_to_be_compiled = model.language_model             else:         ...

[View in documentation](test_utils.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... all very small 1e-9.             if model.config.model_type == "gpt_oss" and torch_device == "cpu":          ...

[View in documentation](test_utils.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...vision_model.post_layernorm": "cpu",             "multi_modal_projector": "cpu",             "language_model": "cpu",    ...

[View in documentation](test_utils.py_docs.md)

### `n_matches`

Occurrences: 4

Context: ...nt_token_is_eos = False         validated_tokens, n_matches = _speculative_sampling(             candidate_in...

[View in documentation](test_utils.py_docs.md)

### `n_prob`

Occurrences: 3

Context: ...ct)         y_prob = next_token_dict["y"]         n_prob = next_token_dict["n"]          self.assertTrue(y...

[View in documentation](test_utils.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...ation])                 for name, module in model.named_modules()                 if isinstance(module, PreTraine...

[View in documentation](test_utils.py_docs.md)

### `negative_prompt_attention_mask`

Occurrences: 1

Context: ...negative_prompt_ids=neg["input_ids"],             negative_prompt_attention_mask=neg["attention_mask"],         )         generate...

[View in documentation](test_utils.py_docs.md)

### `negative_prompt_ids`

Occurrences: 1

Context: ...s=32,             guidance_scale=1.5,             negative_prompt_ids=neg["input_ids"],             negative_prompt_att...

[View in documentation](test_utils.py_docs.md)

### `new_attention_len`

Occurrences: 3

Context: ...es"] = outputs_cached.past_key_values             new_attention_len = outputs_cached.sequences.shape[-1]             ...

[View in documentation](test_utils.py_docs.md)

### `new_input_ids`

Occurrences: 4

Context: ...nue generation re-using the cache                 new_input_ids = output.logits[:, -1, :].float().argmax(-1)[:, N...

[View in documentation](test_utils.py_docs.md)

### `new_logits`

Occurrences: 4

Context: ...ate_length = 3         inf = float("inf")         new_logits = torch.tensor(             [                 [  ...

[View in documentation](test_utils.py_docs.md)

### `new_model`

Occurrences: 2

Context: ...el.cpu().save_pretrained(tmp_dir)                 new_model = model_class.from_pretrained(tmp_dir, device_map...

[View in documentation](test_utils.py_docs.md)

### `new_tokens_only`

Occurrences: 6

Context: ....array([[1, 2, 3, 4, 5]])         discrep_length, new_tokens_only, discrep_only = AssistedCandidateGeneratorDiffere...

[View in documentation](test_utils.py_docs.md)

### `next_logits_with_padding`

Occurrences: 2

Context: ...kwargs(padded_inputs_dict, signature)             next_logits_with_padding = model(**model_kwargs_with_padding).logits[:, -1...

[View in documentation](test_utils.py_docs.md)

### `next_logits_wo_padding`

Occurrences: 2

Context: ..._model_kwargs(inputs_dict, signature)             next_logits_wo_padding = model(**model_kwargs_wo_padding).logits[:, -1, ...

[View in documentation](test_utils.py_docs.md)

### `next_token_dict`

Occurrences: 5

Context: ...       self.assertTrue(len(indices) >= 2)         next_token_dict = {str(t): p for t, p in zip(tokens_max, probs_ma...

[View in documentation](test_utils.py_docs.md)

### `next_token_logits`

Occurrences: 2

Context: ...use_cache=True,                 )                 next_token_logits = output.logits[:, -1, :].float()                ...

[View in documentation](test_utils.py_docs.md)

### `next_token_logits_from_generate`

Occurrences: 2

Context: ...mmy_input_ids, **generate_kwargs)                 next_token_logits_from_generate = generation_out.logits[-1]                  # ac...

[View in documentation](test_utils.py_docs.md)

### `ngram_len`

Occurrences: 1

Context: ...ig = SynthIDTextWatermarkingConfig(keys=[10, 20], ngram_len=5, debug_mode=True)         logits_processor = wa...

[View in documentation](test_utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...andom-gpt2").to(torch_device)          with torch.no_grad():             # Get logits for the next token fr...

[View in documentation](test_utils.py_docs.md)

### `normalize_logits`

Occurrences: 2

Context: ... is working as expected with gready search, with `normalize_logits=True`         """         articles = ["Justin Tim...

[View in documentation](test_utils.py_docs.md)

### `nothing_to_heal`

Occurrences: 1

Context: ...ok about ", "I read a book about"),             ("nothing_to_heal", "I read a book about", "I read a book about"), ...

[View in documentation](test_utils.py_docs.md)

### `num_assistant_tokens`

Occurrences: 11

Context: ...er"             assistant_model.generation_config.num_assistant_tokens = 2  # see b)             assistant_model.generat...

[View in documentation](test_utils.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 5

Context: ... b)             assistant_model.generation_config.num_assistant_tokens_schedule = "constant"  # see b)             generation_kwa...

[View in documentation](test_utils.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ..., None) or text_config.hidden_size // text_config.num_attention_heads             )             num_key_value_heads = (...

[View in documentation](test_utils.py_docs.md)

### `num_beam_groups`

Occurrences: 3

Context: ...,             num_return_sequences=2,             num_beam_groups=4,             diversity_penalty=2.0,            ...

[View in documentation](test_utils.py_docs.md)

### `num_beams`

Occurrences: 42

Context: ...,             "length_penalty": 2.0,             "num_beams": 2,             "num_return_sequences": num_retu...

[View in documentation](test_utils.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_utils.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...fig.num_key_value_heads             )             num_hidden_layers = text_config.num_hidden_layers              inpu...

[View in documentation](test_utils.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...fig.num_attention_heads             )             num_key_value_heads = (                 text_config.num_attention_hea...

[View in documentation](test_utils.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 2

Context: ...fig.num_hidden_layers         if getattr(config, "num_kv_shared_layers", None) is not None:             num_hidden_layer...

[View in documentation](test_utils.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_utils.py_docs.md)

### `num_matches`

Occurrences: 13

Context: ...ate_candidate_strategy(self.input_ids, None, self.num_matches)             self.assertEqual(self.candidate_gene...

[View in documentation](test_utils.py_docs.md)

### `num_output_tokens`

Occurrences: 1

Context: ...Generator(             eos_token_id=eos_token_id, num_output_tokens=4, max_matching_ngram_size=1         )         ou...

[View in documentation](test_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 26

Context: ..._processor_kwargs      def _get_beam_kwargs(self, num_return_sequences=1):         beam_kwargs = {             "early_st...

[View in documentation](test_utils.py_docs.md)

### `numeric_arg`

Occurrences: 1

Context: ...     "custom_arg": "test_value",                 "numeric_arg": 42,             }              model_inputs = m...

[View in documentation](test_utils.py_docs.md)

### `numpy`

Occurrences: 27

Context: ... import warnings from pathlib import Path  import numpy as np import pytest from packaging import version...

[View in documentation](test_utils.py_docs.md)

### `old_models`

Occurrences: 2

Context: ...s don't support assisted generation")             old_models = [  # models that we won't commit resources fixi...

[View in documentation](test_utils.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...            inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["input_ids"])              # Get outp...

[View in documentation](test_utils.py_docs.md)

### `original_decoded`

Occurrences: 2

Context: ...puts, do_sample=False, max_new_tokens=20)         original_decoded = tokenizer.batch_decode(original_outputs, skip_s...

[View in documentation](test_utils.py_docs.md)

### `original_inputs_dict`

Occurrences: 2

Context: ...ion={attn_implementation}`")              config, original_inputs_dict = self.prepare_config_and_inputs_for_generate()  ...

[View in documentation](test_utils.py_docs.md)

### `original_matches`

Occurrences: 13

Context: ...ssertEqual(self.candidate_generator.matches, self.original_matches)             self.assertEqual(self.candidate_gene...

[View in documentation](test_utils.py_docs.md)

### `original_outputs`

Occurrences: 2

Context: ...m_pretrained(checkpoint).to(torch_device)         original_outputs = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_utils.py_docs.md)

### `original_probs`

Occurrences: 2

Context: ..., 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]         self.original_probs = self.candidate_generator.probs         self.ori...

[View in documentation](test_utils.py_docs.md)

### `original_threshold`

Occurrences: 2

Context: ...obs = self.candidate_generator.probs         self.original_threshold = self.assistant_model.generation_config.assistan...

[View in documentation](test_utils.py_docs.md)

### `out_gen`

Occurrences: 4

Context: ...0         input_len = input_ids.shape[-1]         out_gen = model.generate(input_ids=input_ids, max_length=...

[View in documentation](test_utils.py_docs.md)

### `out_gen_embeds`

Occurrences: 4

Context: ...put_ids=input_ids, max_length=max_length)         out_gen_embeds = model.generate(inputs_embeds=inputs_embeds, max...

[View in documentation](test_utils.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_utils.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_utils.py_docs.md)

### `out_text`

Occurrences: 4

Context: ... model.generate(input_ids, max_length=15)         out_text = tokenizer.batch_decode(out)         expected_ou...

[View in documentation](test_utils.py_docs.md)

### `out_with_temp`

Occurrences: 3

Context: ...cores=True, return_dict_in_generate=True)         out_with_temp = model.generate(             input_ids,         ...

[View in documentation](test_utils.py_docs.md)

### `output_assisted`

Occurrences: 5

Context: ...{"assistant_model": assistant_model})             output_assisted = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_utils.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...cores=False,         output_logits=False,         output_attentions=False,         output_hidden_states=False,       ...

[View in documentation](test_utils.py_docs.md)

### `output_generate`

Occurrences: 58

Context: ...rgs(do_sample=False, config=model.config)         output_generate = model.generate(             do_sample=False,   ...

[View in documentation](test_utils.py_docs.md)

### `output_greedy`

Occurrences: 6

Context: ...rocessor_kwargs(config=model.config)              output_greedy = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_utils.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...s=False,         output_attentions=False,         output_hidden_states=False,         return_dict_in_generate=False,    ...

[View in documentation](test_utils.py_docs.md)

### `output_ids_generate`

Occurrences: 2

Context: ...rch_device)             model.eval()              output_ids_generate = model.generate(                 do_sample=False...

[View in documentation](test_utils.py_docs.md)

### `output_length`

Occurrences: 8

Context: ...pt_length=1,  # the BOS token                     output_length=output.sequences.shape[1],                     co...

[View in documentation](test_utils.py_docs.md)

### `output_logits`

Occurrences: 28

Context: ...inputs_dict,         output_scores=False,         output_logits=False,         output_attentions=False,         o...

[View in documentation](test_utils.py_docs.md)

### `output_matches`

Occurrences: 3

Context: ...t_1.sequences.shape[1] - len(output_1.scores)     output_matches = output_1.sequences == output_2.sequences     ha...

[View in documentation](test_utils.py_docs.md)

### `output_prompt_lookup`

Occurrences: 5

Context: ...mpt_lookup_num_tokens": 2})  # see b)             output_prompt_lookup = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_utils.py_docs.md)

### `output_scores`

Occurrences: 40

Context: ...self,         model,         inputs_dict,         output_scores=False,         output_logits=False,         outpu...

[View in documentation](test_utils.py_docs.md)

### `output_selfhash`

Occurrences: 2

Context: ...l_inputs, do_sample=False, max_length=15)         output_selfhash = model.generate(**model_inputs, watermarking_con...

[View in documentation](test_utils.py_docs.md)

### `output_sequences`

Occurrences: 23

Context: ...model.generate(input_ids=input_ids).cpu()         output_sequences = model.generate(input_ids).cpu()          self.a...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_batched`

Occurrences: 2

Context: ...    "num_return_sequences": 5,         }          output_sequences_batched = model.generate(input_ids=input_ids_batched, **g...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_decoder_input_ids`

Occurrences: 5

Context: ...e encoder is not a model with text input)         output_sequences_decoder_input_ids = model.generate(             pixel_values, max_l...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_input_ids`

Occurrences: 4

Context: ...er_input_ids=conditioning_input         )         output_sequences_input_ids = model.generate(pixel_values, max_length=5, inpu...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_kwargs`

Occurrences: 16

Context: ..._ids = ids_tensor((3, 5), vocab_size=10)          output_sequences_kwargs = model.generate(input_ids=input_ids).cpu()      ...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_no_mask`

Occurrences: 4

Context: ...ncoder_outputs = encoder(input_features)          output_sequences_no_mask = model.generate(encoder_outputs=encoder_outputs)...

[View in documentation](test_utils.py_docs.md)

### `output_sequences_with_mask`

Occurrences: 4

Context: ...generate(encoder_outputs=encoder_outputs)         output_sequences_with_mask = model.generate(encoder_outputs=encoder_outputs,...

[View in documentation](test_utils.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...g=generation_config, tokenizer=tokenizer)         output_text = tokenizer.decode(out[0], skip_special_tokens=Tr...

[View in documentation](test_utils.py_docs.md)

### `outputs_assisted`

Occurrences: 4

Context: ...rgs correctly, should be same as previous         outputs_assisted = model.generate(             input_ids,         ...

[View in documentation](test_utils.py_docs.md)

### `outputs_batched_ids`

Occurrences: 2

Context: ...r_start_token_id=decoder_start_token_id)          outputs_batched_ids = bart_model.generate(input_ids, decoder_start_to...

[View in documentation](test_utils.py_docs.md)

### `outputs_cached`

Occurrences: 11

Context: ...ate` calls (like the attention mask).             outputs_cached = model.generate(**inputs, **generate_kwargs, max...

[View in documentation](test_utils.py_docs.md)

### `outputs_from_embeds`

Occurrences: 7

Context: ...del.get_input_embeddings()(input_ids)             outputs_from_embeds = model.generate(input_ids, inputs_embeds=inputs_...

[View in documentation](test_utils.py_docs.md)

### `outputs_from_embeds_wo_ids`

Occurrences: 2

Context: ...   if not missing_attention_mask:                 outputs_from_embeds_wo_ids = model.generate(                     inputs_embe...

[View in documentation](test_utils.py_docs.md)

### `outputs_from_ids`

Occurrences: 3

Context: ...     "use_cache": True,             }             outputs_from_ids = model.generate(input_ids=input_ids, **generatio...

[View in documentation](test_utils.py_docs.md)

### `outputs_from_rand_embeds`

Occurrences: 3

Context: ...beds = torch.rand_like(inputs_embeds)             outputs_from_rand_embeds = model.generate(                 input_ids=input...

[View in documentation](test_utils.py_docs.md)

### `outputs_normal`

Occurrences: 3

Context: ...     # Traditional way of generating text         outputs_normal = model.generate(input_ids)         self.assertEq...

[View in documentation](test_utils.py_docs.md)

### `outputs_tti`

Occurrences: 3

Context: ...# Should be different with token_type_ids         outputs_tti = model.generate(             input_ids,         ...

[View in documentation](test_utils.py_docs.md)

### `outputs_with_user_id`

Occurrences: 2

Context: ...del.generation_config.bos_token_id = None         outputs_with_user_id = bart_model.generate(             input_ids,    ...

[View in documentation](test_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...mport Path  import numpy as np import pytest from packaging import version from parameterized import paramete...

[View in documentation](test_utils.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...der=True), "pad_token_id", None) or 0             pad_size = (input_ids.shape[0], 32, *input_ids.shape[2:]) ...

[View in documentation](test_utils.py_docs.md)

### `pad_token`

Occurrences: 6

Context: ...m_pretrained("Qwen/Qwen2.5-3B")         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_to...

[View in documentation](test_utils.py_docs.md)

### `pad_token_id`

Occurrences: 35

Context: ...nfig.eos_token_id is not None and text_gen_config.pad_token_id is None:             text_gen_config.pad_token_id...

[View in documentation](test_utils.py_docs.md)

### `padded_attention_mask`

Occurrences: 2

Context: ...orch.cat((padding, input_ids), dim=1)             padded_attention_mask = torch.cat(                 (torch.zeros(pad_siz...

[View in documentation](test_utils.py_docs.md)

### `padded_custom_inputs`

Occurrences: 5

Context: ...self, unpadded_custom_inputs: dict | None = None, padded_custom_inputs: dict | None = None     ):         """         Te...

[View in documentation](test_utils.py_docs.md)

### `padded_input_ids`

Occurrences: 2

Context: ..., device=torch_device) * pad_token_id             padded_input_ids = torch.cat((padding, input_ids), dim=1)         ...

[View in documentation](test_utils.py_docs.md)

### `padded_inputs_dict`

Occurrences: 6

Context: ...uts with left-padding (pad length 32)             padded_inputs_dict = copy.deepcopy(inputs_dict)             padded_i...

[View in documentation](test_utils.py_docs.md)

### `padded_token_type_ids`

Occurrences: 4

Context: ...   if token_type_ids is not None:                 padded_token_type_ids = torch.cat(                     (               ...

[View in documentation](test_utils.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...rom_pretrained("allenai/OLMo-2-0425-1B-Instruct", padding_side="left")         generation_config = GenerationCon...

[View in documentation](test_utils.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_utils.py_docs.md)

### `parameterized`

Occurrences: 12

Context: ... import pytest from packaging import version from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_utils.py_docs.md)

### `past`

Occurrences: 11

Context: ...     # Tests that we can continue generating from past key values, returned from a previous `generate` c...

[View in documentation](test_utils.py_docs.md)

### `past_key_values`

Occurrences: 80

Context: ...       outputs = model(**inputs)              if "past_key_values" not in outputs:                 self.skipTest(re...

[View in documentation](test_utils.py_docs.md)

### `past_key_valyes`

Occurrences: 1

Context: ...aises(ValueError):                 model.generate(past_key_valyes=DynamicCache(config=model.config), **generation_k...

[View in documentation](test_utils.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...1, :].float().argmax(-1)[:, None]                 past_length = dummy_input_ids.shape[1]                 positi...

[View in documentation](test_utils.py_docs.md)

### `patch`

Occurrences: 2

Context: ... _speculative_sampling  from unittest.mock import patch  from transformers.utils import is_sklearn_availa...

[View in documentation](test_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort tempfile import unittest import warnings from pathlib import Path  import numpy as np import pytest fro...

[View in documentation](test_utils.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...  ("transformers-community/contrastive-search", {"penalty_alpha": 0.6, "top_k": 4}),             (               ...

[View in documentation](test_utils.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...he generation in vision-to-text models"""         pixel_values = floats_tensor((2, 3, 30, 30))         condition...

[View in documentation](test_utils.py_docs.md)

### `position`

Occurrences: 6

Context: ... attention can continue its generation from given position ids.          NOTE: This serves as regression che...

[View in documentation](test_utils.py_docs.md)

### `position_ids`

Occurrences: 35

Context: ...: model_inputs["attention_mask"]}             if "position_ids" in signature:                 position_ids = tor...

[View in documentation](test_utils.py_docs.md)

### `position_ids_shared_prefix`

Occurrences: 4

Context: ...r. note the repeating figures in the end.         position_ids_shared_prefix = torch.tensor([[0, 1, 2, 3, 3, 3]], device=torch...

[View in documentation](test_utils.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...6": "cpu",             "vision_tower.vision_model.post_layernorm": "cpu",             "multi_modal_projector": "cp...

[View in documentation](test_utils.py_docs.md)

### `predicted_out`

Occurrences: 3

Context: ...alse, max_new_tokens=max_new_tokens_item)         predicted_out = target_model.generate(             input_ids,  ...

[View in documentation](test_utils.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()          # We don't want a few model inputs in ...

[View in documentation](test_utils.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 29

Context: ...del_tester = None     max_new_tokens = 3      def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs_dict ...

[View in documentation](test_utils.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 23

Context: ...if "inputs_embeds" not in inspect.signature(model.prepare_inputs_for_generation).parameters:                 continue            ...

[View in documentation](test_utils.py_docs.md)

### `probs_all`

Occurrences: 4

Context: ...babilities; find scores of y and n tokens         probs_all = torch.nn.functional.softmax(outputs.logits[2][0...

[View in documentation](test_utils.py_docs.md)

### `probs_max`

Occurrences: 2

Context: ...decode(indices, skip_special_tokens=True)         probs_max = probs_all[probs_all > 0.001]          self.asse...

[View in documentation](test_utils.py_docs.md)

### `prompt_length`

Occurrences: 30

Context: ...ch_size * num_return_sequences         )          prompt_length = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_utils.py_docs.md)

### `prompt_lookup_num_tokens`

Occurrences: 1

Context: ...r_kwargs)              generation_kwargs.update({"prompt_lookup_num_tokens": 2})  # see b)             output_prompt_lookup ...

[View in documentation](test_utils.py_docs.md)

### `prompt_plus_new_tokens`

Occurrences: 8

Context: ...):         prompt = np.array([[1, 2, 3]])         prompt_plus_new_tokens = np.array([[4, 5, 6]])         result = Assisted...

[View in documentation](test_utils.py_docs.md)

### `prompt_size`

Occurrences: 2

Context: ...toTokenizer.from_pretrained(target_name)          prompt_size = torch.randint(low=20, high=100, size=(1,))     ...

[View in documentation](test_utils.py_docs.md)

### `pytest`

Occurrences: 49

Context: ...om pathlib import Path  import numpy as np import pytest from packaging import version from parameterized ...

[View in documentation](test_utils.py_docs.md)

### `q_group_size`

Occurrences: 2

Context: ...cache_config": {"backend": "quanto", "nbits": 2, "q_group_size": 8, "residual_length": 128},                 "re...

[View in documentation](test_utils.py_docs.md)

### `query_length`

Occurrences: 4

Context: ...th = prompt_length + generated_length             query_length = (                 prompt_length + generated_len...

[View in documentation](test_utils.py_docs.md)

### `rand_like`

Occurrences: 1

Context: ...y be different)             random_embeds = torch.rand_like(inputs_embeds)             outputs_from_rand_embe...

[View in documentation](test_utils.py_docs.md)

### `random`

Occurrences: 115

Context: ...y import datetime import gc import inspect import random import tempfile import unittest import warnings f...

[View in documentation](test_utils.py_docs.md)

### `random_embeds`

Occurrences: 2

Context: ...gits will almost surely be different)             random_embeds = torch.rand_like(inputs_embeds)             outp...

[View in documentation](test_utils.py_docs.md)

### `recompiles_verbose`

Occurrences: 1

Context: ...     try:                 torch._logging.set_logs(recompiles_verbose=True)                 logger = logging.get_logger...

[View in documentation](test_utils.py_docs.md)

### `remove_invalid_values`

Occurrences: 3

Context: ...          "repetition_penalty": 1.2,             "remove_invalid_values": True,         }         if do_sample:          ...

[View in documentation](test_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...          "bad_words_ids": [[1, 0]],             "repetition_penalty": 1.2,             "remove_invalid_values": True,...

[View in documentation](test_utils.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureLogger,     require_accelerate,     require_flash_attn,     require_flash_attn_3...

[View in documentation](test_utils.py_docs.md)

### `require_flash_attn`

Occurrences: 5

Context: ... (     CaptureLogger,     require_accelerate,     require_flash_attn,     require_flash_attn_3,     require_optimum_qu...

[View in documentation](test_utils.py_docs.md)

### `require_optimum_quanto`

Occurrences: 2

Context: ...require_flash_attn,     require_flash_attn_3,     require_optimum_quanto,     require_read_token,     require_torch,     r...

[View in documentation](test_utils.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ...ire_flash_attn_3,     require_optimum_quanto,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_utils.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...quire_optimum_quanto,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_utils.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...o,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_greater...

[View in documentation](test_utils.py_docs.md)

### `require_torch_gpu`

Occurrences: 8

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_greater_or_equal,     require_...

[View in documentation](test_utils.py_docs.md)

### `require_torch_greater_or_equal`

Occurrences: 2

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_greater_or_equal,     require_torch_multi_accelerator,     set_con...

[View in documentation](test_utils.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 6

Context: ...orch_gpu,     require_torch_greater_or_equal,     require_torch_multi_accelerator,     set_config_for_less_flaky_test,     set_mode...

[View in documentation](test_utils.py_docs.md)

### `res_attn`

Occurrences: 2

Context: ...l_for_less_flaky_test(model_attn)                 res_attn = model_attn.generate(**inputs_dict, **generate_k...

[View in documentation](test_utils.py_docs.md)

### `res_eager`

Occurrences: 2

Context: ..._for_less_flaky_test(model_eager)                 res_eager = model_eager.generate(**inputs_dict, **generate_...

[View in documentation](test_utils.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_utils.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_utils.py_docs.md)

### `residual_length`

Occurrences: 2

Context: ...ckend": "quanto", "nbits": 2, "q_group_size": 8, "residual_length": 128},                 "return_dict_in_generate"...

[View in documentation](test_utils.py_docs.md)

### `ret_success`

Occurrences: 3

Context: ...s f:                 f.write("from .helper import ret_success\ndef generate(*args, **kwargs):\n    return ret_s...

[View in documentation](test_utils.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...e dragon flew over Paris,"], return_tensors="pt", return_attention_mask=True)         input["input_ids"] = input["input_i...

[View in documentation](test_utils.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...marked = detector(output_selfhash[:, input_len:], return_dict=True)         detection_out = detector(output[:, ...

[View in documentation](test_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 50

Context: ...alse,         output_hidden_states=False,         return_dict_in_generate=False,         use_cache=True,     ):         log...

[View in documentation](test_utils.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_utils.py_docs.md)

### `return_tensors`

Occurrences: 67

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_utils.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...r("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_ids = tokenized.input_ids.to(...

[View in documentation](test_utils.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...          "model.layers.1": 1,             "model.rotary_emb": 1,             "model.norm.weight": 1,         ...

[View in documentation](test_utils.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...rectory() as tmp_dir:                 model.cpu().save_pretrained(tmp_dir)                 new_model = model_class....

[View in documentation](test_utils.py_docs.md)

### `scale_embedding`

Occurrences: 5

Context: ...               )              if hasattr(config, "scale_embedding"):                 config.scale_embedding = False...

[View in documentation](test_utils.py_docs.md)

### `seeding_scheme`

Occurrences: 2

Context: ...  watermark_config = WatermarkingConfig(bias=2.5, seeding_scheme="selfhash")         _ = model.generate(**model_in...

[View in documentation](test_utils.py_docs.md)

### `self_attention_cache`

Occurrences: 7

Context: ...                          gen_out.past_key_values.self_attention_cache                             if config.is_encoder_...

[View in documentation](test_utils.py_docs.md)

### `seq_length`

Occurrences: 18

Context: ...g.is_encoder_decoder:                 batch_size, seq_length = inputs["decoder_input_ids"].shape[:2]          ...

[View in documentation](test_utils.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...g_and_inputs_for_common()             batch_size, sequence_length = inputs["input_ids"].shape[:2]             vocab...

[View in documentation](test_utils.py_docs.md)

### `sequences_scores`

Occurrences: 15

Context: ...sting.assert_close(transition_scores_sum, outputs.sequences_scores, rtol=1e-3, atol=1e-3)      @slow     def test_gr...

[View in documentation](test_utils.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...neratorUpdateStrategy(unittest.TestCase):     def setUp(self):         checkpoint = "EleutherAI/pythia-16...

[View in documentation](test_utils.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 7

Context: ...r_equal,     require_torch_multi_accelerator,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,    ...

[View in documentation](test_utils.py_docs.md)

### `set_logs`

Occurrences: 2

Context: ....             try:                 torch._logging.set_logs(recompiles_verbose=True)                 logger =...

[View in documentation](test_utils.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 8

Context: ...elerator,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers....

[View in documentation](test_utils.py_docs.md)

### `set_stance`

Occurrences: 3

Context: ...ch_greater_or_equal("2.6")  # Uses torch.compiler.set_stance     def test_generate_compile_model_forward_fullg...

[View in documentation](test_utils.py_docs.md)

### `single_token`

Occurrences: 1

Context: ...ook about", "I read a book about"),             ("single_token", "I", "I"),             ("empty_prompt", "", "")...

[View in documentation](test_utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 14

Context: ...rated_text = bart_tokenizer.batch_decode(outputs, skip_special_tokens=True)          self.assertListEqual(             ...

[View in documentation](test_utils.py_docs.md)

### `sklearn_available`

Occurrences: 12

Context: ..._update_candidate_strategy_no_matches_short(self, sklearn_available):         self.original_matches = []         self...

[View in documentation](test_utils.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...laky_test(config)             if getattr(config, "sliding_window", 0) is not None and getattr(config, "sliding_win...

[View in documentation](test_utils.py_docs.md)

### `static_cache`

Occurrences: 5

Context: ... full attention mask!          # 6. If we pass a `static_cache`, the attention mask will be prepared as a static...

[View in documentation](test_utils.py_docs.md)

### `static_cache_generation`

Occurrences: 5

Context: ..._cache": True,                 }                  static_cache_generation = model.generate(                     **generatio...

[View in documentation](test_utils.py_docs.md)

### `stop_sequence`

Occurrences: 2

Context: ...  [1, 18],         )      # TODO (joao): replace `stop_sequence` in the pipeline by the more recent `generate` fu...

[View in documentation](test_utils.py_docs.md)

### `stop_strings`

Occurrences: 4

Context: ...aked pizza filled the kitchen",         ]         stop_strings = ["secrets"]          model = AutoModelForCausal...

[View in documentation](test_utils.py_docs.md)

### `stopping_criteria`

Occurrences: 14

Context: ..._tensors="pt").input_ids.to(torch_device)         stopping_criteria = StoppingCriteriaList()         stopping_criteri...

[View in documentation](test_utils.py_docs.md)

### `sub_models_supporting_attn`

Occurrences: 3

Context: ...future updates on multimodality tests             sub_models_supporting_attn = [                 getattr(module, support_flag[...

[View in documentation](test_utils.py_docs.md)

### `support_flag`

Occurrences: 5

Context: ...n.         """         max_new_tokens = 3         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_utils.py_docs.md)

### `target_model`

Occurrences: 3

Context: ...elForCausalLM.from_pretrained(draft_name)         target_model = AutoModelForCausalLM.from_pretrained(target_nam...

[View in documentation](test_utils.py_docs.md)

### `target_name`

Occurrences: 3

Context: ...        draft_name = "double7/vicuna-68m"         target_name = "Qwen/Qwen2-0.5B-Instruct"          draft_model...

[View in documentation](test_utils.py_docs.md)

### `target_tokenizer`

Occurrences: 2

Context: ...AutoTokenizer.from_pretrained(draft_name)         target_tokenizer = AutoTokenizer.from_pretrained(target_name)     ...

[View in documentation](test_utils.py_docs.md)

### `tempfile`

Occurrences: 6

Context: ...ime import gc import inspect import random import tempfile import unittest import warnings from pathlib impo...

[View in documentation](test_utils.py_docs.md)

### `test_TopH_example_integration`

Occurrences: 1

Context: ...ssertTrue(torch.all(is_close))      @slow     def test_TopH_example_integration(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_in_different_accelerator`

Occurrences: 1

Context: ...slow     @require_torch_multi_accelerator     def test_assisted_decoding_in_different_accelerator(self):         device_0 = f"{torch_device}:0" if ...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 2

Context: ...,), ("same",)])     @pytest.mark.generate     def test_assisted_decoding_matches_greedy_search(self, assistant_type):         # This test ensure...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_model_in_accelerator_assistant_in_cpu`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_assisted_decoding_model_in_accelerator_assistant_in_cpu(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_num_assistant_tokens_heuristic_schedule`

Occurrences: 1

Context: ...assisted.tolist(), outputs_tti.tolist())      def test_assisted_decoding_num_assistant_tokens_heuristic_schedule(self):         # This test ensures that the assis...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_num_assistant_tokens_heuristic_transient_schedule`

Occurrences: 1

Context: ...n_config.num_assistant_tokens in (4, 7))      def test_assisted_decoding_num_assistant_tokens_heuristic_transient_schedule(self):         # This test ensures that the assis...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...se_cache=True)      @pytest.mark.generate     def test_assisted_decoding_sample(self):         # In this test we don't check assi...

[View in documentation](test_utils.py_docs.md)

### `test_assisted_generation_early_exit`

Occurrences: 1

Context: ...erated      @require_read_token     @slow     def test_assisted_generation_early_exit(self):         """         Tests that assisted ge...

[View in documentation](test_utils.py_docs.md)

### `test_batched_decoder_start_id`

Occurrences: 1

Context: ....assertListEqual(out_text, expected_out)      def test_batched_decoder_start_id(self):         articles = [             "Justin T...

[View in documentation](test_utils.py_docs.md)

### `test_beam_sample_generate`

Occurrences: 1

Context: ...             )      @pytest.mark.generate     def test_beam_sample_generate(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_beam_sample_generate_dict_output`

Occurrences: 1

Context: ...ds"].shape[1])      @pytest.mark.generate     def test_beam_sample_generate_dict_output(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_advanced_stopping_criteria`

Occurrences: 1

Context: ...d_assisted, [expected_output])      @slow     def test_beam_search_advanced_stopping_criteria(self):         """         Tests that beam search...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_early_stop_heuristic`

Occurrences: 1

Context: ...me.",             ],         )      @slow     def test_beam_search_early_stop_heuristic(self):         """Regression test for #38778 (ear...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_example_integration`

Occurrences: 1

Context: ...ic"!'             ],         )      @slow     def test_beam_search_example_integration(self):         # exactly the example provided in ...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_generate`

Occurrences: 1

Context: ...n_sequences=2)      @pytest.mark.generate     def test_beam_search_generate(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_generate_dict_output`

Occurrences: 1

Context: ...ds"].shape[1])      @pytest.mark.generate     def test_beam_search_generate_dict_output(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ...             )      @pytest.mark.generate     def test_beam_search_generate_dict_outputs_use_cache(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_bos_id`

Occurrences: 6

Context: ...").to(             torch_device         )         test_bos_id = 50          # Sanity-check: the model has a BOS...

[View in documentation](test_utils.py_docs.md)

### `test_cache_dependant_input_preparation_exporting`

Occurrences: 1

Context: ...s[3])      @pytest.mark.torch_export_test     def test_cache_dependant_input_preparation_exporting(self):         self.assertFalse(             is_t...

[View in documentation](test_utils.py_docs.md)

### `test_cache_device_map_with_vision_layer_device_map`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_cache_device_map_with_vision_layer_device_map(self):         """         Test that the cache de...

[View in documentation](test_utils.py_docs.md)

### `test_cfg_mixin`

Occurrences: 1

Context: ...outputs, ["Wie alt bist du?"])      @slow     def test_cfg_mixin(self):         model = GPT2LMHeadModel.from_pretr...

[View in documentation](test_utils.py_docs.md)

### `test_compare_unprocessed_logit_scores`

Occurrences: 1

Context: ...s, assistant_model=assistant_seq_to_seq)      def test_compare_unprocessed_logit_scores(self):         # Get unprocessed logit scores bac...

[View in documentation](test_utils.py_docs.md)

### `test_complete_overlap`

Occurrences: 1

Context: ....assertEqual(result, (None, None, None))      def test_complete_overlap(self):         prompt = np.array([[1, 2, 3]])    ...

[View in documentation](test_utils.py_docs.md)

### `test_constrained_beam_search_example_integration`

Occurrences: 1

Context: ...joao, manuel: remove in v4.62.0     @slow     def test_constrained_beam_search_example_integration(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_utils.py_docs.md)

### `test_cpu_offload_doesnt_compile`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_cpu_offload_doesnt_compile(self):         """Test that CPU offload doesn't t...

[View in documentation](test_utils.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...hared_prefix, position_ids_shared_prefix      def test_custom_4d_attention_mask(self):         if not self.has_attentions:       ...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_bad_requirements`

Occurrences: 1

Context: ...ignature.parameters.get("left_padding"))      def test_custom_generate_bad_requirements(self):         """Tests that we check the `requir...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_callable`

Occurrences: 1

Context: ... )             assert value == "success"      def test_custom_generate_callable(self):         """Tests that passing a callable t...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_from_argument_in_generate`

Occurrences: 1

Context: ...se(hasattr(model_cpu, "_compiled_call"))      def test_custom_generate_from_argument_in_generate(self):         """Tests that the `custom_generate...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_from_model_repo_with_custom_generate_code`

Occurrences: 1

Context: ...><unk><unk>"))  # <unk> is the pad token      def test_custom_generate_from_model_repo_with_custom_generate_code(self):         """         Tests that models from...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_local_directory`

Occurrences: 1

Context: ...mers-community/custom_generate_example")      def test_custom_generate_local_directory(self):         """Tests that custom_generate work...

[View in documentation](test_utils.py_docs.md)

### `test_custom_generate_requires_trust_remote_code`

Occurrences: 1

Context: ...   trust_remote_code=True,             )      def test_custom_generate_requires_trust_remote_code(self):         """Tests that `trust_remote_code` ...

[View in documentation](test_utils.py_docs.md)

### `test_custom_logits_processor`

Occurrences: 1

Context: ...enerate(input_ids, **valid_model_kwargs)      def test_custom_logits_processor(self):         """Tests that custom logits proces...

[View in documentation](test_utils.py_docs.md)

### `test_custom_stopping_criteria`

Occurrences: 1

Context: ...iteria=stopping_criteria, max_length=32)      def test_custom_stopping_criteria(self):         article = """Justin Timberlake and...

[View in documentation](test_utils.py_docs.md)

### `test_custom_stopping_criteria_overload_error`

Occurrences: 1

Context: ...], input_len + out_gen_embeds.shape[-1])      def test_custom_stopping_criteria_overload_error(self):         article = """Justin Timberlake and...

[View in documentation](test_utils.py_docs.md)

### `test_decoder_start_id_from_config`

Occurrences: 1

Context: ....tolist(), outputs_batched_ids.tolist())      def test_decoder_start_id_from_config(self):         # Refer to: (#30899)         artic...

[View in documentation](test_utils.py_docs.md)

### `test_default_assisted_generation`

Occurrences: 1

Context: ...  self.assertEqual(len(warning_list), 0)      def test_default_assisted_generation(self):         # Initialize the GenerationConfig ...

[View in documentation](test_utils.py_docs.md)

### `test_default_max_length_warning`

Occurrences: 1

Context: ...art_model.generate(input_ids, foo="bar")      def test_default_max_length_warning(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_diverse_beam_search`

Occurrences: 1

Context: ...joao, manuel: remove in v4.62.0     @slow     def test_diverse_beam_search(self):         article = """Justin Timberlake and...

[View in documentation](test_utils.py_docs.md)

### `test_eager_matches_fa2_generate`

Occurrences: 1

Context: ...ash_attn     @require_torch_gpu     @slow     def test_eager_matches_fa2_generate(self):         """Tests that generate has equival...

[View in documentation](test_utils.py_docs.md)

### `test_eager_matches_fa3_generate`

Occurrences: 1

Context: ...h_attn_3     @require_torch_gpu     @slow     def test_eager_matches_fa3_generate(self):         """Tests that generate has equival...

[View in documentation](test_utils.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...-3))      @pytest.mark.generate     @slow     def test_eager_matches_sdpa_generate(self):         """Tests that generate has equival...

[View in documentation](test_utils.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ded, logits_padfree, rtol=tol, atol=tol)      def test_eager_padding_matches_padding_free_with_position_ids(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_encoder_decoder_generate_attention_mask`

Occurrences: 1

Context: ...es, axis=-1), outputs.sequences_scores))      def test_encoder_decoder_generate_attention_mask(self):         """         Test that `generate` a...

[View in documentation](test_utils.py_docs.md)

### `test_eos_token_id_int_and_list_greedy_search`

Occurrences: 1

Context: ...es_no_mask, output_sequences_with_mask))      def test_eos_token_id_int_and_list_greedy_search(self):         """Test that `generate` can handle...

[View in documentation](test_utils.py_docs.md)

### `test_eos_token_id_int_and_list_top_k_top_sampling`

Occurrences: 1

Context: ...st(), out_with_temp.scores[-1].tolist())      def test_eos_token_id_int_and_list_top_k_top_sampling(self):         generation_kwargs = {             ...

[View in documentation](test_utils.py_docs.md)

### `test_flash_attention_2_continue_generate_with_position_ids`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_flash_attention_2_continue_generate_with_position_ids(self):         """         Tests whether flash at...

[View in documentation](test_utils.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_flash_attention_3_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... @pytest.mark.flash_attn_3_test     @slow     def test_flash_attention_3_padding_matches_padding_free_with_position_ids(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_flash_attention_3_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ... @pytest.mark.flash_attn_3_test     @slow     def test_flash_attention_3_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_forward_with_logits_to_keep`

Occurrences: 1

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-3)      def test_forward_with_logits_to_keep(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...piled_result))      @pytest.mark.generate     def test_generate_compilation_all_outputs(self):         """         Tests that all optiona...

[View in documentation](test_utils.py_docs.md)

### `test_generate_compile_fullgraph_tiny`

Occurrences: 1

Context: ...ere.      @pytest.mark.torch_compile_test     def test_generate_compile_fullgraph_tiny(self):         """         Tests that we can call...

[View in documentation](test_utils.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 1

Context: ...("2.6")  # Uses torch.compiler.set_stance     def test_generate_compile_model_forward_fullgraph(self):         """         Tests that `.generate`...

[View in documentation](test_utils.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 1

Context: ...st_key_values)      @pytest.mark.generate     def test_generate_continue_from_inputs_embeds(self):         """Tests that we can continue gene...

[View in documentation](test_utils.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ..., cache_shape)      @pytest.mark.generate     def test_generate_continue_from_past_key_values(self):         # Tests that we can continue gener...

[View in documentation](test_utils.py_docs.md)

### `test_generate_custom_cache_position`

Occurrences: 1

Context: ...able_success")      @pytest.mark.generate     def test_generate_custom_cache_position(self):         """         Regression test for #3...

[View in documentation](test_utils.py_docs.md)

### `test_generate_encoder_outputs_attention_mask`

Occurrences: 1

Context: ...ertEqual(output_sequences.shape, (3, 5))      def test_generate_encoder_outputs_attention_mask(self):         """Test that `generate` can handle...

[View in documentation](test_utils.py_docs.md)

### `test_generate_from_inputs_embeds`

Occurrences: 2

Context: ...enerate with random text embeddings.         See `test_generate_from_inputs_embeds` for more general checks.         """         for...

[View in documentation](test_utils.py_docs.md)

### `test_generate_from_inputs_embeds_with_bos_token_id_is_none`

Occurrences: 1

Context: ...   self.assertEqual(predicted, expected)      def test_generate_from_inputs_embeds_with_bos_token_id_is_none(self):         article = "Today a dragon flew ove...

[View in documentation](test_utils.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ..._from_embeds))      @pytest.mark.generate     def test_generate_from_inputs_embeds_with_static_cache(self):         """         Test that StaticCache ...

[View in documentation](test_utils.py_docs.md)

### `test_generate_from_random_inputs_embeds`

Occurrences: 1

Context: ...ecoder_config)      @pytest.mark.generate     def test_generate_from_random_inputs_embeds(self):         """         Text-only: Tests that ...

[View in documentation](test_utils.py_docs.md)

### `test_generate_input_features_as_encoder_kwarg`

Occurrences: 1

Context: ..._ids=input_ids, inputs_embeds=input_ids)      def test_generate_input_features_as_encoder_kwarg(self):         """Test that non-`input_ids` main ...

[View in documentation](test_utils.py_docs.md)

### `test_generate_input_ids_as_encoder_kwarg`

Occurrences: 1

Context: ...rtEqual(output_sequences.shape, (1, 15))      def test_generate_input_ids_as_encoder_kwarg(self):         """Test that `input_ids` work equa...

[View in documentation](test_utils.py_docs.md)

### `test_generate_input_ids_as_kwarg`

Occurrences: 1

Context: ...t))         self.assertTrue(diff < 1e-4)      def test_generate_input_ids_as_kwarg(self):         """Test that `input_ids` work equa...

[View in documentation](test_utils.py_docs.md)

### `test_generate_input_values_as_encoder_kwarg`

Occurrences: 1

Context: ...rtEqual(output_sequences.shape, (3, 10))      def test_generate_input_values_as_encoder_kwarg(self):         input_values = floats_tensor((2, 2...

[View in documentation](test_utils.py_docs.md)

### `test_generate_inputs_and_encoder_kwargs`

Occurrences: 1

Context: ...ertEqual(output_sequences.shape, (1, 5))      def test_generate_inputs_and_encoder_kwargs(self):         """         Test that an exception...

[View in documentation](test_utils.py_docs.md)

### `test_generate_methods_with_logits_to_keep`

Occurrences: 1

Context: ...se_cache=True)      @pytest.mark.generate     def test_generate_methods_with_logits_to_keep(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_generate_multi_accelerator_causal_mask`

Occurrences: 1

Context: ...rate     @require_torch_multi_accelerator     def test_generate_multi_accelerator_causal_mask(self):         """         Tests that cache posit...

[View in documentation](test_utils.py_docs.md)

### `test_generate_non_nlp_input_ids_as_kwarg`

Occurrences: 1

Context: ...erated_text": "Hello I believe in we"}])      def test_generate_non_nlp_input_ids_as_kwarg(self):         model = ImageGPTForCausalImageMode...

[View in documentation](test_utils.py_docs.md)

### `test_generate_too_many_encoder_kwargs`

Occurrences: 1

Context: ...generate(input_ids, input_ids=input_ids)      def test_generate_too_many_encoder_kwargs(self):         """Test that passing redundant inp...

[View in documentation](test_utils.py_docs.md)

### `test_generate_vision2text_conditioning`

Occurrences: 1

Context: ...expectation == len(generated_tokens[0]))      def test_generate_vision2text_conditioning(self):         """Test that `decoder_input_ids` c...

[View in documentation](test_utils.py_docs.md)

### `test_generate_with_quant_cache`

Occurrences: 1

Context: ..._optimum_quanto     @pytest.mark.generate     def test_generate_with_quant_cache(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...st_key_values)      @pytest.mark.generate     def test_generate_with_static_cache(self):         """         Tests that generating ...

[View in documentation](test_utils.py_docs.md)

### `test_generate_with_static_cache_multi_accelerator`

Occurrences: 1

Context: ...rate     @require_torch_multi_accelerator     def test_generate_with_static_cache_multi_accelerator(self):         """         Tests if the static ca...

[View in documentation](test_utils.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 1

Context: ...             )      @pytest.mark.generate     def test_generate_without_input_ids(self):         config, _ = self.prepare_config_an...

[View in documentation](test_utils.py_docs.md)

### `test_generated_length_assisted_generation`

Occurrences: 1

Context: ....assertEqual(config.is_assistant, False)      def test_generated_length_assisted_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_greedy_generate`

Occurrences: 1

Context: ...utput_generate      @pytest.mark.generate     def test_greedy_generate(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_greedy_generate_dict_outputs`

Occurrences: 2

Context: ...ds"].shape[1])      @pytest.mark.generate     def test_greedy_generate_dict_outputs(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_greedy_generate_dict_outputs_use_cache`

Occurrences: 1

Context: ... model.config)      @pytest.mark.generate     def test_greedy_generate_dict_outputs_use_cache(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_green_red_watermark_generation`

Occurrences: 1

Context: ..._scores, rtol=1e-3, atol=1e-3)      @slow     def test_green_red_watermark_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_hub_gen_strategies`

Occurrences: 1

Context: ...8, 169]]},             ),         ]     )     def test_hub_gen_strategies(self, custom_generate, extra_kwargs):         mod...

[View in documentation](test_utils.py_docs.md)

### `test_inherits_generation_mixin`

Occurrences: 1

Context: ...gits.tolist())      @pytest.mark.generate     def test_inherits_generation_mixin(self):         """         Tests that the model c...

[View in documentation](test_utils.py_docs.md)

### `test_init_static_cache_multi_accelerator`

Occurrences: 1

Context: ...rate     @require_torch_multi_accelerator     def test_init_static_cache_multi_accelerator(self):         """         Tests if the static ca...

[View in documentation](test_utils.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 1

Context: ...ape[-1] == 10)      @pytest.mark.generate     def test_left_padding_compatibility(         self, unpadded_custom_inputs: dict | Non...

[View in documentation](test_utils.py_docs.md)

### `test_length_warning_assisted_generation`

Occurrences: 1

Context: ...  self.assertEqual(len(warning_list), 0)      def test_length_warning_assisted_generation(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_logits_processor_not_inplace`

Occurrences: 1

Context: ...onfig=GenerationConfig(do_sample=False))      def test_logits_processor_not_inplace(self):         article = "Today a dragon flew ove...

[View in documentation](test_utils.py_docs.md)

### `test_max_length_if_input_embeds`

Occurrences: 1

Context: ...sertEqual(responses[0], EXPECTED_OUTPUT)      def test_max_length_if_input_embeds(self):         article = "Today a dragon flew ove...

[View in documentation](test_utils.py_docs.md)

### `test_max_time`

Occurrences: 1

Context: ...e(":" in last_non_special_token_decoded)      def test_max_time(self):         tokenizer = GPT2Tokenizer.from_pre...

[View in documentation](test_utils.py_docs.md)

### `test_min_length_if_input_embeds`

Occurrences: 1

Context: ...], input_len + out_gen_embeds.shape[-1])      def test_min_length_if_input_embeds(self):         article = "Today a dragon flew ove...

[View in documentation](test_utils.py_docs.md)

### `test_model_kwarg_assisted_decoding_decoder_only`

Occurrences: 1

Context: ...rue(out.shape[-1] <= (input_length + 7))      def test_model_kwarg_assisted_decoding_decoder_only(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_model_kwarg_encoder_signature_filtering`

Occurrences: 1

Context: ...expectation == len(generated_tokens[0]))      def test_model_kwarg_encoder_signature_filtering(self):         bart_tokenizer = AutoTokenizer.fro...

[View in documentation](test_utils.py_docs.md)

### `test_model_parallel_beam_search`

Occurrences: 1

Context: ...lti_accelerator     @pytest.mark.generate     def test_model_parallel_beam_search(self):         if "xpu" in torch_device:         ...

[View in documentation](test_utils.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ...lobal_rng = random.Random()   # Copied from tests.test_modeling_common.ids_tensor def ids_tensor(shape, vocab_size, rng=...

[View in documentation](test_utils.py_docs.md)

### `test_no_intersection`

Occurrences: 1

Context: ...orDifferentTokenizers(unittest.TestCase):     def test_no_intersection(self):         prompt = np.array([[1, 2, 3]])    ...

[View in documentation](test_utils.py_docs.md)

### `test_no_new_tokens`

Occurrences: 1

Context: ...rray_equal(discrep_only, np.array([[]]))      def test_no_new_tokens(self):         prompt = np.array([[1, 2, 3]])    ...

[View in documentation](test_utils.py_docs.md)

### `test_partial_overlap`

Occurrences: 1

Context: ...rray_equal(discrep_only, np.array([[]]))      def test_partial_overlap(self):         prompt = np.array([[1, 2, 3]])    ...

[View in documentation](test_utils.py_docs.md)

### `test_past_key_values_format`

Occurrences: 1

Context: ...-5, atol=1e-5)      @pytest.mark.generate     def test_past_key_values_format(self):         """         Test that the KV cache...

[View in documentation](test_utils.py_docs.md)

### `test_per_row_stopping_criteria`

Occurrences: 1

Context: ...utputs, ["Wie alt sind Sie?"])      @slow     def test_per_row_stopping_criteria(self):         text = [             "They complet...

[View in documentation](test_utils.py_docs.md)

### `test_prepare_inputs_for_generation_decoder_llm`

Occurrences: 2

Context: ...e == values_1.device == torch.device(1))      def test_prepare_inputs_for_generation_decoder_llm(self):         """Tests GenerationMixin.prepare_i...

[View in documentation](test_utils.py_docs.md)

### `test_prepare_inputs_for_generation_encoder_decoder_llm`

Occurrences: 1

Context: ...e(model_inputs["inputs_embeds"] is None)      def test_prepare_inputs_for_generation_encoder_decoder_llm(self):         """         Same as `test_prepare_...

[View in documentation](test_utils.py_docs.md)

### `test_prepare_inputs_for_generation_kwargs_forwards`

Occurrences: 1

Context: ...ss.__bases__))      @pytest.mark.generate     def test_prepare_inputs_for_generation_kwargs_forwards(self, **extra_kwargs):         """Tests that prep...

[View in documentation](test_utils.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...se_cache=True)      @pytest.mark.generate     def test_prompt_lookup_decoding_matches_greedy_search(self):         # This test ensures that the promp...

[View in documentation](test_utils.py_docs.md)

### `test_prompt_lookup_decoding_stops_at_eos`

Occurrences: 1

Context: ...se_cache=True)      @pytest.mark.generate     def test_prompt_lookup_decoding_stops_at_eos(self):         # This test ensures that the promp...

[View in documentation](test_utils.py_docs.md)

### `test_prompts`

Occurrences: 1

Context: ...("empty_prompt", "", ""),         ]     )     def test_prompts(self, name, input, expected):         model_name_...

[View in documentation](test_utils.py_docs.md)

### `test_return_unprocessed_logit_scores`

Occurrences: 1

Context: ...ogits_fwd.tolist(), logits_gen.tolist())      def test_return_unprocessed_logit_scores(self):         # tell model to generate text and ...

[View in documentation](test_utils.py_docs.md)

### `test_sample_generate`

Occurrences: 1

Context: ...se_cache=True)      @pytest.mark.generate     def test_sample_generate(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_sample_generate_dict_output`

Occurrences: 1

Context: ...ds"].shape[1])      @pytest.mark.generate     def test_sample_generate_dict_output(self):         for model_class in self.all_genera...

[View in documentation](test_utils.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...osition_ids(attn_implementation="eager")      def test_sdpa_padding_matches_padding_free_with_position_ids(self):         self.attention_mask_padding_matche...

[View in documentation](test_utils.py_docs.md)

### `test_special_tokens_fall_back_to_model_default`

Occurrences: 1

Context: ...h <= out.shape[-1] <= input_length + 20)      def test_special_tokens_fall_back_to_model_default(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_speculative_decoding_equals_regular_decoding`

Occurrences: 1

Context: ...(generation_config.bos_token_id is None)      def test_speculative_decoding_equals_regular_decoding(self):         draft_name = "double7/vicuna-68m" ...

[View in documentation](test_utils.py_docs.md)

### `test_speculative_sampling`

Occurrences: 1

Context: ...ss UtilsFunctionsTest(unittest.TestCase):     def test_speculative_sampling(self):         # assume vocab size 10, input leng...

[View in documentation](test_utils.py_docs.md)

### `test_speculative_sampling_target_distribution`

Occurrences: 1

Context: ...lidated_tokens.tolist()[0] == [1, 4, 8])      def test_speculative_sampling_target_distribution(self):         """         Asserts that the targe...

[View in documentation](test_utils.py_docs.md)

### `test_stop_sequence_stopping_criteria`

Occurrences: 1

Context: ... the more recent `generate` functionality     def test_stop_sequence_stopping_criteria(self):         prompt = """Hello I believe in""" ...

[View in documentation](test_utils.py_docs.md)

### `test_synthid_text_watermark_generation_mean_expected_bias`

Occurrences: 1

Context: ...the watermarking algorithm."""      @slow     def test_synthid_text_watermark_generation_mean_expected_bias(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_beam_search_decoder_only`

Occurrences: 1

Context: ...), outputs.sequences_scores, atol=1e-3))      def test_transition_scores_beam_search_decoder_only(self):         """         Test that `compute_tra...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_beam_search_encoder_decoder`

Occurrences: 1

Context: ...ion_scores, expected_scores, atol=1e-3))      def test_transition_scores_beam_search_encoder_decoder(self):         """         Test that `compute_tra...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_beam_search_encoder_decoder_with_eos`

Occurrences: 1

Context: ...), outputs.sequences_scores, atol=1e-3))      def test_transition_scores_beam_search_encoder_decoder_with_eos(self):         """         Test that `compute_tra...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_early_stopping`

Occurrences: 1

Context: ....sequences_scores, atol=1e-3))      @slow     def test_transition_scores_early_stopping(self):         """         Test that `compute_tra...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_greedy_search`

Occurrences: 1

Context: ..._ids, logits_processor=logits_processor)      def test_transition_scores_greedy_search(self):         """Test that `compute_transition_s...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_greedy_search_normalized`

Occurrences: 1

Context: ...ion_scores, expected_scores, atol=1e-3))      def test_transition_scores_greedy_search_normalized(self):         """         Test that `compute_tra...

[View in documentation](test_utils.py_docs.md)

### `test_transition_scores_group_beam_search_encoder_decoder`

Occurrences: 1

Context: ...   # TODO joao, manuel: remove in v4.62.0     def test_transition_scores_group_beam_search_encoder_decoder(self):         articles = [             "Justin T...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_no_matches_short`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_no_matches_short(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_with_matches_1`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_with_matches_1(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_with_matches_2`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_with_matches_2(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_with_matches_3`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_with_matches_3(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_with_matches_4`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_with_matches_4(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_update_candidate_strategy_with_mix_matches_3`

Occurrences: 1

Context: ...nd([(is_sklearn_available(),), (False,)])     def test_update_candidate_strategy_with_mix_matches_3(self, sklearn_available):         self.original_m...

[View in documentation](test_utils.py_docs.md)

### `test_validate_assistant`

Occurrences: 1

Context: ...onfig.num_assistant_tokens, 5)      @slow     def test_validate_assistant(self):         # Generate a random sample:       ...

[View in documentation](test_utils.py_docs.md)

### `test_validate_generation_inputs`

Occurrences: 1

Context: ...etime.timedelta(seconds=1.5 * MAX_TIME))      def test_validate_generation_inputs(self):         """Tests validation of inputs to `...

[View in documentation](test_utils.py_docs.md)

### `test_value`

Occurrences: 1

Context: ...den_states": True,                 "custom_arg": "test_value",                 "numeric_arg": 42,             ...

[View in documentation](test_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...e,     logging,     pipeline, ) from transformers.testing_utils import (     CaptureLogger,     require_accelerat...

[View in documentation](test_utils.py_docs.md)

### `tests.test_modeling_common.floats_tensor`

Occurrences: 1

Context: ..._device).view(shape).contiguous()   # Copied from tests.test_modeling_common.floats_tensor def floats_tensor(shape, scale=1.0, rng=None, nam...

[View in documentation](test_utils.py_docs.md)

### `tests.test_modeling_common.ids_tensor`

Occurrences: 1

Context: ...2)   global_rng = random.Random()   # Copied from tests.test_modeling_common.ids_tensor def ids_tensor(shape, vocab_size, rng=None, name=...

[View in documentation](test_utils.py_docs.md)

### `text_config`

Occurrences: 20

Context: ...turn `past_key_values`             }              text_config = model.config.get_text_config()             head...

[View in documentation](test_utils.py_docs.md)

### `text_gen_config`

Occurrences: 9

Context: ...ing (would break for length-based checks)         text_gen_config = config.get_text_config(decoder=True)         if...

[View in documentation](test_utils.py_docs.md)

### `text_output`

Occurrences: 2

Context: ...        trust_remote_code=True,         )         text_output = tokenizer.decode(gen_out[0])         self.asser...

[View in documentation](test_utils.py_docs.md)

### `text_seq_length`

Occurrences: 1

Context: ...      prompt_length = getattr(self.model_tester, "text_seq_length", prompt_length)          config = config.text_co...

[View in documentation](test_utils.py_docs.md)

### `tmp_dir`

Occurrences: 6

Context: ...            with tempfile.TemporaryDirectory() as tmp_dir:                 model.cpu().save_pretrained(tmp_...

[View in documentation](test_utils.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...    attr_name             for attr_name in config.to_dict()             if attr_name.startswith("encoder") ...

[View in documentation](test_utils.py_docs.md)

### `token_index`

Occurrences: 6

Context: ...ion_end_token_id",             ]:                 token_index = getattr(config, key, None)                 if t...

[View in documentation](test_utils.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ..._mask = inputs_dict["attention_mask"]             token_type_ids = inputs_dict.get("token_type_ids", None)        ...

[View in documentation](test_utils.py_docs.md)

### `tokenized_inputs`

Occurrences: 19

Context: ...os_token_id          text = "Hello world"         tokenized_inputs = tokenizer([text], return_tensors="pt")         ...

[View in documentation](test_utils.py_docs.md)

### `tokens_max`

Occurrences: 2

Context: ...> 0.001)         indices = indices[:, -1]         tokens_max = tokenizer.batch_decode(indices, skip_special_to...

[View in documentation](test_utils.py_docs.md)

### `top_h`

Occurrences: 1

Context: ...le=True,             temperature=1.0,             top_h=0.4,             max_new_tokens=32,             p...

[View in documentation](test_utils.py_docs.md)

### `top_k`

Occurrences: 4

Context: ...gs.update(                 {                     "top_k": 10,                     "top_p": 0.7,          ...

[View in documentation](test_utils.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...                "top_k": 10,                     "top_p": 0.7,                     "temperature": 0.7,   ...

[View in documentation](test_utils.py_docs.md)

### `torch`

Occurrences: 190

Context: ...o_exporting   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_utils.py_docs.md)

### `torch.nn.functional`

Occurrences: 6

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Auto...

[View in documentation](test_utils.py_docs.md)

### `torch_compile_test`

Occurrences: 3

Context: ...dict)      @pytest.mark.generate     @pytest.mark.torch_compile_test     @require_torch_greater_or_equal("2.6")  # Use...

[View in documentation](test_utils.py_docs.md)

### `torch_device`

Occurrences: 189

Context: ...     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers.utils import is_ipex_availab...

[View in documentation](test_utils.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...unts[8] > last_token_counts[3])      @pytest.mark.torch_export_test     def test_cache_dependant_input_preparation_ex...

[View in documentation](test_utils.py_docs.md)

### `total_dims`

Occurrences: 6

Context: ...    if rng is None:         rng = global_rng      total_dims = 1     for dim in shape:         total_dims *= d...

[View in documentation](test_utils.py_docs.md)

### `traditional_outputs`

Occurrences: 5

Context: ...t output, for future         # comparison         traditional_outputs = copy.deepcopy(outputs_2a)         traditional_o...

[View in documentation](test_utils.py_docs.md)

### `trailing_whitespace`

Occurrences: 1

Context: ...ttp', 'The link is <a href="http'),             ("trailing_whitespace", "I read a book about ", "I read a book about"),...

[View in documentation](test_utils.py_docs.md)

### `transformers`

Occurrences: 29

Context: ...ion from parameterized import parameterized  from transformers import (     AutoConfig,     AutoProcessor,     A...

[View in documentation](test_utils.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ...        SpeechEncoderDecoderModel,     )     from transformers.cache_utils import (         Cache,         DynamicCache,    ...

[View in documentation](test_utils.py_docs.md)

### `transformers.generation`

Occurrences: 4

Context: ...antizedLayer,         StaticCache,     )     from transformers.generation import (         CompileConfig,         GenerateB...

[View in documentation](test_utils.py_docs.md)

### `transformers.generation.candidate_generator`

Occurrences: 2

Context: ...ector,         WatermarkingConfig,     )     from transformers.generation.candidate_generator import (         AssistedCandidateGenerator,     ...

[View in documentation](test_utils.py_docs.md)

### `transformers.generation.utils`

Occurrences: 1

Context: ...idateGeneratorDifferentTokenizers,     )     from transformers.generation.utils import _speculative_sampling  from unittest.mock ...

[View in documentation](test_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...orch_available,     logging,     pipeline, ) from transformers.testing_utils import (     CaptureLogger,     require_accelerat...

[View in documentation](test_utils.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...ss_flaky_test,     slow,     torch_device, ) from transformers.utils import is_ipex_available, is_torchdynamo_exportin...

[View in documentation](test_utils.py_docs.md)

### `transition_scores`

Occurrences: 26

Context: ...-community/group-beam-search",         )          transition_scores = model.compute_transition_scores(outputs.sequenc...

[View in documentation](test_utils.py_docs.md)

### `transition_scores_sum`

Occurrences: 2

Context: ...es, outputs.scores, outputs.beam_indices)         transition_scores_sum = transition_scores.sum(-1)          torch.testin...

[View in documentation](test_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 12

Context: ...          remove_invalid_values=True,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_utils.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...port inspect import random import tempfile import unittest import warnings from pathlib import Path  import ...

[View in documentation](test_utils.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...neration.utils import _speculative_sampling  from unittest.mock import patch  from transformers.utils import is_s...

[View in documentation](test_utils.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 5

Context: ...ef test_left_padding_compatibility(         self, unpadded_custom_inputs: dict | None = None, padded_custom_inputs: dict |...

[View in documentation](test_utils.py_docs.md)

### `update_candidate_strategy`

Occurrences: 9

Context: ...generate(**inputs, **generation_kwargs)         # update_candidate_strategy is called only once and therefore, assistant_mode...

[View in documentation](test_utils.py_docs.md)

### `use_cache`

Occurrences: 81

Context: ...t cache use in each test differently             "use_cache",             # Ignore labels if it is in the inp...

[View in documentation](test_utils.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...AutoTokenizer.from_pretrained(model_name_or_path, use_fast=True)         completion_model = AutoModelForCaus...

[View in documentation](test_utils.py_docs.md)

### `use_safetensors`

Occurrences: 5

Context: ...rom_pretrained(             model_id,             use_safetensors=True,         )         model.to(torch_device)   ...

[View in documentation](test_utils.py_docs.md)

### `user`

Occurrences: 7

Context: ...he model "generated" and EOS but didn't stop from user's perspective          input_ids = torch.randint(...

[View in documentation](test_utils.py_docs.md)

### `valid_model_kwargs`

Occurrences: 2

Context: ... however, valid model_kwargs are accepted         valid_model_kwargs = {"attention_mask": torch.tensor(np.zeros_like(i...

[View in documentation](test_utils.py_docs.md)

### `validated_tokens`

Occurrences: 7

Context: ...      last_assistant_token_is_eos = False         validated_tokens, n_matches = _speculative_sampling(             c...

[View in documentation](test_utils.py_docs.md)

### `version`

Occurrences: 5

Context: ...t numpy as np import pytest from packaging import version from parameterized import parameterized  from tra...

[View in documentation](test_utils.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...               "image_token_id",                 "video_token_id",                 "audio_token_id",              ...

[View in documentation](test_utils.py_docs.md)

### `vision_end_token_id`

Occurrences: 1

Context: ...           "audio_end_token_id",                 "vision_end_token_id",             ]:                 token_index = ge...

[View in documentation](test_utils.py_docs.md)

### `vision_model`

Occurrences: 29

Context: ...         device_map = {             "vision_tower.vision_model.embeddings": 0,             "vision_tower.vision_...

[View in documentation](test_utils.py_docs.md)

### `vision_start_token_id`

Occurrences: 1

Context: ...               "audio_token_id",                 "vision_start_token_id",                 "audio_start_token_id",        ...

[View in documentation](test_utils.py_docs.md)

### `vision_tower`

Occurrences: 29

Context: ...n the decoder         device_map = {             "vision_tower.vision_model.embeddings": 0,             "vision_...

[View in documentation](test_utils.py_docs.md)

### `vocab_diff`

Occurrences: 3

Context: ...magegptmodel?) or zero (all other models)         vocab_diff = vocab_size - logits[0].shape[-1]         self.a...

[View in documentation](test_utils.py_docs.md)

### `vocab_size`

Occurrences: 19

Context: ...t None and token_index < config.get_text_config().vocab_size:                     logits_processor_kwargs["bad...

[View in documentation](test_utils.py_docs.md)

### `warning_list`

Occurrences: 6

Context: ...     with warnings.catch_warnings(record=True) as warning_list:             model.generate(input_ids, max_length...

[View in documentation](test_utils.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...ort random import tempfile import unittest import warnings from pathlib import Path  import numpy as np impo...

[View in documentation](test_utils.py_docs.md)

### `watermark_config`

Occurrences: 5

Context: ...Config or Dict, so let's check it here :)         watermark_config = WatermarkingConfig(bias=2.5, seeding_scheme="se...

[View in documentation](test_utils.py_docs.md)

### `watermarking_config`

Occurrences: 4

Context: ...hash")         _ = model.generate(**model_inputs, watermarking_config=watermark_config, do_sample=False, max_length=15)...

[View in documentation](test_utils.py_docs.md)

### `with_all_logits`

Occurrences: 2

Context: ... at 0 keeps all logits (old behavior)             with_all_logits = model.generate(**generation_kwargs, **inputs_di...

[View in documentation](test_utils.py_docs.md)

### `without_all_logits`

Occurrences: 2

Context: ...t to 1 if not provided (new behavior)             without_all_logits = model.generate(**inputs_dict, **generation_kwar...

[View in documentation](test_utils.py_docs.md)

### `y_prob`

Occurrences: 3

Context: ...  self.assertTrue("y" in next_token_dict)         y_prob = next_token_dict["y"]         n_prob = next_toke...

[View in documentation](test_utils.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...model_kwargs = {"attention_mask": torch.tensor(np.zeros_like(input_ids))}         model.generate(input_ids, **...

[View in documentation](test_utils.py_docs.md)

