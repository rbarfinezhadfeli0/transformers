# Keyword Map for `src/transformers/generation/logits_process.py`

## File Path and Links

- **Original File**: `../../src/transformers/generation/logits_process.py`
- **Documentation**: [`logits_process.py_docs.md`](./logits_process.py_docs.md)
- **Parent Folder**: `src/transformers/generation`

## Keywords

This file contains 100 identified keywords and concepts:


### .

- **`..generation.configuration_utils`**: Python module import: ..generation.configuration_utils
  - [View in documentation](./logits_process.py_docs.md#..generation.configuration_utils)
- **`..pytorch_utils`**: Python module import: ..pytorch_utils
  - [View in documentation](./logits_process.py_docs.md#..pytorch_utils)
- **`..utils`**: Python module import: ..utils
  - [View in documentation](./logits_process.py_docs.md#..utils)
- **`..utils.logging`**: Python module import: ..utils.logging
  - [View in documentation](./logits_process.py_docs.md#..utils.logging)

### _

- **`__call__`**: Python function: __call__
  - [View in documentation](./logits_process.py_docs.md#__call__)
- **`__init__`**: Python function: __init__
  - [View in documentation](./logits_process.py_docs.md#__init__)
- **`_calc_banned_ngram_tokens`**: Python function: _calc_banned_ngram_tokens
  - [View in documentation](./logits_process.py_docs.md#_calc_banned_ngram_tokens)
- **`_check_input_ids_shape`**: Python function: _check_input_ids_shape
  - [View in documentation](./logits_process.py_docs.md#_check_input_ids_shape)
- **`_compute_keys`**: Python function: _compute_keys
  - [View in documentation](./logits_process.py_docs.md#_compute_keys)
- **`_convert_list_arguments_into_dict`**: Python function: _convert_list_arguments_into_dict
  - [View in documentation](./logits_process.py_docs.md#_convert_list_arguments_into_dict)
- **`_get_generated_ngrams`**: Python function: _get_generated_ngrams
  - [View in documentation](./logits_process.py_docs.md#_get_generated_ngrams)
- **`_get_greenlist_ids`**: Python function: _get_greenlist_ids
  - [View in documentation](./logits_process.py_docs.md#_get_greenlist_ids)
- **`_get_ngrams`**: Python function: _get_ngrams
  - [View in documentation](./logits_process.py_docs.md#_get_ngrams)
- **`_init_state`**: Python function: _init_state
  - [View in documentation](./logits_process.py_docs.md#_init_state)
- **`_prepare_bias_variables`**: Python function: _prepare_bias_variables
  - [View in documentation](./logits_process.py_docs.md#_prepare_bias_variables)
- **`_score_rejection_sampling`**: Python function: _score_rejection_sampling
  - [View in documentation](./logits_process.py_docs.md#_score_rejection_sampling)
- **`_validate_arguments`**: Python function: _validate_arguments
  - [View in documentation](./logits_process.py_docs.md#_validate_arguments)

### A

- **`accumulate_hash`**: Python function: accumulate_hash
  - [View in documentation](./logits_process.py_docs.md#accumulate_hash)
- **`add_start_docstrings`**: Python module import: add_start_docstrings
  - [View in documentation](./logits_process.py_docs.md#add_start_docstrings)
- **`all_token_bias_pairs_are_valid`**: Python function: all_token_bias_pairs_are_valid
  - [View in documentation](./logits_process.py_docs.md#all_token_bias_pairs_are_valid)
- **`AlternatingCodebooksLogitsProcessor`**: Python class: AlternatingCodebooksLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#alternatingcodebookslogitsprocessor)
- **`AutoModelForCausalLM`**: Python module import: AutoModelForCausalLM
  - [View in documentation](./logits_process.py_docs.md#automodelforcausallm)
- **`AutoProcessor`**: Python module import: AutoProcessor
  - [View in documentation](./logits_process.py_docs.md#autoprocessor)
- **`AutoTokenizer`**: Python module import: AutoTokenizer
  - [View in documentation](./logits_process.py_docs.md#autotokenizer)

### B

- **`BarkEosPrioritizerLogitsProcessor`**: Python class: BarkEosPrioritizerLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#barkeosprioritizerlogitsprocessor)

### C

- **`Callable`**: Python module import: Callable
  - [View in documentation](./logits_process.py_docs.md#callable)
- **`can`**: Python class: can
  - [View in documentation](./logits_process.py_docs.md#can)
- **`ClassifierFreeGuidanceLogitsProcessor`**: Python class: ClassifierFreeGuidanceLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#classifierfreeguidancelogitsprocessor)
- **`collections.abc`**: Python module import: collections.abc
  - [View in documentation](./logits_process.py_docs.md#collections.abc)
- **`compute_context_repetition_mask`**: Python function: compute_context_repetition_mask
  - [View in documentation](./logits_process.py_docs.md#compute_context_repetition_mask)
- **`compute_eos_token_mask`**: Python function: compute_eos_token_mask
  - [View in documentation](./logits_process.py_docs.md#compute_eos_token_mask)
- **`compute_g_values`**: Python function: compute_g_values
  - [View in documentation](./logits_process.py_docs.md#compute_g_values)
- **`compute_ngram_keys`**: Python function: compute_ngram_keys
  - [View in documentation](./logits_process.py_docs.md#compute_ngram_keys)

### D

- **`datasets`**: Python module import: datasets
  - [View in documentation](./logits_process.py_docs.md#datasets)
- **`DiaClassifierFreeGuidanceLogitsProcessor`**: Python class: DiaClassifierFreeGuidanceLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#diaclassifierfreeguidancelogitsprocessor)
- **`DiaEOSChannelFilterLogitsProcessor`**: Python class: DiaEOSChannelFilterLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#diaeoschannelfilterlogitsprocessor)
- **`DiaEOSDelayPatternLogitsProcessor`**: Python class: DiaEOSDelayPatternLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#diaeosdelaypatternlogitsprocessor)

### E

- **`EncoderNoRepeatNGramLogitsProcessor`**: Python class: EncoderNoRepeatNGramLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#encodernorepeatngramlogitsprocessor)
- **`EncoderRepetitionPenaltyLogitsProcessor`**: Python class: EncoderRepetitionPenaltyLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#encoderrepetitionpenaltylogitsprocessor)
- **`EpsilonLogitsWarper`**: Python class: EpsilonLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#epsilonlogitswarper)
- **`EtaLogitsWarper`**: Python class: EtaLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#etalogitswarper)
- **`expected_mean_g_value`**: Python function: expected_mean_g_value
  - [View in documentation](./logits_process.py_docs.md#expected_mean_g_value)
- **`ExponentialDecayLengthPenalty`**: Python class: ExponentialDecayLengthPenalty
  - [View in documentation](./logits_process.py_docs.md#exponentialdecaylengthpenalty)

### F

- **`facilitates`**: Python class: facilitates
  - [View in documentation](./logits_process.py_docs.md#facilitates)
- **`for`**: Python class: for
  - [View in documentation](./logits_process.py_docs.md#for)
- **`ForcedBOSTokenLogitsProcessor`**: Python class: ForcedBOSTokenLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#forcedbostokenlogitsprocessor)
- **`ForcedEOSTokenLogitsProcessor`**: Python class: ForcedEOSTokenLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#forcedeostokenlogitsprocessor)

### G

- **`GenerationConfig`**: Python module import: GenerationConfig
  - [View in documentation](./logits_process.py_docs.md#generationconfig)
- **`get_logger`**: Python module import: get_logger
  - [View in documentation](./logits_process.py_docs.md#get_logger)
- **`get_tokens`**: Python function: get_tokens
  - [View in documentation](./logits_process.py_docs.md#get_tokens)
- **`get_tokens_as_list`**: Python function: get_tokens_as_list
  - [View in documentation](./logits_process.py_docs.md#get_tokens_as_list)
- **`get_unconditional_logits`**: Python function: get_unconditional_logits
  - [View in documentation](./logits_process.py_docs.md#get_unconditional_logits)

### H

- **`HammingDiversityLogitsProcessor`**: Python class: HammingDiversityLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#hammingdiversitylogitsprocessor)

### I

- **`if`**: Python module import: if
  - [View in documentation](./logits_process.py_docs.md#if)
- **`InfNanRemoveLogitsProcessor`**: Python class: InfNanRemoveLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#infnanremovelogitsprocessor)
- **`inherits`**: Python class: inherits
  - [View in documentation](./logits_process.py_docs.md#inherits)
- **`inspect`**: Python module import: inspect
  - [View in documentation](./logits_process.py_docs.md#inspect)
- **`isin_mps_friendly`**: Python module import: isin_mps_friendly
  - [View in documentation](./logits_process.py_docs.md#isin_mps_friendly)

### L

- **`load_dataset`**: Python module import: load_dataset
  - [View in documentation](./logits_process.py_docs.md#load_dataset)
- **`LogitNormalization`**: Python class: LogitNormalization
  - [View in documentation](./logits_process.py_docs.md#logitnormalization)
- **`LogitsProcessor`**: Python class: LogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#logitsprocessor)
- **`LogitsProcessorList`**: Python class: LogitsProcessorList
  - [View in documentation](./logits_process.py_docs.md#logitsprocessorlist)

### M

- **`math`**: Python module import: math
  - [View in documentation](./logits_process.py_docs.md#math)
- **`MinLengthLogitsProcessor`**: Python class: MinLengthLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#minlengthlogitsprocessor)
- **`MinNewTokensLengthLogitsProcessor`**: Python class: MinNewTokensLengthLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#minnewtokenslengthlogitsprocessor)
- **`MinPLogitsWarper`**: Python class: MinPLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#minplogitswarper)

### N

- **`no_speech_prob`**: Python function: no_speech_prob
  - [View in documentation](./logits_process.py_docs.md#no_speech_prob)
- **`NoBadWordsLogitsProcessor`**: Python class: NoBadWordsLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#nobadwordslogitsprocessor)
- **`NoRepeatNGramLogitsProcessor`**: Python class: NoRepeatNGramLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#norepeatngramlogitsprocessor)
- **`numpy`**: Python module import: numpy
  - [View in documentation](./logits_process.py_docs.md#numpy)

### P

- **`prefix_allowed_tokens_fn`**: Python function: prefix_allowed_tokens_fn
  - [View in documentation](./logits_process.py_docs.md#prefix_allowed_tokens_fn)
- **`PrefixConstrainedLogitsProcessor`**: Python class: PrefixConstrainedLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#prefixconstrainedlogitsprocessor)

### R

- **`RepetitionPenaltyLogitsProcessor`**: Python class: RepetitionPenaltyLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#repetitionpenaltylogitsprocessor)

### S

- **`sample_g_values`**: Python function: sample_g_values
  - [View in documentation](./logits_process.py_docs.md#sample_g_values)
- **`SequenceBiasLogitsProcessor`**: Python class: SequenceBiasLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#sequencebiaslogitsprocessor)
- **`set_begin_index`**: Python function: set_begin_index
  - [View in documentation](./logits_process.py_docs.md#set_begin_index)
- **`set_continuous_batching_context`**: Python function: set_continuous_batching_context
  - [View in documentation](./logits_process.py_docs.md#set_continuous_batching_context)
- **`set_inputs`**: Python function: set_inputs
  - [View in documentation](./logits_process.py_docs.md#set_inputs)
- **`set_model`**: Python function: set_model
  - [View in documentation](./logits_process.py_docs.md#set_model)
- **`set_seed`**: Python function: set_seed
  - [View in documentation](./logits_process.py_docs.md#set_seed)
- **`SuppressTokensAtBeginLogitsProcessor`**: Python class: SuppressTokensAtBeginLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#suppresstokensatbeginlogitsprocessor)
- **`SuppressTokensLogitsProcessor`**: Python class: SuppressTokensLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#suppresstokenslogitsprocessor)
- **`SynthIDTextWatermarkLogitsProcessor`**: Python class: SynthIDTextWatermarkLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#synthidtextwatermarklogitsprocessor)
- **`SynthIDTextWatermarkState`**: Python class: SynthIDTextWatermarkState
  - [View in documentation](./logits_process.py_docs.md#synthidtextwatermarkstate)

### T

- **`TemperatureLogitsWarper`**: Python class: TemperatureLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#temperaturelogitswarper)
- **`TopHLogitsWarper`**: Python class: TopHLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#tophlogitswarper)
- **`TopKLogitsWarper`**: Python class: TopKLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#topklogitswarper)
- **`TopPLogitsWarper`**: Python class: TopPLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#topplogitswarper)
- **`torch`**: Python module import: torch
  - [View in documentation](./logits_process.py_docs.md#torch)
- **`transformers`**: Python module import: transformers
  - [View in documentation](./logits_process.py_docs.md#transformers)
- **`TYPE_CHECKING`**: Python module import: TYPE_CHECKING
  - [View in documentation](./logits_process.py_docs.md#type_checking)
- **`TypicalLogitsWarper`**: Python class: TypicalLogitsWarper
  - [View in documentation](./logits_process.py_docs.md#typicallogitswarper)
- **`typing`**: Python module import: typing
  - [View in documentation](./logits_process.py_docs.md#typing)

### U

- **`UnbatchedClassifierFreeGuidanceLogitsProcessor`**: Python class: UnbatchedClassifierFreeGuidanceLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#unbatchedclassifierfreeguidancelogitsprocessor)
- **`update_scores`**: Python function: update_scores
  - [View in documentation](./logits_process.py_docs.md#update_scores)
- **`URL`**: Referenced URL: http://www.apache.org/licenses/LICENSE-2.0
  - [View in documentation](./logits_process.py_docs.md#url)

### W

- **`WatermarkDetector`**: Python module import: WatermarkDetector
  - [View in documentation](./logits_process.py_docs.md#watermarkdetector)
- **`WatermarkLogitsProcessor`**: Python class: WatermarkLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#watermarklogitsprocessor)
- **`WhisperNoSpeechDetection`**: Python class: WhisperNoSpeechDetection
  - [View in documentation](./logits_process.py_docs.md#whispernospeechdetection)
- **`WhisperTimeStampLogitsProcessor`**: Python class: WhisperTimeStampLogitsProcessor
  - [View in documentation](./logits_process.py_docs.md#whispertimestamplogitsprocessor)


## File Type Keywords

- **Extension**: `.py`
- **Category**: Python Source Code
- **Location**: `src/transformers/generation`

## Keyword → Section Map

Links to relevant sections in the documentation:

- [File Metadata](./logits_process.py_docs.md#file-metadata)
- [Original Source](./logits_process.py_docs.md#original-source)
- [High-Level Overview](./logits_process.py_docs.md#high-level-overview)
- [Detailed Walkthrough](./logits_process.py_docs.md#detailed-walkthrough)
- [Design & Architecture](./logits_process.py_docs.md#design--architecture)
- [Performance & Complexity](./logits_process.py_docs.md#performance--complexity)
- [Security & Safety](./logits_process.py_docs.md#security--safety-considerations)
- [Testing & Usage](./logits_process.py_docs.md#testing--usage-notes)

---

*This keyword index was automatically generated as part of a comprehensive repository documentation system.*
