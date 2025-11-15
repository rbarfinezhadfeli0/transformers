# Keywords: test_logits_process.py

**File**: `tests/generation/test_logits_process.py`
**Keywords extracted**: 203

---

## Keyword Index

### `BarkEosPrioritizerLogitsProcessor`

Occurrences: 3

Context: ...ormers.generation.logits_process import (         BarkEosPrioritizerLogitsProcessor,         DiaClassifierFreeGuidanceLogitsProcessor...

[View in documentation](test_logits_process.py_docs.md)

### `DiaClassifierFreeGuidanceLogitsProcessor`

Occurrences: 3

Context: ...       BarkEosPrioritizerLogitsProcessor,         DiaClassifierFreeGuidanceLogitsProcessor,         DiaEOSChannelFilterLogitsProcessor,     ...

[View in documentation](test_logits_process.py_docs.md)

### `EncoderRepetitionPenaltyLogitsProcessor`

Occurrences: 2

Context: ...     EncoderNoRepeatNGramLogitsProcessor,         EncoderRepetitionPenaltyLogitsProcessor,         EpsilonLogitsWarper,         EtaLogitsWa...

[View in documentation](test_logits_process.py_docs.md)

### `EpsilonLogitsWarper`

Occurrences: 3

Context: ... EncoderRepetitionPenaltyLogitsProcessor,         EpsilonLogitsWarper,         EtaLogitsWarper,         ExponentialDeca...

[View in documentation](test_logits_process.py_docs.md)

### `EtaLogitsWarper`

Occurrences: 3

Context: ...tsProcessor,         EpsilonLogitsWarper,         EtaLogitsWarper,         ExponentialDecayLengthPenalty,         F...

[View in documentation](test_logits_process.py_docs.md)

### `ExponentialDecayLengthPenalty`

Occurrences: 2

Context: ...lonLogitsWarper,         EtaLogitsWarper,         ExponentialDecayLengthPenalty,         ForcedBOSTokenLogitsProcessor,         F...

[View in documentation](test_logits_process.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_logits_process.py_docs.md)

### `InfNanRemoveLogitsProcessor`

Occurrences: 2

Context: ...r,         ForcedEOSTokenLogitsProcessor,         InfNanRemoveLogitsProcessor,         LogitNormalization,         LogitsProces...

[View in documentation](test_logits_process.py_docs.md)

### `LogitNormalization`

Occurrences: 2

Context: ...sor,         InfNanRemoveLogitsProcessor,         LogitNormalization,         LogitsProcessorList,         MinLengthLo...

[View in documentation](test_logits_process.py_docs.md)

### `LogitsProcessorList`

Occurrences: 2

Context: ...itsProcessor,         LogitNormalization,         LogitsProcessorList,         MinLengthLogitsProcessor,         MinNew...

[View in documentation](test_logits_process.py_docs.md)

### `LogitsProcessorTest`

Occurrences: 1

Context: ...ternLogitsProcessor,     )   @require_torch class LogitsProcessorTest(unittest.TestCase):     def _get_uniform_logits(s...

[View in documentation](test_logits_process.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...prompt + attention mask         input_ids = torch.LongTensor([[0]])         cfg = UnbatchedClassifierFreeGuida...

[View in documentation](test_logits_process.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 3

Context: ...rmalization,         LogitsProcessorList,         MinLengthLogitsProcessor,         MinNewTokensLengthLogitsProcessor,      ...

[View in documentation](test_logits_process.py_docs.md)

### `MinNewTokensLengthLogitsProcessor`

Occurrences: 2

Context: ...orList,         MinLengthLogitsProcessor,         MinNewTokensLengthLogitsProcessor,         MinPLogitsWarper,         NoBadWordsLogi...

[View in documentation](test_logits_process.py_docs.md)

### `Namespace`

Occurrences: 2

Context: ...est_classifier_free_guidance(self):         class Namespace(dict):             pass          logits_uncond = ...

[View in documentation](test_logits_process.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 4

Context: ...ogitsProcessor,         MinPLogitsWarper,         NoBadWordsLogitsProcessor,         NoRepeatNGramLogitsProcessor,         Pr...

[View in documentation](test_logits_process.py_docs.md)

### `PrefixConstrainedLogitsProcessor`

Occurrences: 3

Context: ...or,         NoRepeatNGramLogitsProcessor,         PrefixConstrainedLogitsProcessor,         RepetitionPenaltyLogitsProcessor,       ...

[View in documentation](test_logits_process.py_docs.md)

### `RepetitionPenaltyLogitsProcessor`

Occurrences: 6

Context: ...        PrefixConstrainedLogitsProcessor,         RepetitionPenaltyLogitsProcessor,         SequenceBiasLogitsProcessor,         Syn...

[View in documentation](test_logits_process.py_docs.md)

### `SequenceBiasLogitsProcessor`

Occurrences: 2

Context: ...        RepetitionPenaltyLogitsProcessor,         SequenceBiasLogitsProcessor,         SynthIDTextWatermarkLogitsProcessor,    ...

[View in documentation](test_logits_process.py_docs.md)

### `TemperatureLogitsWarper`

Occurrences: 4

Context: ...     SynthIDTextWatermarkLogitsProcessor,         TemperatureLogitsWarper,         TopHLogitsWarper,         TopKLogitsWarp...

[View in documentation](test_logits_process.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...@require_torch class LogitsProcessorTest(unittest.TestCase):     def _get_uniform_logits(self, batch_size: i...

[View in documentation](test_logits_process.py_docs.md)

### `TypicalLogitsWarper`

Occurrences: 4

Context: ...pKLogitsWarper,         TopPLogitsWarper,         TypicalLogitsWarper,         UnbatchedClassifierFreeGuidanceLogitsPro...

[View in documentation](test_logits_process.py_docs.md)

### `UnbatchedClassifierFreeGuidanceLogitsProcessor`

Occurrences: 4

Context: ...ogitsWarper,         TypicalLogitsWarper,         UnbatchedClassifierFreeGuidanceLogitsProcessor,         WatermarkLogitsProcessor,     )     from...

[View in documentation](test_logits_process.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ..._allowed_tokens_fn, 1)          self.assertRaises(ValueError, prefix_constrained_logits_proc, input_ids, score...

[View in documentation](test_logits_process.py_docs.md)

### `WatermarkLogitsProcessor`

Occurrences: 4

Context: ...hedClassifierFreeGuidanceLogitsProcessor,         WatermarkLogitsProcessor,     )     from transformers.generation.logits_pr...

[View in documentation](test_logits_process.py_docs.md)

### `_get_uniform_logits`

Occurrences: 32

Context: ...s LogitsProcessorTest(unittest.TestCase):     def _get_uniform_logits(self, batch_size: int, length: int):         scor...

[View in documentation](test_logits_process.py_docs.md)

### `active_batches`

Occurrences: 5

Context: ...        self.assertTrue((~delay_pattern_processor.active_batches).all())         self.assertTrue(             (del...

[View in documentation](test_logits_process.py_docs.md)

### `actual_scores`

Occurrences: 4

Context: ...min_eos_p=min_eos_p, device=torch_device)         actual_scores = esp(input_ids, scores)         expected_scores_...

[View in documentation](test_logits_process.py_docs.md)

### `assert_close`

Occurrences: 13

Context: ... distribution stays uniform         torch.testing.assert_close(probs[0, :], warped_prob_sharp[0, :], rtol=1e-3, ...

[View in documentation](test_logits_process.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... 1.0, 1.0]]])          def dummy_model(input_ids, attention_mask, use_cache=True, past_key_values=None):          ...

[View in documentation](test_logits_process.py_docs.md)

### `bad_word_tokens`

Occurrences: 2

Context: ...], device=torch_device, dtype=torch.long)         bad_word_tokens = [[1], [4], [1, 0], [0, 1, 2], [1, 3, 1, 3]]    ...

[View in documentation](test_logits_process.py_docs.md)

### `bad_words_ids`

Occurrences: 3

Context: ...o_bad_words_dist_proc = NoBadWordsLogitsProcessor(bad_words_ids=bad_word_tokens, eos_token_id=eos_token_id)      ...

[View in documentation](test_logits_process.py_docs.md)

### `batch_id`

Occurrences: 3

Context: ...vocab_size)          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1], [2, 3]]...

[View in documentation](test_logits_process.py_docs.md)

### `batch_size`

Occurrences: 91

Context: ...test.TestCase):     def _get_uniform_logits(self, batch_size: int, length: int):         scores = torch.ones((...

[View in documentation](test_logits_process.py_docs.md)

### `bias_dist_proc`

Occurrences: 2

Context: ... dtype=torch.float, device=torch_device)          bias_dist_proc = SequenceBiasLogitsProcessor(sequence_bias=seque...

[View in documentation](test_logits_process.py_docs.md)

### `bos_token_id`

Occurrences: 8

Context: ...   vocab_size = 20         batch_size = 4         bos_token_id = 0          logits_processor = ForcedBOSTokenLog...

[View in documentation](test_logits_process.py_docs.md)

### `channel_filter`

Occurrences: 2

Context: ... 1  # Eos max (forced) but not channel 0          channel_filter = DiaEOSChannelFilterLogitsProcessor(num_channels...

[View in documentation](test_logits_process.py_docs.md)

### `check_eos_logits`

Occurrences: 4

Context: ...    def test_dia_delay_pattern(self):         def check_eos_logits(out, logits, batch, channel, eos):             fo...

[View in documentation](test_logits_process.py_docs.md)

### `compute_g_values`

Occurrences: 2

Context: ...rking_config)         g_values = logits_processor.compute_g_values(ngrams)         g_values_mean = torch.mean(torch....

[View in documentation](test_logits_process.py_docs.md)

### `context_history_size`

Occurrences: 6

Context: ...           "sampling_table_seed": 0,             "context_history_size": 512,             "device": torch_device,       ...

[View in documentation](test_logits_process.py_docs.md)

### `cumulative_seqlens_q`

Occurrences: 2

Context: ...], device=torch_device, dtype=torch.long)         cumulative_seqlens_q = torch.tensor([0, 3, 6], device=torch_device, dt...

[View in documentation](test_logits_process.py_docs.md)

### `curr_input_ids`

Occurrences: 2

Context: ...], device=torch_device, dtype=torch.long)         curr_input_ids = torch.tensor([[0, 1, 0, 1], [5, 0, 5, 0]], devi...

[View in documentation](test_logits_process.py_docs.md)

### `delay_pattern`

Occurrences: 19

Context: ...logits[batch, c]).all())          eos = 2         delay_pattern = [0, 2, 3]         max_generation_len = 10      ...

[View in documentation](test_logits_process.py_docs.md)

### `delay_pattern_processor`

Occurrences: 17

Context: ...lt in eos         logits[:, :, eos] = -1          delay_pattern_processor = DiaEOSDelayPatternLogitsProcessor(             ...

[View in documentation](test_logits_process.py_docs.md)

### `dummy_model`

Occurrences: 4

Context: ... = torch.tensor([[[1.0, 1.0, 1.0]]])          def dummy_model(input_ids, attention_mask, use_cache=True, past_k...

[View in documentation](test_logits_process.py_docs.md)

### `empty_prefix_allowed_tokens_fn`

Occurrences: 2

Context: ...True, False, False, True]]         )          def empty_prefix_allowed_tokens_fn(batch_id, inputs_ids):             return []     ...

[View in documentation](test_logits_process.py_docs.md)

### `encoder_input_ids`

Occurrences: 11

Context: ...oderRepetitionPenaltyLogitsProcessor(penalty=2.0, encoder_input_ids=input_ids)          processed_scores = rep_penalt...

[View in documentation](test_logits_process.py_docs.md)

### `eos_token_id`

Occurrences: 51

Context: ...   vocab_size = 20         batch_size = 4         eos_token_id = 0          min_dist_processor = MinLengthLogits...

[View in documentation](test_logits_process.py_docs.md)

### `epsilon_warp`

Occurrences: 5

Context: ...type=torch.float             )         )          epsilon_warp = EpsilonLogitsWarper(0.1)         filtered_dist ...

[View in documentation](test_logits_process.py_docs.md)

### `eta_warp`

Occurrences: 5

Context: ...rch_device, dtype=torch.float)         )          eta_warp = EtaLogitsWarper(0.0625, device=torch_device)   ...

[View in documentation](test_logits_process.py_docs.md)

### `expected_eos_scores_before_min_length`

Occurrences: 6

Context: ..._token_id, device=torch_device         )          expected_eos_scores_before_min_length = batch_size * [-float("inf")]         if isinsta...

[View in documentation](test_logits_process.py_docs.md)

### `expected_mean_g_value`

Occurrences: 3

Context: ...es.mean(dtype=torch.float64, dim=(0, 1))          expected_mean_g_value = logits_processor.expected_mean_g_value(        ...

[View in documentation](test_logits_process.py_docs.md)

### `expected_scores_list`

Occurrences: 4

Context: ...   actual_scores = esp(input_ids, scores)         expected_scores_list = [             scores[0].tolist(),             [...

[View in documentation](test_logits_process.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 1

Context: ...ssor = ExponentialDecayLengthPenalty(             exponential_decay_length_penalty=(penalty_start, penalty_factor),             eos_...

[View in documentation](test_logits_process.py_docs.md)

### `filter_value`

Occurrences: 7

Context: ...p_k_warp_safety_check = TopKLogitsWarper(top_k=1, filter_value=0.0, min_tokens_to_keep=3)          scores = top_...

[View in documentation](test_logits_process.py_docs.md)

### `filtered_dist`

Occurrences: 28

Context: ...       top_p_warp = TopPLogitsWarper(0.8)         filtered_dist = torch.exp(top_p_warp(input_ids, dist))         ...

[View in documentation](test_logits_process.py_docs.md)

### `filtered_logits`

Occurrences: 8

Context: ... top_h_warp = TopHLogitsWarper(top_h=0.3)         filtered_logits = top_h_warp(input_ids, dist1.clone())         fi...

[View in documentation](test_logits_process.py_docs.md)

### `filtered_scores`

Occurrences: 11

Context: ..._word_tokens, eos_token_id=eos_token_id)          filtered_scores = no_bad_words_dist_proc(input_ids, scores)      ...

[View in documentation](test_logits_process.py_docs.md)

### `fixed_logits`

Occurrences: 7

Context: ...         if logits_type == "uniform":             fixed_logits = torch.ones((batch_size, vocab_size), device=tor...

[View in documentation](test_logits_process.py_docs.md)

### `g_values`

Occurrences: 7

Context: ...arkLogitsProcessor(**watermarking_config)         g_values = logits_processor.compute_g_values(ngrams)      ...

[View in documentation](test_logits_process.py_docs.md)

### `g_values_mean`

Occurrences: 4

Context: ...logits_processor.compute_g_values(ngrams)         g_values_mean = torch.mean(torch.mean(g_values.float(), dim=0))...

[View in documentation](test_logits_process.py_docs.md)

### `greenlist_id`

Occurrences: 2

Context: ...rmark(input_ids=input_ids, scores=scores)         greenlist_id = 3 if torch_device == "xpu" else 1         self....

[View in documentation](test_logits_process.py_docs.md)

### `greenlist_ratio`

Occurrences: 2

Context: ...ding_scheme="hash")          # raise error if the greenlist_ratio in not in range (0.0, 1.0)         with self.asse...

[View in documentation](test_logits_process.py_docs.md)

### `guidance_scale`

Occurrences: 2

Context: ...   cfg = DiaClassifierFreeGuidanceLogitsProcessor(guidance_scale=1.5)         out = cfg(input_ids, torch.cat([logi...

[View in documentation](test_logits_process.py_docs.md)

### `guidance_top_k`

Occurrences: 1

Context: ...erFreeGuidanceLogitsProcessor(guidance_scale=1.5, guidance_top_k=1)         out = cfg(input_ids, torch.cat([logits...

[View in documentation](test_logits_process.py_docs.md)

### `ids_tensor`

Occurrences: 19

Context: ... torch_device  from ..test_modeling_common import ids_tensor   if is_torch_available():     import torch     f...

[View in documentation](test_logits_process.py_docs.md)

### `input_ids`

Occurrences: 141

Context: ...ck that min length is applied at length 5         input_ids = ids_tensor((batch_size, 5), vocab_size=20)     ...

[View in documentation](test_logits_process.py_docs.md)

### `input_ids_comp`

Occurrences: 2

Context: ...batch_size, sequence_length), vocab_size)         input_ids_comp = input_ids.clone()          scores = self._get_u...

[View in documentation](test_logits_process.py_docs.md)

### `input_ids_seq_length`

Occurrences: 3

Context: ...r((batch_size, 2), vocab_size=vocab_size)         input_ids_seq_length = input_ids.shape[-1]          length_decay_proce...

[View in documentation](test_logits_process.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...)          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1], [2, 3]][batch_id]  ...

[View in documentation](test_logits_process.py_docs.md)

### `is_close`

Occurrences: 4

Context: ...ean(updated_softmaxes, axis=0) / num_keys         is_close = torch.all(             torch.isclose(          ...

[View in documentation](test_logits_process.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ed import parameterized  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_logits_process.py_docs.md)

### `length_decay_processor`

Occurrences: 4

Context: ...put_ids_seq_length = input_ids.shape[-1]          length_decay_processor = ExponentialDecayLengthPenalty(             expo...

[View in documentation](test_logits_process.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...ef lsm(x):             return torch.nn.functional.log_softmax(x, dim=-1)          # explicit unconditional prom...

[View in documentation](test_logits_process.py_docs.md)

### `logit_normalization`

Occurrences: 2

Context: ...orch_device, dtype=torch.float         )          logit_normalization = LogitNormalization()         normalized_scores ...

[View in documentation](test_logits_process.py_docs.md)

### `logit_processor`

Occurrences: 1

Context: ...             )              # Insert ngram-1 into logit_processor state.             for idx in range(watermarking_...

[View in documentation](test_logits_process.py_docs.md)

### `logits_cond`

Occurrences: 15

Context: ..._uncond = torch.tensor([[[1.0, 0, 1.5]]])         logits_cond = torch.tensor([[[1.0, 1.0, 1.0]]])          def ...

[View in documentation](test_logits_process.py_docs.md)

### `logits_indices`

Occurrences: 2

Context: ..., 5] = 6.0         scores[0, 5, 6] = 7.0          logits_indices = torch.tensor([2, 5], device=torch_device, dtype...

[View in documentation](test_logits_process.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...Processor,     )     from transformers.generation.logits_process import (         BarkEosPrioritizerLogitsProcesso...

[View in documentation](test_logits_process.py_docs.md)

### `logits_processor`

Occurrences: 22

Context: ... batch_size = 4         bos_token_id = 0          logits_processor = ForcedBOSTokenLogitsProcessor(bos_token_id=bos_...

[View in documentation](test_logits_process.py_docs.md)

### `logits_type`

Occurrences: 5

Context: ...ssor_distributional_convergence(self, vocab_size, logits_type):         """Check if watermarked distribution co...

[View in documentation](test_logits_process.py_docs.md)

### `logits_uncond`

Occurrences: 13

Context: ... class Namespace(dict):             pass          logits_uncond = torch.tensor([[[1.0, 0, 1.5]]])         logits_...

[View in documentation](test_logits_process.py_docs.md)

### `manual_seed`

Occurrences: 5

Context: ...bias uniformity over iterations."""         torch.manual_seed(0)         np.random.seed(0)         watermarking...

[View in documentation](test_logits_process.py_docs.md)

### `max_generation_len`

Occurrences: 6

Context: ...eos = 2         delay_pattern = [0, 2, 3]         max_generation_len = 10         bsz, channels, vocab = 2, 3, 4      ...

[View in documentation](test_logits_process.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...  batch_size = 4         eos_token_id = 0         max_length = 5          logits_processor = ForcedEOSTokenLog...

[View in documentation](test_logits_process.py_docs.md)

### `mean_g_values`

Occurrences: 2

Context: ...logits_processor.compute_g_values(ngrams)         mean_g_values = g_values.mean(dtype=torch.float64, dim=(0, 1)) ...

[View in documentation](test_logits_process.py_docs.md)

### `min_dist_proc`

Occurrences: 3

Context: ...        # instantiate all dist processors         min_dist_proc = MinLengthLogitsProcessor(min_length=10, eos_tok...

[View in documentation](test_logits_process.py_docs.md)

### `min_dist_processor`

Occurrences: 3

Context: ... batch_size = 4         eos_token_id = 0          min_dist_processor = MinLengthLogitsProcessor(min_length=10, eos_tok...

[View in documentation](test_logits_process.py_docs.md)

### `min_eos_p`

Occurrences: 8

Context: ...input_ids = None         eos_token_id = 2         min_eos_p = 0.1  ## some small float          scores = self...

[View in documentation](test_logits_process.py_docs.md)

### `min_length`

Occurrences: 2

Context: ...    min_dist_processor = MinLengthLogitsProcessor(min_length=10, eos_token_id=eos_token_id, device=torch_devic...

[View in documentation](test_logits_process.py_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ...       prompt_length_to_skip=input_ids.shape[-1], min_new_tokens=3, eos_token_id=eos_token_id, device=torch_device...

[View in documentation](test_logits_process.py_docs.md)

### `min_p_warp`

Occurrences: 5

Context: ...ype=torch.float,             )         )          min_p_warp = MinPLogitsWarper(0.05)         filtered_dist = ...

[View in documentation](test_logits_process.py_docs.md)

### `min_tokens`

Occurrences: 1

Context: ...p_safety_check(input_ids, ramp_logits)          # min_tokens overwrites k: 3 tokens are kept => 2 tokens are n...

[View in documentation](test_logits_process.py_docs.md)

### `min_tokens_to_keep`

Occurrences: 12

Context: ...eck = TopKLogitsWarper(top_k=1, filter_value=0.0, min_tokens_to_keep=3)          scores = top_k_warp_safety_check(inpu...

[View in documentation](test_logits_process.py_docs.md)

### `negative_bias`

Occurrences: 3

Context: ...ositive_bias = {(1,): 100.0, (4,): 100.0}         negative_bias = {(1, 0): -100.0, (0, 1, 2): -100.0, (1, 3, 1, 3...

[View in documentation](test_logits_process.py_docs.md)

### `new_min_dist_processor`

Occurrences: 8

Context: ...ds_tensor((batch_size, 5), vocab_size=20)         new_min_dist_processor = MinNewTokensLengthLogitsProcessor(             ...

[View in documentation](test_logits_process.py_docs.md)

### `next_tokens`

Occurrences: 2

Context: ...rator(device=torch_device).manual_seed(0)         next_tokens = torch.multinomial(             probs,          ...

[View in documentation](test_logits_process.py_docs.md)

### `ngram_keys`

Occurrences: 2

Context: ...arkLogitsProcessor(**watermarking_config)         ngram_keys, _ = logits_processor._compute_keys(             ...

[View in documentation](test_logits_process.py_docs.md)

### `ngram_len`

Occurrences: 16

Context: ...text_watermarking_processor_bias_uniformity(self, ngram_len, num_layers, vocab_size):         """Test SynthID...

[View in documentation](test_logits_process.py_docs.md)

### `no_bad_words_dist_proc`

Occurrences: 7

Context: ...t_uniform_logits(batch_size, vocab_size)          no_bad_words_dist_proc = NoBadWordsLogitsProcessor(bad_words_ids=bad_wor...

[View in documentation](test_logits_process.py_docs.md)

### `no_repeat_proc`

Occurrences: 3

Context: ...       top_p_warp = TopPLogitsWarper(0.8)         no_repeat_proc = NoRepeatNGramLogitsProcessor(2)         no_bad_...

[View in documentation](test_logits_process.py_docs.md)

### `normalized_scores`

Occurrences: 4

Context: ...ogit_normalization = LogitNormalization()         normalized_scores = logit_normalization(input_ids, scores).exp()   ...

[View in documentation](test_logits_process.py_docs.md)

### `num_beams`

Occurrences: 4

Context: ...t_processor(self):         vocab_size = 3         num_beams = 2         batch_size = 1          encoder_input...

[View in documentation](test_logits_process.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...annel_filter = DiaEOSChannelFilterLogitsProcessor(num_channels=channels, eos_token_id=eos)         out = channel...

[View in documentation](test_logits_process.py_docs.md)

### `num_keys`

Occurrences: 3

Context: ...istribution."""         batch_size = 1500         num_keys = 1000          updated_softmaxes = 0         np....

[View in documentation](test_logits_process.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...arking_processor_bias_uniformity(self, ngram_len, num_layers, vocab_size):         """Test SynthID watermarked...

[View in documentation](test_logits_process.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...torch.multinomial(             probs,             num_samples=1,             generator=generator,         )    ...

[View in documentation](test_logits_process.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...tions under the License.  import unittest  import numpy as np from parameterized import parameterized  fr...

[View in documentation](test_logits_process.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...r(             1.5, dummy_model, input_ids, torch.ones_like(input_ids, dtype=torch.long)         )         ou...

[View in documentation](test_logits_process.py_docs.md)

### `orig_input_ids`

Occurrences: 2

Context: ...ocess_exclusion_with_new_input_ids(self):         orig_input_ids = torch.tensor([[0, 1], [5, 0]], device=torch_dev...

[View in documentation](test_logits_process.py_docs.md)

### `original_scores`

Occurrences: 2

Context: ...xt(logits_indices, cumulative_seqlens_q)          original_scores = scores.clone()         processed_scores = rep_p...

[View in documentation](test_logits_process.py_docs.md)

### `out_again`

Occurrences: 2

Context: ... top_h_warp = TopHLogitsWarper(top_h=0.5)         out_again = top_h_warp(input_ids, dist3)         assert not...

[View in documentation](test_logits_process.py_docs.md)

### `parameterized`

Occurrences: 7

Context: ...icense.  import unittest  import numpy as np from parameterized import parameterized  from transformers import is...

[View in documentation](test_logits_process.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ..._model(input_ids, attention_mask, use_cache=True, past_key_values=None):             out = Namespace()             ...

[View in documentation](test_logits_process.py_docs.md)

### `penalty_factor`

Occurrences: 2

Context: ...s_token_id = 0          penalty_start = 5         penalty_factor = 1.1          input_ids = ids_tensor((batch_size...

[View in documentation](test_logits_process.py_docs.md)

### `penalty_start`

Occurrences: 2

Context: ... batch_size = 4         eos_token_id = 0          penalty_start = 5         penalty_factor = 1.1          input_i...

[View in documentation](test_logits_process.py_docs.md)

### `positive_bias`

Occurrences: 2

Context: ...], device=torch_device, dtype=torch.long)         positive_bias = {(1,): 100.0, (4,): 100.0}         negative_bia...

[View in documentation](test_logits_process.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 2

Context: ...iform_logits(batch_size, vocab_size)          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1]...

[View in documentation](test_logits_process.py_docs.md)

### `prefix_constrained_logits_proc`

Occurrences: 4

Context: ...       return [[0, 1], [2, 3]][batch_id]          prefix_constrained_logits_proc = PrefixConstrainedLogitsProcessor(prefix_allowed...

[View in documentation](test_logits_process.py_docs.md)

### `processed_scores`

Occurrences: 51

Context: ...rper_smoother(input_ids, scores), dim=-1)         processed_scores = temp_dist_warper_smoother(input_ids, scores)   ...

[View in documentation](test_logits_process.py_docs.md)

### `prompt_ignore_length`

Occurrences: 2

Context: ...tsProcessor(             penalty=2.0,             prompt_ignore_length=input_ids.shape[-1],         )          processed...

[View in documentation](test_logits_process.py_docs.md)

### `prompt_length_to_skip`

Occurrences: 2

Context: ... = MinNewTokensLengthLogitsProcessor(             prompt_length_to_skip=input_ids.shape[-1], min_new_tokens=3, eos_token_...

[View in documentation](test_logits_process.py_docs.md)

### `ramp_logits`

Occurrences: 34

Context: ...e = 2          # create ramp distribution         ramp_logits = (             torch.arange(vocab_size, device=t...

[View in documentation](test_logits_process.py_docs.md)

### `rep_penalty_proc`

Occurrences: 14

Context: ...e)         scores[1, 5] = 4 / vocab_size          rep_penalty_proc = RepetitionPenaltyLogitsProcessor(penalty=2.0)  ...

[View in documentation](test_logits_process.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, torch_device  from ..test_modeling_common import...

[View in documentation](test_logits_process.py_docs.md)

### `sample_g_values`

Occurrences: 1

Context: ...),         )          g_values = logits_processor.sample_g_values(ngram_keys)         # g_values shape should be [b...

[View in documentation](test_logits_process.py_docs.md)

### `sampling_table_seed`

Occurrences: 4

Context: ...       "sampling_table_size": 2**16,             "sampling_table_seed": 0,             "context_history_size": 512,    ...

[View in documentation](test_logits_process.py_docs.md)

### `sampling_table_size`

Occurrences: 4

Context: ...=0, high=2**16, size=(num_layers,)),             "sampling_table_size": 2**16,             "sampling_table_seed": 0,   ...

[View in documentation](test_logits_process.py_docs.md)

### `scores_after_start`

Occurrences: 5

Context: ...et_uniform_logits(batch_size, vocab_size)         scores_after_start = length_decay_processor(input_ids, scores)      ...

[View in documentation](test_logits_process.py_docs.md)

### `scores_before_min_length`

Occurrences: 16

Context: ...et_uniform_logits(batch_size, vocab_size)         scores_before_min_length = min_dist_processor(input_ids, scores)         s...

[View in documentation](test_logits_process.py_docs.md)

### `scores_before_start`

Occurrences: 2

Context: ...et_uniform_logits(batch_size, vocab_size)         scores_before_start = length_decay_processor(input_ids, scores)      ...

[View in documentation](test_logits_process.py_docs.md)

### `scores_comp`

Occurrences: 4

Context: ...et_uniform_logits(batch_size, vocab_size)         scores_comp = scores.clone()          # instantiate all dist ...

[View in documentation](test_logits_process.py_docs.md)

### `scores_wo_bias`

Occurrences: 2

Context: ...y and tests         input_ids[:, -1] = 10         scores_wo_bias = scores[:, -1].clone()         out = watermark(i...

[View in documentation](test_logits_process.py_docs.md)

### `seeding_scheme`

Occurrences: 2

Context: ..., vocab_size)          # raise error if incorrect seeding_scheme is passed         with self.assertRaises(ValueErr...

[View in documentation](test_logits_process.py_docs.md)

### `sequence_bias`

Occurrences: 3

Context: ...bias.update({(1, 3, 1, 3, 1, 3): -100.0})         sequence_bias = {**positive_bias, **negative_bias}          # s...

[View in documentation](test_logits_process.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...cessor_list(self):         batch_size = 4         sequence_length = 10         vocab_size = 15         eos_token_id...

[View in documentation](test_logits_process.py_docs.md)

### `set_continuous_batching_context`

Occurrences: 1

Context: ...tsProcessor(penalty=2.0)         rep_penalty_proc.set_continuous_batching_context(logits_indices, cumulative_seqlens_q)          or...

[View in documentation](test_logits_process.py_docs.md)

### `temp_dist_warp`

Occurrences: 3

Context: ...ken_id=eos_token_id, device=torch_device)         temp_dist_warp = TemperatureLogitsWarper(temperature=0.5)       ...

[View in documentation](test_logits_process.py_docs.md)

### `temp_dist_warper_sharper`

Occurrences: 2

Context: ... = nn.functional.softmax(scores, dim=-1)          temp_dist_warper_sharper = TemperatureLogitsWarper(temperature=0.5)       ...

[View in documentation](test_logits_process.py_docs.md)

### `temp_dist_warper_smoother`

Occurrences: 3

Context: ... TemperatureLogitsWarper(temperature=0.5)         temp_dist_warper_smoother = TemperatureLogitsWarper(temperature=1.3)       ...

[View in documentation](test_logits_process.py_docs.md)

### `test_bias_dist_processor`

Occurrences: 1

Context: ..., filtered_scores, rtol=1e-3, atol=1e-3)      def test_bias_dist_processor(self):         vocab_size = 5         batch_size ...

[View in documentation](test_logits_process.py_docs.md)

### `test_classifier_free_guidance`

Occurrences: 1

Context: ...(torch.all(scores == normalized_scores))      def test_classifier_free_guidance(self):         class Namespace(dict):            ...

[View in documentation](test_logits_process.py_docs.md)

### `test_dia_channel_filter`

Occurrences: 1

Context: ...qual(out[0, 2].item(), res[0, 2].item())      def test_dia_channel_filter(self):         eos = 2         bsz, channels, voc...

[View in documentation](test_logits_process.py_docs.md)

### `test_dia_classifier_free_guidance`

Occurrences: 1

Context: ...     )         self.assertTrue(is_close)      def test_dia_classifier_free_guidance(self):         input_ids = torch.LongTensor([[0]]...

[View in documentation](test_logits_process.py_docs.md)

### `test_dia_delay_pattern`

Occurrences: 1

Context: ...lf.assertTrue((out[1, :, i] == 0).all())      def test_dia_delay_pattern(self):         def check_eos_logits(out, logits, ...

[View in documentation](test_logits_process.py_docs.md)

### `test_early_stop_processor`

Occurrences: 1

Context: ...lmostEqual(out[2].item(), res[2].item())      def test_early_stop_processor(self):         input_ids = None         eos_token...

[View in documentation](test_logits_process.py_docs.md)

### `test_early_stop_processor_multi_eos`

Occurrences: 1

Context: ...l_scores.tolist(), expected_scores_list)      def test_early_stop_processor_multi_eos(self):         input_ids = None         eos_token...

[View in documentation](test_logits_process.py_docs.md)

### `test_encoder_no_repeat_ngram_dist_processor`

Occurrences: 1

Context: ...h.all(scores == filtered_scores_3_gram))      def test_encoder_no_repeat_ngram_dist_processor(self):         vocab_size = 3         num_beams =...

[View in documentation](test_logits_process.py_docs.md)

### `test_encoder_repetition_penalty_dist_process`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_encoder_repetition_penalty_dist_process(self):         input_ids = torch.tensor([[0, 1], ...

[View in documentation](test_logits_process.py_docs.md)

### `test_epsilon_dist_warper`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [2, 2])      def test_epsilon_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_eta_dist_warper`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [3, 2])      def test_eta_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_exponential_decay_length_penalty`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_exponential_decay_length_penalty(self):         vocab_size = 20         batch_size...

[View in documentation](test_logits_process.py_docs.md)

### `test_forced_bos_token_logits_processor`

Occurrences: 1

Context: ...se(torch.all(scores == filtered_scores))      def test_forced_bos_token_logits_processor(self):         vocab_size = 20         batch_size...

[View in documentation](test_logits_process.py_docs.md)

### `test_forced_eos_token_logits_processor`

Occurrences: 1

Context: ...lse(torch.isinf(processed_scores).any())      def test_forced_eos_token_logits_processor(self):         vocab_size = 20         batch_size...

[View in documentation](test_logits_process.py_docs.md)

### `test_min_length_dist_processor`

Occurrences: 1

Context: ...ch.float) / length         return scores      def test_min_length_dist_processor(self):         vocab_size = 20         batch_size...

[View in documentation](test_logits_process.py_docs.md)

### `test_min_p_dist_warper`

Occurrences: 1

Context: ...assert not torch.all(out_again == dist3)      def test_min_p_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._utils import require_torch, torch_device  from ..test_modeling_common import ids_tensor   if is_torch_available():     ...

[View in documentation](test_logits_process.py_docs.md)

### `test_new_min_length_dist_processor`

Occurrences: 1

Context: ...@parameterized.expand([(0,), ([0, 18],)])     def test_new_min_length_dist_processor(self, eos_token_id: int | list[int]):         voc...

[View in documentation](test_logits_process.py_docs.md)

### `test_no_bad_words_dist_processor`

Occurrences: 1

Context: ...True], [False, False, False]],         )      def test_no_bad_words_dist_processor(self):         vocab_size = 5         batch_size ...

[View in documentation](test_logits_process.py_docs.md)

### `test_no_repeat_ngram_dist_processor`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [2, 2])      def test_no_repeat_ngram_dist_processor(self):         vocab_size = 3         batch_size ...

[View in documentation](test_logits_process.py_docs.md)

### `test_normalization`

Occurrences: 1

Context: ...torch.all(scores == scores_after_start))      def test_normalization(self):         input_ids = None          scores =...

[View in documentation](test_logits_process.py_docs.md)

### `test_prefix_constrained_logits_processor`

Occurrences: 1

Context: ...t_ids.tolist(), input_ids_comp.tolist())      def test_prefix_constrained_logits_processor(self):         vocab_size = 5         batch_size ...

[View in documentation](test_logits_process.py_docs.md)

### `test_processor_list`

Occurrences: 1

Context: ...se(torch.all(scores == filtered_scores))      def test_processor_list(self):         batch_size = 4         sequence_le...

[View in documentation](test_logits_process.py_docs.md)

### `test_remove_nan_inf_logits_processor`

Occurrences: 1

Context: ...lse(torch.isinf(processed_scores).any())      def test_remove_nan_inf_logits_processor(self):         scores = torch.tensor(            ...

[View in documentation](test_logits_process.py_docs.md)

### `test_repetition_penalty_continuous_batching`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_repetition_penalty_continuous_batching(self):         vocab_size = 10          input_ids...

[View in documentation](test_logits_process.py_docs.md)

### `test_repetition_penalty_dist_process`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_repetition_penalty_dist_process(self):         input_ids = torch.tensor([[0, 1], ...

[View in documentation](test_logits_process.py_docs.md)

### `test_repetition_penalty_dist_process_exclusion_no_new_input_ids`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_repetition_penalty_dist_process_exclusion_no_new_input_ids(self):         input_ids = torch.tensor([[0, 1], ...

[View in documentation](test_logits_process.py_docs.md)

### `test_repetition_penalty_dist_process_exclusion_with_new_input_ids`

Occurrences: 1

Context: ...e(torch.all(scores == processed_scores))      def test_repetition_penalty_dist_process_exclusion_with_new_input_ids(self):         orig_input_ids = torch.tensor([[0,...

[View in documentation](test_logits_process.py_docs.md)

### `test_synthidtext_watermark_processor_bias_test`

Occurrences: 1

Context: ..., (100, 5, 1, 0.01), (100, 10, 2, 0.02)])     def test_synthidtext_watermark_processor_bias_test(self, vocab_size, ngram_len, num_layers, atol):  ...

[View in documentation](test_logits_process.py_docs.md)

### `test_synthidtext_watermark_processor_bias_uniformity_across_vocab`

Occurrences: 1

Context: ...eterized.expand([(10000, 3), (1000, 20)])     def test_synthidtext_watermark_processor_bias_uniformity_across_vocab(self, vocab_size, num_layers):         """Test Sy...

[View in documentation](test_logits_process.py_docs.md)

### `test_synthidtext_watermark_processor_distributional_convergence`

Occurrences: 1

Context: ...niform"), (2, "random"), (10, "random")])     def test_synthidtext_watermark_processor_distributional_convergence(self, vocab_size, logits_type):         """Check ...

[View in documentation](test_logits_process.py_docs.md)

### `test_synthidtext_watermarking_processor_bias_uniformity`

Occurrences: 1

Context: ...ed.expand([(5, 3, 10000), (10, 5, 1000)])     def test_synthidtext_watermarking_processor_bias_uniformity(self, ngram_len, num_layers, vocab_size):        ...

[View in documentation](test_logits_process.py_docs.md)

### `test_temperature_dist_warper`

Occurrences: 1

Context: ...h.isinf(scores_before_min_length).any())      def test_temperature_dist_warper(self):         input_ids = None         length = ...

[View in documentation](test_logits_process.py_docs.md)

### `test_top_h_dist_warper`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [3, 2])      def test_top_h_dist_warper(self):         """         We construct small dis...

[View in documentation](test_logits_process.py_docs.md)

### `test_top_k_dist_warper`

Occurrences: 1

Context: ...ll(original_scores == processed_scores))      def test_top_k_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_top_p_dist_warper`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [2, 2])      def test_top_p_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_typical_dist_warper`

Occurrences: 1

Context: ...orch.long).sum(dim=-1).tolist(), [2, 2])      def test_typical_dist_warper(self):         input_ids = None         vocab_siz...

[View in documentation](test_logits_process.py_docs.md)

### `test_watermarking_processor`

Occurrences: 1

Context: ...l_scores.tolist(), expected_scores_list)      def test_watermarking_processor(self):         batch_size = 3         vocab_size ...

[View in documentation](test_logits_process.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch, torch_device  from ..test_m...

[View in documentation](test_logits_process.py_docs.md)

### `top_h`

Occurrences: 5

Context: ...)         )         top_h_warp = TopHLogitsWarper(top_h=0.3)         filtered_logits = top_h_warp(input_i...

[View in documentation](test_logits_process.py_docs.md)

### `top_h_warp`

Occurrences: 10

Context: ...type=torch.float,             )         )         top_h_warp = TopHLogitsWarper(top_h=0.3)         filtered_lo...

[View in documentation](test_logits_process.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...       top_k_warp_safety_check = TopKLogitsWarper(top_k=1, filter_value=0.0, min_tokens_to_keep=3)       ...

[View in documentation](test_logits_process.py_docs.md)

### `top_k_warp`

Occurrences: 5

Context: ...gits[1:, : vocab_size // 2] + vocab_size          top_k_warp = TopKLogitsWarper(3)          scores = top_k_war...

[View in documentation](test_logits_process.py_docs.md)

### `top_k_warp_safety_check`

Occurrences: 3

Context: ...its(batch_size=batch_size, length=length)         top_k_warp_safety_check = TopKLogitsWarper(top_k=1, filter_value=0.0, min...

[View in documentation](test_logits_process.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...filtered to keep min num values so that sum is >= top_p         # exp (-inf) => 0         EXPECTED_FILTER...

[View in documentation](test_logits_process.py_docs.md)

### `top_p_warp`

Occurrences: 8

Context: ...rch_device, dtype=torch.float)         )          top_p_warp = TopPLogitsWarper(0.8)         filtered_dist = t...

[View in documentation](test_logits_process.py_docs.md)

### `torch`

Occurrences: 240

Context: ... ids_tensor   if is_torch_available():     import torch     from torch import nn      from transformers.g...

[View in documentation](test_logits_process.py_docs.md)

### `torch_device`

Occurrences: 74

Context: ... transformers.testing_utils import require_torch, torch_device  from ..test_modeling_common import ids_tensor   ...

[View in documentation](test_logits_process.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... np from parameterized import parameterized  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_logits_process.py_docs.md)

### `transformers.generation`

Occurrences: 2

Context: ...  import torch     from torch import nn      from transformers.generation import (         EncoderNoRepeatNGramLogitsProces...

[View in documentation](test_logits_process.py_docs.md)

### `transformers.generation.logits_process`

Occurrences: 1

Context: ...         WatermarkLogitsProcessor,     )     from transformers.generation.logits_process import (         BarkEosPrioritizerLogitsProcesso...

[View in documentation](test_logits_process.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch, torch_device  from ..test_m...

[View in documentation](test_logits_process.py_docs.md)

### `typical_warp`

Occurrences: 5

Context: ...rch_device, dtype=torch.float)         )          typical_warp = TypicalLogitsWarper(0.5)         filtered_dist ...

[View in documentation](test_logits_process.py_docs.md)

### `typical_warp_safety_check`

Occurrences: 2

Context: ...its(batch_size=batch_size, length=length)         typical_warp_safety_check = TypicalLogitsWarper(mass=0.5, filter_value=0.0,...

[View in documentation](test_logits_process.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  import numpy as np from parameterized import par...

[View in documentation](test_logits_process.py_docs.md)

### `updated_scores`

Occurrences: 4

Context: ...essor(ngrams[:, :idx], fixed_logits)              updated_scores = logits_processor(ngrams, fixed_logits)         ...

[View in documentation](test_logits_process.py_docs.md)

### `updated_softmaxes`

Occurrences: 5

Context: ...atch_size = 1500         num_keys = 1000          updated_softmaxes = 0         np.random.seed(0)         torch.manua...

[View in documentation](test_logits_process.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...       def dummy_model(input_ids, attention_mask, use_cache=True, past_key_values=None):             out = Na...

[View in documentation](test_logits_process.py_docs.md)

### `vocab_size`

Occurrences: 133

Context: ...def test_min_length_dist_processor(self):         vocab_size = 20         batch_size = 4         eos_token_id ...

[View in documentation](test_logits_process.py_docs.md)

### `warped_prob_sharp`

Occurrences: 4

Context: ...TemperatureLogitsWarper(temperature=1.3)          warped_prob_sharp = nn.functional.softmax(temp_dist_warper_sharper(...

[View in documentation](test_logits_process.py_docs.md)

### `warped_prob_smooth`

Occurrences: 4

Context: ...arper_sharper(input_ids, scores), dim=-1)         warped_prob_smooth = nn.functional.softmax(temp_dist_warper_smoother...

[View in documentation](test_logits_process.py_docs.md)

### `watermarking_config`

Occurrences: 9

Context: ....manual_seed(0)         np.random.seed(0)         watermarking_config = {             "ngram_len": ngram_len,          ...

[View in documentation](test_logits_process.py_docs.md)

