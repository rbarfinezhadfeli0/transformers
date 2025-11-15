# Keywords: utils.py

**File**: `src/transformers/generation/utils.py`
**Keywords extracted**: 632

---

## Keyword Index

### `AlignDevicesHook`

Occurrences: 2

Context: ...ate_available():     from accelerate.hooks import AlignDevicesHook, add_hook_to_module   # Variable names used to ho...

[View in documentation](utils.py_docs.md)

### `AssistantVocabTranslatorCache`

Occurrences: 2

Context: ...logging, ) from .candidate_generator import (     AssistantVocabTranslatorCache,     AssistedCandidateGenerator,     AssistedCand...

[View in documentation](utils.py_docs.md)

### `AssistedCandidateGenerator`

Occurrences: 2

Context: ...r import (     AssistantVocabTranslatorCache,     AssistedCandidateGenerator,     AssistedCandidateGeneratorDifferentTokenizer...

[View in documentation](utils.py_docs.md)

### `AssistedCandidateGeneratorDifferentTokenizers`

Occurrences: 2

Context: ...nslatorCache,     AssistedCandidateGenerator,     AssistedCandidateGeneratorDifferentTokenizers,     CandidateGenerator,     EarlyExitCandidateGe...

[View in documentation](utils.py_docs.md)

### `BarkModel`

Occurrences: 2

Context: ...on-related automation in our codebase;         - `BarkModel` has a custom `generate` method and one of its in...

[View in documentation](utils.py_docs.md)

### `BarkSemanticModel`

Occurrences: 1

Context: ...features         elif self.__class__.__name__ == "BarkSemanticModel":             vocab_size = self.config.output_voc...

[View in documentation](utils.py_docs.md)

### `BaseStreamer`

Occurrences: 7

Context: ...reTrainedTokenizerBase     from .streamers import BaseStreamer  logger = logging.get_logger(__name__)  if is_acc...

[View in documentation](utils.py_docs.md)

### `Beam`

Occurrences: 11

Context: ... returned when `output_scores=True`):             Beam transition scores for each vocabulary token at ea...

[View in documentation](utils.py_docs.md)

### `BlipForQuestionAnswering`

Occurrences: 2

Context: ...blic             methods in the mixin;         - `BlipForQuestionAnswering` has a custom `generate` method that approximatel...

[View in documentation](utils.py_docs.md)

### `Callable`

Occurrences: 10

Context: ...rt os import warnings from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](utils.py_docs.md)

### `CandidateGenerator`

Occurrences: 3

Context: ...ssistedCandidateGeneratorDifferentTokenizers,     CandidateGenerator,     EarlyExitCandidateGenerator,     PromptLooku...

[View in documentation](utils.py_docs.md)

### `CompileConfig`

Occurrences: 1

Context: ... 2 and a static cache, you cannot use the option `CompileConfig(fullgraph=True)` as "                         "FA...

[View in documentation](utils.py_docs.md)

### `ConfidenceCriteria`

Occurrences: 2

Context: ...Processor, ) from .stopping_criteria import (     ConfidenceCriteria,     EosTokenCriteria,     MaxLengthCriteria,    ...

[View in documentation](utils.py_docs.md)

### `ContinuousMixin`

Occurrences: 2

Context: ...enerationMode, ) from .continuous_batching import ContinuousMixin from .logits_process import (     EncoderNoRepeat...

[View in documentation](utils.py_docs.md)

### `DeepSpeed`

Occurrences: 4

Context: ... to `True` if using `FullyShardedDataParallel` or DeepSpeed ZeRO Stage 3 with multiple GPUs to avoid         ...

[View in documentation](utils.py_docs.md)

### `DynamicCache`

Occurrences: 6

Context: ...rt nn  from ..cache_utils import (     Cache,     DynamicCache,     EncoderDecoderCache,     QuantizedCache,    ...

[View in documentation](utils.py_docs.md)

### `EarlyExitCandidateGenerator`

Occurrences: 2

Context: ...rDifferentTokenizers,     CandidateGenerator,     EarlyExitCandidateGenerator,     PromptLookupCandidateGenerator,     Universa...

[View in documentation](utils.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...e_utils import (     Cache,     DynamicCache,     EncoderDecoderCache,     QuantizedCache,     StaticCache, ) from ..dy...

[View in documentation](utils.py_docs.md)

### `EncoderRepetitionPenaltyLogitsProcessor`

Occurrences: 2

Context: ...rt (     EncoderNoRepeatNGramLogitsProcessor,     EncoderRepetitionPenaltyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,   ...

[View in documentation](utils.py_docs.md)

### `EosTokenCriteria`

Occurrences: 2

Context: ...ing_criteria import (     ConfidenceCriteria,     EosTokenCriteria,     MaxLengthCriteria,     MaxTimeCriteria,     ...

[View in documentation](utils.py_docs.md)

### `EpsilonLogitsWarper`

Occurrences: 2

Context: ...     EncoderRepetitionPenaltyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthP...

[View in documentation](utils.py_docs.md)

### `EtaLogitsWarper`

Occurrences: 2

Context: ...altyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthPenalty,     ForcedBOS...

[View in documentation](utils.py_docs.md)

### `ExponentialDecayLengthPenalty`

Occurrences: 2

Context: ...    EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthPenalty,     ForcedBOSTokenLogitsProcessor,     ForcedEOS...

[View in documentation](utils.py_docs.md)

### `ExtensionsTrie`

Occurrences: 2

Context: ...sin_mps_friendly from ..tokenization_utils import ExtensionsTrie from ..utils import (     ModelOutput,     Transf...

[View in documentation](utils.py_docs.md)

### `FloatTensor`

Occurrences: 79

Context: ... the `eos_token_id`.         scores (`tuple(torch.FloatTensor)` *optional*, returned when `output_scores=True`)...

[View in documentation](utils.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 4

Context: ...g will be set                 to `True` if using `FullyShardedDataParallel` or DeepSpeed ZeRO Stage 3 with multiple GPUs to ...

[View in documentation](utils.py_docs.md)

### `GPT2Tokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import GPT2Tokenizer, AutoModelForCausalLM         >>> import numpy as...

[View in documentation](utils.py_docs.md)

### `GenerateBeamDecoderOnlyOutput`

Occurrences: 6

Context: ...values: Optional[Cache] = None   @dataclass class GenerateBeamDecoderOnlyOutput(ModelOutput):     """     Outputs of decoder-only...

[View in documentation](utils.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 6

Context: ...values: Optional[Cache] = None   @dataclass class GenerateBeamEncoderDecoderOutput(ModelOutput):     """     Outputs of encoder-deco...

[View in documentation](utils.py_docs.md)

### `GenerateBeamOutput`

Occurrences: 3

Context: ...eDecoderOnlyOutput, GenerateEncoderDecoderOutput] GenerateBeamOutput = Union[GenerateBeamDecoderOnlyOutput, GenerateBe...

[View in documentation](utils.py_docs.md)

### `GenerateDecoderOnlyOutput`

Occurrences: 9

Context: ...ty/constrained-beam-search", }   @dataclass class GenerateDecoderOnlyOutput(ModelOutput):     """     Outputs of decoder-only...

[View in documentation](utils.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 9

Context: ...values: Optional[Cache] = None   @dataclass class GenerateEncoderDecoderOutput(ModelOutput):     """     Outputs of encoder-deco...

[View in documentation](utils.py_docs.md)

### `GenerateNonBeamOutput`

Occurrences: 4

Context: ...lues: Optional[Cache] = None   # Typing shortcuts GenerateNonBeamOutput = Union[GenerateDecoderOnlyOutput, GenerateEncode...

[View in documentation](utils.py_docs.md)

### `GenerateOutput`

Occurrences: 2

Context: ...oderOnlyOutput, GenerateBeamEncoderDecoderOutput] GenerateOutput = Union[GenerateNonBeamOutput, GenerateBeamOutput...

[View in documentation](utils.py_docs.md)

### `GenerationConfig`

Occurrences: 29

Context: ...MENTATIONS,     STATIC_CACHE_IMPLEMENTATIONS,     GenerationConfig,     GenerationMode, ) from .continuous_batching ...

[View in documentation](utils.py_docs.md)

### `GenerationMixin`

Occurrences: 15

Context: ...enerateNonBeamOutput, GenerateBeamOutput]   class GenerationMixin(ContinuousMixin):     """     A class containing ...

[View in documentation](utils.py_docs.md)

### `GenerationMode`

Occurrences: 17

Context: ..._CACHE_IMPLEMENTATIONS,     GenerationConfig,     GenerationMode, ) from .continuous_batching import ContinuousMix...

[View in documentation](utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...eam Authors, Facebook AI Research authors and The HuggingFace Inc. team. # Copyright (c) 2020, NVIDIA CORPORATI...

[View in documentation](utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...mum_quanto_available():                     raise ImportError(                         "You need to install opt...

[View in documentation](utils.py_docs.md)

### `InfNanRemoveLogitsProcessor`

Occurrences: 2

Context: ...Processor,     ForcedEOSTokenLogitsProcessor,     InfNanRemoveLogitsProcessor,     LogitNormalization,     LogitsProcessorList,...

[View in documentation](utils.py_docs.md)

### `LogitNormalization`

Occurrences: 3

Context: ...tsProcessor,     InfNanRemoveLogitsProcessor,     LogitNormalization,     LogitsProcessorList,     MinLengthLogitsProc...

[View in documentation](utils.py_docs.md)

### `LogitsProcessor`

Occurrences: 4

Context: ...orList`] list object that contains all relevant [`LogitsProcessor`]         instances used to modify the scores of ...

[View in documentation](utils.py_docs.md)

### `LogitsProcessorList`

Occurrences: 21

Context: ...emoveLogitsProcessor,     LogitNormalization,     LogitsProcessorList,     MinLengthLogitsProcessor,     MinNewTokensLe...

[View in documentation](utils.py_docs.md)

### `LogitsWarpers`

Occurrences: 1

Context: ...essor)          # Processors previously known as `LogitsWarpers`, only applied with sampling strategies         i...

[View in documentation](utils.py_docs.md)

### `LongTensor`

Occurrences: 58

Context: ...eam methods.      Args:         sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](utils.py_docs.md)

### `MaxLengthCriteria`

Occurrences: 2

Context: ...    ConfidenceCriteria,     EosTokenCriteria,     MaxLengthCriteria,     MaxTimeCriteria,     StoppingCriteria,     S...

[View in documentation](utils.py_docs.md)

### `MaxTimeCriteria`

Occurrences: 2

Context: ...     EosTokenCriteria,     MaxLengthCriteria,     MaxTimeCriteria,     StoppingCriteria,     StoppingCriteriaList, ...

[View in documentation](utils.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 2

Context: ... LogitNormalization,     LogitsProcessorList,     MinLengthLogitsProcessor,     MinNewTokensLengthLogitsProcessor,     MinPL...

[View in documentation](utils.py_docs.md)

### `MinNewTokensLengthLogitsProcessor`

Occurrences: 2

Context: ...sProcessorList,     MinLengthLogitsProcessor,     MinNewTokensLengthLogitsProcessor,     MinPLogitsWarper,     NoBadWordsLogitsProces...

[View in documentation](utils.py_docs.md)

### `ModelOutput`

Occurrences: 12

Context: ...s import ExtensionsTrie from ..utils import (     ModelOutput,     TransformersKwargs,     is_accelerate_availa...

[View in documentation](utils.py_docs.md)

### `MoshiDepthDecoder`

Occurrences: 1

Context: ...cial cases         if self.__class__.__name__ == "MoshiDepthDecoder":             vocab_size = self.config.audio_voca...

[View in documentation](utils.py_docs.md)

### `MusicgenForConditionalGeneration`

Occurrences: 1

Context: ...r = getattr(self, "encoder", None)             # `MusicgenForConditionalGeneration` has `text_encoder` and `audio_encoder`.         ...

[View in documentation](utils.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 2

Context: ...sLengthLogitsProcessor,     MinPLogitsWarper,     NoBadWordsLogitsProcessor,     NoRepeatNGramLogitsProcessor,     PrefixCons...

[View in documentation](utils.py_docs.md)

### `NotImplementedError`

Occurrences: 6

Context: ...pping_criteria is not None:                 raise NotImplementedError(                     f"stopping_criteria is not s...

[View in documentation](utils.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...rained_model_name_or_path: Optional[Union[str, os.PathLike]] = None,         trust_remote_code: Optional[boo...

[View in documentation](utils.py_docs.md)

### `PreTrainedModel`

Occurrences: 7

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..tokenization_utils_base import PreTrai...

[View in documentation](utils.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 10

Context: ...edModel     from ..tokenization_utils_base import PreTrainedTokenizerBase     from .streamers import BaseStreamer  logger =...

[View in documentation](utils.py_docs.md)

### `PrefixConstrainedLogitsProcessor`

Occurrences: 2

Context: ...sProcessor,     NoRepeatNGramLogitsProcessor,     PrefixConstrainedLogitsProcessor,     RepetitionPenaltyLogitsProcessor,     Sequen...

[View in documentation](utils.py_docs.md)

### `PromptLookupCandidateGenerator`

Occurrences: 2

Context: ...teGenerator,     EarlyExitCandidateGenerator,     PromptLookupCandidateGenerator,     UniversalSpeculativeDecodingGenerator,     _...

[View in documentation](utils.py_docs.md)

### `QuantizedCache`

Occurrences: 2

Context: ...e,     DynamicCache,     EncoderDecoderCache,     QuantizedCache,     StaticCache, ) from ..dynamic_module_utils i...

[View in documentation](utils.py_docs.md)

### `RecurrentGemma`

Occurrences: 1

Context: ...eorder_cache` exists for special models like RAG, RecurrentGemma etc.             if model_kwargs.get("past_key_va...

[View in documentation](utils.py_docs.md)

### `ReduceOp`

Occurrences: 1

Context: ... dist.all_reduce(this_peer_finished_flag, op=dist.ReduceOp.SUM)             # did all peers finish? the redu...

[View in documentation](utils.py_docs.md)

### `RepetitionPenaltyLogitsProcessor`

Occurrences: 2

Context: ...cessor,     PrefixConstrainedLogitsProcessor,     RepetitionPenaltyLogitsProcessor,     SequenceBiasLogitsProcessor,     SuppressTok...

[View in documentation](utils.py_docs.md)

### `SequenceBiasLogitsProcessor`

Occurrences: 2

Context: ...cessor,     RepetitionPenaltyLogitsProcessor,     SequenceBiasLogitsProcessor,     SuppressTokensAtBeginLogitsProcessor,     Su...

[View in documentation](utils.py_docs.md)

### `SoftMax`

Occurrences: 6

Context: ...ing head (scores for each vocabulary token before SoftMax)             at each generation step. Tuple of `t...

[View in documentation](utils.py_docs.md)

### `StaticCache`

Occurrences: 3

Context: ...     EncoderDecoderCache,     QuantizedCache,     StaticCache, ) from ..dynamic_module_utils import (     check...

[View in documentation](utils.py_docs.md)

### `StopStringCriteria`

Occurrences: 2

Context: ...  StoppingCriteria,     StoppingCriteriaList,     StopStringCriteria, )   if TYPE_CHECKING:     from ..modeling_utils ...

[View in documentation](utils.py_docs.md)

### `StoppingCriteria`

Occurrences: 5

Context: ...,     MaxLengthCriteria,     MaxTimeCriteria,     StoppingCriteria,     StoppingCriteriaList,     StopStringCriteria...

[View in documentation](utils.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 19

Context: ...a,     MaxTimeCriteria,     StoppingCriteria,     StoppingCriteriaList,     StopStringCriteria, )   if TYPE_CHECKING:   ...

[View in documentation](utils.py_docs.md)

### `SuppressTokensAtBeginLogitsProcessor`

Occurrences: 2

Context: ...tsProcessor,     SequenceBiasLogitsProcessor,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     Temperatu...

[View in documentation](utils.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 2

Context: ...or,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     TemperatureLogitsWarper,     TopHLogitsWarpe...

[View in documentation](utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...m dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  import torch import torch....

[View in documentation](utils.py_docs.md)

### `TemperatureLogitsWarper`

Occurrences: 2

Context: ...Processor,     SuppressTokensLogitsProcessor,     TemperatureLogitsWarper,     TopHLogitsWarper,     TopKLogitsWarper,     ...

[View in documentation](utils.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...nsTrie from ..utils import (     ModelOutput,     TransformersKwargs,     is_accelerate_available,     is_hqq_availabl...

[View in documentation](utils.py_docs.md)

### `TypicalLogitsWarper`

Occurrences: 2

Context: ...,     TopKLogitsWarper,     TopPLogitsWarper,     TypicalLogitsWarper,     UnbatchedClassifierFreeGuidanceLogitsProcess...

[View in documentation](utils.py_docs.md)

### `UnbatchedClassifierFreeGuidanceLogitsProcessor`

Occurrences: 2

Context: ...   TopPLogitsWarper,     TypicalLogitsWarper,     UnbatchedClassifierFreeGuidanceLogitsProcessor, ) from .stopping_criteria import (     Confidenc...

[View in documentation](utils.py_docs.md)

### `UniversalSpeculativeDecodingGenerator`

Occurrences: 2

Context: ...enerator,     PromptLookupCandidateGenerator,     UniversalSpeculativeDecodingGenerator,     _prepare_attention_mask,     _prepare_token_...

[View in documentation](utils.py_docs.md)

### `UserWarning`

Occurrences: 7

Context: ...te`, ignoring the argument.",                     UserWarning,                 )         if generation_config.r...

[View in documentation](utils.py_docs.md)

### `ValueError`

Occurrences: 30

Context: ...ot None and inputs is not None:             raise ValueError(                 f"`inputs`: {inputs}` were passe...

[View in documentation](utils.py_docs.md)

### `_all_`

Occurrences: 1

Context: ... defined.          # Gather the top K scores from _all_ beams.         if do_sample:             topk_ind...

[View in documentation](utils.py_docs.md)

### `_assisted_decoding`

Occurrences: 2

Context: ...search",     GenerationMode.ASSISTED_GENERATION: "_assisted_decoding",     # Deprecated methods     GenerationMode.DOL...

[View in documentation](utils.py_docs.md)

### `_beam_search`

Occurrences: 3

Context: ...ARCH: "_sample",     GenerationMode.BEAM_SEARCH: "_beam_search",     GenerationMode.BEAM_SAMPLE: "_beam_search",...

[View in documentation](utils.py_docs.md)

### `_beam_search_has_unfinished_sequences`

Occurrences: 2

Context: ...keepdim=True         )      @staticmethod     def _beam_search_has_unfinished_sequences(         is_early_stop_heuristic_unsatisfied: tor...

[View in documentation](utils.py_docs.md)

### `_cache_dependant_input_preparation`

Occurrences: 3

Context: ...         return custom_generate_function      def _cache_dependant_input_preparation(         self,         input_ids: torch.LongTenso...

[View in documentation](utils.py_docs.md)

### `_cache_dependant_input_preparation_exporting`

Occurrences: 2

Context: ..._torchdynamo_exporting():             return self._cache_dependant_input_preparation_exporting(input_ids, inputs_embeds, cache_position)        ...

[View in documentation](utils.py_docs.md)

### `_check_early_stop_heuristic`

Occurrences: 2

Context: ...return gathered_tensor      @staticmethod     def _check_early_stop_heuristic(         is_early_stop_heuristic_unsatisfied: tor...

[View in documentation](utils.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ...      return input_ids, model_kwargs          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](utils.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 2

Context: ...nput_ids, model_kwargs      @staticmethod     def _expand_inputs_for_generation(         expand_size: int = 1,         is_encoder...

[View in documentation](utils.py_docs.md)

### `_extract_generation_mode_kwargs`

Occurrences: 2

Context: ...epo}."             )         return repo      def _extract_generation_mode_kwargs(         self,         custom_generate,         k...

[View in documentation](utils.py_docs.md)

### `_flatten_beam_dim`

Occurrences: 7

Context: ...      return input_ids      @staticmethod     def _flatten_beam_dim(tensor: torch.Tensor) -> torch.Tensor:         ""...

[View in documentation](utils.py_docs.md)

### `_gather_beams`

Occurrences: 10

Context: ...um_beams] + shape[1:])      @staticmethod     def _gather_beams(tensor: torch.Tensor, beam_indices: torch.Tensor)...

[View in documentation](utils.py_docs.md)

### `_get_cache`

Occurrences: 2

Context: ...che_position         return model_kwargs      def _get_cache(self, cache_implementation: str, batch_size: int,...

[View in documentation](utils.py_docs.md)

### `_get_candidate_generator`

Occurrences: 2

Context: ..._positions))         return model_kwargs      def _get_candidate_generator(         self,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `_get_deprecated_gen_repo`

Occurrences: 2

Context: ...raph = False          return can_compile      def _get_deprecated_gen_repo(         self,         generation_mode: Generatio...

[View in documentation](utils.py_docs.md)

### `_get_initial_cache_position`

Occurrences: 3

Context: ...  return generation_config, model_kwargs      def _get_initial_cache_position(self, seq_length, device, model_kwargs):         ...

[View in documentation](utils.py_docs.md)

### `_get_logits_processor`

Occurrences: 2

Context: ...    )         return candidate_generator      def _get_logits_processor(         self,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `_get_running_beams_for_next_iteration`

Occurrences: 2

Context: ...ing_sequences, topk_running_beam_indices      def _get_running_beams_for_next_iteration(         self,         topk_log_probs: torch.Tens...

[View in documentation](utils.py_docs.md)

### `_get_stopping_criteria`

Occurrences: 2

Context: ...rmalization())         return processors      def _get_stopping_criteria(         self,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `_get_top_k_continuations`

Occurrences: 2

Context: ...& exists_open_beam & valid_continuations      def _get_top_k_continuations(         self,         accumulated_log_probs: tor...

[View in documentation](utils.py_docs.md)

### `_has_unfinished_sequences`

Occurrences: 4

Context: ...kwargs,         )          return result      def _has_unfinished_sequences(self, this_peer_finished: bool, synced_gpus: bool...

[View in documentation](utils.py_docs.md)

### `_maybe_initialize_input_ids_for_generation`

Occurrences: 3

Context: ...                 model_kwargs["input_ids"] = self._maybe_initialize_input_ids_for_generation(                     inputs, bos_token_id, model_...

[View in documentation](utils.py_docs.md)

### `_merge_criteria_processor_list`

Occurrences: 3

Context: ...order of the processors         processors = self._merge_criteria_processor_list(processors, logits_processor)          # Processo...

[View in documentation](utils.py_docs.md)

### `_prefill`

Occurrences: 3

Context: ...  prefill_consumed = False         outputs = self._prefill(input_ids, generation_config, model_kwargs)      ...

[View in documentation](utils.py_docs.md)

### `_prepare_attention_mask_for_generation`

Occurrences: 2

Context: ...long, device=self.device) * bos_token_id      def _prepare_attention_mask_for_generation(         self,         inputs_tensor: torch.Tenso...

[View in documentation](utils.py_docs.md)

### `_prepare_cache_for_generation`

Occurrences: 2

Context: ...      "lfm2_vl",             ]         )      def _prepare_cache_for_generation(         self,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `_prepare_decoder_input_ids_for_generation`

Occurrences: 2

Context: ...ype: ignore          return model_kwargs      def _prepare_decoder_input_ids_for_generation(         self,         batch_size: int,         m...

[View in documentation](utils.py_docs.md)

### `_prepare_encoder_decoder_kwargs_for_generation`

Occurrences: 2

Context: ...         )         return attention_mask      def _prepare_encoder_decoder_kwargs_for_generation(         self,         inputs_tensor: torch.Tenso...

[View in documentation](utils.py_docs.md)

### `_prepare_generated_length`

Occurrences: 2

Context: ...          UserWarning,                 )      def _prepare_generated_length(         self,         generation_config,        ...

[View in documentation](utils.py_docs.md)

### `_prepare_generation_config`

Occurrences: 3

Context: ...1], 0)          return generation_config      def _prepare_generation_config(         self,         generation_config: Optiona...

[View in documentation](utils.py_docs.md)

### `_prepare_model_inputs`

Occurrences: 2

Context: ...bels", None)         return model_inputs      def _prepare_model_inputs(         self,         inputs: Optional[torch.Ten...

[View in documentation](utils.py_docs.md)

### `_prepare_special_tokens`

Occurrences: 2

Context: ...gnature(self.forward).parameters.keys())      def _prepare_special_tokens(         self,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `_sample`

Occurrences: 5

Context: ...ION_MODES_MAPPING = {     GenerationMode.SAMPLE: "_sample",     GenerationMode.GREEDY_SEARCH: "_sample",   ...

[View in documentation](utils.py_docs.md)

### `_speculative_sampling`

Occurrences: 2

Context: ...t None:                 valid_tokens, n_matches = _speculative_sampling(                     candidate_input_ids,        ...

[View in documentation](utils.py_docs.md)

### `_split_model_outputs`

Occurrences: 6

Context: ...coder:                         cross_attentions = _split_model_outputs(                             cross_attentions, ou...

[View in documentation](utils.py_docs.md)

### `_supports_default_dynamic_cache`

Occurrences: 3

Context: ...     return self._cache      @classmethod     def _supports_default_dynamic_cache(cls) -> bool:         """         Return `True` i...

[View in documentation](utils.py_docs.md)

### `_supports_logits_to_keep`

Occurrences: 2

Context: ...,  # cross-attention cache             )      def _supports_logits_to_keep(self) -> bool:         """         Return True if...

[View in documentation](utils.py_docs.md)

### `_tensor_or_none`

Occurrences: 5

Context: ...  # Convert special tokens to tensors         def _tensor_or_none(token, device=None):             if token is None...

[View in documentation](utils.py_docs.md)

### `_unflatten_beam_dim`

Occurrences: 4

Context: ...shape[1]] + shape[2:])      @staticmethod     def _unflatten_beam_dim(tensor: torch.Tensor, batch_size: int, num_beams:...

[View in documentation](utils.py_docs.md)

### `_update_finished_beams`

Occurrences: 2

Context: ...unning_beam_scores, running_beam_indices      def _update_finished_beams(         self,         sequences: torch.Tensor,  ...

[View in documentation](utils.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 4

Context: ...          return input_ids, model_kwargs      def _update_model_kwargs_for_generation(         self,         outputs: ModelOutput,     ...

[View in documentation](utils.py_docs.md)

### `_valid_auto_compile_criteria`

Occurrences: 3

Context: ...oken_tensor = decoder_start_token_tensor      def _valid_auto_compile_criteria(self, model_kwargs: dict[str, Any], generation_co...

[View in documentation](utils.py_docs.md)

### `_validate_generated_length`

Occurrences: 2

Context: ...lso show up in this list)"             )      def _validate_generated_length(self, generation_config, input_ids_length, has_de...

[View in documentation](utils.py_docs.md)

### `_validate_generation_mode`

Occurrences: 2

Context: ...k] = 0          return transition_scores      def _validate_generation_mode(self, generation_mode, generation_config, generat...

[View in documentation](utils.py_docs.md)

### `_validate_model_kwargs`

Occurrences: 2

Context: ... {doc_reference}."                     )      def _validate_model_kwargs(self, model_kwargs: dict[str, Any]):         """V...

[View in documentation](utils.py_docs.md)

### `accelerate.hooks`

Occurrences: 1

Context: ...__name__)  if is_accelerate_available():     from accelerate.hooks import AlignDevicesHook, add_hook_to_module   # V...

[View in documentation](utils.py_docs.md)

### `accepts_attention_mask`

Occurrences: 2

Context: ... is not None else StoppingCriteriaList()          accepts_attention_mask = "attention_mask" in set(inspect.signature(self....

[View in documentation](utils.py_docs.md)

### `accumulated_log_probs`

Occurrences: 5

Context: ...f _get_top_k_continuations(         self,         accumulated_log_probs: torch.Tensor,         running_sequences: torch.T...

[View in documentation](utils.py_docs.md)

### `add_hook_to_module`

Occurrences: 2

Context: ...   from accelerate.hooks import AlignDevicesHook, add_hook_to_module   # Variable names used to hold the cache at gene...

[View in documentation](utils.py_docs.md)

### `added_len`

Occurrences: 3

Context: ...plit_model_outputs(outputs, new_outputs, cur_len, added_len, is_decoder_attention=False):     """     Given t...

[View in documentation](utils.py_docs.md)

### `adjust_generation_fn`

Occurrences: 1

Context: ...xt output     output_modalities = "text"      def adjust_generation_fn(         self,         generation_config,        ...

[View in documentation](utils.py_docs.md)

### `all_model_devices`

Occurrences: 4

Context: ...   if hasattr(self, "hf_device_map"):             all_model_devices = set(self.hf_device_map.values())             # ...

[View in documentation](utils.py_docs.md)

### `all_reduce`

Occurrences: 1

Context: ....0 if we finished, 1.0 otherwise             dist.all_reduce(this_peer_finished_flag, op=dist.ReduceOp.SUM)   ...

[View in documentation](utils.py_docs.md)

### `all_scores`

Occurrences: 5

Context: ...       )          # 2. init output tuples         all_scores = () if (return_dict_in_generate and output_score...

[View in documentation](utils.py_docs.md)

### `alt_tok`

Occurrences: 2

Context: ...                 (tokenizer.convert_tokens_to_ids(alt_tok),): 10.0 for alt_tok in vocab_trie.extensions(pre...

[View in documentation](utils.py_docs.md)

### `are_equal`

Occurrences: 2

Context: ...) if attr in attributes_to_check]                 are_equal = all(                     getattr(self.config, a...

[View in documentation](utils.py_docs.md)

### `arguments`

Occurrences: 22

Context: ...   `GenerationMixin.generate` (it has a few extra arguments, and the same output). That function also calls  ...

[View in documentation](utils.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 4

Context: ...ig.is_assistant             and generation_config.assistant_confidence_threshold is not None             and generation_config.ass...

[View in documentation](utils.py_docs.md)

### `assistant_early_exit`

Occurrences: 1

Context: ...sistant_tokenizer))          if generation_config.assistant_early_exit is not None:             candidate_generator = Ea...

[View in documentation](utils.py_docs.md)

### `assistant_model`

Occurrences: 38

Context: ...do_sample=True`         - *assisted decoding* if `assistant_model` or `prompt_lookup_num_tokens` is passed to `.gen...

[View in documentation](utils.py_docs.md)

### `assistant_prune_lm_head`

Occurrences: 1

Context: ...istant_model=assistant_model,                     assistant_prune_lm_head=True,  # prune LM head of assistant model        ...

[View in documentation](utils.py_docs.md)

### `assistant_tokenizer`

Occurrences: 18

Context: ...tional["PreTrainedTokenizerBase"] = None,         assistant_tokenizer: Optional["PreTrainedTokenizerBase"] = None,     ...

[View in documentation](utils.py_docs.md)

### `assisted`

Occurrences: 16

Context: ... if `num_beams>1` and `do_sample=True`         - *assisted decoding* if `assistant_model` or `prompt_lookup_...

[View in documentation](utils.py_docs.md)

### `assisted_generation`

Occurrences: 1

Context: ...   Returns the candidate generator to be used in `assisted_generation`         """         different_tokenizers = all(v...

[View in documentation](utils.py_docs.md)

### `atm_translator`

Occurrences: 3

Context: ...eration_config.do_sample is True:                 atm_translator = AssistantVocabTranslatorCache.get_translator(  ...

[View in documentation](utils.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.LongTensor] = None,         input...

[View in documentation](utils.py_docs.md)

### `attention_mask_from_padding`

Occurrences: 2

Context: ... * is_pad_token_not_equal_to_eos_token_id         attention_mask_from_padding = inputs_tensor.ne(pad_token_id).long()          ...

[View in documentation](utils.py_docs.md)

### `attention_mask_key`

Occurrences: 2

Context: ...der_decoder else attention_mask         )         attention_mask_key = "decoder_attention_mask" if self.config.is_enco...

[View in documentation](utils.py_docs.md)

### `attributes_to_check`

Occurrences: 4

Context: ..._model.config.is_encoder_decoder:                 attributes_to_check = ["encoder_attention_heads", "encoder_ffn_dim", ...

[View in documentation](utils.py_docs.md)

### `audio_encoder`

Occurrences: 1

Context: ...ForConditionalGeneration` has `text_encoder` and `audio_encoder`.             # Also, it has `base_model_prefix =...

[View in documentation](utils.py_docs.md)

### `audio_vocab_size`

Occurrences: 1

Context: ...pthDecoder":             vocab_size = self.config.audio_vocab_size         elif self.__class__.__name__ == "ImageGPT...

[View in documentation](utils.py_docs.md)

### `bad_words_ids`

Occurrences: 2

Context: ...g,                 )         if generation_config.bad_words_ids is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `base_model`

Occurrences: 9

Context: ...l (XXXModel class) or in its decoder.             base_model = getattr(self, self.base_model_prefix, self)    ...

[View in documentation](utils.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...oder.             base_model = getattr(self, self.base_model_prefix, self)             decoder = base_model.get_decod...

[View in documentation](utils.py_docs.md)

### `base_version`

Occurrences: 1

Context: ...arse(self.generation_config.transformers_version).base_version)             if use_model_defaults is True or (  ...

[View in documentation](utils.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s         prompts = [p.strip() for p in tokenizer.batch_decode(input_ids, skip_special_tokens=True)]         inp...

[View in documentation](utils.py_docs.md)

### `batch_id`

Occurrences: 2

Context: ...d. This function takes 2 arguments: the batch ID `batch_id` and                 `input_ids`. It has to retur...

[View in documentation](utils.py_docs.md)

### `batch_ids`

Occurrences: 5

Context: ... enumerate(zip(tail_ids, tail_toks)):             batch_ids = input_ids[batch_idx]             if torch.all(b...

[View in documentation](utils.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...kenizer.decode(t) for t in tail_ids)          for batch_idx, (tail_id, tail_tok) in enumerate(zip(tail_ids, t...

[View in documentation](utils.py_docs.md)

### `batch_modified_indices`

Occurrences: 2

Context: ...=topk_ids.device).view(-1, 1) * num_beams         batch_modified_indices = topk_current_beam_indices + batch_offset       ...

[View in documentation](utils.py_docs.md)

### `batch_offset`

Occurrences: 2

Context: ... real beam index = beam index % num beams         batch_offset = torch.arange(batch_size, device=topk_ids.device...

[View in documentation](utils.py_docs.md)

### `batch_size`

Occurrences: 94

Context: ...         sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             The generated se...

[View in documentation](utils.py_docs.md)

### `batch_size_unflattened`

Occurrences: 2

Context: ...= generation_config.num_return_sequences          batch_size_unflattened, cur_len = input_ids.shape[:2]         batch_size...

[View in documentation](utils.py_docs.md)

### `beam_idx`

Occurrences: 3

Context: ...t("past_key_values") is not None:                 beam_idx = self._flatten_beam_dim(running_beam_indices[......

[View in documentation](utils.py_docs.md)

### `beam_indices`

Occurrences: 45

Context: ...atch_size*num_beams, config.vocab_size)`.         beam_indices (`torch.LongTensor`, *optional*, returned when `o...

[View in documentation](utils.py_docs.md)

### `beam_indices_mask`

Occurrences: 6

Context: .... cut beam_indices to longest beam length         beam_indices_mask = beam_indices < 0         max_beam_length = (1 -...

[View in documentation](utils.py_docs.md)

### `beam_scores`

Occurrences: 17

Context: ...       running_beam_scores: torch.Tensor,         beam_scores: torch.Tensor,         is_sent_finished: torch.Te...

[View in documentation](utils.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...oder_decoder=True`.         """         # 1. init beam_search values         pad_token_id = generation_config._...

[View in documentation](utils.py_docs.md)

### `beam_sequence_indices`

Occurrences: 2

Context: ...ocab size to gather correctly from scores         beam_sequence_indices = beam_indices * self.config.get_text_config().vo...

[View in documentation](utils.py_docs.md)

### `beams_in_batch_are_full`

Occurrences: 2

Context: ... if beam is full and early stopping is on         beams_in_batch_are_full = torch.all(is_sent_finished, axis=-1, keepdims=T...

[View in documentation](utils.py_docs.md)

### `beams_to_keep`

Occurrences: 8

Context: ...prompt_len: int,         do_sample: bool,         beams_to_keep: int,         num_beams: int,         vocab_size:...

[View in documentation](utils.py_docs.md)

### `begin_index`

Occurrences: 5

Context: ...ig.begin_suppress_tokens is not None:             begin_index = input_ids_seq_length             begin_index = ...

[View in documentation](utils.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 2

Context: ...     )             )         if generation_config.begin_suppress_tokens is not None:             begin_index = input_ids_...

[View in documentation](utils.py_docs.md)

### `being`

Occurrences: 6

Context: ...s` may be present in the model kwargs, instead of being the main input (e.g. multimodal model)         if...

[View in documentation](utils.py_docs.md)

### `best_hypothetical_length`

Occurrences: 3

Context: ... == "never" and length_penalty > 0.0:             best_hypothetical_length = max_length - decoder_prompt_len         else:  ...

[View in documentation](utils.py_docs.md)

### `best_possible_running_score`

Occurrences: 2

Context: ...cal_length = cur_len - decoder_prompt_len         best_possible_running_score = running_beam_scores[:, :1] / (best_hypothetical...

[View in documentation](utils.py_docs.md)

### `bos_token_id`

Occurrences: 19

Context: ...   inputs: Optional[torch.Tensor] = None,         bos_token_id: Optional[torch.Tensor] = None,         model_kwa...

[View in documentation](utils.py_docs.md)

### `bos_token_tensor`

Occurrences: 3

Context: ...(token, device=device, dtype=torch.long)          bos_token_tensor = _tensor_or_none(generation_config.bos_token_id,...

[View in documentation](utils.py_docs.md)

### `branch_1`

Occurrences: 2

Context: ...ne the outputs to avoid aliasing.             def branch_1(inputs_embeds, cache_position):                 r...

[View in documentation](utils.py_docs.md)

### `branch_2`

Occurrences: 2

Context: ...che_position.shape[0] :].clone()              def branch_2(input_ids, cache_position):                 retur...

[View in documentation](utils.py_docs.md)

### `branch_3`

Occurrences: 2

Context: ...che_position.shape[0] :].clone()              def branch_3(input_ids, cache_position):                 retur...

[View in documentation](utils.py_docs.md)

### `cache_config`

Occurrences: 7

Context: ...hini-nlp."                     )                  cache_config = generation_config.cache_config if generation_co...

[View in documentation](utils.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...e,         pretrained_model_name_or_path,         cache_dir,         force_download,         proxies,        ...

[View in documentation](utils.py_docs.md)

### `cache_implementation`

Occurrences: 32

Context: ...ndow attention were forced to have             # `cache_implementation="hybrid"` (the static sliding window cache). For ...

[View in documentation](utils.py_docs.md)

### `cache_key`

Occurrences: 21

Context: ...rate:             cache = None             if any(cache_key in model_kwargs for cache_key in ALL_CACHE_NAMES)...

[View in documentation](utils.py_docs.md)

### `cache_name`

Occurrences: 10

Context: ...ast_buckets_states", "mems"):                     cache_name = "past_key_values"                 else:        ...

[View in documentation](utils.py_docs.md)

### `cache_params`

Occurrences: 2

Context: ..._NAMES = [     "past_key_values",  # default     "cache_params",  # mamba-based models     "state",  # rwkv     ...

[View in documentation](utils.py_docs.md)

### `cache_position`

Occurrences: 64

Context: ...puts_embeds: Optional[torch.FloatTensor],         cache_position: Optional[torch.LongTensor],     ) -> tuple[torch...

[View in documentation](utils.py_docs.md)

### `cache_size_limit`

Occurrences: 1

Context: ...cryptic warnings             torch._dynamo.config.cache_size_limit = 64              chunk_size = generation_config....

[View in documentation](utils.py_docs.md)

### `cache_to_check`

Occurrences: 4

Context: ...          if hasattr(self, "_cache"):             cache_to_check = self._cache.self_attention_cache if requires_cr...

[View in documentation](utils.py_docs.md)

### `cache_utils`

Occurrences: 5

Context: ...aging import version from torch import nn  from ..cache_utils import (     Cache,     DynamicCache,     Encoder...

[View in documentation](utils.py_docs.md)

### `can_compile`

Occurrences: 6

Context: ...ast_key_values"].is_compileable         )         can_compile = valid_hardware and using_compilable_cache      ...

[View in documentation](utils.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...te_code,         **kwargs,     ):         if self.can_generate() and generation_config is not None:             ...

[View in documentation](utils.py_docs.md)

### `can_infer_attention_mask`

Occurrences: 3

Context: ...st_elements=pad_token_id).any()         )         can_infer_attention_mask = is_pad_token_in_inputs * is_pad_token_not_equal...

[View in documentation](utils.py_docs.md)

### `candidate_generator`

Occurrences: 14

Context: ...   is_torchdynamo_exporting,     logging, ) from .candidate_generator import (     AssistantVocabTranslatorCache,     A...

[View in documentation](utils.py_docs.md)

### `candidate_input_ids`

Occurrences: 13

Context: ...rator` and move to the correct device             candidate_input_ids, candidate_logits = candidate_generator.get_candi...

[View in documentation](utils.py_docs.md)

### `candidate_kwargs`

Occurrences: 9

Context: ...      # 2.1. Prepare the model inputs             candidate_kwargs = copy.copy(model_kwargs)             candidate_k...

[View in documentation](utils.py_docs.md)

### `candidate_length`

Occurrences: 13

Context: ...s = candidate_logits.to(self.device)              candidate_length = candidate_input_ids.shape[1] - input_ids.shape[...

[View in documentation](utils.py_docs.md)

### `candidate_logits`

Occurrences: 9

Context: ...e correct device             candidate_input_ids, candidate_logits = candidate_generator.get_candidates(input_ids)  ...

[View in documentation](utils.py_docs.md)

### `candidate_new_tokens`

Occurrences: 2

Context: ...kens = new_logits.argmax(dim=-1)                  candidate_new_tokens = candidate_input_ids[:, cur_len:]               ...

[View in documentation](utils.py_docs.md)

### `causal_mask_creation_function`

Occurrences: 7

Context: ...(base_model, "get_decoder") else None             causal_mask_creation_function = getattr(                 base_model, "_prepare_...

[View in documentation](utils.py_docs.md)

### `causes`

Occurrences: 1

Context: ... in model classes.     Inheriting from this class causes the model to have special generation-related beha...

[View in documentation](utils.py_docs.md)

### `check_python_requirements`

Occurrences: 2

Context: ...Cache, ) from ..dynamic_module_utils import (     check_python_requirements,     get_cached_module_file,     get_class_in_mod...

[View in documentation](utils.py_docs.md)

### `chunk_size`

Occurrences: 2

Context: ..._dynamo.config.cache_size_limit = 64              chunk_size = generation_config.prefill_chunk_size           ...

[View in documentation](utils.py_docs.md)

### `class`

Occurrences: 21

Context: ...ommunity/constrained-beam-search", }   @dataclass class GenerateDecoderOnlyOutput(ModelOutput):     """  ...

[View in documentation](utils.py_docs.md)

### `class_name`

Occurrences: 2

Context: ...model.         """          is_hybrid_cache = any(class_name in self.__class__.__name__.lower() for class_name...

[View in documentation](utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ols import inspect import os import warnings from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](utils.py_docs.md)

### `compile_config`

Occurrences: 9

Context: ...a", "xpu"] or bool(             generation_config.compile_config is not None and generation_config.compile_config....

[View in documentation](utils.py_docs.md)

### `compiler_cudagraph_trees`

Occurrences: 1

Context: ...e         # https://pytorch.org/docs/stable/torch.compiler_cudagraph_trees.html#limitations         generation_config._bos_t...

[View in documentation](utils.py_docs.md)

### `compute_transition_scores`

Occurrences: 5

Context: ...append(custom)         return final_list      def compute_transition_scores(         self,         sequences: torch.Tensor,  ...

[View in documentation](utils.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ention_mask,     _prepare_token_type_ids, ) from .configuration_utils import (     ALL_STATIC_CACHE_IMPLEMENTATIONS,   ...

[View in documentation](utils.py_docs.md)

### `construct_processor`

Occurrences: 1

Context: ...            generation_config.watermarking_config.construct_processor(                     self.config.get_text_config(...

[View in documentation](utils.py_docs.md)

### `containing`

Occurrences: 7

Context: ...rationMixin(ContinuousMixin):     """     A class containing all functions for auto-regressive text generation...

[View in documentation](utils.py_docs.md)

### `contiguous_format`

Occurrences: 3

Context: ...ut_ids_key] = input_ids.clone(memory_format=torch.contiguous_format)                 model_inputs["inputs_embeds"] = ...

[View in documentation](utils.py_docs.md)

### `continuous_batching`

Occurrences: 1

Context: ...    GenerationConfig,     GenerationMode, ) from .continuous_batching import ContinuousMixin from .logits_process impor...

[View in documentation](utils.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...") is not None:             space_tok = tokenizer.convert_ids_to_tokens(tokenizer.convert_tokens_to_ids(" "))[0]         ...

[View in documentation](utils.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 3

Context: ...s prefixed with a whitespace         if tokenizer.convert_tokens_to_ids(" ") is not None:             space_tok = tokeniz...

[View in documentation](utils.py_docs.md)

### `copy`

Occurrences: 11

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](utils.py_docs.md)

### `create_masks_for_generate`

Occurrences: 3

Context: ...s_fsdp_managed_module from ..masking_utils import create_masks_for_generate from ..pytorch_utils import isin_mps_friendly fro...

[View in documentation](utils.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...    need_new_cache                 or self._cache.cross_attention_cache.max_cache_len != model_kwargs["encoder_outputs"][...

[View in documentation](utils.py_docs.md)

### `cross_attention_cache_kwargs`

Occurrences: 2

Context: ...f requires_cross_attention_cache:                 cross_attention_cache_kwargs = {                     "config": self.config.get...

[View in documentation](utils.py_docs.md)

### `cross_attentions`

Occurrences: 20

Context: ...ads, generated_length, sequence_length)`.         cross_attentions (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](utils.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...config.         irrelevant_prefix = ["decoder_", "cross_attn", "use_cache"]         encoder_kwargs = {        ...

[View in documentation](utils.py_docs.md)

### `cur_len`

Occurrences: 44

Context: ...equences are already finished         batch_size, cur_len = input_ids.shape[:2]         this_peer_finished ...

[View in documentation](utils.py_docs.md)

### `current_input_length`

Occurrences: 2

Context: ...ues is not None or use_cache:                     current_input_length = (                         model_inputs["inputs_...

[View in documentation](utils.py_docs.md)

### `current_length`

Occurrences: 4

Context: ... for input_chunk in input_chunks:                 current_length = past_length + input_chunk.shape[-1]            ...

[View in documentation](utils.py_docs.md)

### `custom_gen_config_value`

Occurrences: 2

Context: ...generation_config, key, None)                     custom_gen_config_value = getattr(generation_config, key, None)          ...

[View in documentation](utils.py_docs.md)

### `custom_generate`

Occurrences: 25

Context: ...te_code:                 try:                     custom_generate = self.load_custom_generate(                     ...

[View in documentation](utils.py_docs.md)

### `custom_generate_function`

Occurrences: 4

Context: ...ate/requirements.txt", **kwargs         )         custom_generate_function = get_class_in_module("generate", module)        ...

[View in documentation](utils.py_docs.md)

### `custom_generate_kwargs`

Occurrences: 2

Context: ...ationMixin._sample).parameters.keys()             custom_generate_kwargs = inspect.signature(custom_generate).parameters.k...

[View in documentation](utils.py_docs.md)

### `custom_list`

Occurrences: 4

Context: ...gitsProcessorList, StoppingCriteriaList],         custom_list: Union[LogitsProcessorList, StoppingCriteriaList]...

[View in documentation](utils.py_docs.md)

### `cut_idx`

Occurrences: 2

Context: ...efine which indices contributed to scores         cut_idx = sequences.shape[-1] - max_beam_length         i...

[View in documentation](utils.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from dataclasses import dataclass from typing import TYPE_CHECKING...

[View in documentation](utils.py_docs.md)

### `debug_io`

Occurrences: 1

Context: ...rgs.__optional_keys__                 and key != "debug_io"             ):                 unused_model_args...

[View in documentation](utils.py_docs.md)

### `decoder_attention_mask`

Occurrences: 18

Context: ...       attention_mask = (             kwargs.pop("decoder_attention_mask", None) if self.config.is_encoder_decoder else at...

[View in documentation](utils.py_docs.md)

### `decoder_attentions`

Occurrences: 25

Context: ...tch_size, sequence_length, hidden_size)`.         decoder_attentions (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](utils.py_docs.md)

### `decoder_hidden_states`

Occurrences: 25

Context: ...ads, generated_length, sequence_length)`.         decoder_hidden_states (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](utils.py_docs.md)

### `decoder_input_ids`

Occurrences: 18

Context: ...repare base model inputs         input_ids_key = "decoder_input_ids" if self.config.is_encoder_decoder else "input_id...

[View in documentation](utils.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...], dtype=torch.int64).cumsum(0) - 1         elif "decoder_inputs_embeds" in model_kwargs and self.config.is_encoder_decod...

[View in documentation](utils.py_docs.md)

### `decoder_model_args`

Occurrences: 2

Context: ...          if decoder is not None:                 decoder_model_args = set(inspect.signature(decoder.forward).paramete...

[View in documentation](utils.py_docs.md)

### `decoder_position_ids`

Occurrences: 2

Context: ...else "attention_mask"         position_ids_key = "decoder_position_ids" if self.config.is_encoder_decoder else "position...

[View in documentation](utils.py_docs.md)

### `decoder_prompt_len`

Occurrences: 16

Context: ...   cur_len: int,         max_length: int,         decoder_prompt_len: int,         early_stopping: Union[bool, str],  ...

[View in documentation](utils.py_docs.md)

### `decoder_start_token_id`

Occurrences: 23

Context: ...   model_kwargs: dict[str, torch.Tensor],         decoder_start_token_id: torch.Tensor,         device: Optional[torch.dev...

[View in documentation](utils.py_docs.md)

### `decoder_start_token_tensor`

Occurrences: 6

Context: ...ation_config.pad_token_id, device=device)         decoder_start_token_tensor = _tensor_or_none(generation_config.decoder_start...

[View in documentation](utils.py_docs.md)

### `decoding_method`

Occurrences: 4

Context: ...sinstance(custom_generate, Callable):             decoding_method = custom_generate         else:             # typ...

[View in documentation](utils.py_docs.md)

### `default_attention_mask`

Occurrences: 4

Context: ...nference -> return default attention mask         default_attention_mask = torch.ones(inputs_tensor.shape[:2], dtype=torch...

[View in documentation](utils.py_docs.md)

### `default_list`

Occurrences: 4

Context: ...ge_criteria_processor_list(         self,         default_list: Union[LogitsProcessorList, StoppingCriteriaList]...

[View in documentation](utils.py_docs.md)

### `deprecated_mode_repo`

Occurrences: 2

Context: ...O joao, manuel: remove this in v4.62.0         if deprecated_mode_repo := self._get_deprecated_gen_repo(generation_mode,...

[View in documentation](utils.py_docs.md)

### `derived`

Occurrences: 6

Context: ...LogitsProcessorList`]. List of instances of class derived from [`LogitsProcessor`]                 used to ...

[View in documentation](utils.py_docs.md)

### `dict_to_expand`

Occurrences: 7

Context: ...l_kwargs          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_expand:         ...

[View in documentation](utils.py_docs.md)

### `did_top_num_beams_just_finished`

Occurrences: 3

Context: ...m_beams` sequences to         # continue.         did_top_num_beams_just_finished = next_token_hits_stopping_criteria & top_num_bea...

[View in documentation](utils.py_docs.md)

### `different_tokenizers`

Occurrences: 2

Context: ...used in `assisted_generation`         """         different_tokenizers = all(v is not None for v in (assistant_model, ta...

[View in documentation](utils.py_docs.md)

### `disable_compile`

Occurrences: 2

Context: ...tion time.         """         # Override: honor `disable_compile` flag         if generation_config.disable_compil...

[View in documentation](utils.py_docs.md)

### `do_sample`

Occurrences: 28

Context: ...        - *greedy decoding* if `num_beams=1` and `do_sample=False`         - *multinomial sampling* if `num_b...

[View in documentation](utils.py_docs.md)

### `doc_reference`

Occurrences: 3

Context: ... for Whisper."                     )              doc_reference = (                 "(see https://huggingface.co/...

[View in documentation](utils.py_docs.md)

### `dynamic_cache_kwargs`

Occurrences: 5

Context: ...entation == "dynamic_full"         ):             dynamic_cache_kwargs = {}         else:             dynamic_cache_kwar...

[View in documentation](utils.py_docs.md)

### `dynamic_full`

Occurrences: 2

Context: ...ache (forcing a full-layer cache).         # The "dynamic_full" option is a shortcut for generate() users to avo...

[View in documentation](utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...he,     QuantizedCache,     StaticCache, ) from ..dynamic_module_utils import (     check_python_requirements,     get_c...

[View in documentation](utils.py_docs.md)

### `early_stopping`

Occurrences: 18

Context: ...th: int,         decoder_prompt_len: int,         early_stopping: Union[bool, str],         length_penalty: float,...

[View in documentation](utils.py_docs.md)

### `encoder_accepts_wildcard`

Occurrences: 2

Context: ...ct.signature(encoder.forward).parameters)         encoder_accepts_wildcard = "kwargs" in encoder_signature or "model_kwargs"...

[View in documentation](utils.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._decoder:                 attributes_to_check = ["encoder_attention_heads", "encoder_ffn_dim", "encoder_layers"]           ...

[View in documentation](utils.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ... Create missing `position_ids` on the fly         encoder_attention_mask = attention_mask if self.config.is_encoder_decode...

[View in documentation](utils.py_docs.md)

### `encoder_attentions`

Occurrences: 13

Context: ... shape `(batch_size, config.vocab_size)`.         encoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](utils.py_docs.md)

### `encoder_decoder`

Occurrences: 2

Context: ...             # Also, it has `base_model_prefix = "encoder_decoder"` but there is no `self.encoder_decoder`         ...

[View in documentation](utils.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ttributes_to_check = ["encoder_attention_heads", "encoder_ffn_dim", "encoder_layers"]                 attributes_to...

[View in documentation](utils.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...      sequence_length, sequence_length)`.         encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](utils.py_docs.md)

### `encoder_input_ids`

Occurrences: 7

Context: ...put_ids_seq_length: Optional[int] = None,         encoder_input_ids: Optional[torch.LongTensor] = None,         prefi...

[View in documentation](utils.py_docs.md)

### `encoder_kwargs`

Occurrences: 8

Context: ...= ["decoder_", "cross_attn", "use_cache"]         encoder_kwargs = {             argument: value             for a...

[View in documentation](utils.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...= ["encoder_attention_heads", "encoder_ffn_dim", "encoder_layers"]                 attributes_to_check = [attr for...

[View in documentation](utils.py_docs.md)

### `encoder_model_args`

Occurrences: 2

Context: ...          if encoder is not None:                 encoder_model_args = set(inspect.signature(encoder.forward).paramete...

[View in documentation](utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 4

Context: ...size))         if (             generation_config.encoder_no_repeat_ngram_size is not None             and generation_config.enc...

[View in documentation](utils.py_docs.md)

### `encoder_outputs`

Occurrences: 26

Context: ...s is not None:             return inputs          encoder_outputs = model_kwargs.get("encoder_outputs")         if ...

[View in documentation](utils.py_docs.md)

### `encoder_repetition_penalty`

Occurrences: 4

Context: ...ias))          if (             generation_config.encoder_repetition_penalty is not None             and generation_config.enc...

[View in documentation](utils.py_docs.md)

### `encoder_signature`

Occurrences: 4

Context: ...(p) for p in irrelevant_prefix)         }         encoder_signature = set(inspect.signature(encoder.forward).paramete...

[View in documentation](utils.py_docs.md)

### `eos_token_id`

Occurrences: 23

Context: ...        if all batches finished early due to the `eos_token_id`.         scores (`tuple(torch.FloatTensor)` *opt...

[View in documentation](utils.py_docs.md)

### `eos_token_tensor`

Occurrences: 14

Context: ...ation_config.bos_token_id, device=device)         eos_token_tensor = _tensor_or_none(generation_config.eos_token_id,...

[View in documentation](utils.py_docs.md)

### `epsilon_cutoff`

Occurrences: 3

Context: ...               )             if generation_config.epsilon_cutoff is not None and 0.0 < generation_config.epsilon_c...

[View in documentation](utils.py_docs.md)

### `error_message`

Occurrences: 3

Context: ...ath.exists(pretrained_model_name_or_path)         error_message = (             f"The repository `{pretrained_mod...

[View in documentation](utils.py_docs.md)

### `eta_cutoff`

Occurrences: 3

Context: ...               )             if generation_config.eta_cutoff is not None and 0.0 < generation_config.eta_cutof...

[View in documentation](utils.py_docs.md)

### `exists_open_beam`

Occurrences: 2

Context: ...n as all beams have a completed sequence.         exists_open_beam = ~(torch.all(is_sent_finished) & (early_stopping...

[View in documentation](utils.py_docs.md)

### `expand_size`

Occurrences: 7

Context: ...od     def _expand_inputs_for_generation(         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](utils.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 2

Context: ...veLogitsProcessor())         if generation_config.exponential_decay_length_penalty is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `exposes`

Occurrences: 1

Context: ...t breaks the `generate` interface.      The class exposes [`~generation.GenerationMixin.generate`], which c...

[View in documentation](utils.py_docs.md)

### `fill_value`

Occurrences: 3

Context: ... (batch_size, num_beams, max_length),             fill_value=output_fill_value,             dtype=torch.int64,...

[View in documentation](utils.py_docs.md)

### `final_list`

Occurrences: 6

Context: ...t) == 0:             return default_list          final_list = type(default_list)()         for default in def...

[View in documentation](utils.py_docs.md)

### `flat_running_sequences`

Occurrences: 4

Context: ...clone()          prefill_consumed = False         flat_running_sequences = input_ids         model_outputs = self._prefill...

[View in documentation](utils.py_docs.md)

### `force_download`

Occurrences: 3

Context: ...ed_model_name_or_path,         cache_dir,         force_download,         proxies,         local_files_only,      ...

[View in documentation](utils.py_docs.md)

### `forced_bos_token_id`

Occurrences: 3

Context: ...     )             )         if generation_config.forced_bos_token_id is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `forced_eos_token_id`

Occurrences: 2

Context: ...     )             )         if generation_config.forced_eos_token_id is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `from`

Occurrences: 84

Context: ...unctools import inspect import os import warnings from collections.abc import Callable from dataclasses ...

[View in documentation](utils.py_docs.md)

### `from_auto_class`

Occurrences: 2

Context: ...         self,         generation_config,         from_auto_class,         from_pipeline,         pretrained_model_...

[View in documentation](utils.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...  self.generation_config = self.generation_config.from_dict(generation_config.to_dict())         elif self.ca...

[View in documentation](utils.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...         new_generation_config = GenerationConfig.from_model_config(self.config)                 if new_generation_co...

[View in documentation](utils.py_docs.md)

### `from_pipeline`

Occurrences: 2

Context: ...neration_config,         from_auto_class,         from_pipeline,         pretrained_model_name_or_path,         c...

[View in documentation](utils.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...        self.generation_config = GenerationConfig.from_pretrained(                     pretrained_model_name_or_pat...

[View in documentation](utils.py_docs.md)

### `functools`

Occurrences: 2

Context: ...limitations under the License. import copy import functools import inspect import os import warnings from col...

[View in documentation](utils.py_docs.md)

### `gathered_tensor`

Occurrences: 2

Context: ...beam_indices = beam_indices.unsqueeze(-1)         gathered_tensor = torch.take_along_dim(input=tensor, indices=beam...

[View in documentation](utils.py_docs.md)

### `generate`

Occurrences: 84

Context: ...rationConfig` at initialization time or ensuring `generate`-related tests are run in `transformers` CI.     ...

[View in documentation](utils.py_docs.md)

### `generate_arguments`

Occurrences: 3

Context: ...     "custom_generate",             }             generate_arguments = {key: value for key, value in locals().items() ...

[View in documentation](utils.py_docs.md)

### `generate_batch`

Occurrences: 3

Context: ...ing. You should consider using "                 "generate_batch directly instead."             )              # g...

[View in documentation](utils.py_docs.md)

### `generated_length`

Occurrences: 10

Context: ...ch.FloatTensor` of shape `(batch_size, num_heads, generated_length, sequence_length)`.         hidden_states (`tuple...

[View in documentation](utils.py_docs.md)

### `generated_tokens`

Occurrences: 3

Context: ...ecoder else inputs.input_ids.shape[1]         >>> generated_tokens = outputs.sequences[:, input_length:]         >>>...

[View in documentation](utils.py_docs.md)

### `generation_config`

Occurrences: 345

Context: ...  def adjust_generation_fn(         self,         generation_config,         from_auto_class,         from_pipeline, ...

[View in documentation](utils.py_docs.md)

### `generation_mode`

Occurrences: 15

Context: ...n_scores      def _validate_generation_mode(self, generation_mode, generation_config, generation_mode_kwargs):     ...

[View in documentation](utils.py_docs.md)

### `generation_mode_kwargs`

Occurrences: 19

Context: ...on_mode(self, generation_mode, generation_config, generation_mode_kwargs):         if generation_mode == GenerationMode.BE...

[View in documentation](utils.py_docs.md)

### `generation_strategies`

Occurrences: 5

Context: ...efer to the [text generation strategies guide](../generation_strategies).     """      # Should be overwritten by models ...

[View in documentation](utils.py_docs.md)

### `generation_utils_samplers`

Occurrences: 1

Context: ...files             # all samplers can be found in `generation_utils_samplers.py`             if generation_config.temperature ...

[View in documentation](utils.py_docs.md)

### `get_cached_module_file`

Occurrences: 2

Context: ...utils import (     check_python_requirements,     get_cached_module_file,     get_class_in_module,     resolve_trust_remot...

[View in documentation](utils.py_docs.md)

### `get_candidates`

Occurrences: 1

Context: ...input_ids, candidate_logits = candidate_generator.get_candidates(input_ids)             candidate_input_ids = cand...

[View in documentation](utils.py_docs.md)

### `get_class_in_module`

Occurrences: 2

Context: ...hon_requirements,     get_cached_module_file,     get_class_in_module,     resolve_trust_remote_code, ) from ..integrat...

[View in documentation](utils.py_docs.md)

### `get_compiled_call`

Occurrences: 2

Context: ...vice)          model_forward = (             self.get_compiled_call(generation_config.compile_config)             if ...

[View in documentation](utils.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...el_prefix, self)             decoder = base_model.get_decoder() if hasattr(base_model, "get_decoder") else None...

[View in documentation](utils.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...:         # 1. get encoder         encoder = self.get_encoder()         # Compatibility with Accelerate big mod...

[View in documentation](utils.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...    )         generation_mode = generation_config.get_generation_mode(assistant_model)         if isinstance(custom_gen...

[View in documentation](utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... .streamers import BaseStreamer  logger = logging.get_logger(__name__)  if is_accelerate_available():     from...

[View in documentation](utils.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...                    target_length=past_key_values.get_max_cache_shape(),                     dtype=self.dtype,         ...

[View in documentation](utils.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...usalImageModeling":             vocab_size = self.get_output_embeddings().out_features         elif self.__class__.__name...

[View in documentation](utils.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e[0][0].shape[2]             elif hasattr(cache, "get_seq_length"):                 past_length = cache.get_seq_le...

[View in documentation](utils.py_docs.md)

### `get_text_config`

Occurrences: 12

Context: ...processor,                 vocab_size=self.config.get_text_config().vocab_size,             )         elif differen...

[View in documentation](utils.py_docs.md)

### `get_translator`

Occurrences: 1

Context: ...   atm_translator = AssistantVocabTranslatorCache.get_translator(                     target_tokenizer,           ...

[View in documentation](utils.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ..._id         vocab_trie = ExtensionsTrie(tokenizer.get_vocab())         generation_config = GenerationConfig(m...

[View in documentation](utils.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...abled() or is_fsdp_managed_module(self)) and dist.get_world_size() > 1             if synced_gpus is None         ...

[View in documentation](utils.py_docs.md)

### `global_default_generation_config`

Occurrences: 2

Context: ...             modified_values = {}                 global_default_generation_config = GenerationConfig()                 model_genera...

[View in documentation](utils.py_docs.md)

### `global_default_value`

Occurrences: 3

Context: ...                     continue                     global_default_value = getattr(global_default_generation_config, key, ...

[View in documentation](utils.py_docs.md)

### `global_keys_to_exclude`

Occurrences: 3

Context: ...om `GenerationMixin` through `model`.             global_keys_to_exclude = {                 "self",                 "kwar...

[View in documentation](utils.py_docs.md)

### `guidance_scale`

Occurrences: 3

Context: ...gits_processor = []          if generation_config.guidance_scale is not None and generation_config.guidance_scale ...

[View in documentation](utils.py_docs.md)

### `has_cpu_offload`

Occurrences: 2

Context: ... April 2025, this results in a crash)             has_cpu_offload = "cpu" in all_model_devices and len(all_model_de...

[View in documentation](utils.py_docs.md)

### `has_default_max_length`

Occurrences: 10

Context: ...length(self, generation_config, input_ids_length, has_default_max_length):         """Performs validation related to the r...

[View in documentation](utils.py_docs.md)

### `has_default_min_length`

Occurrences: 5

Context: ...n_config,         has_default_max_length,         has_default_min_length,         model_input_name,         input_ids_leng...

[View in documentation](utils.py_docs.md)

### `has_disk_offload`

Occurrences: 2

Context: ...load is not supported for compilation             has_disk_offload = "disk" in all_model_devices             can_com...

[View in documentation](utils.py_docs.md)

### `has_eos_stopping_criteria`

Occurrences: 2

Context: ...generation_config.return_dict_in_generate         has_eos_stopping_criteria = any(hasattr(criteria, "eos_token_id") for crite...

[View in documentation](utils.py_docs.md)

### `has_inputs_embeds_forwarding`

Occurrences: 2

Context: ...t self.config.is_encoder_decoder:                 has_inputs_embeds_forwarding = "inputs_embeds" in set(                     ins...

[View in documentation](utils.py_docs.md)

### `has_local_code`

Occurrences: 1

Context: ...       pretrained_model_name_or_path,             has_local_code=is_local_code,             has_remote_code=not is...

[View in documentation](utils.py_docs.md)

### `has_remote_code`

Occurrences: 1

Context: ...        has_local_code=is_local_code,             has_remote_code=not is_local_code,             error_message=erro...

[View in documentation](utils.py_docs.md)

### `heal_tokens`

Occurrences: 2

Context: ...onfig.token_healing:             input_ids = self.heal_tokens(input_ids, generation_mode_kwargs.get("tokenizer"...

[View in documentation](utils.py_docs.md)

### `hf_device_map`

Occurrences: 3

Context: ...       # as the inputs.         if hasattr(self, "hf_device_map"):             if hasattr(encoder, "_hf_hook"):  ...

[View in documentation](utils.py_docs.md)

### `hf_quantizer`

Occurrences: 2

Context: ...not support compilation         if getattr(self, "hf_quantizer", None) is not None:             can_compile &= s...

[View in documentation](utils.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...tTensor` of shape `(batch_size, generated_length, hidden_size)`.         past_key_values (`Cache`, *optional*, ...

[View in documentation](utils.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...ads, generated_length, sequence_length)`.         hidden_states (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](utils.py_docs.md)

### `improvement_possible`

Occurrences: 2

Context: ...n beams improve the top completed scores?         improvement_possible = torch.any(is_early_stop_heuristic_unsatisfied) ...

[View in documentation](utils.py_docs.md)

### `input`

Occurrences: 30

Context: ...sor]:         """         Generic cache-dependent input preparation         The code is put in a separate...

[View in documentation](utils.py_docs.md)

### `input_chunk`

Occurrences: 4

Context: ...None)             past_length = 0             for input_chunk in input_chunks:                 current_length =...

[View in documentation](utils.py_docs.md)

### `input_chunks`

Occurrences: 2

Context: ... generation_config.prefill_chunk_size             input_chunks = torch.split(input_ids, chunk_size, dim=-1)     ...

[View in documentation](utils.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...cessed tokens         - Exception 1: when passing input_embeds, input_ids may be missing entries         - Excep...

[View in documentation](utils.py_docs.md)

### `input_features`

Occurrences: 1

Context: ... of                 `input_ids`, `input_values`, `input_features`, or `pixel_values`.             generation_confi...

[View in documentation](utils.py_docs.md)

### `input_id`

Occurrences: 1

Context: ...e latter code assumes the input_ids is not empty, input_id has to be checked if contains elements         if...

[View in documentation](utils.py_docs.md)

### `input_ids`

Occurrences: 192

Context: ...ependant_input_preparation(         self,         input_ids: torch.LongTensor,         inputs_embeds: Optiona...

[View in documentation](utils.py_docs.md)

### `input_ids_key`

Occurrences: 6

Context: ...)          # 3. Prepare base model inputs         input_ids_key = "decoder_input_ids" if self.config.is_encoder_d...

[View in documentation](utils.py_docs.md)

### `input_ids_length`

Occurrences: 17

Context: ...alidate_generated_length(self, generation_config, input_ids_length, has_default_max_length):         """Performs val...

[View in documentation](utils.py_docs.md)

### `input_ids_seq_length`

Occurrences: 6

Context: ...     generation_config: GenerationConfig,         input_ids_seq_length: Optional[int] = None,         encoder_input_ids:...

[View in documentation](utils.py_docs.md)

### `input_ids_string`

Occurrences: 2

Context: ...ngth >= generation_config.max_length:             input_ids_string = "decoder_input_ids" if self.config.is_encoder_d...

[View in documentation](utils.py_docs.md)

### `input_length`

Occurrences: 4

Context: ...normalize_logits=True         ... )         >>> # input_length is the length of the input prompt for decoder-onl...

[View in documentation](utils.py_docs.md)

### `input_name`

Occurrences: 10

Context: ...me != self.main_input_name         ):             input_name = self.encoder.main_input_name         else:     ...

[View in documentation](utils.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...an represent any of                 `input_ids`, `input_values`, `input_features`, or `pixel_values`.           ...

[View in documentation](utils.py_docs.md)

### `inputs_embeds`

Occurrences: 58

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: Optional[torch.FloatTensor],         cache_posit...

[View in documentation](utils.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...D `batch_id` and the previously generated tokens `inputs_ids`. This argument is useful                 for con...

[View in documentation](utils.py_docs.md)

### `inputs_kwarg`

Occurrences: 4

Context: ...yes and `inputs` is None use kwarg inputs         inputs_kwarg = model_kwargs.pop(input_name, None)         if i...

[View in documentation](utils.py_docs.md)

### `inputs_tensor`

Occurrences: 47

Context: ...ention_mask_for_generation(         self,         inputs_tensor: torch.Tensor,         generation_config: Generat...

[View in documentation](utils.py_docs.md)

### `inspect`

Occurrences: 13

Context: ... the License. import copy import functools import inspect import os import warnings from collections.abc im...

[View in documentation](utils.py_docs.md)

### `io_same_device`

Occurrences: 2

Context: ...er, "_hf_hook"):                 encoder._hf_hook.io_same_device = True             else:                 add_hook...

[View in documentation](utils.py_docs.md)

### `irrelevant_prefix`

Occurrences: 2

Context: ... from model kwargs and generation config.         irrelevant_prefix = ["decoder_", "cross_attn", "use_cache"]        ...

[View in documentation](utils.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...rt (     ModelOutput,     TransformersKwargs,     is_accelerate_available,     is_hqq_available,     is_optimum_quanto_avai...

[View in documentation](utils.py_docs.md)

### `is_accepted`

Occurrences: 2

Context: ...     r_i = torch.rand_like(probability_ratio)     is_accepted = r_i <= probability_ratio     n_matches = ((~is_...

[View in documentation](utils.py_docs.md)

### `is_assistant`

Occurrences: 1

Context: ...nsor))         if (             generation_config.is_assistant             and generation_config.assistant_confi...

[View in documentation](utils.py_docs.md)

### `is_compileable`

Occurrences: 4

Context: ...ey_values, Cache)             and past_key_values.is_compileable             and attention_mask is not None       ...

[View in documentation](utils.py_docs.md)

### `is_decoder_attention`

Occurrences: 5

Context: ...  newly_added_length,                             is_decoder_attention=True,                         )                  ...

[View in documentation](utils.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...mote_code, ) from ..integrations.deepspeed import is_deepspeed_zero3_enabled from ..integrations.fsdp import is_fsdp_managed_m...

[View in documentation](utils.py_docs.md)

### `is_done_candidate`

Occurrences: 5

Context: ...put_ids.shape[1] - input_ids.shape[1]             is_done_candidate = stopping_criteria(candidate_input_ids, None)   ...

[View in documentation](utils.py_docs.md)

### `is_early_stop_heuristic_unsatisfied`

Occurrences: 13

Context: ...thod     def _check_early_stop_heuristic(         is_early_stop_heuristic_unsatisfied: torch.Tensor,         running_beam_scores: torch...

[View in documentation](utils.py_docs.md)

### `is_encoder_decoder`

Occurrences: 66

Context: ...nput_ids_key = "decoder_input_ids" if self.config.is_encoder_decoder else "input_ids"         # if `inputs_embeds` are...

[View in documentation](utils.py_docs.md)

### `is_first_iteration`

Occurrences: 3

Context: ...args)          this_peer_finished = False         is_first_iteration = True  # to preserve the same API in the output ...

[View in documentation](utils.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ..._token_tensor is not None and (             torch.is_floating_point(eos_token_tensor) or (eos_token_tensor < 0).any()...

[View in documentation](utils.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...eed_zero3_enabled from ..integrations.fsdp import is_fsdp_managed_module from ..masking_utils import create_masks_for_gene...

[View in documentation](utils.py_docs.md)

### `is_hqq_available`

Occurrences: 2

Context: ...nsformersKwargs,     is_accelerate_available,     is_hqq_available,     is_optimum_quanto_available,     is_torchdyn...

[View in documentation](utils.py_docs.md)

### `is_hybrid_cache`

Occurrences: 2

Context: ... name expected by the model.         """          is_hybrid_cache = any(class_name in self.__class__.__name__.lower...

[View in documentation](utils.py_docs.md)

### `is_input_ids`

Occurrences: 2

Context: ...           return default_attention_mask          is_input_ids = len(inputs_tensor.shape) == 2 and inputs_tensor...

[View in documentation](utils.py_docs.md)

### `is_local_code`

Occurrences: 3

Context: ...trust_remote_code` and related exceptions         is_local_code = os.path.exists(pretrained_model_name_or_path)  ...

[View in documentation](utils.py_docs.md)

### `is_optimum_quanto_available`

Occurrences: 2

Context: ...s_accelerate_available,     is_hqq_available,     is_optimum_quanto_available,     is_torchdynamo_exporting,     logging, ) fro...

[View in documentation](utils.py_docs.md)

### `is_pad_token_in_inputs`

Occurrences: 2

Context: ...           return default_attention_mask          is_pad_token_in_inputs = (pad_token_id is not None) and (             is...

[View in documentation](utils.py_docs.md)

### `is_pad_token_not_equal_to_eos_token_id`

Occurrences: 2

Context: ...st_elements=pad_token_id).any()         )         is_pad_token_not_equal_to_eos_token_id = (eos_token_id is None) or ~(             isin_m...

[View in documentation](utils.py_docs.md)

### `is_sent_finished`

Occurrences: 16

Context: ...ensor,         beam_scores: torch.Tensor,         is_sent_finished: torch.Tensor,         cur_len: int,         max_...

[View in documentation](utils.py_docs.md)

### `is_torchdynamo_exporting`

Occurrences: 2

Context: ...q_available,     is_optimum_quanto_available,     is_torchdynamo_exporting,     logging, ) from .candidate_generator import ...

[View in documentation](utils.py_docs.md)

### `isin_mps_friendly`

Occurrences: 4

Context: ...te_masks_for_generate from ..pytorch_utils import isin_mps_friendly from ..tokenization_utils import ExtensionsTrie f...

[View in documentation](utils.py_docs.md)

### `kwargs.`

Occurrences: 15

Context: ...ed argument takes precedence.         use_cache = kwargs.get("use_cache")         if use_cache is None:    ...

[View in documentation](utils.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 9

Context: ...     generation_config: GenerationConfig,         kwargs_has_attention_mask: Optional[bool] = None,         device: Optional[...

[View in documentation](utils.py_docs.md)

### `last_dim_size`

Occurrences: 4

Context: ... ()         for layer in new_outputs:             last_dim_size = cur_len if is_decoder_attention else layer.shap...

[View in documentation](utils.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ... for encoding             shape = encoder_outputs.last_hidden_state.size()[:-1]             return torch.ones(shape, ...

[View in documentation](utils.py_docs.md)

### `length_penalty`

Occurrences: 16

Context: ...ransition_scores.numpy() < 0, axis=1)         >>> length_penalty = model.generation_config.length_penalty         ...

[View in documentation](utils.py_docs.md)

### `load_custom_generate`

Occurrences: 4

Context: ...verride `generate`)             if hasattr(self, "load_custom_generate") and trust_remote_code:                 try:    ...

[View in documentation](utils.py_docs.md)

### `local_files_only`

Occurrences: 3

Context: ...         force_download,         proxies,         local_files_only,         token,         revision,         subfold...

[View in documentation](utils.py_docs.md)

### `log_probs`

Occurrences: 11

Context: ... to existing running logprobs scores.             log_probs = nn.functional.log_softmax(logits, dim=-1)      ...

[View in documentation](utils.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...ape[-1])             scores = torch.nn.functional.log_softmax(scores, dim=1)             scores = scores.reshap...

[View in documentation](utils.py_docs.md)

### `logits`

Occurrences: 50

Context: ... shape `(batch_size, config.vocab_size)`.         logits (`tuple(torch.FloatTensor)` *optional*, returned ...

[View in documentation](utils.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ....continuous_batching import ContinuousMixin from .logits_process import (     EncoderNoRepeatNGramLogitsProcessor,...

[View in documentation](utils.py_docs.md)

### `logits_processor`

Occurrences: 37

Context: ...sor,         inputs_tensor: torch.Tensor,         logits_processor: LogitsProcessorList,         model_kwargs: dict[...

[View in documentation](utils.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ... the current model supports the keyword argument `logits_to_keep` in forward()         to save memory. Checking it...

[View in documentation](utils.py_docs.md)

### `low_memory`

Occurrences: 2

Context: ...ded cache)         sequential = generation_config.low_memory         if sequential:             raise ValueErr...

[View in documentation](utils.py_docs.md)

### `main_classes`

Occurrences: 3

Context: ...(https://huggingface.co/docs/transformers/main/en/main_classes/text_generation)"                 )             g...

[View in documentation](utils.py_docs.md)

### `main_input_name`

Occurrences: 5

Context: ...ttr(self, "encoder")             and self.encoder.main_input_name != self.main_input_name         ):             in...

[View in documentation](utils.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             kwargs[positi...

[View in documentation](utils.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...rations.fsdp import is_fsdp_managed_module from ..masking_utils import create_masks_for_generate from ..pytorch_u...

[View in documentation](utils.py_docs.md)

### `max_batch_size`

Occurrences: 1

Context: ...ng != offload_cache             or cache_to_check.max_batch_size != batch_size             or cache_to_check.max_c...

[View in documentation](utils.py_docs.md)

### `max_beam_length`

Occurrences: 4

Context: ...     beam_indices_mask = beam_indices < 0         max_beam_length = (1 - beam_indices_mask.long()).sum(-1).max()   ...

[View in documentation](utils.py_docs.md)

### `max_cache_len`

Occurrences: 8

Context: ...self, cache_implementation: str, batch_size: int, max_cache_len: int, model_kwargs) -> Cache:         """        ...

[View in documentation](utils.py_docs.md)

### `max_cache_length`

Occurrences: 5

Context: ... GenerationMode,         batch_size: int,         max_cache_length: int,     ) -> bool:         """         Prepares...

[View in documentation](utils.py_docs.md)

### `max_generated_length`

Occurrences: 3

Context: ... a         # previous decoding iteration)         max_generated_length = ((beam_indices + 1).bool()).sum(dim=1).max()   ...

[View in documentation](utils.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...                # Ensure we don't generate beyond max_len or an EOS token                 if is_done_candid...

[View in documentation](utils.py_docs.md)

### `max_length`

Occurrences: 57

Context: ...d dimension (sequence_length) is either equal to `max_length` or shorter             if all batches finished e...

[View in documentation](utils.py_docs.md)

### `max_matching_ngram_size`

Occurrences: 2

Context: ..._config.prompt_lookup_num_tokens,                 max_matching_ngram_size=generation_config.max_matching_ngram_size or 2,  ...

[View in documentation](utils.py_docs.md)

### `max_new_tokens`

Occurrences: 20

Context: ...on step. Tuple of `torch.FloatTensor` with up to `max_new_tokens` elements (one element for             each gener...

[View in documentation](utils.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ...ration_config.max_length is not None:             max_position_embeddings = getattr(self.config, "max_position_embeddings",...

[View in documentation](utils.py_docs.md)

### `max_time`

Occurrences: 3

Context: ...     )             )         if generation_config.max_time is not None:             criteria.append(MaxTimeC...

[View in documentation](utils.py_docs.md)

### `memory_format`

Occurrences: 3

Context: ...    model_inputs[input_ids_key] = input_ids.clone(memory_format=torch.contiguous_format)                 model_in...

[View in documentation](utils.py_docs.md)

### `merged_beam_indices`

Occurrences: 2

Context: ...cat((beam_scores, topk_log_probs), dim=1)         merged_beam_indices = torch.cat((beam_indices, topk_running_beam_indi...

[View in documentation](utils.py_docs.md)

### `merged_is_sent_finished`

Occurrences: 2

Context: ...dices, topk_running_beam_indices), dim=1)         merged_is_sent_finished = torch.cat((is_sent_finished, did_top_num_beams_...

[View in documentation](utils.py_docs.md)

### `merged_scores`

Occurrences: 3

Context: ...equences, topk_running_sequences), dim=1)         merged_scores = torch.cat((beam_scores, topk_log_probs), dim=1)...

[View in documentation](utils.py_docs.md)

### `merged_sequences`

Occurrences: 2

Context: ... and keep the best `num_beams` sequences.         merged_sequences = torch.cat((sequences, topk_running_sequences), ...

[View in documentation](utils.py_docs.md)

### `method`

Occurrences: 18

Context: ...`, or when it     has defined a custom `generate` method that relies on `GenerationMixin`, directly or ind...

[View in documentation](utils.py_docs.md)

### `min_length`

Occurrences: 16

Context: ...     )         if (             generation_config.min_length is not None             and getattr(generation_co...

[View in documentation](utils.py_docs.md)

### `min_length_error_suffix`

Occurrences: 4

Context: ... due to unfeasible parameter combinations         min_length_error_suffix = (             " Generation will stop at the def...

[View in documentation](utils.py_docs.md)

### `min_new_tokens`

Occurrences: 12

Context: ...     )         if (             generation_config.min_new_tokens is not None             and getattr(generation_co...

[View in documentation](utils.py_docs.md)

### `min_p`

Occurrences: 3

Context: ...               )             if generation_config.min_p is not None:                 # Applied after temp...

[View in documentation](utils.py_docs.md)

### `min_tokens_to_keep`

Occurrences: 16

Context: ...fig._eos_token_tensor, list):                     min_tokens_to_keep = len(generation_config._eos_token_tensor) + 1   ...

[View in documentation](utils.py_docs.md)

### `model`

Occurrences: 150

Context: ...d when `use_cache=True`):             Returns the model cache, used to speed up decoding. Different model...

[View in documentation](utils.py_docs.md)

### `model_args`

Occurrences: 7

Context: ...ey, None)          unused_model_args = []         model_args = set(inspect.signature(self.prepare_inputs_for_g...

[View in documentation](utils.py_docs.md)

### `model_base_version`

Occurrences: 2

Context: ... make sure we have the tokens defined             model_base_version = version.parse(version.parse(self.generation_con...

[View in documentation](utils.py_docs.md)

### `model_forward`

Occurrences: 4

Context: ...ype=torch.long, device=input_ids.device)          model_forward = (             self.get_compiled_call(generation...

[View in documentation](utils.py_docs.md)

### `model_gen_config_value`

Occurrences: 4

Context: ...which we'll want to copy                 for key, model_gen_config_value in model_generation_config.__dict__.items():     ...

[View in documentation](utils.py_docs.md)

### `model_generation_config`

Occurrences: 3

Context: ...ation_config = GenerationConfig()                 model_generation_config = self.generation_config                 # we ite...

[View in documentation](utils.py_docs.md)

### `model_input`

Occurrences: 7

Context: ...n_type_ids", "decoder_position_ids"]:             model_input = kwargs.get(model_input_name)             if mod...

[View in documentation](utils.py_docs.md)

### `model_input_name`

Occurrences: 24

Context: ...d have the same length as `input_ids`         for model_input_name in ["position_ids", "token_type_ids", "decoder_po...

[View in documentation](utils.py_docs.md)

### `model_inputs`

Occurrences: 35

Context: ...LMs.         """          # 1. Handle BC:         model_inputs = {}         model_inputs["cache_position"] = cac...

[View in documentation](utils.py_docs.md)

### `model_kwargs`

Occurrences: 211

Context: ..._token_id: Optional[torch.Tensor] = None,         model_kwargs: Optional[dict[str, torch.Tensor]] = None,     ) ...

[View in documentation](utils.py_docs.md)

### `model_outputs`

Occurrences: 10

Context: ...       flat_running_sequences = input_ids         model_outputs = self._prefill(input_ids, generation_config, mod...

[View in documentation](utils.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...s__.__name__.lower() or (             self.config.model_type == "vision-encoder-decoder" and "donut" in self.c...

[View in documentation](utils.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...pStringCriteria, )   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..tokenization_ut...

[View in documentation](utils.py_docs.md)

### `modified_values`

Occurrences: 4

Context: ...on.parse("4.50.0")             ):                 modified_values = {}                 global_default_generation_co...

[View in documentation](utils.py_docs.md)

### `module_file`

Occurrences: 1

Context: ...e(                 pretrained_model_name_or_path, module_file="custom_generate/generate.py", **kwargs          ...

[View in documentation](utils.py_docs.md)

### `my_model_directory`

Occurrences: 1

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.             trust_remote_code (`bool`, *option...

[View in documentation](utils.py_docs.md)

### `n_eos_tokens`

Occurrences: 2

Context: ... top `num_beams` all select an EOS token.         n_eos_tokens = eos_token_id.shape[0] if eos_token_id is not No...

[View in documentation](utils.py_docs.md)

### `n_matches`

Occurrences: 20

Context: ...logits is not None:                 valid_tokens, n_matches = _speculative_sampling(                     cand...

[View in documentation](utils.py_docs.md)

### `need_new_cache`

Occurrences: 4

Context: ...s_cross_attention_cache else self._cache          need_new_cache = (             not hasattr(self, "_cache")      ...

[View in documentation](utils.py_docs.md)

### `negative_prompt_attention_mask`

Occurrences: 11

Context: ...rompt_ids: Optional[torch.Tensor] = None,         negative_prompt_attention_mask: Optional[torch.Tensor] = None,     ) -> LogitsPr...

[View in documentation](utils.py_docs.md)

### `negative_prompt_ids`

Occurrences: 12

Context: ..._kwargs: Optional[dict[str, Any]] = None,         negative_prompt_ids: Optional[torch.Tensor] = None,         negative_...

[View in documentation](utils.py_docs.md)

### `new_candidate_input_ids`

Occurrences: 5

Context: ...iable names match those in the paper.     """     new_candidate_input_ids = candidate_input_ids[:, -candidate_length:]     ...

[View in documentation](utils.py_docs.md)

### `new_cur_len`

Occurrences: 3

Context: ...     streamer.put(valid_tokens.cpu())             new_cur_len = input_ids.shape[1]              # 4.2. Discard ...

[View in documentation](utils.py_docs.md)

### `new_custom_keys`

Occurrences: 2

Context: ...re(custom_generate).parameters.keys()             new_custom_keys = custom_generate_kwargs - usual_mode_kwargs     ...

[View in documentation](utils.py_docs.md)

### `new_generation_config`

Occurrences: 3

Context: ...eters()) > 0  # 3)             ):                 new_generation_config = GenerationConfig.from_model_config(self.config)...

[View in documentation](utils.py_docs.md)

### `new_logits`

Occurrences: 11

Context: ...cision for later logits manipulations             new_logits = outputs.logits[:, -candidate_length - 1 :].to( ...

[View in documentation](utils.py_docs.md)

### `new_ones`

Occurrences: 2

Context: ...                  [attention_mask, attention_mask.new_ones((attention_mask.shape[0], 1))], dim=-1           ...

[View in documentation](utils.py_docs.md)

### `new_outputs`

Occurrences: 3

Context: ...ns, n_matches   def _split_model_outputs(outputs, new_outputs, cur_len, added_len, is_decoder_attention=False):...

[View in documentation](utils.py_docs.md)

### `new_positions`

Occurrences: 2

Context: ... = model_kwargs.pop("cache_position")             new_positions = torch.arange(                 past_positions[-1...

[View in documentation](utils.py_docs.md)

### `new_tuple`

Occurrences: 6

Context: ...e     # prompt.     if len(outputs) == 0:         new_tuple = ()         for layer in new_outputs:           ...

[View in documentation](utils.py_docs.md)

### `newly_added_length`

Occurrences: 10

Context: ...      if return_dict_in_generate:                 newly_added_length = n_matches + 1                 if output_scores:...

[View in documentation](utils.py_docs.md)

### `next_token_hits_stopping_criteria`

Occurrences: 15

Context: ...,         is_sent_finished: torch.Tensor,         next_token_hits_stopping_criteria: torch.Tensor,         early_stopping: Union[bool...

[View in documentation](utils.py_docs.md)

### `next_token_logits`

Occurrences: 5

Context: ... # (the clone itself is always small)             next_token_logits = outputs.logits[:, -1, :].to(copy=True, dtype=to...

[View in documentation](utils.py_docs.md)

### `next_token_scores`

Occurrences: 4

Context: ...           # pre-process distribution             next_token_scores = logits_processor(input_ids, next_token_logits) ...

[View in documentation](utils.py_docs.md)

### `next_tokens`

Occurrences: 6

Context: ...ncompatible ops']", find solution                 next_tokens = torch.multinomial(probs, num_samples=1).squeeze...

[View in documentation](utils.py_docs.md)

### `next_topk_indices`

Occurrences: 4

Context: ...ping_criteria.to(torch.float32) * -1.0e9          next_topk_indices = torch.topk(topk_running_log_probs, k=num_beams)...

[View in documentation](utils.py_docs.md)

### `no_exist`

Occurrences: 1

Context: ... the model repo. If it doesn't exist, a file in `.no_exist` cache directory         # is created (preventing...

[View in documentation](utils.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        return generation_mode_kwargs      @torch.no_grad()     def generate(         self,         inputs:...

[View in documentation](utils.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 3

Context: ...repetition_penalty))         if generation_config.no_repeat_ngram_size is not None and generation_config.no_repeat_ngram...

[View in documentation](utils.py_docs.md)

### `normalize_logits`

Occurrences: 7

Context: ...m_indices: Optional[torch.Tensor] = None,         normalize_logits: bool = False,     ) -> torch.Tensor:         """...

[View in documentation](utils.py_docs.md)

### `num_assistant_tokens`

Occurrences: 2

Context: ...idate_generator.assistant_model.generation_config.num_assistant_tokens = (                 candidate_generator.num_assis...

[View in documentation](utils.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 1

Context: ...idate_generator.assistant_model.generation_config.num_assistant_tokens_schedule == "heuristic"         ):             candidate_g...

[View in documentation](utils.py_docs.md)

### `num_beam`

Occurrences: 2

Context: ...ed sequences.         """         # Only the top `num_beam` sequences can be considered for the final return...

[View in documentation](utils.py_docs.md)

### `num_beams`

Occurrences: 72

Context: ...           with each tensor of shape `(batch_size*num_beams, config.vocab_size)`.         logits (`tuple(torc...

[View in documentation](utils.py_docs.md)

### `num_beams_to_select`

Occurrences: 1

Context: ...am_indices (`torch.Tensor` of shape `(batch_size, num_beams_to_select)`): The indices of the beams to                 s...

[View in documentation](utils.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...       `torch.FloatTensor` of shape `(batch_size, num_heads, generated_length, sequence_length)`.         hid...

[View in documentation](utils.py_docs.md)

### `num_new_tokens`

Occurrences: 4

Context: ...        is_encoder_decoder: bool = False,         num_new_tokens: int = 1,     ) -> dict[str, Any]:         # upda...

[View in documentation](utils.py_docs.md)

### `num_output_tokens`

Occurrences: 1

Context: ...eration_config._eos_token_tensor,                 num_output_tokens=generation_config.prompt_lookup_num_tokens,      ...

[View in documentation](utils.py_docs.md)

### `num_return_sequences`

Occurrences: 29

Context: ...quences (`torch.LongTensor` of shape `(batch_size*num_return_sequences, sequence_length)`):             The generated se...

[View in documentation](utils.py_docs.md)

### `num_samples`

Occurrences: 4

Context: ...           next_tokens = torch.multinomial(probs, num_samples=1).squeeze(1)             else:                 n...

[View in documentation](utils.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...okenizer, AutoModelForCausalLM         >>> import numpy as np          >>> tokenizer = GPT2Tokenizer.from...

[View in documentation](utils.py_docs.md)

### `object_type`

Occurrences: 2

Context: ...ype(custom) is type(default):                     object_type = "stopping criteria" if isinstance(custom, Stopp...

[View in documentation](utils.py_docs.md)

### `offload_cache`

Occurrences: 4

Context: ...("encoder_outputs") is not None         )         offload_cache = "offloaded" in cache_implementation          if...

[View in documentation](utils.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...tion_mask = torch.cat(                     (torch.ones_like(decoder_attention_mask)[:, :1], decoder_attention...

[View in documentation](utils.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...        vocab_size = self.get_output_embeddings().out_features         elif self.__class__.__name__ == "BarkSema...

[View in documentation](utils.py_docs.md)

### `output_attentions`

Occurrences: 34

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True`):             Tuple (one element for each g...

[View in documentation](utils.py_docs.md)

### `output_fill_value`

Occurrences: 2

Context: ...ent token in loop and completed sequences         output_fill_value = pad_token_id or eos_token_id[0] if eos_token_id...

[View in documentation](utils.py_docs.md)

### `output_hidden_states`

Occurrences: 28

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_hidden_states=True`):             Tuple (one element for each g...

[View in documentation](utils.py_docs.md)

### `output_length`

Occurrences: 4

Context: ...gth does NOT include the input length         >>> output_length = np.sum(transition_scores.numpy() < 0, axis=1)  ...

[View in documentation](utils.py_docs.md)

### `output_logits`

Occurrences: 17

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_logits=True`):             Unprocessed prediction scores...

[View in documentation](utils.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...n by models that can generate non-text output     output_modalities = "text"      def adjust_generation_fn(         s...

[View in documentation](utils.py_docs.md)

### `output_scores`

Occurrences: 24

Context: ...le(torch.FloatTensor)` *optional*, returned when `output_scores=True`):             Processed prediction scores o...

[View in documentation](utils.py_docs.md)

### `output_vocab_size`

Occurrences: 1

Context: ...anticModel":             vocab_size = self.config.output_vocab_size         else:             vocab_size = self.confi...

[View in documentation](utils.py_docs.md)

### `p_prime`

Occurrences: 5

Context: ...      q_n_plus_1 = q[:, n_matches, :]             p_prime = torch.clamp((p_n_plus_1 - q_n_plus_1), min=0)  ...

[View in documentation](utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...mport torch import torch.distributed as dist from packaging import version from torch import nn  from ..cache...

[View in documentation](utils.py_docs.md)

### `pad_token_id`

Occurrences: 24

Context: ...ict[str, Any],     ) -> torch.LongTensor:         pad_token_id = generation_config._pad_token_tensor         eos...

[View in documentation](utils.py_docs.md)

### `pad_token_tensor`

Occurrences: 6

Context: ...ation_config.eos_token_id, device=device)         pad_token_tensor = _tensor_or_none(generation_config.pad_token_id,...

[View in documentation](utils.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...                 "generation results, please set `padding_side='left'` when initializing the tokenizer."        ...

[View in documentation](utils.py_docs.md)

### `past_buckets_states`

Occurrences: 2

Context: ...ls     "state",  # rwkv     "mems",  # xlnet     "past_buckets_states",  # reformer ]  GENERATION_MODES_MAPPING = {    ...

[View in documentation](utils.py_docs.md)

### `past_key_values`

Occurrences: 54

Context: ...cache at generation time ALL_CACHE_NAMES = [     "past_key_values",  # default     "cache_params",  # mamba-based m...

[View in documentation](utils.py_docs.md)

### `past_length`

Occurrences: 9

Context: ...orch.int64, device=device).cumsum(0) - 1          past_length = 0         if model_kwargs.get("past_key_values"...

[View in documentation](utils.py_docs.md)

### `past_positions`

Occurrences: 6

Context: ...][-1:] + num_new_tokens         else:             past_positions = model_kwargs.pop("cache_position")             ...

[View in documentation](utils.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...input_ids`, `input_values`, `input_features`, or `pixel_values`.             generation_config ([`~generation.Ge...

[View in documentation](utils.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...ey and cloning when appropriate,         creating position_ids from the attention_mask when missing, slicing inp...

[View in documentation](utils.py_docs.md)

### `position_ids_key`

Occurrences: 5

Context: ....is_encoder_decoder else "attention_mask"         position_ids_key = "decoder_position_ids" if self.config.is_encode...

[View in documentation](utils.py_docs.md)

### `possible_cache_name`

Occurrences: 5

Context: ...keeping its naming used in model code         for possible_cache_name in ALL_CACHE_NAMES:             if possible_cache...

[View in documentation](utils.py_docs.md)

### `prefill_chunk_size`

Occurrences: 2

Context: ...nfig, model_kwargs):         if generation_config.prefill_chunk_size is None:             model_kwargs = self._get_ini...

[View in documentation](utils.py_docs.md)

### `prefill_consumed`

Occurrences: 6

Context: ...            else self.__call__         )          prefill_consumed = False         outputs = self._prefill(input_ids...

[View in documentation](utils.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 12

Context: ...t_ids: Optional[torch.LongTensor] = None,         prefix_allowed_tokens_fn: Optional[Callable[[int, torch.Tensor], list[int]...

[View in documentation](utils.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 10

Context: ...         return inputs_embeds, input_ids      def prepare_inputs_for_generation(         self,         input_ids: torch.LongTenso...

[View in documentation](utils.py_docs.md)

### `prepared_logits_processor`

Occurrences: 2

Context: ...e logits processors and stopping criteria         prepared_logits_processor = self._get_logits_processor(             generat...

[View in documentation](utils.py_docs.md)

### `prepared_stopping_criteria`

Occurrences: 2

Context: ...negative_prompt_attention_mask,         )         prepared_stopping_criteria = self._get_stopping_criteria(             genera...

[View in documentation](utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 14

Context: ...  from_auto_class,         from_pipeline,         pretrained_model_name_or_path,         cache_dir,         force_download,      ...

[View in documentation](utils.py_docs.md)

### `probability_ratio`

Occurrences: 6

Context: ...ngth), new_candidate_input_ids].squeeze(0, 1)     probability_ratio = p_i / q_i      # When probability_ratio > 1 (i....

[View in documentation](utils.py_docs.md)

### `prompt_ids`

Occurrences: 1

Context: ...sequences = [                 outputs[f"req_{i}"].prompt_ids + outputs[f"req_{i}"].generated_tokens for i in r...

[View in documentation](utils.py_docs.md)

### `prompt_lookup_num_tokens`

Occurrences: 3

Context: ...   - *assisted decoding* if `assistant_model` or `prompt_lookup_num_tokens` is passed to `.generate()`      To learn more ab...

[View in documentation](utils.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...ing_utils import create_masks_for_generate from ..pytorch_utils import isin_mps_friendly from ..tokenization_util...

[View in documentation](utils.py_docs.md)

### `rand_like`

Occurrences: 1

Context: ... tokens until the first rejection     r_i = torch.rand_like(probability_ratio)     is_accepted = r_i <= proba...

[View in documentation](utils.py_docs.md)

### `raw_logits`

Occurrences: 12

Context: ..._in_generate and output_scores) else None         raw_logits = () if (return_dict_in_generate and output_logit...

[View in documentation](utils.py_docs.md)

### `reconstructed_scores`

Occurrences: 2

Context: ...odel.generation_config.length_penalty         >>> reconstructed_scores = transition_scores.sum(axis=1) / (output_length*...

[View in documentation](utils.py_docs.md)

### `recurrent_gemma`

Occurrences: 1

Context: ..._cache` below because some stateful models (like `recurrent_gemma`) expect input slicing if         # their caching...

[View in documentation](utils.py_docs.md)

### `remove_invalid_values`

Occurrences: 1

Context: ...     )             )         if generation_config.remove_invalid_values is True:             processors.append(InfNanRemo...

[View in documentation](utils.py_docs.md)

### `renormalize_logits`

Occurrences: 1

Context: ...cessor, when present         if generation_config.renormalize_logits is True:             processors.append(LogitNorma...

[View in documentation](utils.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...                  model_kwargs["past_key_values"].reorder_cache(beam_idx)              cur_len = cur_len + 1     ...

[View in documentation](utils.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ... expand_size, ...]"""         # Do not call torch.repeat_interleave if expand_size is 1 because it clones         # t...

[View in documentation](utils.py_docs.md)

### `repetition_penalty`

Occurrences: 4

Context: ...                assistant_model.generation_config.repetition_penalty = None                 candidate_generator = Univ...

[View in documentation](utils.py_docs.md)

### `repo_loading_kwargs`

Occurrences: 3

Context: ...ained_model_name_or_path is not None:             repo_loading_kwargs = {                 "cache_dir": cache_dir,      ...

[View in documentation](utils.py_docs.md)

### `requirements_file`

Occurrences: 1

Context: ...ments(             pretrained_model_name_or_path, requirements_file="custom_generate/requirements.txt", **kwargs     ...

[View in documentation](utils.py_docs.md)

### `requires_attention_mask`

Occurrences: 2

Context: ...ignature(self.forward).parameters.keys())         requires_attention_mask = "encoder_outputs" not in model_kwargs         k...

[View in documentation](utils.py_docs.md)

### `requires_cross_attention_cache`

Occurrences: 6

Context: ...s the resulting cache object.         """         requires_cross_attention_cache = (             self.config.is_encoder_decoder or...

[View in documentation](utils.py_docs.md)

### `resolve_trust_remote_code`

Occurrences: 2

Context: ..._cached_module_file,     get_class_in_module,     resolve_trust_remote_code, ) from ..integrations.deepspeed import is_deepsp...

[View in documentation](utils.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...else self.main_input_name         encoder_kwargs["return_dict"] = True         encoder_kwargs[model_input_name]...

[View in documentation](utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 40

Context: ...puts = model.generate(**inputs, max_new_tokens=5, return_dict_in_generate=True, output_scores=True)         >>> transition_...

[View in documentation](utils.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...n_id         >>> inputs = tokenizer(["Today is"], return_tensors="pt")          >>> # Example 1: Print the scores ...

[View in documentation](utils.py_docs.md)

### `returns`

Occurrences: 4

Context: ...     ) -> Callable:         """         Loads and returns a custom generate function, given a model repo.  ...

[View in documentation](utils.py_docs.md)

### `running_beam_indices`

Occurrences: 10

Context: ...         running_sequences: torch.Tensor,         running_beam_indices: torch.Tensor,         cur_len: int,         deco...

[View in documentation](utils.py_docs.md)

### `running_beam_scores`

Occurrences: 10

Context: ...stop_heuristic_unsatisfied: torch.Tensor,         running_beam_scores: torch.Tensor,         beam_scores: torch.Tensor,...

[View in documentation](utils.py_docs.md)

### `running_sequences`

Occurrences: 11

Context: ...     accumulated_log_probs: torch.Tensor,         running_sequences: torch.Tensor,         running_beam_indices: torc...

[View in documentation](utils.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.             tru...

[View in documentation](utils.py_docs.md)

### `scores`

Occurrences: 97

Context: ...finished early due to the `eos_token_id`.         scores (`tuple(torch.FloatTensor)` *optional*, returned ...

[View in documentation](utils.py_docs.md)

### `selected_tokens`

Occurrences: 4

Context: ... = new_logits.softmax(dim=-1)                     selected_tokens = torch.multinomial(probs[0, :, :], num_samples=1...

[View in documentation](utils.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...cache"):             cache_to_check = self._cache.self_attention_cache if requires_cross_attention_cache else self._cach...

[View in documentation](utils.py_docs.md)

### `self_attention_cache_kwargs`

Occurrences: 2

Context: ...        )          if need_new_cache:             self_attention_cache_kwargs = {                 "config": self.config.get_tex...

[View in documentation](utils.py_docs.md)

### `seq_bias`

Occurrences: 5

Context: ...ns) to the tail token             """             seq_bias key has to be tuple with int so have to use      ...

[View in documentation](utils.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...on steps] with # generation steps being         # seq_len - input_length         scores = torch.stack(score...

[View in documentation](utils.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...g,                     # we only need batch size, seq_length and dtype here - we don't care about the values o...

[View in documentation](utils.py_docs.md)

### `sequence_bias`

Occurrences: 4

Context: ...     )             )         if generation_config.sequence_bias is not None:             processors.append(Sequen...

[View in documentation](utils.py_docs.md)

### `sequence_length`

Occurrences: 35

Context: ...uences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             The generated sequences. The seco...

[View in documentation](utils.py_docs.md)

### `sequences_as_tensor`

Occurrences: 4

Context: ...erate method, we unsqueeze the tensor             sequences_as_tensor = torch.tensor(sequences, dtype=torch.long, devic...

[View in documentation](utils.py_docs.md)

### `sequences_scores`

Occurrences: 7

Context: ...finished early due to the `eos_token_id`.         sequences_scores (`torch.FloatTensor` of shape `(batch_size*num_re...

[View in documentation](utils.py_docs.md)

### `should`

Occurrences: 31

Context: ... are run in `transformers` CI.      A model class should inherit from `GenerationMixin` to enable calling ...

[View in documentation](utils.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...trip() for p in tokenizer.batch_decode(input_ids, skip_special_tokens=True)]         input_ids = tokenizer(            ...

[View in documentation](utils.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...fig.cache_implementation in ["static", "hybrid", "sliding_window"] or (             "past_key_values" in model_kwa...

[View in documentation](utils.py_docs.md)

### `space_tok`

Occurrences: 2

Context: ...nvert_tokens_to_ids(" ") is not None:             space_tok = tokenizer.convert_ids_to_tokens(tokenizer.conve...

[View in documentation](utils.py_docs.md)

### `special_model_name`

Occurrences: 2

Context: ... return not cls._is_stateful and all(             special_model_name not in cls.__name__.lower()             for speci...

[View in documentation](utils.py_docs.md)

### `speculative`

Occurrences: 3

Context: ...e have logits for the candidates (originally from speculative decoding)             # 👉 Apply algorithm 1 from ...

[View in documentation](utils.py_docs.md)

### `stop_strings`

Occurrences: 3

Context: ...on_config.max_time))         if generation_config.stop_strings is not None:             if tokenizer is None:   ...

[View in documentation](utils.py_docs.md)

### `stopping_criteria`

Occurrences: 28

Context: ...hedClassifierFreeGuidanceLogitsProcessor, ) from .stopping_criteria import (     ConfidenceCriteria,     EosTokenCrit...

[View in documentation](utils.py_docs.md)

### `suppress_tokens`

Occurrences: 2

Context: ...     )             )         if generation_config.suppress_tokens is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `synced_gpus`

Occurrences: 27

Context: ...         custom_generate,         kwargs,         synced_gpus,         assistant_model,         streamer,     )...

[View in documentation](utils.py_docs.md)

### `tail_id`

Occurrences: 2

Context: ...de(t) for t in tail_ids)          for batch_idx, (tail_id, tail_tok) in enumerate(zip(tail_ids, tail_toks))...

[View in documentation](utils.py_docs.md)

### `tail_ids`

Occurrences: 4

Context: ...mel() == 0:             return input_ids          tail_ids = input_ids[:, -1].tolist()          # tail token...

[View in documentation](utils.py_docs.md)

### `tail_tok`

Occurrences: 2

Context: ... t in tail_ids)          for batch_idx, (tail_id, tail_tok) in enumerate(zip(tail_ids, tail_toks)):         ...

[View in documentation](utils.py_docs.md)

### `tail_toks`

Occurrences: 3

Context: ...enizer.convert_tokens_to_ids(" "))[0]             tail_toks = (tokenizer.decode(t).replace(" ", space_tok) fo...

[View in documentation](utils.py_docs.md)

### `take_along_dim`

Occurrences: 2

Context: ...or with the selected beams         """         # `take_along_dim` requires its indices arg to have the same number...

[View in documentation](utils.py_docs.md)

### `target_length`

Occurrences: 1

Context: ...uence_length=sequence_length,                     target_length=past_key_values.get_max_cache_shape(),           ...

[View in documentation](utils.py_docs.md)

### `target_tokenizer`

Occurrences: 8

Context: ...odel: Optional["PreTrainedModel"] = None,         target_tokenizer: Optional["PreTrainedTokenizerBase"] = None,     ...

[View in documentation](utils.py_docs.md)

### `test_elements`

Occurrences: 3

Context: ...        isin_mps_friendly(elements=inputs_tensor, test_elements=pad_token_id).any()         )         is_pad_toke...

[View in documentation](utils.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...        # `MusicgenForConditionalGeneration` has `text_encoder` and `audio_encoder`.             # Also, it has ...

[View in documentation](utils.py_docs.md)

### `text_generation`

Occurrences: 3

Context: ...ingface.co/docs/transformers/main/en/main_classes/text_generation)"                 )             generation_config...

[View in documentation](utils.py_docs.md)

### `this`

Occurrences: 43

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](utils.py_docs.md)

### `this_peer_finished`

Occurrences: 16

Context: ...n result      def _has_unfinished_sequences(self, this_peer_finished: bool, synced_gpus: bool, device: torch.device) -...

[View in documentation](utils.py_docs.md)

### `this_peer_finished_flag`

Occurrences: 3

Context: ...rs finished generating their sequence             this_peer_finished_flag = torch.tensor(0.0 if this_peer_finished else 1.0...

[View in documentation](utils.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...elf.generation_config.from_dict(generation_config.to_dict())         elif self.can_generate() and pretraine...

[View in documentation](utils.py_docs.md)

### `token_healing`

Occurrences: 1

Context: ...l_kwargs,         )          if generation_config.token_healing:             input_ids = self.heal_tokens(input_i...

[View in documentation](utils.py_docs.md)

### `token_ids`

Occurrences: 3

Context: ... are passed                 through `streamer.put(token_ids)` and the streamer is responsible for any further...

[View in documentation](utils.py_docs.md)

### `token_type_ids`

Occurrences: 12

Context: ...        for model_input_name in ["position_ids", "token_type_ids", "decoder_position_ids"]:             model_inpu...

[View in documentation](utils.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...m ..pytorch_utils import isin_mps_friendly from ..tokenization_utils import ExtensionsTrie from ..utils import (     M...

[View in documentation](utils.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ....modeling_utils import PreTrainedModel     from ..tokenization_utils_base import PreTrainedTokenizerBase     from .streamer...

[View in documentation](utils.py_docs.md)

### `top_h`

Occurrences: 3

Context: ...ig.temperature))             if generation_config.top_h is not None:                 processors.append(To...

[View in documentation](utils.py_docs.md)

### `top_k`

Occurrences: 4

Context: ...n_config.top_h))             if generation_config.top_k is not None and generation_config.top_k != 0:    ...

[View in documentation](utils.py_docs.md)

### `top_num_beam_mask`

Occurrences: 5

Context: ...ken_hits_stopping_criteria: torch.Tensor,         top_num_beam_mask: torch.Tensor,         num_beams: int,         cu...

[View in documentation](utils.py_docs.md)

### `top_p`

Occurrences: 4

Context: ...               )             if generation_config.top_p is not None and generation_config.top_p < 1.0:   ...

[View in documentation](utils.py_docs.md)

### `topk_current_beam_indices`

Occurrences: 4

Context: ... division and token id by modulo division         topk_current_beam_indices = topk_indices // vocab_size         topk_running...

[View in documentation](utils.py_docs.md)

### `topk_ids`

Occurrences: 3

Context: ...ing_sequences, topk_current_beam_indices)         topk_ids = topk_indices % vocab_size          # Update seq...

[View in documentation](utils.py_docs.md)

### `topk_indices`

Occurrences: 5

Context: ...om _all_ beams.         if do_sample:             topk_indices = torch.multinomial(                 nn.functiona...

[View in documentation](utils.py_docs.md)

### `topk_log_probs`

Occurrences: 17

Context: ...m_samples=beams_to_keep             )             topk_log_probs = torch.gather(input=accumulated_log_probs, dim=1...

[View in documentation](utils.py_docs.md)

### `topk_merged_indices`

Occurrences: 5

Context: ... did_top_num_beams_just_finished), dim=1)         topk_merged_indices = torch.topk(merged_scores, k=num_beams)[1]      ...

[View in documentation](utils.py_docs.md)

### `topk_running_beam_indices`

Occurrences: 12

Context: ...beam_indices = topk_indices // vocab_size         topk_running_beam_indices = self._gather_beams(running_beam_indices, topk_c...

[View in documentation](utils.py_docs.md)

### `topk_running_log_probs`

Occurrences: 3

Context: ...         # to a very large negative value         topk_running_log_probs = topk_log_probs + next_token_hits_stopping_crite...

[View in documentation](utils.py_docs.md)

### `topk_running_sequences`

Occurrences: 13

Context: ..._beam_indices, topk_current_beam_indices)         topk_running_sequences = self._gather_beams(running_sequences, topk_curr...

[View in documentation](utils.py_docs.md)

### `torch`

Occurrences: 342

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import torch import torch.distributed as dist from packaging i...

[View in documentation](utils.py_docs.md)

### `torch.distributed`

Occurrences: 1

Context: ...ECKING, Any, Optional, Union  import torch import torch.distributed as dist from packaging import version from torch ...

[View in documentation](utils.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...ated methods     GenerationMode.DOLA_GENERATION: "transformers-community/dola",     GenerationMode.CONTRASTIVE_S...

[View in documentation](utils.py_docs.md)

### `transformers_version`

Occurrences: 2

Context: ...ersion.parse(version.parse(self.generation_config.transformers_version).base_version)             if use_model_defaults ...

[View in documentation](utils.py_docs.md)

### `transition_scores`

Occurrences: 9

Context: ...in_generate=True, output_scores=True)         >>> transition_scores = model.compute_transition_scores(         ...   ...

[View in documentation](utils.py_docs.md)

### `trimmed_ids`

Occurrences: 5

Context: ...onfig.update(sequence_bias=seq_bias)              trimmed_ids = batch_ids[:-1]              """             the...

[View in documentation](utils.py_docs.md)

### `trust_remote_code`

Occurrences: 20

Context: ...ken,         revision,         subfolder,         trust_remote_code,         **kwargs,     ):         if self.can_gen...

[View in documentation](utils.py_docs.md)

### `typical_p`

Occurrences: 3

Context: ...               )             if generation_config.typical_p is not None and generation_config.typical_p < 1.0...

[View in documentation](utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](utils.py_docs.md)

### `unconditional_attention_mask`

Occurrences: 1

Context: ...onal_ids=negative_prompt_ids,                     unconditional_attention_mask=negative_prompt_attention_mask,                  ...

[View in documentation](utils.py_docs.md)

### `unconditional_ids`

Occurrences: 1

Context: ...le,                     self,                     unconditional_ids=negative_prompt_ids,                     uncondit...

[View in documentation](utils.py_docs.md)

### `unfinished_sequences`

Occurrences: 10

Context: ...pe[:2]         this_peer_finished = False         unfinished_sequences = torch.ones(batch_size, dtype=torch.long, device...

[View in documentation](utils.py_docs.md)

### `unused_model_args`

Occurrences: 4

Context: ...             model_kwargs.pop(key, None)          unused_model_args = []         model_args = set(inspect.signature(s...

[View in documentation](utils.py_docs.md)

### `update_candidate_strategy`

Occurrences: 1

Context: ...trategy if needed             candidate_generator.update_candidate_strategy(input_ids, new_logits, n_matches)              # ...

[View in documentation](utils.py_docs.md)

### `use_cache`

Occurrences: 25

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True`):             Returns the model cache, used...

[View in documentation](utils.py_docs.md)

### `use_model_defaults`

Occurrences: 11

Context: ...ation_config: Optional[GenerationConfig],         use_model_defaults: Optional[bool] = None,         **kwargs: Any,   ...

[View in documentation](utils.py_docs.md)

### `user_defined_cache`

Occurrences: 3

Context: ...heck for conflicting `generate` arguments         user_defined_cache = model_kwargs.get(cache_name)         if user_de...

[View in documentation](utils.py_docs.md)

### `using_compilable_cache`

Occurrences: 2

Context: ...ile_config._compile_all_devices         )         using_compilable_cache = (             isinstance(model_kwargs.get("past...

[View in documentation](utils.py_docs.md)

### `using_custom`

Occurrences: 3

Context: ...         for default in default_list:             using_custom = False             for custom in custom_list:   ...

[View in documentation](utils.py_docs.md)

### `using_model_generation_config`

Occurrences: 3

Context: ...o): per-model generation config classes.          using_model_generation_config = False         if generation_config is None:    ...

[View in documentation](utils.py_docs.md)

### `usual_mode_kwargs`

Occurrences: 2

Context: ...sinstance(custom_generate, Callable):             usual_mode_kwargs = inspect.signature(GenerationMixin._sample).para...

[View in documentation](utils.py_docs.md)

### `valid_continuations`

Occurrences: 2

Context: .... we have         # reached `max_length``         valid_continuations = ~torch.all(next_token_hits_stopping_criteria)  ...

[View in documentation](utils.py_docs.md)

### `valid_hardware`

Occurrences: 2

Context: ...       return False          # Base logic         valid_hardware = self.device.type in ["cuda", "xpu"] or bool(   ...

[View in documentation](utils.py_docs.md)

### `valid_tokens`

Occurrences: 8

Context: ...and candidate_logits is not None:                 valid_tokens, n_matches = _speculative_sampling(              ...

[View in documentation](utils.py_docs.md)

### `version`

Occurrences: 4

Context: ...t torch.distributed as dist from packaging import version from torch import nn  from ..cache_utils import (...

[View in documentation](utils.py_docs.md)

### `vocab_size`

Occurrences: 30

Context: ...), with each tensor of shape `(batch_size, config.vocab_size)`.         logits (`tuple(torch.FloatTensor)` *op...

[View in documentation](utils.py_docs.md)

### `vocab_trie`

Occurrences: 2

Context: ...izer.bos_token_id, tokenizer.pad_token_id         vocab_trie = ExtensionsTrie(tokenizer.get_vocab())         g...

[View in documentation](utils.py_docs.md)

### `warning_once`

Occurrences: 9

Context: ...lse "logits processor"                     logger.warning_once(                         f"A custom {object_type}...

[View in documentation](utils.py_docs.md)

### `warnings`

Occurrences: 12

Context: ... import functools import inspect import os import warnings from collections.abc import Callable from datacla...

[View in documentation](utils.py_docs.md)

### `watermarking_config`

Occurrences: 2

Context: ...inished (see #34630)         if generation_config.watermarking_config is not None:             processors.append(      ...

[View in documentation](utils.py_docs.md)

### `worst_finished_score`

Occurrences: 2

Context: ...best_hypothetical_length**length_penalty)         worst_finished_score = torch.where(is_sent_finished, torch.min(beam_sc...

[View in documentation](utils.py_docs.md)

