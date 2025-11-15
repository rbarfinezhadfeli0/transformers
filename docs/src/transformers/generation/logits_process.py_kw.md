# Keywords: logits_process.py

**File**: `src/transformers/generation/logits_process.py`
**Keywords extracted**: 435

---

## Keyword Index

### `AlternatingCodebooksLogitsProcessor`

Occurrences: 1

Context: ...nce_scale         return scores_processed   class AlternatingCodebooksLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 46

Context: ...:      ```python     >>> from transformers import AutoModelForCausalLM, AutoTokenizer      >>> tokenizer = AutoTokenizer...

[View in documentation](logits_process.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...:      ```python     >>> from transformers import AutoProcessor, WhisperForConditionalGeneration     >>> from dat...

[View in documentation](logits_process.py_docs.md)

### `AutoTokenizer`

Occurrences: 51

Context: ...>> from transformers import AutoModelForCausalLM, AutoTokenizer      >>> tokenizer = AutoTokenizer.from_pretraine...

[View in documentation](logits_process.py_docs.md)

### `BarkEosPrioritizerLogitsProcessor`

Occurrences: 1

Context: ...al_logits         return scores_processed   class BarkEosPrioritizerLogitsProcessor(LogitsProcessor):     r"""This processor ensures ...

[View in documentation](logits_process.py_docs.md)

### `Bernoulli`

Occurrences: 1

Context: ...Tensor:         """         Samples g values from Bernoulli distribution.          It is not possible to pass...

[View in documentation](logits_process.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...t inspect import math from collections.abc import Callable, Iterable from typing import TYPE_CHECKING, Optio...

[View in documentation](logits_process.py_docs.md)

### `ClassifierFreeGuidanceLogitsProcessor`

Occurrences: 2

Context: ...f.no_speech_token]          return scores   class ClassifierFreeGuidanceLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...pyright 2024 The HuggingFace Inc. team and Google DeepMind. # # Licensed under the Apache License, Version 2...

[View in documentation](logits_process.py_docs.md)

### `DiaClassifierFreeGuidanceLogitsProcessor`

Occurrences: 1

Context: ...- coinflip_prob) * (1 - (1 / vocab_size))   class DiaClassifierFreeGuidanceLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `DiaEOSChannelFilterLogitsProcessor`

Occurrences: 1

Context: ...("inf"))          return scores_processed   class DiaEOSChannelFilterLogitsProcessor(LogitsProcessor):     r"""Specialized processor t...

[View in documentation](logits_process.py_docs.md)

### `DiaEOSDelayPatternLogitsProcessor`

Occurrences: 1

Context: ...st, -float("inf"))          return scores   class DiaEOSDelayPatternLogitsProcessor(LogitsProcessor):     r"""Special logits processo...

[View in documentation](logits_process.py_docs.md)

### `EncoderNoRepeatNGramLogitsProcessor`

Occurrences: 1

Context: ...t("inf")          return scores_processed   class EncoderNoRepeatNGramLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `EncoderRepetitionPenaltyLogitsProcessor`

Occurrences: 1

Context: ...s, score)         return scores_processed   class EncoderRepetitionPenaltyLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `English`

Occurrences: 1

Context: ...all")      >>> inputs = tokenizer("Translate from English to German: I love cats.", return_tensors="pt")   ...

[View in documentation](logits_process.py_docs.md)

### `EosTokenCriteria`

Occurrences: 1

Context: ...Subsequent padding tokens are     handled by the `EosTokenCriteria` when an EOS has been detected.      <Tip warning...

[View in documentation](logits_process.py_docs.md)

### `EpsilonLogitsWarper`

Occurrences: 1

Context: ...er_value)         return scores_processed   class EpsilonLogitsWarper(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `EtaLogitsWarper`

Occurrences: 1

Context: ...er_value)         return scores_processed   class EtaLogitsWarper(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `ExponentialDecayLengthPenalty`

Occurrences: 1

Context: ...ocessed)          return scores_processed   class ExponentialDecayLengthPenalty(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `FloatTensor`

Occurrences: 87

Context: ...s?](../glossary#input-ids)         scores (`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):    ...

[View in documentation](logits_process.py_docs.md)

### `ForcedBOSTokenLogitsProcessor`

Occurrences: 1

Context: ...       )          return scores_processed   class ForcedBOSTokenLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `ForcedEOSTokenLogitsProcessor`

Occurrences: 1

Context: ...n_id] = 0         return scores_processed   class ForcedEOSTokenLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `GenerateConfig`

Occurrences: 1

Context: ...information.      Args:         generate_config (`GenerateConfig`):             The generate config used to genera...

[View in documentation](logits_process.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...     from ..generation.configuration_utils import GenerationConfig  logger = get_logger(__name__)   LOGITS_PROCESSOR...

[View in documentation](logits_process.py_docs.md)

### `HammingDiversityLogitsProcessor`

Occurrences: 3

Context: ...es + mask         return scores_processed   class HammingDiversityLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team and Google DeepMind. # # Licensed under...

[View in documentation](logits_process.py_docs.md)

### `InfNanRemoveLogitsProcessor`

Occurrences: 1

Context: ...n_id] = 0         return scores_processed   class InfNanRemoveLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `LogitNormalization`

Occurrences: 1

Context: ...penalties         return scores_processed   class LogitNormalization(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `LogitsProcessor`

Occurrences: 67

Context: ...)`: The processed prediction scores.  """   class LogitsProcessor:     """Abstract base class for all logit process...

[View in documentation](logits_process.py_docs.md)

### `LogitsProcessorList`

Occurrences: 1

Context: ...ting this class can be called."         )   class LogitsProcessorList(list):     """     This class can be used to crea...

[View in documentation](logits_process.py_docs.md)

### `LongTensor`

Occurrences: 81

Context: ...STRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](logits_process.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 2

Context: ...input_ids, scores)          return scores   class MinLengthLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `MinNewTokensLengthLogitsProcessor`

Occurrences: 1

Context: ..., scores)         return scores_processed   class MinNewTokensLengthLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `MinPLogitsWarper`

Occurrences: 1

Context: ...ter_value         return scores_processed   class MinPLogitsWarper(LogitsProcessor):     """     [`LogitsProcessor`]...

[View in documentation](logits_process.py_docs.md)

### `MusicGen`

Occurrences: 1

Context: ...its processor is exclusively compatible with     [MusicGen](https://huggingface.co/docs/transformers/main/en...

[View in documentation](logits_process.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 2

Context: ...n     >>> from transformers import AutoProcessor, MusicgenForConditionalGeneration      >>> processor = AutoProcessor.from_pretraine...

[View in documentation](logits_process.py_docs.md)

### `Neural`

Occurrences: 1

Context: ... Beam     Search: Decoding Diverse Solutions from Neural Sequence Models](https://huggingface.co/papers/16...

[View in documentation](logits_process.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 1

Context: ... sublist[1] for sublist in temp_sequence}   class NoBadWordsLogitsProcessor(SequenceBiasLogitsProcessor):     """     [`Logit...

[View in documentation](logits_process.py_docs.md)

### `NoRepeatNGramLogitsProcessor`

Occurrences: 2

Context: ...num_hypos)     ]     return banned_tokens   class NoRepeatNGramLogitsProcessor(LogitsProcessor):     r"""     N-grams are groups...

[View in documentation](logits_process.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ....FloatTensor) -> torch.FloatTensor:         raise NotImplementedError(             f"{self.__class__} is an abstract cl...

[View in documentation](logits_process.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...hat this logits processor is only effective for [`PreTrainedModel.group_beam_search`]. See [Diverse Beam     Search...

[View in documentation](logits_process.py_docs.md)

### `PrefixConstrainedLogitsProcessor`

Occurrences: 1

Context: ...s, but is {bad_words_ids}."             )   class PrefixConstrainedLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `RepetitionPenaltyLogitsProcessor`

Occurrences: 4

Context: ...mperature         return scores_processed   class RepetitionPenaltyLogitsProcessor(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `SequenceBiasLogitsProcessor`

Occurrences: 2

Context: ...t("inf")          return scores_processed   class SequenceBiasLogitsProcessor(LogitsProcessor):     """     [`LogitsProcessor`]...

[View in documentation](logits_process.py_docs.md)

### `SuppressTokensAtBeginLogitsProcessor`

Occurrences: 2

Context: ...x(dim=-1)         return scores_processed   class SuppressTokensAtBeginLogitsProcessor(LogitsProcessor):     r"""     [`SuppressTokensAt...

[View in documentation](logits_process.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 1

Context: ... scores)          return scores_processed   class SuppressTokensLogitsProcessor(LogitsProcessor):     r"""     This processor can...

[View in documentation](logits_process.py_docs.md)

### `SynthIDTextWatermarkLogitsProcessor`

Occurrences: 1

Context: ...ice,         )         self.num_calls = 0   class SynthIDTextWatermarkLogitsProcessor(LogitsProcessor):     r"""     Logits processor t...

[View in documentation](logits_process.py_docs.md)

### `SynthIDTextWatermarkState`

Occurrences: 3

Context: ...elf.bias          return scores_processed   class SynthIDTextWatermarkState:     """SynthID watermarking state."""      def _...

[View in documentation](logits_process.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ....abc import Callable, Iterable from typing import TYPE_CHECKING, Optional, Union  import numpy as np import torch...

[View in documentation](logits_process.py_docs.md)

### `TemperatureLogitsWarper`

Occurrences: 4

Context: ... scores)          return scores_processed   class TemperatureLogitsWarper(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `TopHLogitsWarper`

Occurrences: 1

Context: ...er_value)         return scores_processed   class TopHLogitsWarper(LogitsProcessor):     """     [`LogitsProcessor`]...

[View in documentation](logits_process.py_docs.md)

### `TopKLogitsWarper`

Occurrences: 4

Context: ...used together with [`TopPLogitsWarper`] and     [`TopKLogitsWarper`].      <Tip>      Make sure that `do_sample=True...

[View in documentation](logits_process.py_docs.md)

### `TopPLogitsWarper`

Occurrences: 4

Context: ... the predicted tokens. Often used together with [`TopPLogitsWarper`] and     [`TopKLogitsWarper`].      <Tip>      M...

[View in documentation](logits_process.py_docs.md)

### `TypicalLogitsWarper`

Occurrences: 1

Context: ...er_value)         return scores_processed   class TypicalLogitsWarper(LogitsProcessor):     r"""     [`LogitsProcessor`...

[View in documentation](logits_process.py_docs.md)

### `UnbatchedClassifierFreeGuidanceLogitsProcessor`

Occurrences: 1

Context: ...t("inf")          return scores_processed   class UnbatchedClassifierFreeGuidanceLogitsProcessor(LogitsProcessor):     r"""     Logits processor f...

[View in documentation](logits_process.py_docs.md)

### `ValueError`

Occurrences: 54

Context: ...tion_args.keys())[2:]):                     raise ValueError(                         f"Make sure that all the...

[View in documentation](logits_process.py_docs.md)

### `WatermarkDetector`

Occurrences: 5

Context: ... by this `LogitsProcessor` can be detected using `WatermarkDetector`. See [`~WatermarkDetector.__call__`] for details...

[View in documentation](logits_process.py_docs.md)

### `WatermarkLogitsProcessor`

Occurrences: 1

Context: ... scores)          return scores_processed   class WatermarkLogitsProcessor(LogitsProcessor):     r"""     Logits processor f...

[View in documentation](logits_process.py_docs.md)

### `WatermarkingConfig`

Occurrences: 2

Context: ...rmers import AutoTokenizer, AutoModelForCausalLM, WatermarkingConfig      >>> model = AutoModelForCausalLM.from_pretra...

[View in documentation](logits_process.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 6

Context: ...n     >>> from transformers import AutoProcessor, WhisperForConditionalGeneration     >>> from datasets import load_dataset      >>...

[View in documentation](logits_process.py_docs.md)

### `WhisperNoSpeechDetection`

Occurrences: 1

Context: ...t("inf")          return scores_processed   class WhisperNoSpeechDetection(LogitsProcessor):     """     This processor can ...

[View in documentation](logits_process.py_docs.md)

### `WhisperTimeStampLogitsProcessor`

Occurrences: 2

Context: ...oat("inf"), scores)         return scores   class WhisperTimeStampLogitsProcessor(LogitsProcessor):     r"""      [`LogitsProcessor...

[View in documentation](logits_process.py_docs.md)

### `__call__`

Occurrences: 40

Context: ...trings(LOGITS_PROCESSOR_INPUTS_DOCSTRING)     def __call__(self, input_ids: torch.LongTensor, scores: torch....

[View in documentation](logits_process.py_docs.md)

### `__init__`

Occurrences: 37

Context: ... hundred and ninety-four     ```     """      def __init__(self, min_length: int, eos_token_id: Union[int, l...

[View in documentation](logits_process.py_docs.md)

### `_calc_banned_ngram_tokens`

Occurrences: 2

Context: ...    return banned_ngrams.get(ngram_idx, [])   def _calc_banned_ngram_tokens(     ngram_size: int, prev_input_ids: torch.Tenso...

[View in documentation](logits_process.py_docs.md)

### `_check_input_ids_shape`

Occurrences: 5

Context: ...h.FloatTensor) -> torch.FloatTensor:         self._check_input_ids_shape(input_ids)         batch_size, vocab_size = score...

[View in documentation](logits_process.py_docs.md)

### `_compute_keys`

Occurrences: 2

Context: ... ngram_keys, hash_result_with_just_context = self._compute_keys(self.state.context, all_indices)         # ngram_...

[View in documentation](logits_process.py_docs.md)

### `_convert_list_arguments_into_dict`

Occurrences: 2

Context: ...s         self._validate_arguments()         self._convert_list_arguments_into_dict()          # Bias variables that will be populate...

[View in documentation](logits_process.py_docs.md)

### `_get_generated_ngrams`

Occurrences: 3

Context: ...) + [ngram[-1]]     return generated_ngrams   def _get_generated_ngrams(banned_ngrams, prev_input_ids, ngram_size, cur_le...

[View in documentation](logits_process.py_docs.md)

### `_get_greenlist_ids`

Occurrences: 3

Context: ...self.rng.manual_seed(seed % (2**64 - 1))      def _get_greenlist_ids(self, input_seq: torch.LongTensor) -> torch.LongT...

[View in documentation](logits_process.py_docs.md)

### `_get_ngrams`

Occurrences: 3

Context: ...lter_value)         return scores_processed   def _get_ngrams(ngram_size: int, prev_input_ids: torch.Tensor, nu...

[View in documentation](logits_process.py_docs.md)

### `_init_state`

Occurrences: 3

Context: ...lls         self.debug_mode = debug_mode      def _init_state(self, batch_size: int):         """Initializes th...

[View in documentation](logits_process.py_docs.md)

### `_prepare_bias_variables`

Occurrences: 2

Context: ...ot self.prepared_bias_variables:             self._prepare_bias_variables(scores)          # 2 - prepares an empty bias to ...

[View in documentation](logits_process.py_docs.md)

### `_score_rejection_sampling`

Occurrences: 2

Context: ...nlist_size]         return greenlist_ids      def _score_rejection_sampling(self, input_seq: torch.LongTensor, scores: torch....

[View in documentation](logits_process.py_docs.md)

### `_validate_arguments`

Occurrences: 4

Context: ...  self.sequence_bias = sequence_bias         self._validate_arguments()         self._convert_list_arguments_into_dict(...

[View in documentation](logits_process.py_docs.md)

### `accumulate_hash`

Occurrences: 7

Context: ...       return updated_watermarked_scores      def accumulate_hash(         self,         current_hash: torch.LongTe...

[View in documentation](logits_process.py_docs.md)

### `active_batches`

Occurrences: 7

Context: ...     # Update during first iteration         self.active_batches = None         self.delay_pattern = torch.tensor(...

[View in documentation](logits_process.py_docs.md)

### `add_prefix_space`

Occurrences: 3

Context: ...pear in the generated text, make sure to set     `add_prefix_space=True` when initializing the tokenizer, and use `t...

[View in documentation](logits_process.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...okens(word):     ...     return tokenizer([word], add_special_tokens=False).input_ids[0]      >>> # IMPORTANT: Remembe...

[View in documentation](logits_process.py_docs.md)

### `add_start_docstrings`

Occurrences: 32

Context: ...tils import isin_mps_friendly from ..utils import add_start_docstrings from ..utils.logging import get_logger   # TODO (...

[View in documentation](logits_process.py_docs.md)

### `all_eos_equated`

Occurrences: 2

Context: ...hape(input_ids)         noneos_masks = []         all_eos_equated = input_ids == eos_token_id         for eos_equat...

[View in documentation](logits_process.py_docs.md)

### `all_indices`

Occurrences: 2

Context: ...compute watermarking on the dense logits.         all_indices = torch.stack([torch.arange(vocab_size, device=se...

[View in documentation](logits_process.py_docs.md)

### `all_token_bias_pairs_are_valid`

Occurrences: 2

Context: ...   f"{sequence_bias}."             )          def all_token_bias_pairs_are_valid(sequence):             return (                 i...

[View in documentation](logits_process.py_docs.md)

### `are_repeated_contexts`

Occurrences: 5

Context: ...     _, num_contexts, _ = contexts.shape          are_repeated_contexts = []         for i in range(num_contexts):       ...

[View in documentation](logits_process.py_docs.md)

### `arg_name`

Occurrences: 3

Context: ...,         device: str = "cpu",     ):         for arg_name, arg_value in [             ("prompt_length_to_sk...

[View in documentation](logits_process.py_docs.md)

### `arg_value`

Occurrences: 4

Context: ...device: str = "cpu",     ):         for arg_name, arg_value in [             ("prompt_length_to_skip", prompt...

[View in documentation](logits_process.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...dx_bsz, idx_channel = forced_eos_channels.nonzero(as_tuple=True)          # Force eos if delay is kicking in...

[View in documentation](logits_process.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...     "input_ids": unconditional_ids,             "attention_mask": unconditional_attention_mask,             "use_...

[View in documentation](logits_process.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...   ...     return_tensors="pt",     ... )     >>> audio_values = model.generate(**inputs, do_sample=True, guidan...

[View in documentation](logits_process.py_docs.md)

### `b_idx`

Occurrences: 4

Context: ...    scores_processed = scores.clone()         for b_idx, input_seq in enumerate(input_ids):             i...

[View in documentation](logits_process.py_docs.md)

### `bad_token_seq`

Occurrences: 2

Context: ...d_words_ids = list(                 filter(lambda bad_token_seq: all(bad_token_seq != [i] for i in eos_token_id_l...

[View in documentation](logits_process.py_docs.md)

### `bad_word_ids`

Occurrences: 6

Context: ...t[int], torch.Tensor]] = None     ):         self.bad_word_ids = bad_words_ids         self._validate_arguments(...

[View in documentation](logits_process.py_docs.md)

### `bad_words`

Occurrences: 1

Context: ...en initializing the tokenizer, and use `tokenizer(bad_words,     add_special_tokens=False).input_ids`. The `a...

[View in documentation](logits_process.py_docs.md)

### `bad_words_ids`

Occurrences: 21

Context: ...i/pre-tokenizers).      </Tip>      Args:         bad_words_ids (`list[list[int]]`):             List of list of ...

[View in documentation](logits_process.py_docs.md)

### `banned_batch_tokens`

Occurrences: 4

Context: ...        scores_processed = scores.clone()         banned_batch_tokens = _calc_banned_ngram_tokens(self.ngram_size, inpu...

[View in documentation](logits_process.py_docs.md)

### `banned_ngrams`

Occurrences: 3

Context: ...turn generated_ngrams   def _get_generated_ngrams(banned_ngrams, prev_input_ids, ngram_size, cur_len):     """   ...

[View in documentation](logits_process.py_docs.md)

### `banned_tokens`

Occurrences: 6

Context: ...ngrams(ngram_size, prev_input_ids, num_hypos)     banned_tokens = [         _get_generated_ngrams(generated_ngram...

[View in documentation](logits_process.py_docs.md)

### `batch_decode`

Occurrences: 53

Context: ... model.generate(**inputs)     >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])     A numb...

[View in documentation](logits_process.py_docs.md)

### `batch_id`

Occurrences: 9

Context: ...         arguments `inputs_ids` and the batch ID `batch_id`. It has to return a list with the allowed tokens...

[View in documentation](logits_process.py_docs.md)

### `batch_idx`

Occurrences: 5

Context: ...    scores_processed = scores.clone()         for batch_idx in range(batch_size):             # predicted tok...

[View in documentation](logits_process.py_docs.md)

### `batch_size`

Occurrences: 77

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input...

[View in documentation](logits_process.py_docs.md)

### `beam_group_idx`

Occurrences: 3

Context: ...        current_tokens: torch.LongTensor,         beam_group_idx: int,     ) -> torch.FloatTensor:         r"""   ...

[View in documentation](logits_process.py_docs.md)

### `beam_groups`

Occurrences: 1

Context: ...roups > num_beams:             raise ValueError("`beam_groups` has to be smaller or equal to `num_beams`.")    ...

[View in documentation](logits_process.py_docs.md)

### `beam_id`

Occurrences: 3

Context: ...or batch_id in range(batch_size):             for beam_id in range(self._num_beams):                 sent =...

[View in documentation](logits_process.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...    """Copied from fairseq for no_repeat_ngram in beam_search"""     if cur_len + 1 < ngram_size:         # ret...

[View in documentation](logits_process.py_docs.md)

### `begin_index`

Occurrences: 30

Context: ... `generate` function starts     generating using `begin_index` tokens. This should ensure that the tokens defin...

[View in documentation](logits_process.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 8

Context: ...s. This should ensure that the tokens defined by `begin_suppress_tokens` are     not generated at the beginning. Original...

[View in documentation](logits_process.py_docs.md)

### `biased_ids`

Occurrences: 6

Context: ...mp"), -10.0],]  # will fail to apply bias     >>> biased_ids = model.generate(     ...     inputs["input_ids"]...

[View in documentation](logits_process.py_docs.md)

### `biasing`

Occurrences: 3

Context: ...an complete it. Consequently, to take the most of biasing sequences with more than     one token, consider ...

[View in documentation](logits_process.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...th encoder-decoder     models.      Args:         bos_token_id (`int`):             The id of the token to force...

[View in documentation](logits_process.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...   def set_inputs(self, inputs):         # build `cache_position` on the fly         seq_length = inputs["input_id...

[View in documentation](logits_process.py_docs.md)

### `channel_generated_eos`

Occurrences: 2

Context: ...ck if eos has been generated in any batch         channel_generated_eos = torch.argmax(scores, dim=-1)[:, 0] == self.eos_...

[View in documentation](logits_process.py_docs.md)

### `codebook_size`

Occurrences: 6

Context: ...ns associated to the semantic vocabulary.         codebook_size (`int`):             Number of tokens associated ...

[View in documentation](logits_process.py_docs.md)

### `coinflip_prob`

Occurrences: 5

Context: ... def expected_mean_g_value(self, vocab_size: int, coinflip_prob: float = 0.5) -> float:         """         Compu...

[View in documentation](logits_process.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License.  import inspect import math from collections.abc import Callable, Iterable from typing import TYPE...

[View in documentation](logits_process.py_docs.md)

### `compute_context_repetition_mask`

Occurrences: 1

Context: ... return self.sample_g_values(ngram_keys)      def compute_context_repetition_mask(self, input_ids: torch.LongTensor) -> torch.LongT...

[View in documentation](logits_process.py_docs.md)

### `compute_eos_token_mask`

Occurrences: 1

Context: ...torch.logical_not(are_repeated_contexts)      def compute_eos_token_mask(self, input_ids: torch.LongTensor, eos_token_id: ...

[View in documentation](logits_process.py_docs.md)

### `compute_g_values`

Occurrences: 1

Context: ..., input_len), but is {input_ids.shape}")      def compute_g_values(self, input_ids: torch.LongTensor) -> torch.LongT...

[View in documentation](logits_process.py_docs.md)

### `compute_hash`

Occurrences: 1

Context: ...    # So we can vmap over the depth dimension for compute_hash         keys = self.keys[None, None, :, None]    ...

[View in documentation](logits_process.py_docs.md)

### `compute_ngram_keys`

Occurrences: 2

Context: ..., increment)         return current_hash      def compute_ngram_keys(self, ngrams: torch.LongTensor) -> torch.LongTens...

[View in documentation](logits_process.py_docs.md)

### `cond_logits`

Occurrences: 7

Context: ...      unguided_bsz = scores.shape[0] // 2         cond_logits, uncond_logits = scores.split(unguided_bsz, dim=0...

[View in documentation](logits_process.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ar import if TYPE_CHECKING:     from ..generation.configuration_utils import GenerationConfig  logger = get_logger(__na...

[View in documentation](logits_process.py_docs.md)

### `consideration`

Occurrences: 1

Context: ...e infinity which eliminates those tokens     from consideration when further processing the scores. Note that, fo...

[View in documentation](logits_process.py_docs.md)

### `context_hash`

Occurrences: 3

Context: ...device=self.device, dtype=torch.long)             context_hash = self.accumulate_hash(hash_result, context)[:, N...

[View in documentation](logits_process.py_docs.md)

### `context_history`

Occurrences: 7

Context: ...            device=device,         )         self.context_history = torch.zeros(             (batch_size, context_h...

[View in documentation](logits_process.py_docs.md)

### `context_history_size`

Occurrences: 11

Context: ... batch_size: int,         ngram_len: int,         context_history_size: int,         device: torch.device,     ):       ...

[View in documentation](logits_process.py_docs.md)

### `context_width`

Occurrences: 8

Context: ...xt length makes watermarking more robust.         context_width (`int`, *optional*, defaults to 1):             T...

[View in documentation](logits_process.py_docs.md)

### `cu_seq_lens`

Occurrences: 3

Context: ...ke(last_scores, dtype=torch.bool)                 cu_seq_lens = self.cu_seq_lens_q                 lengths = cu...

[View in documentation](logits_process.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 6

Context: ...h         self.logits_indices = None         self.cu_seq_lens_q = None      def set_continuous_batching_context(s...

[View in documentation](logits_process.py_docs.md)

### `cumulative_entropy`

Occurrences: 2

Context: ...       entropy_terms = -probs * log_probs         cumulative_entropy = torch.cumsum(entropy_terms, dim=-1)          # ...

[View in documentation](logits_process.py_docs.md)

### `cumulative_probs`

Occurrences: 4

Context: ...es = torch.sort(scores, descending=False)         cumulative_probs = sorted_logits.softmax(dim=-1).cumsum(dim=-1)   ...

[View in documentation](logits_process.py_docs.md)

### `cur_len`

Occurrences: 18

Context: ...ngrams(banned_ngrams, prev_input_ids, ngram_size, cur_len):     """     Determines the banned tokens for th...

[View in documentation](logits_process.py_docs.md)

### `curr_len`

Occurrences: 2

Context: ... torch.FloatTensor) -> torch.FloatTensor:         curr_len = input_ids.shape[-1]          # even -> first co...

[View in documentation](logits_process.py_docs.md)

### `current_hash`

Occurrences: 10

Context: ...s      def accumulate_hash(         self,         current_hash: torch.LongTensor,         data: torch.LongTensor...

[View in documentation](logits_process.py_docs.md)

### `current_tokens`

Occurrences: 4

Context: ...ensor,         scores: torch.FloatTensor,         current_tokens: torch.LongTensor,         beam_group_idx: int,  ...

[View in documentation](logits_process.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...sor, WhisperForConditionalGeneration     >>> from datasets import load_dataset      >>> processor = AutoProc...

[View in documentation](logits_process.py_docs.md)

### `debug_mode`

Occurrences: 5

Context: ...       Whether to skip first ngram calls.         debug_mode (`bool`, optional, *optional*, defaults to `False...

[View in documentation](logits_process.py_docs.md)

### `decay_factor`

Occurrences: 4

Context: ...      This tuple shall consist of: `(start_index, decay_factor)` where `start_index` indicates where penalty    ...

[View in documentation](logits_process.py_docs.md)

### `decode_with_timestamps`

Occurrences: 1

Context: ...scription = processor.batch_decode(generated_ids, decode_with_timestamps=True)[0]     >>> print("Transcription:", transcri...

[View in documentation](logits_process.py_docs.md)

### `delay_pattern`

Occurrences: 10

Context: ...en/model_doc/dia).      </Tip>      Args:         delay_pattern (`List[int]`):             The delays per channel...

[View in documentation](logits_process.py_docs.md)

### `detection_preds`

Occurrences: 2

Context: ...watermarking_config= watermarking_config)     >>> detection_preds = detector(out)     >>> detection_preds     array...

[View in documentation](logits_process.py_docs.md)

### `diversity_penalty`

Occurrences: 9

Context: ...   beams in the same time step.     Args:         diversity_penalty (`float`):             This value is subtracted f...

[View in documentation](logits_process.py_docs.md)

### `do_early_stop`

Occurrences: 4

Context: ...n_id] = scores[:, self.eos_token_id]              do_early_stop = probs[:, self.eos_token_id] > self.min_eos_p   ...

[View in documentation](logits_process.py_docs.md)

### `do_sample`

Occurrences: 28

Context: ...pKLogitsWarper`].      <Tip>      Make sure that `do_sample=True` is included in the `generate` arguments oth...

[View in documentation](logits_process.py_docs.md)

### `early_stop_scores`

Occurrences: 3

Context: ...l of -inf except for the eos_token_id             early_stop_scores = torch.ones_like(scores) * -float("inf")        ...

[View in documentation](logits_process.py_docs.md)

### `encoder_input_ids`

Occurrences: 15

Context: ...         and 1.0 penalizes prompt tokens.         encoder_input_ids (`torch.LongTensor`):             The encoder_inp...

[View in documentation](logits_process.py_docs.md)

### `encoder_ngram_size`

Occurrences: 8

Context: ... previous conversation rounds.      Args:         encoder_ngram_size (`int`):             All ngrams of size `ngram_si...

[View in documentation](logits_process.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 1

Context: ...inion.     >>> outputs = model.generate(**inputs, encoder_no_repeat_ngram_size=2)     >>> print(tokenizer.batch_decode(outputs, ...

[View in documentation](logits_process.py_docs.md)

### `encoder_repetition_penalty`

Occurrences: 2

Context: ...er's name was not mentioned.      >>> # With the `encoder_repetition_penalty` argument we can trigger this logits processor in...

[View in documentation](logits_process.py_docs.md)

### `entropy_terms`

Occurrences: 2

Context: ... calculated for all top_n tokens at once.         entropy_terms = -probs * log_probs         cumulative_entropy =...

[View in documentation](logits_process.py_docs.md)

### `eos_equated`

Occurrences: 3

Context: ...s_equated = input_ids == eos_token_id         for eos_equated in all_eos_equated:             nonzero_idx = tor...

[View in documentation](logits_process.py_docs.md)

### `eos_highest_mask`

Occurrences: 2

Context: ...x(scores, dim=-1)          # 2. Force EOS         eos_highest_mask = top_logit_indices == self.eos_id         mask_e...

[View in documentation](logits_process.py_docs.md)

### `eos_id`

Occurrences: 9

Context: ...    self.num_channels = num_channels         self.eos_id = eos_token_id      @add_start_docstrings(LOGITS_...

[View in documentation](logits_process.py_docs.md)

### `eos_not_highest_mask`

Occurrences: 2

Context: ...-float("inf"))          # 3. Suppress EOS         eos_not_highest_mask = top_logit_indices != self.eos_id         mask_e...

[View in documentation](logits_process.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...ences without having a hard cutoff, allowing the `eos_token` to be     predicted in a meaningful position.   ...

[View in documentation](logits_process.py_docs.md)

### `eos_token_id`

Occurrences: 111

Context: ...     The minimum length below which the score of `eos_token_id` is set to `-float("Inf")`.         eos_token_id ...

[View in documentation](logits_process.py_docs.md)

### `eos_token_id_list`

Occurrences: 2

Context: ...oken_id = torch.tensor(eos_token_id)              eos_token_id_list = eos_token_id.tolist()  # convert to python list...

[View in documentation](logits_process.py_docs.md)

### `eos_token_mask`

Occurrences: 4

Context: ...e(scores.shape[-1], device=scores.device)         eos_token_mask = isin_mps_friendly(vocab_tensor, self.eos_token_...

[View in documentation](logits_process.py_docs.md)

### `epsilon_cutoff`

Occurrences: 3

Context: ...y.     >>> # Pro tip: The paper recommends using `epsilon_cutoff` values between 3e-4 and 9e-4     >>> outputs = m...

[View in documentation](logits_process.py_docs.md)

### `eta_cutoff`

Occurrences: 3

Context: ...).     >>> # Pro tip: The paper recommends using `eta_cutoff` values between 3e-4 to 4e-3     >>> outputs = mo...

[View in documentation](logits_process.py_docs.md)

### `except_msg`

Occurrences: 3

Context: ...ure, float) or not (temperature > 0):             except_msg = (                 f"`temperature` (={temperatur...

[View in documentation](logits_process.py_docs.md)

### `expected_mean_g_value`

Occurrences: 1

Context: ... return torch.stack(noneos_masks, dim=0)      def expected_mean_g_value(self, vocab_size: int, coinflip_prob: float = 0.5...

[View in documentation](logits_process.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 7

Context: ...cted in a meaningful position.      Args:         exponential_decay_length_penalty (`tuple(int, float)`):             This tuple sha...

[View in documentation](logits_process.py_docs.md)

### `facilitates`

Occurrences: 1

Context: ...niques for text generation models.     This class facilitates the application of SynthID text watermarking, a m...

[View in documentation](logits_process.py_docs.md)

### `fairseq`

Occurrences: 3

Context: ... int ) -> list[Iterable[int]]:     """Copied from fairseq for no_repeat_ngram in beam_search"""     if cur_...

[View in documentation](logits_process.py_docs.md)

### `fill_value`

Occurrences: 2

Context: ...        scores[:, 1:, self.eos_id :],             fill_value=-float("inf"),         )         scores[:, 0, sel...

[View in documentation](logits_process.py_docs.md)

### `filter_value`

Occurrences: 35

Context: ...          higher are kept for generation.         filter_value (`float`, *optional*, defaults to -inf):         ...

[View in documentation](logits_process.py_docs.md)

### `final_greenlist`

Occurrences: 3

Context: ...e the methods is not batched.         """         final_greenlist = []         _, greedy_predictions = scores.sort(...

[View in documentation](logits_process.py_docs.md)

### `first_pass`

Occurrences: 3

Context: ...            "past_key_values": None,             "first_pass": True,         }      def get_unconditional_logi...

[View in documentation](logits_process.py_docs.md)

### `fixed_table`

Occurrences: 3

Context: ...         self.table_size = 1_000_003         self.fixed_table = torch.randperm(self.table_size, generator=self....

[View in documentation](logits_process.py_docs.md)

### `forced_bos_token_id`

Occurrences: 2

Context: ...<pad> Ich liebe Kitty.</s>      >>> # We can use `forced_bos_token_id` to force the start of generation with an encoder...

[View in documentation](logits_process.py_docs.md)

### `forced_decoder_ids`

Occurrences: 2

Context: ...:             raise ValueError(                 "`forced_decoder_ids` is deprecated in favor of `task` and `language` ...

[View in documentation](logits_process.py_docs.md)

### `forced_eos_channels`

Occurrences: 2

Context: ...   # Find channels that need to force eos         forced_eos_channels = self.active_batches[:, None] & (self.delay_patt...

[View in documentation](logits_process.py_docs.md)

### `forced_eos_token_id`

Occurrences: 2

Context: ...   A sequence: 1, 2, 3, 4, 5, 6, 7, 8      >>> # `forced_eos_token_id` ensures the generation ends with a EOS token    ...

[View in documentation](logits_process.py_docs.md)

### `from_pretrained`

Occurrences: 59

Context: ... AutoTokenizer      >>> tokenizer = AutoTokenizer.from_pretrained("bigscience/bloomz-560m")     >>> model = AutoMod...

[View in documentation](logits_process.py_docs.md)

### `full_like`

Occurrences: 5

Context: ...ensor) -> torch.FloatTensor:         mask = torch.full_like(scores, -math.inf)         batch_size = input_ids...

[View in documentation](logits_process.py_docs.md)

### `function_args`

Occurrences: 4

Context: ...   """         for processor in self:             function_args = inspect.signature(processor.__call__).parameter...

[View in documentation](logits_process.py_docs.md)

### `g_mass_at_depth`

Occurrences: 2

Context: ...g_values_at_depth = g_values[:, :, i]             g_mass_at_depth = (g_values_at_depth * probs).sum(axis=1, keepdim...

[View in documentation](logits_process.py_docs.md)

### `g_values`

Occurrences: 7

Context: ...ef update_scores(self, scores: torch.FloatTensor, g_values: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](logits_process.py_docs.md)

### `g_values_at_depth`

Occurrences: 3

Context: ...im=1)          for i in range(depth):             g_values_at_depth = g_values[:, :, i]             g_mass_at_depth =...

[View in documentation](logits_process.py_docs.md)

### `gen_out`

Occurrences: 14

Context: ...kenizer("A number:", return_tensors="pt")     >>> gen_out = model.generate(**inputs)     >>> print(tokenize...

[View in documentation](logits_process.py_docs.md)

### `gen_tokens`

Occurrences: 3

Context: ..._hypos)]     for idx in range(num_hypos):         gen_tokens = prev_input_ids[idx].tolist()         generated_...

[View in documentation](logits_process.py_docs.md)

### `generate_config`

Occurrences: 9

Context: ...2.04356) for more information.      Args:         generate_config (`GenerateConfig`):             The generate conf...

[View in documentation](logits_process.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ...et random outputs due to random sampling.     >>> generate_kwargs = {"max_new_tokens": 10, "do_sample": True, "temp...

[View in documentation](logits_process.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ..._features      >>> #Displaying timestamps     >>> generated_ids = model.generate(inputs=input_features, return_ti...

[View in documentation](logits_process.py_docs.md)

### `generated_ngram`

Occurrences: 3

Context: ...gen_tokens = prev_input_ids[idx].tolist()         generated_ngram = generated_ngrams[idx]         # Loop through ea...

[View in documentation](logits_process.py_docs.md)

### `generated_ngrams`

Occurrences: 8

Context: ...grams need to be generated.      Returns:         generated_ngrams (`dict`):             Dictionary of generated ngr...

[View in documentation](logits_process.py_docs.md)

### `generation`

Occurrences: 33

Context: ...be a circular import if TYPE_CHECKING:     from ..generation.configuration_utils import GenerationConfig  logg...

[View in documentation](logits_process.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ... this case it's the word "can"(460)     >>> model.generation_config.eos_token_id = 460     >>> generated_ids = model....

[View in documentation](logits_process.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ... add_start_docstrings from ..utils.logging import get_logger   # TODO (joao): We shouldn't need this, but ther...

[View in documentation](logits_process.py_docs.md)

### `get_tokens`

Occurrences: 4

Context: ...e of Donald is Donald John Trump Sr.      >>> def get_tokens(word):     ...     return tokenizer([word], add_s...

[View in documentation](logits_process.py_docs.md)

### `get_tokens_as_list`

Occurrences: 2

Context: ...unity/gpt2", add_prefix_space=True)       >>> def get_tokens_as_list(word_list):     ...     "Converts a sequence of w...

[View in documentation](logits_process.py_docs.md)

### `get_unconditional_logits`

Occurrences: 2

Context: ...           "first_pass": True,         }      def get_unconditional_logits(self, input_ids):         if self.unconditional_c...

[View in documentation](logits_process.py_docs.md)

### `greedy_predictions`

Occurrences: 4

Context: ...      """         final_greenlist = []         _, greedy_predictions = scores.sort(dim=-1, descending=True)          #...

[View in documentation](logits_process.py_docs.md)

### `greenlist_ids`

Occurrences: 8

Context: ...ice=input_seq.device, generator=self.rng)         greenlist_ids = vocab_permutation[: self.greenlist_size]       ...

[View in documentation](logits_process.py_docs.md)

### `greenlist_ratio`

Occurrences: 7

Context: ...     The device where model is allocated.         greenlist_ratio (`float`, optional, *optional*, defaults to 0.25)...

[View in documentation](logits_process.py_docs.md)

### `greenlist_size`

Occurrences: 2

Context: ...        self.vocab_size = vocab_size         self.greenlist_size = int(self.vocab_size * greenlist_ratio)         ...

[View in documentation](logits_process.py_docs.md)

### `group_beam_search`

Occurrences: 1

Context: ...processor is only effective for [`PreTrainedModel.group_beam_search`]. See [Diverse Beam     Search: Decoding Diverse...

[View in documentation](logits_process.py_docs.md)

### `group_end_idx`

Occurrences: 2

Context: ...dx = beam_group_idx * self._num_sub_beams         group_end_idx = min(group_start_idx + self._num_sub_beams, self...

[View in documentation](logits_process.py_docs.md)

### `group_size`

Occurrences: 3

Context: ...x + self._num_sub_beams, self._num_beams)         group_size = group_end_idx - group_start_idx         vocab_s...

[View in documentation](logits_process.py_docs.md)

### `group_start_idx`

Occurrences: 5

Context: ...urrent_tokens.shape[0] // self._num_beams         group_start_idx = beam_group_idx * self._num_sub_beams         gr...

[View in documentation](logits_process.py_docs.md)

### `guidance_scale`

Occurrences: 29

Context: ...l and unconditional logits, parameterised by the `guidance_scale`.      See [the paper](https://huggingface.co/pap...

[View in documentation](logits_process.py_docs.md)

### `guidance_top_k`

Occurrences: 10

Context: ...usually at the expense of poorer quality.         guidance_top_k (int, *optional*):             The number of high...

[View in documentation](logits_process.py_docs.md)

### `hash_key`

Occurrences: 3

Context: ...rng = torch.Generator(device=device)         self.hash_key = hashing_key         self.context_width = contex...

[View in documentation](logits_process.py_docs.md)

### `hash_result`

Occurrences: 22

Context: ...         batch_size, _, _ = ngrams.shape          hash_result = torch.ones(batch_size, device=self.device, dtyp...

[View in documentation](logits_process.py_docs.md)

### `hash_result_with_just_context`

Occurrences: 8

Context: ...r each ngram key combination.         ngram_keys, hash_result_with_just_context = self._compute_keys(self.state.context, all_indi...

[View in documentation](logits_process.py_docs.md)

### `hashing_key`

Occurrences: 4

Context: ...    range of [0.5, 2.0]. Defaults to 2.0.         hashing_key (`int`, optional, *optional*, defaults to 1548586...

[View in documentation](logits_process.py_docs.md)

### `hypo_idx`

Occurrences: 6

Context: ... [         _get_generated_ngrams(generated_ngrams[hypo_idx], prev_input_ids[hypo_idx], ngram_size, cur_len) ...

[View in documentation](logits_process.py_docs.md)

### `idx_bsz`

Occurrences: 3

Context: ...lse` by having empty tensors in that case         idx_bsz, idx_channel = forced_eos_channels.nonzero(as_tup...

[View in documentation](logits_process.py_docs.md)

### `idx_channel`

Occurrences: 3

Context: ...aving empty tensors in that case         idx_bsz, idx_channel = forced_eos_channels.nonzero(as_tuple=True)     ...

[View in documentation](logits_process.py_docs.md)

### `in_dims`

Occurrences: 4

Context: ...   hash_result = torch.vmap(self.accumulate_hash, in_dims=(None, 1), out_dims=1)(hash_result, ngrams)      ...

[View in documentation](logits_process.py_docs.md)

### `indices_to_remove`

Occurrences: 16

Context: ...atter sorted tensors to original indexing         indices_to_remove = sorted_indices_to_remove.scatter(1, sorted_indi...

[View in documentation](logits_process.py_docs.md)

### `inherits`

Occurrences: 1

Context: ...y process a `scores` input tensor.     This class inherits from list and adds a specific *__call__* method t...

[View in documentation](logits_process.py_docs.md)

### `input_features`

Occurrences: 5

Context: ...]["audio"]["array"], return_tensors="pt")     >>> input_features = inputs.input_features      >>> #Displaying time...

[View in documentation](logits_process.py_docs.md)

### `input_ids`

Occurrences: 150

Context: ...OCESSOR_INPUTS_DOCSTRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](logits_process.py_docs.md)

### `input_ids_seq_length`

Occurrences: 3

Context: ...The id(s) of the *end-of-sequence* token.         input_ids_seq_length (`int`):             The length of the input sequ...

[View in documentation](logits_process.py_docs.md)

### `input_len`

Occurrences: 7

Context: ...Error(f"Input ids should be of shape (batch_size, input_len), but is {input_ids.shape}")      def compute_g_v...

[View in documentation](logits_process.py_docs.md)

### `input_seq`

Occurrences: 15

Context: ...=self.rng, device=device)      def set_seed(self, input_seq: torch.LongTensor):         input_seq = input_seq...

[View in documentation](logits_process.py_docs.md)

### `input_start_len`

Occurrences: 8

Context: ...     for examples.      </Tip>      Args:         input_start_len (`int`):             The length of the initial in...

[View in documentation](logits_process.py_docs.md)

### `input_starting_length`

Occurrences: 1

Context: ...ut_start_len < 0:             raise ValueError(f"`input_starting_length` has to be a non-negative integer, but is {input_...

[View in documentation](logits_process.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...tep. This function takes 2             arguments `inputs_ids` and the batch ID `batch_id`. It has to return a ...

[View in documentation](logits_process.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ions and # limitations under the License.  import inspect import math from collections.abc import Callable,...

[View in documentation](logits_process.py_docs.md)

### `invalid_biases`

Occurrences: 4

Context: ...      # Check biased tokens out of bounds         invalid_biases = []         for sequence_ids in self.sequence_bi...

[View in documentation](logits_process.py_docs.md)

### `is_first_codebook`

Occurrences: 2

Context: ...-> first codebook, odd -> second codebook         is_first_codebook = ((curr_len - self.input_start_len) % 2) == 0   ...

[View in documentation](logits_process.py_docs.md)

### `is_floating_point`

Occurrences: 3

Context: ...elf.eos_token_id = eos_token_id          if torch.is_floating_point(eos_token_id) or (eos_token_id < 0).any():       ...

[View in documentation](logits_process.py_docs.md)

### `is_repeated_context`

Occurrences: 4

Context: ... = hash_result_with_just_context[:, None]         is_repeated_context = (self.state.context_history == hash_result_with...

[View in documentation](logits_process.py_docs.md)

### `is_scores_logprobs`

Occurrences: 5

Context: ...        self._no_speech_prob = [0.0]         self.is_scores_logprobs = scores_is_logprobs          # overwritten dynam...

[View in documentation](logits_process.py_docs.md)

### `isin_mps_friendly`

Occurrences: 5

Context: ...y as np import torch  from ..pytorch_utils import isin_mps_friendly from ..utils import add_start_docstrings from ..u...

[View in documentation](logits_process.py_docs.md)

### `keep_mask`

Occurrences: 5

Context: ...ores.shape         device = scores.device         keep_mask = torch.zeros((batch_size, vocab_size), dtype=tor...

[View in documentation](logits_process.py_docs.md)

### `last_allowed`

Occurrences: 2

Context: ...tial_timestamp_index is not None:                 last_allowed = self.timestamp_begin + self.max_initial_timesta...

[View in documentation](logits_process.py_docs.md)

### `last_ind`

Occurrences: 3

Context: ... with cumulative mass above the threshold         last_ind = (cumulative_probs < self.mass).sum(dim=1)      ...

[View in documentation](logits_process.py_docs.md)

### `last_positions`

Occurrences: 3

Context: ...d self.cu_seq_lens_q is not None:                 last_positions = self.logits_indices                 last_scores...

[View in documentation](logits_process.py_docs.md)

### `last_scores`

Occurrences: 13

Context: ...t_positions = self.logits_indices                 last_scores = scores[0, last_positions, :]                  #...

[View in documentation](logits_process.py_docs.md)

### `last_token`

Occurrences: 2

Context: ...prefix_length = len(sequence_ids) - 1             last_token = sequence_ids[-1]             matching_rows = to...

[View in documentation](logits_process.py_docs.md)

### `last_was_timestamp`

Occurrences: 3

Context: ... seq = list(sampled_tokens.tolist())              last_was_timestamp = len(seq) >= 1 and seq[-1] >= self.timestamp_beg...

[View in documentation](logits_process.py_docs.md)

### `length`

Occurrences: 23

Context: ...     r"""     [`LogitsProcessor`] enforcing a min-length by setting EOS probability to 0. Note that, for d...

[View in documentation](logits_process.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 3

Context: ...")     >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")     >>> inputs = p...

[View in documentation](logits_process.py_docs.md)

### `list`

Occurrences: 64

Context: ...be called."         )   class LogitsProcessorList(list):     """     This class can be used to create a ...

[View in documentation](logits_process.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ...onditionalGeneration     >>> from datasets import load_dataset      >>> processor = AutoProcessor.from_pretraine...

[View in documentation](logits_process.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...robs         log_probs = torch.log(probs)  # dist.log_prob(idx)          # 3. Calculate the entropy-based th...

[View in documentation](logits_process.py_docs.md)

### `log_probs`

Occurrences: 8

Context: ...ts=top_logits)         probs = dist.probs         log_probs = torch.log(probs)  # dist.log_prob(idx)         ...

[View in documentation](logits_process.py_docs.md)

### `log_softmax`

Occurrences: 5

Context: ... entropy         normalized = torch.nn.functional.log_softmax(scores, dim=-1)         p = torch.exp(normalized)...

[View in documentation](logits_process.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...e_repeated_contexts, dim=1)          return torch.logical_not(are_repeated_contexts)      def compute_eos_token...

[View in documentation](logits_process.py_docs.md)

### `logits_indices`

Occurrences: 6

Context: ...ignore_length = prompt_ignore_length         self.logits_indices = None         self.cu_seq_lens_q = None      def...

[View in documentation](logits_process.py_docs.md)

### `logits_processor`

Occurrences: 1

Context: ...     >>> penalized_ids = model.generate(**inputs, logits_processor=[rep_pen_processor])     >>> print(tokenizer.batc...

[View in documentation](logits_process.py_docs.md)

### `logprobs`

Occurrences: 4

Context: ...         Whether timestamps can be predicted from logprobs over all timestamps.      Examples:     ``` pytho...

[View in documentation](logits_process.py_docs.md)

### `manual_seed`

Occurrences: 3

Context: ...f.context_width = context_width          self.rng.manual_seed(hashing_key)         self.table_size = 1_000_003 ...

[View in documentation](logits_process.py_docs.md)

### `mask_eos_highest`

Occurrences: 3

Context: ...t_mask = top_logit_indices == self.eos_id         mask_eos_highest = torch.zeros_like(scores, dtype=torch.bool)     ...

[View in documentation](logits_process.py_docs.md)

### `mask_eos_unless_highest`

Occurrences: 3

Context: ...t_mask = top_logit_indices != self.eos_id         mask_eos_unless_highest = torch.zeros_like(scores, dtype=torch.bool)     ...

[View in documentation](logits_process.py_docs.md)

### `masked_fill`

Occurrences: 9

Context: ...ices_to_remove)         scores_processed = scores.masked_fill(indices_to_remove, self.filter_value)         ret...

[View in documentation](logits_process.py_docs.md)

### `matching_rows`

Occurrences: 2

Context: ...        last_token = sequence_ids[-1]             matching_rows = torch.eq(                 input_ids[:, -prefix_...

[View in documentation](logits_process.py_docs.md)

### `math`

Occurrences: 6

Context: ...tations under the License.  import inspect import math from collections.abc import Callable, Iterable fr...

[View in documentation](logits_process.py_docs.md)

### `max_generation_len`

Occurrences: 5

Context: ...       The id of *end-of-sequence* token.         max_generation_len (`int`):             The max sequence length that...

[View in documentation](logits_process.py_docs.md)

### `max_initial_timestamp`

Occurrences: 1

Context: ...stamp_last] = -float("inf")          # apply the `max_initial_timestamp` option         if input_ids.shape[1] == self.beg...

[View in documentation](logits_process.py_docs.md)

### `max_initial_timestamp_index`

Occurrences: 7

Context: ...f the `"<|notimestamps|>"` token.                 max_initial_timestamp_index (`int`, *optional*, defaults to 1):              ...

[View in documentation](logits_process.py_docs.md)

### `max_length`

Occurrences: 14

Context: ...,     ...     diversity_penalty=10.0,     ...     max_length=100,     ...     num_beams=4,     ...     num_ret...

[View in documentation](logits_process.py_docs.md)

### `max_new_tokens`

Occurrences: 15

Context: ...e to random sampling.     >>> generate_kwargs = {"max_new_tokens": 10, "do_sample": True, "temperature": 1.0, "num...

[View in documentation](logits_process.py_docs.md)

### `max_text_token_logprob`

Occurrences: 2

Context: ....timestamp_begin :].logsumexp(dim=-1)             max_text_token_logprob = logprobs[k, : self.timestamp_begin].max()      ...

[View in documentation](logits_process.py_docs.md)

### `max_tokens`

Occurrences: 1

Context: ...tart_index, decay_factor)`. Instead of cutting at max_tokens, the output comes to an end before and usually   ...

[View in documentation](logits_process.py_docs.md)

### `min_eos_p`

Occurrences: 11

Context: ... selected if its probability is greater than the `min_eos_p`.      <Tip warning={true}>      This logits proc...

[View in documentation](logits_process.py_docs.md)

### `min_length`

Occurrences: 13

Context: ...he length includes the prompt.      Args:         min_length (`int`):             The minimum length below whi...

[View in documentation](logits_process.py_docs.md)

### `min_new_tokens`

Occurrences: 9

Context: ...ally assign the             input length.         min_new_tokens (`int`):             The minimum *new* tokens len...

[View in documentation](logits_process.py_docs.md)

### `min_p`

Occurrences: 14

Context: ...eration-webui/pull/4449/files)      Args:         min_p (`float`):             Minimum token probability,...

[View in documentation](logits_process.py_docs.md)

### `min_tokens_to_keep`

Occurrences: 57

Context: ...d values will be set to this float value.         min_tokens_to_keep (`int`, *optional*, defaults to 1):             M...

[View in documentation](logits_process.py_docs.md)

### `model_config`

Occurrences: 1

Context: ...markDetector     >>> detector = WatermarkDetector(model_config=model.config, device="cpu", watermarking_config= ...

[View in documentation](logits_process.py_docs.md)

### `model_doc`

Occurrences: 8

Context: ...Whisper](https://huggingface.co/docs/transformers/model_doc/whisper).      Examples:      ```python     >>> f...

[View in documentation](logits_process.py_docs.md)

### `neg_inputs`

Occurrences: 4

Context: ...an 100'      >>> # with a negative prompt     >>> neg_inputs = tokenizer(["A very happy event happened,"], ret...

[View in documentation](logits_process.py_docs.md)

### `negative_prompt_ids`

Occurrences: 3

Context: ...         making the negative prompt provided with negative_prompt_ids (if any) act as a positive prompt.         model ...

[View in documentation](logits_process.py_docs.md)

### `new_tokens_length`

Occurrences: 2

Context: ... torch.FloatTensor) -> torch.FloatTensor:         new_tokens_length = input_ids.shape[-1] - self.prompt_length_to_ski...

[View in documentation](logits_process.py_docs.md)

### `ngram`

Occurrences: 12

Context: ...ze in the list of tokens (gen_tokens)         for ngram in zip(*[gen_tokens[i:] for i in range(ngram_size...

[View in documentation](logits_process.py_docs.md)

### `ngram_idx`

Occurrences: 2

Context: ...ared     start_idx = cur_len + 1 - ngram_size     ngram_idx = tuple(prev_input_ids[start_idx:cur_len].tolist(...

[View in documentation](logits_process.py_docs.md)

### `ngram_keys`

Occurrences: 10

Context: ...ndom keys for each ngram key combination.         ngram_keys, hash_result_with_just_context = self._compute_ke...

[View in documentation](logits_process.py_docs.md)

### `ngram_len`

Occurrences: 27

Context: ..._(         self,         batch_size: int,         ngram_len: int,         context_history_size: int,         ...

[View in documentation](logits_process.py_docs.md)

### `ngram_size`

Occurrences: 25

Context: ...        return scores_processed   def _get_ngrams(ngram_size: int, prev_input_ids: torch.Tensor, num_hypos: in...

[View in documentation](logits_process.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...t_of_trans_offset > 1:                 with torch.no_grad():                     logits = self.model(**self...

[View in documentation](logits_process.py_docs.md)

### `no_repeat_ngram`

Occurrences: 1

Context: ...st[Iterable[int]]:     """Copied from fairseq for no_repeat_ngram in beam_search"""     if cur_len + 1 < ngram_size...

[View in documentation](logits_process.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 3

Context: ...# return no banned tokens if we haven't generated no_repeat_ngram_size tokens yet         return [[] for _ in range(num_...

[View in documentation](logits_process.py_docs.md)

### `no_speech_index`

Occurrences: 2

Context: ...self.model(**self.inputs).logits                  no_speech_index = self.begin_index - self.start_of_trans_offset  ...

[View in documentation](logits_process.py_docs.md)

### `no_speech_prob`

Occurrences: 1

Context: ...uts.pop("input_ids", None)      @property     def no_speech_prob(self):         return self._no_speech_prob      d...

[View in documentation](logits_process.py_docs.md)

### `no_speech_scores`

Occurrences: 4

Context: ...ndex - self.start_of_trans_offset                 no_speech_scores = logits[:, no_speech_index]                 is_s...

[View in documentation](logits_process.py_docs.md)

### `no_speech_token`

Occurrences: 4

Context: ...al implementation     """      def __init__(self, no_speech_token: int, begin_index: int, scores_is_logprobs: bool ...

[View in documentation](logits_process.py_docs.md)

### `no_timestamps_token_id`

Occurrences: 5

Context: ...d of the *end-of-sequence* token.                 no_timestamps_token_id (`int`, *optional*, defaults to 50363):          ...

[View in documentation](logits_process.py_docs.md)

### `noneos_mask`

Occurrences: 3

Context: ...zero_idx = torch.nonzero(eos_equated)             noneos_mask = torch.ones_like(eos_equated)             if non...

[View in documentation](logits_process.py_docs.md)

### `noneos_masks`

Occurrences: 3

Context: ...   self._check_input_ids_shape(input_ids)         noneos_masks = []         all_eos_equated = input_ids == eos_t...

[View in documentation](logits_process.py_docs.md)

### `nonzero_idx`

Occurrences: 3

Context: ...  for eos_equated in all_eos_equated:             nonzero_idx = torch.nonzero(eos_equated)             noneos_m...

[View in documentation](logits_process.py_docs.md)

### `num_batch_hypotheses`

Occurrences: 2

Context: ... torch.FloatTensor) -> torch.FloatTensor:         num_batch_hypotheses = scores.shape[0]         cur_len = input_ids.sha...

[View in documentation](logits_process.py_docs.md)

### `num_beam_groups`

Occurrences: 8

Context: ... for beam search. 1 means no beam search.         num_beam_groups (`int`):             Number of groups to divide `...

[View in documentation](logits_process.py_docs.md)

### `num_beams`

Occurrences: 18

Context: ....FloatTensor) -> torch.FloatTensor:         # B x num_beams         num_hypos = scores.shape[0]         num_b...

[View in documentation](logits_process.py_docs.md)

### `num_calls`

Occurrences: 3

Context: ...            device=device,         )         self.num_calls = 0   class SynthIDTextWatermarkLogitsProcessor(L...

[View in documentation](logits_process.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...en/model_doc/dia).      </Tip>      Args:         num_channels (`int`):             Number of audio codebooks. S...

[View in documentation](logits_process.py_docs.md)

### `num_contexts`

Occurrences: 2

Context: ...len - 1,             step=1,         )         _, num_contexts, _ = contexts.shape          are_repeated_context...

[View in documentation](logits_process.py_docs.md)

### `num_hypos`

Occurrences: 12

Context: ...ms(ngram_size: int, prev_input_ids: torch.Tensor, num_hypos: int):     """     Assume ngram_size=2 and prev_i...

[View in documentation](logits_process.py_docs.md)

### `num_indices`

Occurrences: 8

Context: ...        indices of the continuations (batch_size, num_indices)          Returns:             Ngram keys (batch_...

[View in documentation](logits_process.py_docs.md)

### `num_ngrams`

Occurrences: 10

Context: ...LongTensor`):                 Ngrams (batch_size, num_ngrams, ngram_len).          Returns:             ngram ...

[View in documentation](logits_process.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...ens": 10, "do_sample": True, "temperature": 1.0, "num_return_sequences": 2}     >>> outputs = model.generate(**inputs, *...

[View in documentation](logits_process.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np import torch  from ..pytorch_utils import i...

[View in documentation](logits_process.py_docs.md)

### `ones_like`

Occurrences: 6

Context: ...f.unconditional_context["attention_mask"] = torch.ones_like(                     self.unconditional_context["...

[View in documentation](logits_process.py_docs.md)

### `orig`

Occurrences: 1

Context: ... to save compute and not run for long (taken from orig repo)         for i in range(40):             gre...

[View in documentation](logits_process.py_docs.md)

### `other`

Occurrences: 9

Context: ...s applied to the tokens present in the prompt. In other words, a penalty above 1.0 increases the odds of ...

[View in documentation](logits_process.py_docs.md)

### `out_dims`

Occurrences: 4

Context: ...rch.vmap(self.accumulate_hash, in_dims=(None, 1), out_dims=1)(hash_result, ngrams)         # hash_result sha...

[View in documentation](logits_process.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...d, the cake is a"], return_tensors="pt")      >>> output_ids = model.generate(inputs["input_ids"], max_new_tok...

[View in documentation](logits_process.py_docs.md)

### `output_scores`

Occurrences: 7

Context: ...rue, typical_p=0.1, return_dict_in_generate=True, output_scores=True     ... )     >>> print(tokenizer.batch_deco...

[View in documentation](logits_process.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ...e, "], return_tensors="pt", padding=True)     >>> output_sequences = model.generate(     ...     **tokenized_prompts...

[View in documentation](logits_process.py_docs.md)

### `outputs_diverse`

Occurrences: 2

Context: ...="pt")     >>> # Generate diverse summary     >>> outputs_diverse = model.generate(     ...     **inputs,     ...  ...

[View in documentation](logits_process.py_docs.md)

### `outputs_non_diverse`

Occurrences: 2

Context: ...e)     >>> # Generate non-diverse summary     >>> outputs_non_diverse = model.generate(     ...     **inputs,     ...  ...

[View in documentation](logits_process.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...ned("openai-community/gpt2")     >>> model.config.pad_token_id = model.config.eos_token_id     >>> inputs = toke...

[View in documentation](logits_process.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained('google/gemma-2-2b', padding_side="left")     >>> model = AutoModelForCausalLM.from...

[View in documentation](logits_process.py_docs.md)

### `paper`

Occurrences: 13

Context: ... the prompt     by default.      In the original [paper](https://huggingface.co/papers/1909.05858), the a...

[View in documentation](logits_process.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...             "use_cache": use_cache,             "past_key_values": None,             "first_pass": True,         }...

[View in documentation](logits_process.py_docs.md)

### `penalized_ids`

Occurrences: 4

Context: ...s generates a penalty for repeated tokens     >>> penalized_ids = model.generate(**inputs, repetition_penalty=1.1...

[View in documentation](logits_process.py_docs.md)

### `penalty_idx`

Occurrences: 2

Context: ...  if cur_len > self.regulation_start:             penalty_idx = cur_len - self.regulation_start             # T...

[View in documentation](logits_process.py_docs.md)

### `penalty_scores`

Occurrences: 4

Context: ...                  # Apply penalty                 penalty_scores = torch.where(last_scores < 0, last_scores * self...

[View in documentation](logits_process.py_docs.md)

### `penultimate_was_timestamp`

Occurrences: 3

Context: ...1 and seq[-1] >= self.timestamp_begin             penultimate_was_timestamp = len(seq) < 2 or seq[-2] >= self.timestamp_begin...

[View in documentation](logits_process.py_docs.md)

### `predicting`

Occurrences: 1

Context: ...sed to prevent the model from                     predicting timestamps that are too far in the future.       ...

[View in documentation](logits_process.py_docs.md)

### `prefix_allowed_tokens`

Occurrences: 3

Context: ...h_id * self._num_beams + beam_id]                 prefix_allowed_tokens = self._prefix_allowed_tokens_fn(batch_id, sent) ...

[View in documentation](logits_process.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 9

Context: ...0.00904) for more information.      Args:         prefix_allowed_tokens_fn (`Callable[[int, torch.Tensor], list[int]]`):    ...

[View in documentation](logits_process.py_docs.md)

### `prefix_length`

Occurrences: 2

Context: ...text, ignore                 continue             prefix_length = len(sequence_ids) - 1             last_token = ...

[View in documentation](logits_process.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ... other inputs         self.inputs = {**self.model.prepare_inputs_for_generation(**inputs), **inputs}         self.inputs["input_f...

[View in documentation](logits_process.py_docs.md)

### `prepared_bias_variables`

Occurrences: 3

Context: ...e)         self.length_1_bias = None         self.prepared_bias_variables = False      @add_start_docstrings(LOGITS_PROCESS...

[View in documentation](logits_process.py_docs.md)

### `prev_input_ids`

Occurrences: 10

Context: ...ores_processed   def _get_ngrams(ngram_size: int, prev_input_ids: torch.Tensor, num_hypos: int):     """     Assum...

[View in documentation](logits_process.py_docs.md)

### `prev_ngram_tuple`

Occurrences: 3

Context: ...ens[i:] for i in range(ngram_size)]):             prev_ngram_tuple = tuple(ngram[:-1])             generated_ngram[p...

[View in documentation](logits_process.py_docs.md)

### `previous_group_tokens`

Occurrences: 2

Context: ... of last time step of previous groups             previous_group_tokens = current_tokens[                 batch_idx * sel...

[View in documentation](logits_process.py_docs.md)

### `prob_cut_off`

Occurrences: 2

Context: ... top-p, i.e. restricting to top tokens summing to prob_cut_off <= prob_cut_off.     Often used together with [`T...

[View in documentation](logits_process.py_docs.md)

### `prompt`

Occurrences: 24

Context: ...odels     like most LLMs, the length includes the prompt.      Args:         min_length (`int`):          ...

[View in documentation](logits_process.py_docs.md)

### `prompt_ignore_length`

Occurrences: 13

Context: ... 1.0 rewards previously generated tokens.         prompt_ignore_length (`int`, *optional*):             The original inp...

[View in documentation](logits_process.py_docs.md)

### `prompt_length_to_skip`

Occurrences: 7

Context: ... processor ignores the prompt.      Args:         prompt_length_to_skip (`int`):             The input tokens length. Not...

[View in documentation](logits_process.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...l, Union  import numpy as np import torch  from ..pytorch_utils import isin_mps_friendly from ..utils import add_...

[View in documentation](logits_process.py_docs.md)

### `reached_max_len`

Occurrences: 2

Context: ...      # Check if max len has been reached         reached_max_len = input_ids.shape[1] == self.max_generation_len  ...

[View in documentation](logits_process.py_docs.md)

### `regulation_factor`

Occurrences: 2

Context: ...th_penalty[0] + input_ids_seq_length         self.regulation_factor = exponential_decay_length_penalty[1]          if...

[View in documentation](logits_process.py_docs.md)

### `regulation_start`

Occurrences: 3

Context: ...   input_ids_seq_length: int,     ):         self.regulation_start = exponential_decay_length_penalty[0] + input_ids...

[View in documentation](logits_process.py_docs.md)

### `renormalize_logits`

Occurrences: 1

Context: ...cation     >>> outputs = model.generate(**inputs, renormalize_logits=True, return_dict_in_generate=True, output_scores...

[View in documentation](logits_process.py_docs.md)

### `rep_pen_processor`

Occurrences: 2

Context: ...nd passing it as a custom logit processor     >>> rep_pen_processor = RepetitionPenaltyLogitsProcessor(     ...     p...

[View in documentation](logits_process.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...seq_lens[:-1]                 seq_indices = torch.repeat_interleave(torch.arange(len(lengths), device=input_ids.devic...

[View in documentation](logits_process.py_docs.md)

### `repeating`

Occurrences: 2

Context: ..."pt")      >>> # With greedy decoding, we see Bob repeating Alice's opinion. If Bob was a chatbot, it would b...

[View in documentation](logits_process.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...     >>> penalized_ids = model.generate(**inputs, repetition_penalty=1.1)     >>> print(tokenizer.batch_decode(penaliz...

[View in documentation](logits_process.py_docs.md)

### `return_dict_in_generate`

Occurrences: 7

Context: ... ...     **inputs, do_sample=True, typical_p=0.1, return_dict_in_generate=True, output_scores=True     ... )     >>> print(...

[View in documentation](logits_process.py_docs.md)

### `return_tensors`

Occurrences: 32

Context: ...z-560m")      >>> inputs = tokenizer("A number:", return_tensors="pt")     >>> gen_out = model.generate(**inputs) ...

[View in documentation](logits_process.py_docs.md)

### `return_timestamps`

Occurrences: 2

Context: ...rated_ids = model.generate(inputs=input_features, return_timestamps=True)     >>> transcription = processor.batch_dec...

[View in documentation](logits_process.py_docs.md)

### `sample_g_values`

Occurrences: 3

Context: ...    # 3. Sample g values.         g_values = self.sample_g_values(ngram_keys)         # g_values shape [batch_size,...

[View in documentation](logits_process.py_docs.md)

### `sampled_tokens`

Occurrences: 4

Context: ...  for k in range(input_ids.shape[0]):             sampled_tokens = input_ids[k, self.begin_index :]             se...

[View in documentation](logits_process.py_docs.md)

### `sampling_table`

Occurrences: 5

Context: ...to text generated by the Gemini App.         self.sampling_table = torch.randint(             low=0,             h...

[View in documentation](logits_process.py_docs.md)

### `sampling_table_seed`

Occurrences: 3

Context: ...:             Size of the sampling table.         sampling_table_seed (`int`):             Random seed to generate the ...

[View in documentation](logits_process.py_docs.md)

### `sampling_table_size`

Occurrences: 6

Context: ...of watermarking keys, one for each depth.         sampling_table_size (`int`):             Size of the sampling table. ...

[View in documentation](logits_process.py_docs.md)

### `scaled_min_p`

Occurrences: 2

Context: ...ng min_p with the top token's probability         scaled_min_p = self.min_p * top_probs         # Create a mask ...

[View in documentation](logits_process.py_docs.md)

### `scores_is_logprobs`

Occurrences: 2

Context: ...t__(self, no_speech_token: int, begin_index: int, scores_is_logprobs: bool = False):         self.no_speech_token = no...

[View in documentation](logits_process.py_docs.md)

### `scores_processed`

Occurrences: 93

Context: ...friendly(vocab_tensor, self.eos_token_id)         scores_processed = scores.clone()         if input_ids.shape[-1] <...

[View in documentation](logits_process.py_docs.md)

### `seeding_scheme`

Occurrences: 11

Context: ...een" tokens selection process depends on the     `seeding_scheme` used. The code was based on the [original repo](...

[View in documentation](logits_process.py_docs.md)

### `selection_mask`

Occurrences: 4

Context: ...e most probable token is always included.         selection_mask = cumulative_entropy <= tau         selection_mas...

[View in documentation](logits_process.py_docs.md)

### `semantic_vocab_size`

Occurrences: 7

Context: ...The length of the initial input sequence.         semantic_vocab_size (`int`):             Vocabulary size of the seman...

[View in documentation](logits_process.py_docs.md)

### `seq_indices`

Occurrences: 2

Context: ...u_seq_lens[1:] - cu_seq_lens[:-1]                 seq_indices = torch.repeat_interleave(torch.arange(len(length...

[View in documentation](logits_process.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...es)             else:                 batch_size, seq_len, vocab_size = scores.shape                 last_s...

[View in documentation](logits_process.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...      # build `cache_position` on the fly         seq_length = inputs["input_ids"].shape[1]         inputs = s...

[View in documentation](logits_process.py_docs.md)

### `sequence_bias`

Occurrences: 47

Context: ...e/chapter2/4?fw=pt      </Tip>      Args:         sequence_bias (`list[list[Union[list[int], float]]]`):         ...

[View in documentation](logits_process.py_docs.md)

### `sequence_generator`

Occurrences: 1

Context: .../a07cb6f40480928c9e0548b737aadd36ee66ac76/fairseq/sequence_generator.py#L345).      <Tip>      Use n-gram penalties wi...

[View in documentation](logits_process.py_docs.md)

### `sequence_ids`

Occurrences: 16

Context: ...ch biased sequences may be completed.         for sequence_ids, sequence_bias in self.sequence_bias.items():    ...

[View in documentation](logits_process.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](logits_process.py_docs.md)

### `set_begin_index`

Occurrences: 3

Context: ...)         self.begin_index = begin_index      def set_begin_index(self, begin_index):         self.begin_index = be...

[View in documentation](logits_process.py_docs.md)

### `set_continuous_batching_context`

Occurrences: 1

Context: ...= None         self.cu_seq_lens_q = None      def set_continuous_batching_context(self, logits_indices: torch.Tensor, cu_seq_lens_q...

[View in documentation](logits_process.py_docs.md)

### `set_inputs`

Occurrences: 1

Context: ...self, model):         self.model = model      def set_inputs(self, inputs):         # build `cache_position` o...

[View in documentation](logits_process.py_docs.md)

### `set_model`

Occurrences: 1

Context: ....model = None         self.inputs = None      def set_model(self, model):         self.model = model      def...

[View in documentation](logits_process.py_docs.md)

### `set_seed`

Occurrences: 21

Context: ...rmers import AutoTokenizer, AutoModelForCausalLM, set_seed      >>> set_seed(0)  # for reproducibility      ...

[View in documentation](logits_process.py_docs.md)

### `shifted_scores`

Occurrences: 2

Context: ..., keepdim=True)          # shift and sort         shifted_scores = torch.abs((-normalized) - ent)         sorted_s...

[View in documentation](logits_process.py_docs.md)

### `single_token_biases`

Occurrences: 3

Context: ...heir biases         single_token_ids = []         single_token_biases = []         for sequence_ids, bias in self.seque...

[View in documentation](logits_process.py_docs.md)

### `single_token_ids`

Occurrences: 4

Context: ...t single-token sequences and their biases         single_token_ids = []         single_token_biases = []         for...

[View in documentation](logits_process.py_docs.md)

### `skip_first_ngram_calls`

Occurrences: 5

Context: ...orch.device`):             Device to use.         skip_first_ngram_calls (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](logits_process.py_docs.md)

### `skip_special_tokens`

Occurrences: 47

Context: ...ts)     >>> print(tokenizer.batch_decode(gen_out, skip_special_tokens=True)[0])     A number: one      >>> # setting `m...

[View in documentation](logits_process.py_docs.md)

### `sorted_indices`

Occurrences: 8

Context: ...sor) -> torch.FloatTensor:         sorted_logits, sorted_indices = torch.sort(scores, descending=False)         cu...

[View in documentation](logits_process.py_docs.md)

### `sorted_indices_to_remove`

Occurrences: 12

Context: ...ove the threshold (token with 0 are kept)         sorted_indices_to_remove = cumulative_probs <= (1 - self.top_p)         # ...

[View in documentation](logits_process.py_docs.md)

### `sorted_logits`

Occurrences: 4

Context: ... torch.FloatTensor) -> torch.FloatTensor:         sorted_logits, sorted_indices = torch.sort(scores, descending=F...

[View in documentation](logits_process.py_docs.md)

### `sorted_scores`

Occurrences: 4

Context: ...d_scores = torch.abs((-normalized) - ent)         sorted_scores, sorted_indices = torch.sort(shifted_scores, desc...

[View in documentation](logits_process.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...decoding of ngrams that have already appeared     start_idx = cur_len + 1 - ngram_size     ngram_idx = tuple(...

[View in documentation](logits_process.py_docs.md)

### `start_index`

Occurrences: 5

Context: ... increases the score of the `eos_token_id` after `start_index` has been     reached. This allows generating sho...

[View in documentation](logits_process.py_docs.md)

### `start_of_trans_offset`

Occurrences: 3

Context: ...n of the first generated token index         self.start_of_trans_offset = begin_index          # `self.begin_index` is a ...

[View in documentation](logits_process.py_docs.md)

### `summaries_diverse`

Occurrences: 2

Context: ......     num_return_sequences=2,     ... )     >>> summaries_diverse = tokenizer.batch_decode(outputs_diverse, skip_sp...

[View in documentation](logits_process.py_docs.md)

### `summary_ids`

Occurrences: 4

Context: ... generate without any specific parameters     >>> summary_ids = model.generate(**inputs)     >>> print(tokenize...

[View in documentation](logits_process.py_docs.md)

### `summary_non_diverse`

Occurrences: 2

Context: ......     num_return_sequences=2,     ... )     >>> summary_non_diverse = tokenizer.batch_decode(outputs_non_diverse, ski...

[View in documentation](logits_process.py_docs.md)

### `suppress_token_mask`

Occurrences: 4

Context: ...e(scores.shape[-1], device=scores.device)         suppress_token_mask = isin_mps_friendly(vocab_tensor, self.begin_supp...

[View in documentation](logits_process.py_docs.md)

### `suppress_tokens`

Occurrences: 6

Context: ... token     tensor(-inf)      >>> # If we disable `suppress_tokens`, we can generate it.     >>> outputs = model.gen...

[View in documentation](logits_process.py_docs.md)

### `table_size`

Occurrences: 4

Context: ...   self.rng.manual_seed(hashing_key)         self.table_size = 1_000_003         self.fixed_table = torch.rand...

[View in documentation](logits_process.py_docs.md)

### `take_along_dim`

Occurrences: 1

Context: ...m_keys % sampling_table_size         return torch.take_along_dim(sampling_table, indices=ngram_keys, dim=2)      d...

[View in documentation](logits_process.py_docs.md)

### `temp_sequence`

Occurrences: 2

Context: ...isinstance(self.sequence_bias, list):             temp_sequence = self.sequence_bias             self.sequence_bi...

[View in documentation](logits_process.py_docs.md)

### `tensor_len`

Occurrences: 1

Context: ...ata (`torch.LongTensor`):                 (shape, tensor_len)             multiplier (`int`, optional, *option...

[View in documentation](logits_process.py_docs.md)

### `that`

Occurrences: 107

Context: ...  """Abstract base class for all logit processors that can be applied during generation."""      @add_st...

[View in documentation](logits_process.py_docs.md)

### `three_bricks`

Occurrences: 1

Context: ... in         # https://github.com/facebookresearch/three_bricks. We note that the hashing employed in this reposi...

[View in documentation](logits_process.py_docs.md)

### `timestamp_begin`

Occurrences: 11

Context: ...nerate_config.no_timestamps_token_id         self.timestamp_begin = generate_config.no_timestamps_token_id + 1     ...

[View in documentation](logits_process.py_docs.md)

### `timestamp_last`

Occurrences: 3

Context: ...ot penultimate_was_timestamp:                     timestamp_last = timestamps[-1]                 else:           ...

[View in documentation](logits_process.py_docs.md)

### `timestamp_logprob`

Occurrences: 2

Context: ...  for k in range(input_ids.shape[0]):             timestamp_logprob = logprobs[k, self.timestamp_begin :].logsumexp(d...

[View in documentation](logits_process.py_docs.md)

### `token_frequency`

Occurrences: 2

Context: ...beams + group_start_idx             ]             token_frequency = torch.bincount(previous_group_tokens, minlength...

[View in documentation](logits_process.py_docs.md)

### `token_id`

Occurrences: 12

Context: ...quence_ids in self.sequence_bias:             for token_id in sequence_ids:                 if token_id >= v...

[View in documentation](logits_process.py_docs.md)

### `token_mask`

Occurrences: 7

Context: ...             # Prepare token mask                 token_mask = torch.zeros_like(last_scores, dtype=torch.bool)...

[View in documentation](logits_process.py_docs.md)

### `tokenized_prompts`

Occurrences: 2

Context: ...)      >>> # Generation with watermarking     >>> tokenized_prompts = tokenizer(["Once upon a time, "], return_tensor...

[View in documentation](logits_process.py_docs.md)

### `tokenized_word`

Occurrences: 2

Context: ...   ...     for word in word_list:     ...         tokenized_word = tokenizer_with_prefix_space([word], add_special...

[View in documentation](logits_process.py_docs.md)

### `tokenizer_with_prefix_space`

Occurrences: 2

Context: ... the tokenizer is initialized differently     >>> tokenizer_with_prefix_space = AutoTokenizer.from_pretrained("openai-community...

[View in documentation](logits_process.py_docs.md)

### `tokens_list`

Occurrences: 3

Context: ...uence of words into a list of tokens"     ...     tokens_list = []     ...     for word in word_list:     ...  ...

[View in documentation](logits_process.py_docs.md)

### `tokens_to_remove`

Occurrences: 2

Context: ... a probability less than the scaled min_p         tokens_to_remove = probs < scaled_min_p          sorted_indices = ...

[View in documentation](logits_process.py_docs.md)

### `top_h`

Occurrences: 9

Context: ...tps://arxiv.org/abs/2509.02510      Args:         top_h (`float`):             Scaling coefficient for th...

[View in documentation](logits_process.py_docs.md)

### `top_idx`

Occurrences: 3

Context: ...d indices for the whole batch         top_logits, top_idx = torch.topk(scores, top_n, dim=-1, largest=True,...

[View in documentation](logits_process.py_docs.md)

### `top_k`

Occurrences: 21

Context: ...er`] and [`TopPLogitsWarper`].      Args:         top_k (`int`):             The number of highest probab...

[View in documentation](logits_process.py_docs.md)

### `top_k_indices`

Occurrences: 2

Context: ...k based on the combined CFG output             _, top_k_indices = torch.topk(scores_processed, k=self.guidance_to...

[View in documentation](logits_process.py_docs.md)

### `top_k_mask`

Occurrences: 4

Context: ...essed, k=self.guidance_top_k, dim=-1)             top_k_mask = torch.ones_like(scores_processed, dtype=torch.b...

[View in documentation](logits_process.py_docs.md)

### `top_logit_indices`

Occurrences: 3

Context: ...ape[-1])          # Sample highest tokens         top_logit_indices = torch.argmax(scores, dim=-1)          # 2. Forc...

[View in documentation](logits_process.py_docs.md)

### `top_logits`

Occurrences: 2

Context: ...-k logits and indices for the whole batch         top_logits, top_idx = torch.topk(scores, top_n, dim=-1, larg...

[View in documentation](logits_process.py_docs.md)

### `top_n`

Occurrences: 6

Context: ...low down generation. Default is 100.         self.top_n = 100          self.top_h = top_h         self.fi...

[View in documentation](logits_process.py_docs.md)

### `top_p`

Occurrences: 18

Context: ...er`] and [`TopKLogitsWarper`].      Args:         top_p (`float`):             If set to < 1, only the sm...

[View in documentation](logits_process.py_docs.md)

### `top_probs`

Occurrences: 2

Context: ... top token for each sequence in the batch         top_probs, _ = probs.max(dim=-1, keepdim=True)         # Ca...

[View in documentation](logits_process.py_docs.md)

### `torch`

Occurrences: 360

Context: ...CKING, Optional, Union  import numpy as np import torch  from ..pytorch_utils import isin_mps_friendly fr...

[View in documentation](logits_process.py_docs.md)

### `transformers`

Occurrences: 39

Context: ...nsors.      Examples:      ```python     >>> from transformers import AutoModelForCausalLM, AutoTokenizer      >...

[View in documentation](logits_process.py_docs.md)

### `typical_p`

Occurrences: 4

Context: ...optional*, defaults to 0.9):             Value of typical_p between 0 and 1 inclusive, defaults to 0.9.      ...

[View in documentation](logits_process.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om collections.abc import Callable, Iterable from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](logits_process.py_docs.md)

### `uncond_logits`

Occurrences: 5

Context: ...d_bsz = scores.shape[0] // 2         cond_logits, uncond_logits = scores.split(unguided_bsz, dim=0)         score...

[View in documentation](logits_process.py_docs.md)

### `unconditional_attention_mask`

Occurrences: 3

Context: ...            the last token of the prompt.         unconditional_attention_mask (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](logits_process.py_docs.md)

### `unconditional_context`

Occurrences: 18

Context: ...nce_scale         self.model = model         self.unconditional_context = {             "input_ids": unconditional_ids,  ...

[View in documentation](logits_process.py_docs.md)

### `unconditional_ids`

Occurrences: 5

Context: ...omputed internally by prompting `model` with the `unconditional_ids` branch.      See [the paper](https://huggingface...

[View in documentation](logits_process.py_docs.md)

### `unconditional_logits`

Occurrences: 3

Context: ...self.get_unconditional_logits(input_ids)          unconditional_logits = torch.nn.functional.log_softmax(logits[:, -1], ...

[View in documentation](logits_process.py_docs.md)

### `unguided_bsz`

Occurrences: 4

Context: ...ape[0]} for the input ids."             )         unguided_bsz = scores.shape[0] // 2         cond_logits, uncon...

[View in documentation](logits_process.py_docs.md)

### `unique_tokens`

Occurrences: 2

Context: ...     if input_ids.dim() == 1:                     unique_tokens = torch.unique(input_ids)                     tok...

[View in documentation](logits_process.py_docs.md)

### `update_scores`

Occurrences: 2

Context: ...           device=self.device,         )      def update_scores(self, scores: torch.FloatTensor, g_values: torch....

[View in documentation](logits_process.py_docs.md)

### `updated_scores`

Occurrences: 2

Context: ...op_k, depth]          # 4. Modify scores.         updated_scores = self.update_scores(scores, g_values)         # ...

[View in documentation](logits_process.py_docs.md)

### `updated_watermarked_scores`

Occurrences: 2

Context: ...y),             dim=1,         )[:, :-1]          updated_watermarked_scores = torch.where(             is_repeated_context,  ...

[View in documentation](logits_process.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...    Attention mask for unconditional_ids.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](logits_process.py_docs.md)

### `vocab_permutation`

Occurrences: 2

Context: ...gTensor:         self.set_seed(input_seq)         vocab_permutation = torch.randperm(self.vocab_size, device=input_se...

[View in documentation](logits_process.py_docs.md)

### `vocab_size`

Occurrences: 30

Context: ...`torch.FloatTensor` of shape `(batch_size, config.vocab_size)`):             Prediction scores of a language m...

[View in documentation](logits_process.py_docs.md)

### `vocab_tensor`

Occurrences: 8

Context: ... torch.FloatTensor) -> torch.FloatTensor:         vocab_tensor = torch.arange(scores.shape[-1], device=scores.de...

[View in documentation](logits_process.py_docs.md)

### `vocabulary_size`

Occurrences: 4

Context: ...riables(self, scores: torch.FloatTensor):         vocabulary_size = scores.shape[-1]          # Check biased tokens...

[View in documentation](logits_process.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...beams: int, num_beam_groups: int):         logger.warning_once(             "`HammingDiversityLogitsProcessor` i...

[View in documentation](logits_process.py_docs.md)

### `watermarked_text`

Occurrences: 1

Context: ..._sample=True, max_new_tokens=10     ... )     >>> watermarked_text = tokenizer.batch_decode(output_sequences, skip_s...

[View in documentation](logits_process.py_docs.md)

### `watermarking_config`

Occurrences: 8

Context: ...ou\'re'      >>> # watermarked generation     >>> watermarking_config = WatermarkingConfig(bias=2.5, context_width=2, s...

[View in documentation](logits_process.py_docs.md)

### `without_timestamps`

Occurrences: 1

Context: ...  # suppress <|notimestamps|> which is handled by without_timestamps         scores_processed = scores.clone()        ...

[View in documentation](logits_process.py_docs.md)

### `word_list`

Occurrences: 3

Context: ...efix_space=True)       >>> def get_tokens_as_list(word_list):     ...     "Converts a sequence of words into ...

[View in documentation](logits_process.py_docs.md)

### `zeros_like`

Occurrences: 6

Context: ...are token mask                 token_mask = torch.zeros_like(last_scores, dtype=torch.bool)                 cu...

[View in documentation](logits_process.py_docs.md)

