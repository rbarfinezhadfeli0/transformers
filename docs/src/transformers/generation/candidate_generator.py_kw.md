# Keywords: candidate_generator.py

**File**: `src/transformers/generation/candidate_generator.py`
**Keywords extracted**: 278

---

## Keyword Index

### `AssistantToTargetTranslator`

Occurrences: 5

Context: ...urn self.original_embedding(my_input_ids)   class AssistantToTargetTranslator:     """     Translates token ids and logits betw...

[View in documentation](candidate_generator.py_docs.md)

### `AssistantVocabTranslatorCache`

Occurrences: 1

Context: ...ndices_mask]         return target_logits   class AssistantVocabTranslatorCache:     """     Cache for `AssistantToTargetTranslat...

[View in documentation](candidate_generator.py_docs.md)

### `AssistedCandidateGenerator`

Occurrences: 6

Context: ... "`update_candidate_strategy`."         )   class AssistedCandidateGenerator(CandidateGenerator):     """     `CandidateGenera...

[View in documentation](candidate_generator.py_docs.md)

### `AssistedCandidateGeneratorDifferentTokenizers`

Occurrences: 4

Context: ...   return candidate_ids, candidate_logits   class AssistedCandidateGeneratorDifferentTokenizers(AssistedCandidateGenerator):     """     `Candida...

[View in documentation](candidate_generator.py_docs.md)

### `CandidateGenerator`

Occurrences: 8

Context: ...nfiguration_utils import GenerationConfig   class CandidateGenerator:     """Abstract base class for all candidate gen...

[View in documentation](candidate_generator.py_docs.md)

### `DistilWhisper`

Occurrences: 1

Context: ...encoder-decoder with decoder-only assistant (like DistilWhisper)             self.input_ids_key = "input_ids"    ...

[View in documentation](candidate_generator.py_docs.md)

### `DynamicCache`

Occurrences: 1

Context: ... roll back the cache in assisted generation, only DynamicCache is supported         self.generation_config.cache...

[View in documentation](candidate_generator.py_docs.md)

### `EarlyExitCandidateGenerator`

Occurrences: 1

Context: ...  # Currently does nothing         return   class EarlyExitCandidateGenerator(AssistedCandidateGenerator):     """     `Candida...

[View in documentation](candidate_generator.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...Tensor) -> tuple[torch.LongTensor, Optional[torch.FloatTensor]]:         """         Fetches the candidates to ...

[View in documentation](candidate_generator.py_docs.md)

### `GenerationConfig`

Occurrences: 8

Context: ...okenizerBase     from .configuration_utils import GenerationConfig   class CandidateGenerator:     """Abstract base ...

[View in documentation](candidate_generator.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](candidate_generator.py_docs.md)

### `LogitsProcessor`

Occurrences: 4

Context: ...List`]. List of instances of class derived from [`LogitsProcessor`]             used to modify the prediction score...

[View in documentation](candidate_generator.py_docs.md)

### `LogitsProcessorList`

Occurrences: 17

Context: ...ort isin_mps_friendly from .logits_process import LogitsProcessorList, MinLengthLogitsProcessor, SuppressTokensLogitsPr...

[View in documentation](candidate_generator.py_docs.md)

### `LongTensor`

Occurrences: 50

Context: ...""      def get_candidates(self, input_ids: torch.LongTensor) -> tuple[torch.LongTensor, Optional[torch.FloatT...

[View in documentation](candidate_generator.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 4

Context: ... from .logits_process import LogitsProcessorList, MinLengthLogitsProcessor, SuppressTokensLogitsProcessor   if TYPE_CHECKING...

[View in documentation](candidate_generator.py_docs.md)

### `MinNewTokensLogitsProcessor`

Occurrences: 1

Context: ...Processor` if exists (NOTE: no need to check for `MinNewTokensLogitsProcessor`)         self.main_model_min_length = self.gener...

[View in documentation](candidate_generator.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ated to each candidate.         """         raise NotImplementedError(             f"{self.__class__} is an abstract cl...

[View in documentation](candidate_generator.py_docs.md)

### `PreTrainedModel`

Occurrences: 11

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..tokenization_utils_base import PreTrai...

[View in documentation](candidate_generator.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 15

Context: ...edModel     from ..tokenization_utils_base import PreTrainedTokenizerBase     from .configuration_utils import GenerationCo...

[View in documentation](candidate_generator.py_docs.md)

### `PromptLookupCandidateGenerator`

Occurrences: 1

Context: ...tant_input_ids, len(assistant_new_ids[0])   class PromptLookupCandidateGenerator(CandidateGenerator):     """     `CandidateGenera...

[View in documentation](candidate_generator.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 2

Context: ...rt LogitsProcessorList, MinLengthLogitsProcessor, SuppressTokensLogitsProcessor   if TYPE_CHECKING:     from ..modeling_utils imp...

[View in documentation](candidate_generator.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...e.  import copy import weakref from typing import TYPE_CHECKING, Any, Optional  import numpy as np import torch i...

[View in documentation](candidate_generator.py_docs.md)

### `UniversalSpeculativeDecodingGenerator`

Occurrences: 1

Context: ...:                 del assistant_dict[key]   class UniversalSpeculativeDecodingGenerator(AssistedCandidateGeneratorDifferentTokenizers):  ...

[View in documentation](candidate_generator.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... MinLengthLogitsProcessor):                 raise ValueError(                     "Passing `MinLengthLogitsPro...

[View in documentation](candidate_generator.py_docs.md)

### `WeakKeyDictionary`

Occurrences: 2

Context: ...d recomputing them.     """      _cache = weakref.WeakKeyDictionary()      @classmethod     def get_translator(      ...

[View in documentation](candidate_generator.py_docs.md)

### `_MapInputEmbedding`

Occurrences: 3

Context: ...dden_states)         return pruned_logits   class _MapInputEmbedding(nn.Module):     def __init__(self, original_embed...

[View in documentation](candidate_generator.py_docs.md)

### `_PruneReindexingLMHead`

Occurrences: 2

Context: ...ax_length]          return new_target_ids   class _PruneReindexingLMHead(nn.Module):     """     A class to prune and rein...

[View in documentation](candidate_generator.py_docs.md)

### `__init__`

Occurrences: 13

Context: ...dels, this is the encoder input.     """      def __init__(         self,         input_ids: torch.LongTenso...

[View in documentation](candidate_generator.py_docs.md)

### `_calculate_new_tokens`

Occurrences: 3

Context: ...ate         min_new_tokens, max_new_tokens = self._calculate_new_tokens(input_ids)         if max_new_tokens == 0:       ...

[View in documentation](candidate_generator.py_docs.md)

### `_generate_candidates`

Occurrences: 3

Context: ...s)         candidate_ids, candidate_logits = self._generate_candidates(generation_args)         return candidate_ids, ca...

[View in documentation](candidate_generator.py_docs.md)

### `_get_assistant_to_target_input_ids`

Occurrences: 2

Context: ...arget_to_assistant_input_ids = (             self._get_assistant_to_target_input_ids()         )         self._suppress_input_ids: lis...

[View in documentation](candidate_generator.py_docs.md)

### `_get_longest_diag_dict`

Occurrences: 2

Context: ...g.assistant_lookbehind      @staticmethod     def _get_longest_diag_dict(input_matrix, nonzero_idx):         """         C...

[View in documentation](candidate_generator.py_docs.md)

### `_get_longest_diag_index`

Occurrences: 2

Context: ...n         return diags      @staticmethod     def _get_longest_diag_index(input_matrix):         """         Returns the st...

[View in documentation](candidate_generator.py_docs.md)

### `_get_suppress_input_ids`

Occurrences: 3

Context: ...       self._suppress_input_ids: list[int] = self._get_suppress_input_ids()         self.logits_processors: Optional[Logits...

[View in documentation](candidate_generator.py_docs.md)

### `_get_tokens_diag`

Occurrences: 3

Context: ...dex, diag_start_length      @staticmethod     def _get_tokens_diag(prompt, prompt_plus_new_tokens):         """     ...

[View in documentation](candidate_generator.py_docs.md)

### `_prepare_assistant_input_ids`

Occurrences: 4

Context: ...      assistant_input_ids, remove_from_pkv = self._prepare_assistant_input_ids(input_ids)         self.prev_assistant_ids = assi...

[View in documentation](candidate_generator.py_docs.md)

### `_prepare_attention_mask`

Occurrences: 3

Context: ...added_tokens)             self.assistant_kwargs = _prepare_attention_mask(                 self.assistant_kwargs, input_ids...

[View in documentation](candidate_generator.py_docs.md)

### `_prepare_generation_args`

Occurrences: 4

Context: ...enerate candidates         generation_args = self._prepare_generation_args(input_ids, min_new_tokens, max_new_tokens)       ...

[View in documentation](candidate_generator.py_docs.md)

### `_prepare_token_type_ids`

Occurrences: 2

Context: ...            )             self.assistant_kwargs = _prepare_token_type_ids(self.assistant_kwargs, input_ids.shape[-1])      ...

[View in documentation](candidate_generator.py_docs.md)

### `_process_assistant_outputs`

Occurrences: 2

Context: ...f.assistant_kwargs)         new_target_ids = self._process_assistant_outputs(input_ids, assistant_output.sequences)          #...

[View in documentation](candidate_generator.py_docs.md)

### `_update_past_and_masks`

Occurrences: 7

Context: ...  # Update past key values and masks         self._update_past_and_masks(input_ids)         # Generate candidates         ...

[View in documentation](candidate_generator.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...e)         dest_ids = destination_tokenizer(text, add_special_tokens=True, return_tensors="pt")["input_ids"]         r...

[View in documentation](candidate_generator.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...tches             match_indices = matches.nonzero(as_tuple=True)[1]              # Iterate through match ind...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_candidate_ids`

Occurrences: 3

Context: ...     self, assistant_input_ids, target_input_ids, assistant_candidate_ids: torch.LongTensor     ) -> torch.LongTensor:     ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_candidate_logits`

Occurrences: 2

Context: ...gits_processors         self._prev_assistant_ids, assistant_candidate_logits = self._generate_candidates(generation_args)     ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_confidence_threshold`

Occurrences: 8

Context: ...neration_config.num_assistant_tokens         self.assistant_confidence_threshold = assistant_model.generation_config.assistant_con...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_dict`

Occurrences: 10

Context: ...se,     ) -> AssistantToTargetTranslator:         assistant_dict = cls._cache.get(target_tokenizer)         if ass...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_early_exit`

Occurrences: 4

Context: ...`generate`         # with early exit         self.assistant_early_exit = self.generation_config.assistant_early_exit    ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_id`

Occurrences: 3

Context: ...t_input_ids: dict[int, int] = {}         for tok, assistant_id in assistant_vocab.items():             target_id...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_indices_mask`

Occurrences: 3

Context: ...       )         # Mask for valid indices         assistant_indices_mask = self._assistant_to_target_input_ids != self.SUP...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_input_ids`

Occurrences: 30

Context: ...odel.device)         remove_from_pkv = 0          assistant_input_ids, remove_from_pkv = self._prepare_assistant_input_...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_kwargs`

Occurrences: 27

Context: ...repare the kwargs for the assistant model         assistant_kwargs = {}         for key, value in model_kwargs.items...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_logits`

Occurrences: 4

Context: ...eeze(0)), dim=1)      def get_target_logits(self, assistant_logits: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_lookbehind`

Occurrences: 3

Context: ....generation_config.target_lookbehind         self.assistant_lookbehind = assistant_model.generation_config.assistant_loo...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_model`

Occurrences: 54

Context: ...at are input IDs?](../glossary#input-ids)         assistant_model (`PreTrainedModel`):             The model to be ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_new_ids`

Occurrences: 9

Context: ...count:]          # Convert the new tokens         assistant_new_ids = None         if self._target_seq_len_with_candi...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_output`

Occurrences: 11

Context: ...e sequences using the assistant model."""         assistant_output = self.assistant_model.generate(**generation_args...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_overlap_token_ids`

Occurrences: 11

Context: ...    """      def __init__(self, original_lm_head, assistant_overlap_token_ids):         super().__init__()         self.pruned_...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_prune_lm_head`

Occurrences: 10

Context: ...aults to None for backward compatibility.         assistant_prune_lm_head (bool): Whether to prune the assistant model's la...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_sequences`

Occurrences: 2

Context: ...tputs(         self, input_ids: torch.LongTensor, assistant_sequences: torch.LongTensor     ) -> torch.LongTensor:     ...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_space_ids`

Occurrences: 3

Context: ...ds_to_tokens(target_space_ids)[0][0]              assistant_space_ids = self._assistant_tokenizer(space_str, add_specia...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_space_sign`

Occurrences: 4

Context: ... if len(assistant_space_ids) > 0:                 assistant_space_sign = self._assistant_tokenizer.convert_ids_to_tokens...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_to_target_input_ids`

Occurrences: 3

Context: ...ant_index = max(assistant_vocab.values())         assistant_to_target_input_ids = torch.full((max_assistant_index + 1,), self.SUP...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_tokenizer`

Occurrences: 18

Context: ... The tokenizer used for the target model.         assistant_tokenizer (`PreTrainedTokenizerBase`):             The toke...

[View in documentation](candidate_generator.py_docs.md)

### `assistant_vocab`

Occurrences: 6

Context: ...ocab = self._target_tokenizer.get_vocab()         assistant_vocab = self._assistant_tokenizer.get_vocab()          ...

[View in documentation](candidate_generator.py_docs.md)

### `assisted_generation`

Occurrences: 2

Context: ...  "Passing `MinLengthLogitsProcessor` when using `assisted_generation is disabled. "                     "Please pass i...

[View in documentation](candidate_generator.py_docs.md)

### `atm_translator`

Occurrences: 2

Context: ...ationConfig",         model_kwargs: dict,         atm_translator: AssistantToTargetTranslator,         inputs_tens...

[View in documentation](candidate_generator.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ... = "input_ids"             self.assistant_kwargs["attention_mask"] = self.assistant_kwargs.get(                 "d...

[View in documentation](candidate_generator.py_docs.md)

### `base_model`

Occurrences: 4

Context: ... of hidden layers to the early exit value         base_model = getattr(self.assistant_model, self.assistant_mo...

[View in documentation](candidate_generator.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...etattr(self.assistant_model, self.assistant_model.base_model_prefix)         original_num_hidden_layers = base_model....

[View in documentation](candidate_generator.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... IDs.         """         text = source_tokenizer.batch_decode(input_ids, skip_special_tokens=True, clean_up_tok...

[View in documentation](candidate_generator.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](candidate_generator.py_docs.md)

### `being`

Occurrences: 2

Context: ...the assistant pruning for the language model head being enabled.          This method is required for the...

[View in documentation](candidate_generator.py_docs.md)

### `best_diag`

Occurrences: 3

Context: ...)         diags_keys = list(diags.keys())         best_diag = np.argmax(diags_values)         diag_start_inde...

[View in documentation](candidate_generator.py_docs.md)

### `best_threshold`

Occurrences: 2

Context: ...hreshold_index = np.argmin(costs)                 best_threshold = thresholds[optimal_threshold_index]            ...

[View in documentation](candidate_generator.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ... inputs_tensor, assistant_model.generation_config.bos_token_id, assistant_kwargs             )             assis...

[View in documentation](candidate_generator.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...Cache is supported         self.generation_config.cache_implementation = "dynamic_full"          if (             is_skl...

[View in documentation](candidate_generator.py_docs.md)

### `candidate_ids`

Occurrences: 6

Context: ...nput_ids, min_new_tokens, max_new_tokens)         candidate_ids, candidate_logits = self._generate_candidates(gen...

[View in documentation](candidate_generator.py_docs.md)

### `candidate_idx`

Occurrences: 3

Context: ...                    )                         for candidate_idx, new_candidate_token in enumerate(chosen_ids):   ...

[View in documentation](candidate_generator.py_docs.md)

### `candidate_input_ids`

Occurrences: 2

Context: ...     chosen_ids = chosen_ids.unsqueeze(0)         candidate_input_ids = torch.cat((input_ids, chosen_ids), dim=1)      ...

[View in documentation](candidate_generator.py_docs.md)

### `candidate_length`

Occurrences: 10

Context: ...        `torch.LongTensor` of shape `(batch_size, candidate_length)` containing the candidate sequences to be       ...

[View in documentation](candidate_generator.py_docs.md)

### `candidate_logits`

Occurrences: 6

Context: ...ew_tokens, max_new_tokens)         candidate_ids, candidate_logits = self._generate_candidates(generation_args)     ...

[View in documentation](candidate_generator.py_docs.md)

### `chosen_ids`

Occurrences: 17

Context: ... + 1:             return input_ids, None          chosen_ids = None         match_found = False         for ng...

[View in documentation](candidate_generator.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...batch_decode(input_ids, skip_special_tokens=True, clean_up_tokenization_spaces=True)         dest_ids = destination_tokenizer(te...

[View in documentation](candidate_generator.py_docs.md)

### `cleanup`

Occurrences: 1

Context: ...         return mapping      @classmethod     def cleanup(cls):         """         Clean up dead reference...

[View in documentation](candidate_generator.py_docs.md)

### `compare_mat`

Occurrences: 5

Context: ...not in prompt_plus_new_tokens         """         compare_mat = prompt_plus_new_tokens.T == prompt         if n...

[View in documentation](candidate_generator.py_docs.md)

### `compare_mat_int`

Occurrences: 3

Context: ... compare_mat = torch.tensor(compare_mat)          compare_mat_int = compare_mat.to(int)          if not compare_mat...

[View in documentation](candidate_generator.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ils_base import PreTrainedTokenizerBase     from .configuration_utils import GenerationConfig   class CandidateGenerato...

[View in documentation](candidate_generator.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...       target_space_sign = self._target_tokenizer.convert_ids_to_tokens(target_space_ids)[0][0]              assistant_sp...

[View in documentation](candidate_generator.py_docs.md)

### `convert_kwargs`

Occurrences: 3

Context: ...ant input IDs, handling discrepancies."""         convert_kwargs = {             "source_tokenizer": self.target_t...

[View in documentation](candidate_generator.py_docs.md)

### `convert_source_tokens_to_target_tokens`

Occurrences: 4

Context: ...ength, new_tokens_only, discrepancy_only      def convert_source_tokens_to_target_tokens(         self,         input_ids,         source_...

[View in documentation](candidate_generator.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](candidate_generator.py_docs.md)

### `cross_attention_mask`

Occurrences: 4

Context: ...=-1)      # Handle cross attention models     if "cross_attention_mask" in model_kwargs:         # Mllama case         c...

[View in documentation](candidate_generator.py_docs.md)

### `cross_mask`

Occurrences: 8

Context: ...k" in model_kwargs:         # Mllama case         cross_mask = model_kwargs["cross_attention_mask"]         if...

[View in documentation](candidate_generator.py_docs.md)

### `cur_diag_len`

Occurrences: 3

Context: ...         visited.add(tuple_start_idx)             cur_diag_len = 1             start_idx += 1             while ...

[View in documentation](candidate_generator.py_docs.md)

### `dead_keys`

Occurrences: 4

Context: ...e the target_tokenizer is no longer alive         dead_keys = [key for key in cls._cache if key is None]     ...

[View in documentation](candidate_generator.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ...k"] = self.assistant_kwargs.get(                 "decoder_attention_mask",                 torch.ones((input_ids.shape[0],...

[View in documentation](candidate_generator.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...encoder-decoder             self.input_ids_key = "decoder_input_ids"         elif "encoder_outputs" in assistant_kwar...

[View in documentation](candidate_generator.py_docs.md)

### `derived`

Occurrences: 4

Context: ...LogitsProcessorList`]. List of instances of class derived from [`LogitsProcessor`]             used to modi...

[View in documentation](candidate_generator.py_docs.md)

### `dest_ids`

Occurrences: 2

Context: ...=True, clean_up_tokenization_spaces=True)         dest_ids = destination_tokenizer(text, add_special_tokens=...

[View in documentation](candidate_generator.py_docs.md)

### `destination_tokenizer`

Occurrences: 5

Context: ...     input_ids,         source_tokenizer,         destination_tokenizer,     ):         """         Convert token IDs fro...

[View in documentation](candidate_generator.py_docs.md)

### `diag_start_index`

Occurrences: 2

Context: ...      best_diag = np.argmax(diags_values)         diag_start_index = diags_keys[best_diag]         diag_start_length...

[View in documentation](candidate_generator.py_docs.md)

### `diag_start_length`

Occurrences: 2

Context: ... diag_start_index = diags_keys[best_diag]         diag_start_length = diags_values[best_diag]         return diag_sta...

[View in documentation](candidate_generator.py_docs.md)

### `diags_keys`

Occurrences: 2

Context: ...      diags_values = list(diags.values())         diags_keys = list(diags.keys())         best_diag = np.argma...

[View in documentation](candidate_generator.py_docs.md)

### `diags_values`

Occurrences: 3

Context: ..._matrix, input_matrix.nonzero()         )         diags_values = list(diags.values())         diags_keys = list(...

[View in documentation](candidate_generator.py_docs.md)

### `discrepancy_length`

Occurrences: 13

Context: ...dditional new tokens.         Output:             discrepancy_length: int, represents the number of tokens that need t...

[View in documentation](candidate_generator.py_docs.md)

### `discrepancy_length_diff`

Occurrences: 2

Context: ...iscrepancy_only.shape[1]:                         discrepancy_length_diff = discrepancy_length - discrepancy_only.shape[1] ...

[View in documentation](candidate_generator.py_docs.md)

### `discrepancy_only`

Occurrences: 11

Context: ...the new tokens that are not in prompt             discrepancy_only: 2D array of shape (batch_size, discrepancy_lengt...

[View in documentation](candidate_generator.py_docs.md)

### `discrepancy_with_old`

Occurrences: 2

Context: ...longest_location[0] + longest_diag_length         discrepancy_with_old = longest_location[1] + longest_diag_length      ...

[View in documentation](candidate_generator.py_docs.md)

### `dynamic_full`

Occurrences: 2

Context: ...   self.generation_config.cache_implementation = "dynamic_full"          if (             is_sklearn_available()...

[View in documentation](candidate_generator.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...er outputs with grads             if key not in ("encoder_outputs", "past_key_values"):                 assistant_k...

[View in documentation](candidate_generator.py_docs.md)

### `end_idx`

Occurrences: 5

Context: ...     start_idx = idx + ngram_size                 end_idx = start_idx + self.num_output_tokens             ...

[View in documentation](candidate_generator.py_docs.md)

### `eos_token_id`

Occurrences: 7

Context: ...el         self.assistant_model.generation_config.eos_token_id = generation_config.eos_token_id          # Prepa...

[View in documentation](candidate_generator.py_docs.md)

### `excess_length`

Occurrences: 3

Context: ...d(0)              # update self.probs             excess_length = len(self.probs) - len(self.matches)            ...

[View in documentation](candidate_generator.py_docs.md)

### `fake_candidate_logits`

Occurrences: 3

Context: ...e, fake_input_logits)                             fake_candidate_logits = fake_output_logits[0, new_candidate_token]     ...

[View in documentation](candidate_generator.py_docs.md)

### `fake_input_logits`

Occurrences: 2

Context: ...ith_candidate = input_ids                         fake_input_logits = torch.ones(                             (bsz, s...

[View in documentation](candidate_generator.py_docs.md)

### `fake_output_logits`

Occurrences: 2

Context: ...numerate(chosen_ids):                             fake_output_logits = self.logits_processor(sequence_with_candidate, ...

[View in documentation](candidate_generator.py_docs.md)

### `final_token_type`

Occurrences: 2

Context: ...ken_type_ids = model_kwargs["token_type_ids"]     final_token_type = token_type_ids[:, -1].unsqueeze(-1)     type_le...

[View in documentation](candidate_generator.py_docs.md)

### `first_eos_index`

Occurrences: 2

Context: ..._indices_eos.numel() > 0:                         first_eos_index = match_indices_eos[0].item()                    ...

[View in documentation](candidate_generator.py_docs.md)

### `forward`

Occurrences: 5

Context: ...reduce the number of unnecessary draft and target forward passes. The costs are estimated based on the ROC ...

[View in documentation](candidate_generator.py_docs.md)

### `generates`

Occurrences: 6

Context: ...d generation and speculative decoding. This class generates     candidates through the use of a smaller model...

[View in documentation](candidate_generator.py_docs.md)

### `generation_args`

Occurrences: 11

Context: ...(input_ids)         # Generate candidates         generation_args = self._prepare_generation_args(input_ids, min_ne...

[View in documentation](candidate_generator.py_docs.md)

### `generation_config`

Occurrences: 44

Context: ...el should be smaller than the main model.         generation_config (`~generation.GenerationConfig`, *optional*):    ...

[View in documentation](candidate_generator.py_docs.md)

### `get_candidates`

Occurrences: 9

Context: ...e applied during assisted generation."""      def get_candidates(self, input_ids: torch.LongTensor) -> tuple[torch...

[View in documentation](candidate_generator.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...      original_input_embeddings = assistant_model.get_input_embeddings()                 map_input_embeddings = _MapInpu...

[View in documentation](candidate_generator.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...               original_lm_head = assistant_model.get_output_embeddings()                 pruned_lm_head = _PruneReindexi...

[View in documentation](candidate_generator.py_docs.md)

### `get_target_ids`

Occurrences: 2

Context: ..._input_ids == self.SUPPRESS_TOKEN_ID)[0]      def get_target_ids(         self, assistant_input_ids, target_input_...

[View in documentation](candidate_generator.py_docs.md)

### `get_target_logits`

Occurrences: 2

Context: ... transformed_slice.unsqueeze(0)), dim=1)      def get_target_logits(self, assistant_logits: torch.FloatTensor) -> tor...

[View in documentation](candidate_generator.py_docs.md)

### `get_translator`

Occurrences: 1

Context: ...ref.WeakKeyDictionary()      @classmethod     def get_translator(         cls,         target_tokenizer: "PreTrain...

[View in documentation](candidate_generator.py_docs.md)

### `get_vocab`

Occurrences: 3

Context: ... be different from the length of target_tokenizer.get_vocab()         assistant_model: Optional["PreTrainedMo...

[View in documentation](candidate_generator.py_docs.md)

### `has_past_key_values`

Occurrences: 3

Context: ...asks for subsequent generation rounds."""         has_past_key_values = self.assistant_kwargs.get("past_key_values", No...

[View in documentation](candidate_generator.py_docs.md)

### `heuristic_transient`

Occurrences: 1

Context: ...hedule in {             "heuristic",             "heuristic_transient",         }:             # len(scores[0])-1 is th...

[View in documentation](candidate_generator.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...ead.weight.dtype         )      def forward(self, hidden_states):         pruned_logits = self.pruned_lm_head(hid...

[View in documentation](candidate_generator.py_docs.md)

### `image_attention_mask`

Occurrences: 4

Context: ...orch.cat([cross_mask, new_mask], dim=1)     elif "image_attention_mask" in model_kwargs:         # IDEFICS case         ...

[View in documentation](candidate_generator.py_docs.md)

### `input_ids`

Occurrences: 90

Context: ...sted generation."""      def get_candidates(self, input_ids: torch.LongTensor) -> tuple[torch.LongTensor, Opt...

[View in documentation](candidate_generator.py_docs.md)

### `input_ids_key`

Occurrences: 4

Context: ...      # both are encoder-decoder             self.input_ids_key = "decoder_input_ids"         elif "encoder_outpu...

[View in documentation](candidate_generator.py_docs.md)

### `input_length`

Occurrences: 4

Context: ...e sequences to be tried.         """         bsz, input_length = input_ids.shape          # Don't generate more ...

[View in documentation](candidate_generator.py_docs.md)

### `input_matrix`

Occurrences: 9

Context: ...     @staticmethod     def _get_longest_diag_dict(input_matrix, nonzero_idx):         """         Calculates the...

[View in documentation](candidate_generator.py_docs.md)

### `inputs_tensor`

Occurrences: 17

Context: ... the assistant             model as well.         inputs_tensor (`torch.Tensor`, *optional*):             The mod...

[View in documentation](candidate_generator.py_docs.md)

### `is_assistant`

Occurrences: 1

Context: ... model generation.         self.generation_config.is_assistant = True          # avoid unnecessary warnings that...

[View in documentation](candidate_generator.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ... the assistant.         if assistant_model.config.is_encoder_decoder:             inputs_tensor, model_input_name, ass...

[View in documentation](candidate_generator.py_docs.md)

### `is_sklearn_available`

Occurrences: 5

Context: ...ils import prune_linear_layer from ..utils import is_sklearn_available   if is_sklearn_available():     from sklearn.met...

[View in documentation](candidate_generator.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ..._plus_new_tokens.T == prompt         if not torch.is_tensor(compare_mat):             compare_mat = torch.ten...

[View in documentation](candidate_generator.py_docs.md)

### `isin_mps_friendly`

Occurrences: 2

Context: ...ics import roc_curve  from ..pytorch_utils import isin_mps_friendly from .logits_process import LogitsProcessorList, ...

[View in documentation](candidate_generator.py_docs.md)

### `last_candidate_ids`

Occurrences: 4

Context: ...t last `num_new_tokens` candidate IDs             last_candidate_ids = assistant_candidate_ids[0, -num_new_tokens:]   ...

[View in documentation](candidate_generator.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...om ..pytorch_utils import isin_mps_friendly from .logits_process import LogitsProcessorList, MinLengthLogitsProces...

[View in documentation](candidate_generator.py_docs.md)

### `logits_processor`

Occurrences: 25

Context: ... parametrization for the generation call.         logits_processor (`LogitsProcessorList`):             An instance ...

[View in documentation](candidate_generator.py_docs.md)

### `logits_processors`

Occurrences: 4

Context: ...nt] = self._get_suppress_input_ids()         self.logits_processors: Optional[LogitsProcessorList] = None         sel...

[View in documentation](candidate_generator.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...           )          # Remove potential default "logits_to_keep" key         if "logits_to_keep" in assistant_kwa...

[View in documentation](candidate_generator.py_docs.md)

### `longest_diag_length`

Occurrences: 3

Context: ...eturn None, None, None          longest_location, longest_diag_length = AssistedCandidateGeneratorDifferentTokenizers._...

[View in documentation](candidate_generator.py_docs.md)

### `longest_location`

Occurrences: 3

Context: ...kens             return None, None, None          longest_location, longest_diag_length = AssistedCandidateGenerator...

[View in documentation](candidate_generator.py_docs.md)

### `main_model_min_length`

Occurrences: 3

Context: ...k for `MinNewTokensLogitsProcessor`)         self.main_model_min_length = self.generation_config.min_length         self....

[View in documentation](candidate_generator.py_docs.md)

### `map_input_embeddings`

Occurrences: 5

Context: ...tant_model.get_input_embeddings()                 map_input_embeddings = _MapInputEmbedding(original_input_embeddings, s...

[View in documentation](candidate_generator.py_docs.md)

### `mask_key`

Occurrences: 5

Context: ... decoding purposes, to the defined length"""      mask_key = "decoder_attention_mask" if is_encoder_decoder ...

[View in documentation](candidate_generator.py_docs.md)

### `mask_length_diff`

Occurrences: 13

Context: ...del_kwargs      mask = model_kwargs[mask_key]     mask_length_diff = new_length - mask.shape[1]      if mask_length_...

[View in documentation](candidate_generator.py_docs.md)

### `match_found`

Occurrences: 4

Context: ...nput_ids, None          chosen_ids = None         match_found = False         for ngram_size in range(min(self....

[View in documentation](candidate_generator.py_docs.md)

### `match_indices`

Occurrences: 2

Context: ...         # Get the indices of matches             match_indices = matches.nonzero(as_tuple=True)[1]              ...

[View in documentation](candidate_generator.py_docs.md)

### `match_indices_eos`

Occurrences: 3

Context: ...hosen_ids, self.eos_token_id)                     match_indices_eos = torch.nonzero(mask)                     if matc...

[View in documentation](candidate_generator.py_docs.md)

### `max_assistant_index`

Occurrences: 2

Context: ...tant_vocab.items()                     }          max_assistant_index = max(assistant_vocab.values())         assistant...

[View in documentation](candidate_generator.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...elf.num_assistant_tokens), self.generation_config.max_length - new_cur_len - 1)         min_new_tokens = max(m...

[View in documentation](candidate_generator.py_docs.md)

### `max_matching_ngram_size`

Occurrences: 7

Context: ... tokens to be output as candidate tokens.         max_matching_ngram_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](candidate_generator.py_docs.md)

### `max_new_tokens`

Occurrences: 17

Context: ...necessary warnings that min_length is larger than max_new_tokens         # remove the `MinLengthLogitsProcessor` i...

[View in documentation](candidate_generator.py_docs.md)

### `min_length`

Occurrences: 4

Context: ...= True          # avoid unnecessary warnings that min_length is larger than max_new_tokens         # remove th...

[View in documentation](candidate_generator.py_docs.md)

### `min_new_tokens`

Occurrences: 12

Context: ...fig.min_length = 0         self.generation_config.min_new_tokens = None         for processor in self.logits_proce...

[View in documentation](candidate_generator.py_docs.md)

### `model_input_name`

Occurrences: 2

Context: ...ig.is_encoder_decoder:             inputs_tensor, model_input_name, assistant_kwargs = assistant_model._prepare_mode...

[View in documentation](candidate_generator.py_docs.md)

### `model_kwargs`

Occurrences: 37

Context: ...ing head applied at each generation step.         model_kwargs (`Dict`):             The keyword arguments that ...

[View in documentation](candidate_generator.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ensLogitsProcessor   if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel     from ..tokenization_ut...

[View in documentation](candidate_generator.py_docs.md)

### `my_input_ids`

Occurrences: 3

Context: ...   # Get the last item from input_ids             my_input_ids = self.assistant_overlap_token_ids[input_ids[0, -...

[View in documentation](candidate_generator.py_docs.md)

### `new_assistant_ids`

Occurrences: 5

Context: ...get_ids_len - self.target_lookbehind              new_assistant_ids = self.convert_source_tokens_to_target_tokens(   ...

[View in documentation](candidate_generator.py_docs.md)

### `new_cache_size`

Occurrences: 2

Context: ... None         if has_past_key_values:             new_cache_size = input_ids.shape[-1] - 1 - remove_from_pkv      ...

[View in documentation](candidate_generator.py_docs.md)

### `new_candidate_token`

Occurrences: 2

Context: ...     )                         for candidate_idx, new_candidate_token in enumerate(chosen_ids):                        ...

[View in documentation](candidate_generator.py_docs.md)

### `new_cur_len`

Occurrences: 3

Context: ...imum number of new tokens to generate."""         new_cur_len = input_ids.shape[-1]         max_new_tokens = mi...

[View in documentation](candidate_generator.py_docs.md)

### `new_id`

Occurrences: 1

Context: ... IDs.                           Example: {old_id: new_id}         """         super().__init__()         s...

[View in documentation](candidate_generator.py_docs.md)

### `new_length`

Occurrences: 4

Context: ...pare_attention_mask(model_kwargs: dict[str, Any], new_length: int, is_encoder_decoder: bool) -> dict[str, Any]...

[View in documentation](candidate_generator.py_docs.md)

### `new_mask`

Occurrences: 4

Context: ...f]         elif mask_length_diff > 0:             new_mask = cross_mask[:, -1:, :, :].repeat(1, mask_length_...

[View in documentation](candidate_generator.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...   model_kwargs[mask_key] = torch.cat([mask, mask.new_ones((mask.shape[0], mask_length_diff))], dim=-1)     ...

[View in documentation](candidate_generator.py_docs.md)

### `new_target_ids`

Occurrences: 12

Context: ...generation_args, **self.assistant_kwargs)         new_target_ids = self._process_assistant_outputs(input_ids, assi...

[View in documentation](candidate_generator.py_docs.md)

### `new_target_ids_from_window`

Occurrences: 4

Context: ...ev_assistant - self.assistant_lookbehind          new_target_ids_from_window = self.convert_source_tokens_to_target_tokens(   ...

[View in documentation](candidate_generator.py_docs.md)

### `new_token_count`

Occurrences: 3

Context: ..._target_seq_len_with_candidates == 0:             new_token_count = target_seq_len         else:             new_to...

[View in documentation](candidate_generator.py_docs.md)

### `new_token_length`

Occurrences: 1

Context: ...  new_tokens_only: 2D array of shape (batch_size, new_token_length), represents the new tokens that are not in promp...

[View in documentation](candidate_generator.py_docs.md)

### `new_token_start_index`

Occurrences: 4

Context: ...ex(             compare_mat_int         )         new_token_start_index = longest_location[0] + longest_diag_length      ...

[View in documentation](candidate_generator.py_docs.md)

### `new_tokens_only`

Occurrences: 7

Context: ... that need to be replaced from prompt             new_tokens_only: 2D array of shape (batch_size, new_token_length)...

[View in documentation](candidate_generator.py_docs.md)

### `ngram_size`

Occurrences: 5

Context: ...ds = None         match_found = False         for ngram_size in range(min(self.max_matching_ngram_size, input_...

[View in documentation](candidate_generator.py_docs.md)

### `ngram_tensor`

Occurrences: 2

Context: ...vert ngram to a tensor for comparison             ngram_tensor = input_ids[0, -ngram_size:]              # Find ...

[View in documentation](candidate_generator.py_docs.md)

### `nonzero_idx`

Occurrences: 3

Context: ...thod     def _get_longest_diag_dict(input_matrix, nonzero_idx):         """         Calculates the length of th...

[View in documentation](candidate_generator.py_docs.md)

### `num_added_tokens`

Occurrences: 8

Context: ..._ids: torch.LongTensor, remove_from_pkv: int = 0, num_added_tokens: int = 1     ) -> bool:         """Update past ke...

[View in documentation](candidate_generator.py_docs.md)

### `num_assistant_tokens`

Occurrences: 7

Context: ...lf.assistant_model = assistant_model         self.num_assistant_tokens = assistant_model.generation_config.num_assistant...

[View in documentation](candidate_generator.py_docs.md)

### `num_assistant_tokens_schedule`

Occurrences: 1

Context: ...        if self.assistant_model.generation_config.num_assistant_tokens_schedule in {             "heuristic",             "heuris...

[View in documentation](candidate_generator.py_docs.md)

### `num_candidates`

Occurrences: 1

Context: ...Return:             `torch.LongTensor` of shape `(num_candidates, candidate_length)`: The candidate sequences to b...

[View in documentation](candidate_generator.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...   original_num_hidden_layers = base_model.config.num_hidden_layers         base_model.config.num_hidden_layers = sel...

[View in documentation](candidate_generator.py_docs.md)

### `num_matches`

Occurrences: 8

Context: ...ids: torch.LongTensor, scores: torch.FloatTensor, num_matches: int):         """         Updates the candidate ...

[View in documentation](candidate_generator.py_docs.md)

### `num_new_tokens`

Occurrences: 4

Context: ...sistant_to_target_input_ids.         """          num_new_tokens = len(assistant_candidate_ids[0]) - assistant_inp...

[View in documentation](candidate_generator.py_docs.md)

### `num_output_tokens`

Occurrences: 7

Context: ...he token id of the end of sequence token.         num_output_tokens (`int`, *optional*, defaults to 10):             ...

[View in documentation](candidate_generator.py_docs.md)

### `num_prev_assistant`

Occurrences: 2

Context: ...nt outputs to obtain target input IDs."""         num_prev_assistant = self.prev_assistant_ids.shape[1]         start_...

[View in documentation](candidate_generator.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...yping import TYPE_CHECKING, Any, Optional  import numpy as np import torch import torch.nn as nn  from .....

[View in documentation](candidate_generator.py_docs.md)

### `old_id`

Occurrences: 1

Context: ...ew token IDs.                           Example: {old_id: new_id}         """         super().__init__()  ...

[View in documentation](candidate_generator.py_docs.md)

### `optimal_threshold_index`

Occurrences: 2

Context: ...threshold that minimizes the cost                 optimal_threshold_index = np.argmin(costs)                 best_threshold...

[View in documentation](candidate_generator.py_docs.md)

### `original`

Occurrences: 7

Context: ...shape (batch_size, prompt_length), represents the original prompt tokens             prompt_plus_new_tokens:...

[View in documentation](candidate_generator.py_docs.md)

### `original_embedding`

Occurrences: 6

Context: ...InputEmbedding(nn.Module):     def __init__(self, original_embedding: nn.Embedding, assistant_overlap_token_ids):     ...

[View in documentation](candidate_generator.py_docs.md)

### `original_input_embeddings`

Occurrences: 3

Context: ...utput_embeddings(pruned_lm_head)                  original_input_embeddings = assistant_model.get_input_embeddings()         ...

[View in documentation](candidate_generator.py_docs.md)

### `original_lm_head`

Occurrences: 7

Context: ...ck to the original vocabulary.      Args:         original_lm_head (nn.Module): The original language model head.   ...

[View in documentation](candidate_generator.py_docs.md)

### `original_num_hidden_layers`

Occurrences: 2

Context: ..., self.assistant_model.base_model_prefix)         original_num_hidden_layers = base_model.config.num_hidden_layers         bas...

[View in documentation](candidate_generator.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ...in_generate = True         self.generation_config.output_scores = True         self.generation_config.assistant_c...

[View in documentation](candidate_generator.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...ds             if key not in ("encoder_outputs", "past_key_values"):                 assistant_kwargs[key] = (     ...

[View in documentation](candidate_generator.py_docs.md)

### `prev_assistant_ids`

Occurrences: 7

Context: ...target_ids_len: Optional[int] = None         self.prev_assistant_ids = None         self.target_lookbehind = assistant...

[View in documentation](candidate_generator.py_docs.md)

### `prev_target_ids_len`

Occurrences: 6

Context: ...tant_tokenizer = assistant_tokenizer         self.prev_target_ids_len: Optional[int] = None         self.prev_assistant...

[View in documentation](candidate_generator.py_docs.md)

### `prompt`

Occurrences: 22

Context: ...     to ensure the new tokens include the correct prompt suffix.      Args:         input_ids (`torch.Long...

[View in documentation](candidate_generator.py_docs.md)

### `prompt_length`

Occurrences: 2

Context: ...           prompt: 2D array of shape (batch_size, prompt_length), represents the original prompt tokens          ...

[View in documentation](candidate_generator.py_docs.md)

### `prompt_plus_new_tokens`

Occurrences: 7

Context: ...   @staticmethod     def _get_tokens_diag(prompt, prompt_plus_new_tokens):         """         Input:             prompt: ...

[View in documentation](candidate_generator.py_docs.md)

### `prompt_use`

Occurrences: 2

Context: ...e_length = new_assistant_ids.shape[1]             prompt_use = self.prev_assistant_ids[:, -prompt_use_length:]...

[View in documentation](candidate_generator.py_docs.md)

### `prompt_use_length`

Occurrences: 2

Context: ...dow:], **convert_kwargs             )             prompt_use_length = new_assistant_ids.shape[1]             prompt_u...

[View in documentation](candidate_generator.py_docs.md)

### `prune_linear_layer`

Occurrences: 2

Context: ...mport torch.nn as nn  from ..pytorch_utils import prune_linear_layer from ..utils import is_sklearn_available   if is_...

[View in documentation](candidate_generator.py_docs.md)

### `pruned_lm_head`

Occurrences: 4

Context: ...ken_ids):         super().__init__()         self.pruned_lm_head = prune_linear_layer(original_lm_head, assistant_...

[View in documentation](candidate_generator.py_docs.md)

### `pruned_logits`

Occurrences: 2

Context: ... )      def forward(self, hidden_states):         pruned_logits = self.pruned_lm_head(hidden_states)         retu...

[View in documentation](candidate_generator.py_docs.md)

### `prunes`

Occurrences: 1

Context: ... reindex the language model head.      This class prunes the language model head to only include the speci...

[View in documentation](candidate_generator.py_docs.md)

### `pytorch_utils`

Occurrences: 2

Context: ... as np import torch import torch.nn as nn  from ..pytorch_utils import prune_linear_layer from ..utils import is_...

[View in documentation](candidate_generator.py_docs.md)

### `remove_from_pkv`

Occurrences: 8

Context: ...masks(         self, input_ids: torch.LongTensor, remove_from_pkv: int = 0, num_added_tokens: int = 1     ) -> bool...

[View in documentation](candidate_generator.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...eneration_config)          self.generation_config.return_dict_in_generate = True         self.generation_config.output_scor...

[View in documentation](candidate_generator.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...tination_tokenizer(text, add_special_tokens=True, return_tensors="pt")["input_ids"]         return dest_ids.to(inp...

[View in documentation](candidate_generator.py_docs.md)

### `roc_curve`

Occurrences: 2

Context: ...earn_available():     from sklearn.metrics import roc_curve  from ..pytorch_utils import isin_mps_friendly fr...

[View in documentation](candidate_generator.py_docs.md)

### `scores_softmax`

Occurrences: 2

Context: ...h.cat(assistant_output.scores, dim=0)             scores_softmax = torch.softmax(scores_tensor, dim=-1)           ...

[View in documentation](candidate_generator.py_docs.md)

### `scores_tensor`

Occurrences: 2

Context: ...AssistedCandidateGenerator         ):             scores_tensor = torch.cat(assistant_output.scores, dim=0)      ...

[View in documentation](candidate_generator.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...rch.LongTensor): Tensor of token IDs (batch_size, seq_len).          Returns:             torch.FloatTensor...

[View in documentation](candidate_generator.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](candidate_generator.py_docs.md)

### `sequence_with_candidate`

Occurrences: 3

Context: ...ts_processor is not None:                         sequence_with_candidate = input_ids                         fake_input_lo...

[View in documentation](candidate_generator.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ..._input_embeddings                 assistant_model.set_input_embeddings(map_input_embeddings)                 self.map_in...

[View in documentation](candidate_generator.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ... original_lm_head                 assistant_model.set_output_embeddings(pruned_lm_head)                  original_input_e...

[View in documentation](candidate_generator.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...  text = source_tokenizer.batch_decode(input_ids, skip_special_tokens=True, clean_up_tokenization_spaces=True)         ...

[View in documentation](candidate_generator.py_docs.md)

### `sklearn.metrics`

Occurrences: 1

Context: ...n_available   if is_sklearn_available():     from sklearn.metrics import roc_curve  from ..pytorch_utils import isi...

[View in documentation](candidate_generator.py_docs.md)

### `source_tokenizer`

Occurrences: 5

Context: ..._tokens(         self,         input_ids,         source_tokenizer,         destination_tokenizer,     ):         ""...

[View in documentation](candidate_generator.py_docs.md)

### `space_str`

Occurrences: 3

Context: ... = self._assistant_tokenizer.get_vocab()          space_str = " "         target_space_ids = self._target_tok...

[View in documentation](candidate_generator.py_docs.md)

### `start_assistant_look_index`

Occurrences: 2

Context: ...istant = self.prev_assistant_ids.shape[1]         start_assistant_look_index = num_prev_assistant - self.assistant_lookbehind ...

[View in documentation](candidate_generator.py_docs.md)

### `start_idx`

Occurrences: 13

Context: ... = {}         for idx in nonzero_idx:             start_idx = torch.clone(idx)             tuple_start_idx = ...

[View in documentation](candidate_generator.py_docs.md)

### `start_index_in_target_window`

Occurrences: 2

Context: ...put ids and some new target input ids             start_index_in_target_window = self.prev_target_ids_len - self.target_lookbehi...

[View in documentation](candidate_generator.py_docs.md)

### `target_candidate_ids`

Occurrences: 3

Context: ...e translator to convert tokens and logits         target_candidate_ids = self._atm_translator.get_target_ids(           ...

[View in documentation](candidate_generator.py_docs.md)

### `target_candidate_logits`

Occurrences: 2

Context: ...ndidates = target_candidate_ids.shape[-1]         target_candidate_logits = self._atm_translator.get_target_logits(assistan...

[View in documentation](candidate_generator.py_docs.md)

### `target_id`

Occurrences: 4

Context: ...istant_id in assistant_vocab.items():             target_id = target_vocab.get(tok)             if target_id ...

[View in documentation](candidate_generator.py_docs.md)

### `target_input_ids`

Occurrences: 10

Context: ...et_target_ids(         self, assistant_input_ids, target_input_ids, assistant_candidate_ids: torch.LongTensor     ) ...

[View in documentation](candidate_generator.py_docs.md)

### `target_logits`

Occurrences: 4

Context: ...ogits.shape[:-1], self.target_vocab_size)         target_logits: torch.FloatTensor = torch.full(             targ...

[View in documentation](candidate_generator.py_docs.md)

### `target_logits_supported_indices`

Occurrences: 3

Context: ...OKEN_ID         # Exclude invalid indices         target_logits_supported_indices = self._assistant_to_target_input_ids[assistant_i...

[View in documentation](candidate_generator.py_docs.md)

### `target_lookbehind`

Occurrences: 4

Context: ...      self.prev_assistant_ids = None         self.target_lookbehind = assistant_model.generation_config.target_lookbe...

[View in documentation](candidate_generator.py_docs.md)

### `target_new_ids`

Occurrences: 3

Context: ...    else:             new_token_count = 1         target_new_ids = target_input_ids[:, -new_token_count:]         ...

[View in documentation](candidate_generator.py_docs.md)

### `target_new_text`

Occurrences: 2

Context: ...        if assistant_new_ids is None:             target_new_text = self.target_tokenizer.batch_decode(            ...

[View in documentation](candidate_generator.py_docs.md)

### `target_new_tokens_only`

Occurrences: 4

Context: ...ut_ids[:, -target_prompt_use_length:]          _, target_new_tokens_only, _ = self._get_tokens_diag(target_prompt_use, new...

[View in documentation](candidate_generator.py_docs.md)

### `target_prompt_use`

Occurrences: 2

Context: ...th = new_target_ids_from_window.shape[1]          target_prompt_use = input_ids[:, -target_prompt_use_length:]       ...

[View in documentation](candidate_generator.py_docs.md)

### `target_prompt_use_length`

Occurrences: 2

Context: ...okenizer=self.target_tokenizer,         )         target_prompt_use_length = new_target_ids_from_window.shape[1]          ta...

[View in documentation](candidate_generator.py_docs.md)

### `target_seq_len`

Occurrences: 3

Context: ...   # Calculate new tokens since last call         target_seq_len = target_input_ids.shape[-1]         if self._tar...

[View in documentation](candidate_generator.py_docs.md)

### `target_shape`

Occurrences: 2

Context: ...ond to the assistant logits.         """          target_shape: tuple[int, ...] = (*assistant_logits.shape[:-1],...

[View in documentation](candidate_generator.py_docs.md)

### `target_space_ids`

Occurrences: 3

Context: ...izer.get_vocab()          space_str = " "         target_space_ids = self._target_tokenizer(space_str, add_special_t...

[View in documentation](candidate_generator.py_docs.md)

### `target_space_sign`

Occurrences: 3

Context: ...        if len(target_space_ids) > 0:             target_space_sign = self._target_tokenizer.convert_ids_to_tokens(ta...

[View in documentation](candidate_generator.py_docs.md)

### `target_to_assistant_input_ids`

Occurrences: 6

Context: ...        self._assistant_to_target_input_ids, self.target_to_assistant_input_ids = (             self._get_assistant_to_target_inp...

[View in documentation](candidate_generator.py_docs.md)

### `target_tokenizer`

Occurrences: 19

Context: ...el should be smaller than the main model.         target_tokenizer (`PreTrainedTokenizerBase`):             The toke...

[View in documentation](candidate_generator.py_docs.md)

### `target_vocab`

Occurrences: 2

Context: ..._get_assistant_to_target_input_ids(self):         target_vocab = self._target_tokenizer.get_vocab()         assi...

[View in documentation](candidate_generator.py_docs.md)

### `target_vocab_size`

Occurrences: 8

Context: ...he tokenizer used by the assistant model.         target_vocab_size (`int`):             The size of the target model...

[View in documentation](candidate_generator.py_docs.md)

### `those`

Occurrences: 2

Context: ...s of the longest diagonal sequences starting from those indices.         """          visited = set()    ...

[View in documentation](candidate_generator.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ...odule): The original language model head.         token_ids (list[int]): The list of token IDs to keep.     "...

[View in documentation](candidate_generator.py_docs.md)

### `token_type_copies`

Occurrences: 2

Context: ...ngth_diff]     elif type_length_diff > 0:         token_type_copies = final_token_type.repeat(1, type_length_diff)   ...

[View in documentation](candidate_generator.py_docs.md)

### `token_type_ids`

Occurrences: 11

Context: ...ct[str, Any]:     """Expands or crops the model's token_type_ids for decoding purposes, to the defined length"""  ...

[View in documentation](candidate_generator.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ....modeling_utils import PreTrainedModel     from ..tokenization_utils_base import PreTrainedTokenizerBase     from .configur...

[View in documentation](candidate_generator.py_docs.md)

### `tokens_to_remove`

Occurrences: 3

Context: ...ids = assistant_new_ids         else:             tokens_to_remove = self._target_seq_len_with_candidates + 1 - targ...

[View in documentation](candidate_generator.py_docs.md)

### `torch`

Occurrences: 116

Context: ...HECKING, Any, Optional  import numpy as np import torch import torch.nn as nn  from ..pytorch_utils impor...

[View in documentation](candidate_generator.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... Optional  import numpy as np import torch import torch.nn as nn  from ..pytorch_utils import prune_linear_l...

[View in documentation](candidate_generator.py_docs.md)

### `transformed_slice`

Occurrences: 2

Context: ...overlap_token_ids[last_candidate_ids]             transformed_slice = self._assistant_to_target_input_ids[last_candid...

[View in documentation](candidate_generator.py_docs.md)

### `tuple_start_idx`

Occurrences: 5

Context: ...         start_idx = torch.clone(idx)             tuple_start_idx = tuple(start_idx.tolist())              if tuple...

[View in documentation](candidate_generator.py_docs.md)

### `type_length_diff`

Occurrences: 5

Context: ...en_type = token_type_ids[:, -1].unsqueeze(-1)     type_length_diff = new_length - token_type_ids.shape[1]      if ty...

[View in documentation](candidate_generator.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License.  import copy import weakref from typing import TYPE_CHECKING, Any, Optional  import numpy...

[View in documentation](candidate_generator.py_docs.md)

### `unmap_input_ids`

Occurrences: 2

Context: ...sistant_model_device)]                 )      def unmap_input_ids(self):         """         Disables the mapping o...

[View in documentation](candidate_generator.py_docs.md)

### `update_candidate_strategy`

Occurrences: 4

Context: ...ss can call `get_candidates`."         )      def update_candidate_strategy(self, input_ids: torch.LongTensor, scores: torch....

[View in documentation](candidate_generator.py_docs.md)

### `valid_assistant_logits`

Occurrences: 2

Context: ...ces] = assistant_logits         else:             valid_assistant_logits = assistant_logits[..., : self._assistant_to_targ...

[View in documentation](candidate_generator.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...` of shape `(batch_size, candidate_length, config.vocab_size)`):                 Prediction scores of a langua...

[View in documentation](candidate_generator.py_docs.md)

### `vocabulary_size`

Occurrences: 3

Context: ...shape `(batch_size, candidate_length,             vocabulary_size)` containing the logits associated to each candid...

[View in documentation](candidate_generator.py_docs.md)

### `weakref`

Occurrences: 3

Context: ...imitations under the License.  import copy import weakref from typing import TYPE_CHECKING, Any, Optional  ...

[View in documentation](candidate_generator.py_docs.md)

