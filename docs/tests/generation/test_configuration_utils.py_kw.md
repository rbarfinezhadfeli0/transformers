# Keywords: test_configuration_utils.py

**File**: `tests/generation/test_configuration_utils.py`
**Keywords extracted**: 197

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoConfig, GenerationConfig, WatermarkingConfig, is_torch_a...

[View in documentation](test_configuration_utils.py_docs.md)

### `CaptureLogger`

Occurrences: 11

Context: ...ransformers.testing_utils import (     TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     is_s...

[View in documentation](test_configuration_utils.py_docs.md)

### `ClassifierFreeGuidanceLogitsProcessor`

Occurrences: 3

Context: ... torch  from transformers.generation import (     ClassifierFreeGuidanceLogitsProcessor,     EncoderNoRepeatNGramLogitsProcessor,     Enc...

[View in documentation](test_configuration_utils.py_docs.md)

### `ConfigPushToHubTester`

Occurrences: 1

Context: ...xt_width, context_width)   @is_staging_test class ConfigPushToHubTester(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_configuration_utils.py_docs.md)

### `EncoderRepetitionPenaltyLogitsProcessor`

Occurrences: 3

Context: ...sor,     EncoderNoRepeatNGramLogitsProcessor,     EncoderRepetitionPenaltyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `EpsilonLogitsWarper`

Occurrences: 3

Context: ...     EncoderRepetitionPenaltyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthP...

[View in documentation](test_configuration_utils.py_docs.md)

### `EtaLogitsWarper`

Occurrences: 3

Context: ...altyLogitsProcessor,     EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthPenalty,     ForcedBOS...

[View in documentation](test_configuration_utils.py_docs.md)

### `ExponentialDecayLengthPenalty`

Occurrences: 3

Context: ...    EpsilonLogitsWarper,     EtaLogitsWarper,     ExponentialDecayLengthPenalty,     ForcedBOSTokenLogitsProcessor,     ForcedEOS...

[View in documentation](test_configuration_utils.py_docs.md)

### `GenerationConfig`

Occurrences: 109

Context: ...rameterized  from transformers import AutoConfig, GenerationConfig, WatermarkingConfig, is_torch_available from tran...

[View in documentation](test_configuration_utils.py_docs.md)

### `GenerationConfigSerializationTest`

Occurrences: 1

Context: ...lf.assertEqual(config.cache_config, None)   class GenerationConfigSerializationTest(unittest.TestCase):     def test_serialize_genera...

[View in documentation](test_configuration_utils.py_docs.md)

### `GenerationConfigTest`

Occurrences: 1

Context: ...     is_staging_test,     torch_device, )   class GenerationConfigTest(unittest.TestCase):     @parameterized.expand([(N...

[View in documentation](test_configuration_utils.py_docs.md)

### `GenerationMode`

Occurrences: 6

Context: ...Processor,     ForcedEOSTokenLogitsProcessor,     GenerationMode,     MinLengthLogitsProcessor,     MinNewTokensLe...

[View in documentation](test_configuration_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_configuration_utils.py_docs.md)

### `LoggingLevel`

Occurrences: 4

Context: ..._utils import (     TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     is_staging_test,     t...

[View in documentation](test_configuration_utils.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...  guidance_scale = 2.0          input_ids = torch.LongTensor([[0]])          generation_config = GenerationCon...

[View in documentation](test_configuration_utils.py_docs.md)

### `MinLengthLogitsProcessor`

Occurrences: 3

Context: ...dEOSTokenLogitsProcessor,     GenerationMode,     MinLengthLogitsProcessor,     MinNewTokensLengthLogitsProcessor,     MinPL...

[View in documentation](test_configuration_utils.py_docs.md)

### `MinNewTokensLengthLogitsProcessor`

Occurrences: 3

Context: ...GenerationMode,     MinLengthLogitsProcessor,     MinNewTokensLengthLogitsProcessor,     MinPLogitsWarper,     NoBadWordsLogitsProces...

[View in documentation](test_configuration_utils.py_docs.md)

### `NoBadWordsLogitsProcessor`

Occurrences: 3

Context: ...sLengthLogitsProcessor,     MinPLogitsWarper,     NoBadWordsLogitsProcessor,     NoRepeatNGramLogitsProcessor,     PrefixCons...

[View in documentation](test_configuration_utils.py_docs.md)

### `PrefixConstrainedLogitsProcessor`

Occurrences: 3

Context: ...sProcessor,     NoRepeatNGramLogitsProcessor,     PrefixConstrainedLogitsProcessor,     RepetitionPenaltyLogitsProcessor,     Sequen...

[View in documentation](test_configuration_utils.py_docs.md)

### `RepetitionPenaltyLogitsProcessor`

Occurrences: 3

Context: ...cessor,     PrefixConstrainedLogitsProcessor,     RepetitionPenaltyLogitsProcessor,     SequenceBiasLogitsProcessor,     SuppressTok...

[View in documentation](test_configuration_utils.py_docs.md)

### `SequenceBiasLogitsProcessor`

Occurrences: 3

Context: ...cessor,     RepetitionPenaltyLogitsProcessor,     SequenceBiasLogitsProcessor,     SuppressTokensAtBeginLogitsProcessor,     Su...

[View in documentation](test_configuration_utils.py_docs.md)

### `SuppressTokensAtBeginLogitsProcessor`

Occurrences: 3

Context: ...tsProcessor,     SequenceBiasLogitsProcessor,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     Temperatu...

[View in documentation](test_configuration_utils.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 3

Context: ...or,     SuppressTokensAtBeginLogitsProcessor,     SuppressTokensLogitsProcessor,     TemperatureLogitsWarper,     TopKLogitsWarpe...

[View in documentation](test_configuration_utils.py_docs.md)

### `TemperatureLogitsWarper`

Occurrences: 3

Context: ...Processor,     SuppressTokensLogitsProcessor,     TemperatureLogitsWarper,     TopKLogitsWarper,     TopPLogitsWarper,     ...

[View in documentation](test_configuration_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 31

Context: ..., 2, 3], [4, 5]],         )         with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(...

[View in documentation](test_configuration_utils.py_docs.md)

### `TemporaryHubRepo`

Occurrences: 6

Context: ...  TOKEN,     CaptureLogger,     LoggingLevel,     TemporaryHubRepo,     is_staging_test,     torch_device, )   class...

[View in documentation](test_configuration_utils.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...h_device, )   class GenerationConfigTest(unittest.TestCase):     @parameterized.expand([(None,), ("foo.json"...

[View in documentation](test_configuration_utils.py_docs.md)

### `TypicalLogitsWarper`

Occurrences: 3

Context: ...,     TopKLogitsWarper,     TopPLogitsWarper,     TypicalLogitsWarper,     UnbatchedClassifierFreeGuidanceLogitsProcess...

[View in documentation](test_configuration_utils.py_docs.md)

### `UnbatchedClassifierFreeGuidanceLogitsProcessor`

Occurrences: 3

Context: ...   TopPLogitsWarper,     TypicalLogitsWarper,     UnbatchedClassifierFreeGuidanceLogitsProcessor,     WatermarkLogitsProcessor, ) from transformer...

[View in documentation](test_configuration_utils.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...raise an exception         with self.assertRaises(ValueError):             GenerationConfig(do_sample=False, n...

[View in documentation](test_configuration_utils.py_docs.md)

### `WatermarkLogitsProcessor`

Occurrences: 3

Context: ...batchedClassifierFreeGuidanceLogitsProcessor,     WatermarkLogitsProcessor, ) from transformers.testing_utils import (     T...

[View in documentation](test_configuration_utils.py_docs.md)

### `WatermarkingConfig`

Occurrences: 3

Context: ...transformers import AutoConfig, GenerationConfig, WatermarkingConfig, is_torch_available from transformers import logg...

[View in documentation](test_configuration_utils.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ..._proc.penalty, 1 / penalty)         torch.testing.assert_close(rep_penalty_proc.encoder_input_ids, input_ids)   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `assistant_model`

Occurrences: 1

Context: ...      self.assertEqual(config.get_generation_mode(assistant_model="foo"), GenerationMode.ASSISTED_GENERATION)      ...

[View in documentation](test_configuration_utils.py_docs.md)

### `bad_word_ids`

Occurrences: 1

Context: ...  self.assertSequenceEqual(no_bad_words_dist_proc.bad_word_ids, bad_word_tokens)      def test_serialize_generat...

[View in documentation](test_configuration_utils.py_docs.md)

### `bad_word_tokens`

Occurrences: 4

Context: ...ssor is initialized with bad_words_ids"""         bad_word_tokens = [[1], [4], [1, 0], [0, 1, 2], [1, 3, 1, 3]]    ...

[View in documentation](test_configuration_utils.py_docs.md)

### `bad_words_ids`

Occurrences: 8

Context: ...=0.7,             length_penalty=1.0,             bad_words_ids=[[1, 2, 3], [4, 5]],         )         with tempf...

[View in documentation](test_configuration_utils.py_docs.md)

### `batch_id`

Occurrences: 2

Context: ...m_beams = 1          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1], [2, 3]]...

[View in documentation](test_configuration_utils.py_docs.md)

### `begin_index`

Occurrences: 6

Context: ...ssor is initialized with begin_suppress_token and begin_index"""          begin_suppress_tokens = [220, 50256] ...

[View in documentation](test_configuration_utils.py_docs.md)

### `begin_suppress_token`

Occurrences: 1

Context: ...sTokensAtBeginLogitsProcessor is initialized with begin_suppress_token and begin_index"""          begin_suppress_tokens...

[View in documentation](test_configuration_utils.py_docs.md)

### `begin_suppress_tokens`

Occurrences: 9

Context: ... begin_suppress_token and begin_index"""          begin_suppress_tokens = [220, 50256]         begin_index = 0         ge...

[View in documentation](test_configuration_utils.py_docs.md)

### `bias_logits_processor`

Occurrences: 2

Context: ...uence_bias = {(45, 67): -0.6, (89,): 1.2}         bias_logits_processor = SequenceBiasLogitsProcessor(new_config.sequence...

[View in documentation](test_configuration_utils.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...ForcedBOSTokenLogitsProcessor is initialized with bos_token_id"""         bos_token_id = 0          generation_c...

[View in documentation](test_configuration_utils.py_docs.md)

### `cache_clear`

Occurrences: 10

Context: ...not throw any warning         logger.warning_once.cache_clear()         with CaptureLogger(logger) as captured_...

[View in documentation](test_configuration_utils.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...tation, "static")         self.assertEqual(config.cache_config, None)   class GenerationConfigSerializationTest(...

[View in documentation](test_configuration_utils.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...ache config."""         config = GenerationConfig(cache_implementation="static")         self.assertEqual(config.cache_i...

[View in documentation](test_configuration_utils.py_docs.md)

### `captured_logs`

Occurrences: 24

Context: ...che_clear()         with CaptureLogger(logger) as captured_logs:             GenerationConfig()         self.asse...

[View in documentation](test_configuration_utils.py_docs.md)

### `captured_warnings`

Occurrences: 2

Context: ...     with warnings.catch_warnings(record=True) as captured_warnings:                 # Catch logs (up to WARNING leve...

[View in documentation](test_configuration_utils.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...       # Catch warnings             with warnings.catch_warnings(record=True) as captured_warnings:               ...

[View in documentation](test_configuration_utils.py_docs.md)

### `classifier_processor`

Occurrences: 2

Context: ...w_config.guidance_scale, guidance_scale)          classifier_processor = ClassifierFreeGuidanceLogitsProcessor(guidance_...

[View in documentation](test_configuration_utils.py_docs.md)

### `config_name`

Occurrences: 5

Context: ...foo.json",)])     def test_save_load_config(self, config_name):         config = GenerationConfig(             ...

[View in documentation](test_configuration_utils.py_docs.md)

### `configuration_utils`

Occurrences: 2

Context: ...rmers_logging.get_logger("transformers.generation.configuration_utils")          # A correct configuration will not thr...

[View in documentation](test_configuration_utils.py_docs.md)

### `context_width`

Occurrences: 9

Context: ... = 10         seeding_scheme = "lefthash"         context_width = 10         watermarking_config = WatermarkingCo...

[View in documentation](test_configuration_utils.py_docs.md)

### `copy`

Occurrences: 2

Context: ...ions and # limitations under the License.  import copy import logging import os import tempfile import u...

[View in documentation](test_configuration_utils.py_docs.md)

### `create_pull_request`

Occurrences: 2

Context: ...test import warnings  from huggingface_hub import create_pull_request from parameterized import parameterized  from tra...

[View in documentation](test_configuration_utils.py_docs.md)

### `default_config`

Occurrences: 4

Context: ... attributes at `from_pretrained` time."""         default_config = GenerationConfig()         self.assertEqual(def...

[View in documentation](test_configuration_utils.py_docs.md)

### `default_generation_config`

Occurrences: 3

Context: ...ionConfig.from_model_config(model_config)         default_generation_config = GenerationConfig()          # The generation co...

[View in documentation](test_configuration_utils.py_docs.md)

### `do_sample`

Occurrences: 29

Context: ...):         config = GenerationConfig(             do_sample=True,             temperature=0.7,             le...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...   penalty=new_config.encoder_repetition_penalty, encoder_input_ids=input_ids         )         self.assertEqual(rep_...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_ngram_size`

Occurrences: 1

Context: ... EncoderNoRepeatNGramLogitsProcessor(             encoder_ngram_size=new_config.encoder_no_repeat_ngram_size, encoder_...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_no_repeat_ngram_proc`

Occurrences: 2

Context: ...ncoder_no_repeat_ngram_size, ngram_size)          encoder_no_repeat_ngram_proc = EncoderNoRepeatNGramLogitsProcessor(           ...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...ng)          generation_config = GenerationConfig(encoder_no_repeat_ngram_size=ngram_size, do_sample=True)         with tempfile...

[View in documentation](test_configuration_utils.py_docs.md)

### `encoder_repetition_penalty`

Occurrences: 3

Context: ...ng)          generation_config = GenerationConfig(encoder_repetition_penalty=penalty)         with tempfile.TemporaryDirectory...

[View in documentation](test_configuration_utils.py_docs.md)

### `eos_token_id`

Occurrences: 31

Context: ...ion_config)          # One of those parameters is eos_token_id -- check if it matches         self.assertNotEqua...

[View in documentation](test_configuration_utils.py_docs.md)

### `epsilon_cutoff`

Occurrences: 3

Context: ...0.8          generation_config = GenerationConfig(epsilon_cutoff=epsilon, do_sample=True)         with tempfile.Te...

[View in documentation](test_configuration_utils.py_docs.md)

### `epsilon_logits_wrap`

Occurrences: 2

Context: ...qual(new_config.epsilon_cutoff, epsilon)          epsilon_logits_wrap = EpsilonLogitsWarper(epsilon=new_config.epsilon_...

[View in documentation](test_configuration_utils.py_docs.md)

### `eta_cutoff`

Occurrences: 3

Context: ...0.8          generation_config = GenerationConfig(eta_cutoff=epsilon, do_sample=True)         with tempfile.Te...

[View in documentation](test_configuration_utils.py_docs.md)

### `eta_logits_wrap`

Occurrences: 2

Context: ...ertEqual(new_config.eta_cutoff, epsilon)          eta_logits_wrap = EtaLogitsWarper(epsilon=new_config.eta_cutoff) ...

[View in documentation](test_configuration_utils.py_docs.md)

### `expected_sequence_bias`

Occurrences: 2

Context: ...new_config.sequence_bias, sequence_bias)          expected_sequence_bias = {(45, 67): -0.6, (89,): 1.2}         bias_logit...

[View in documentation](test_configuration_utils.py_docs.md)

### `exponential_decay_length_penalty`

Occurrences: 8

Context: ...r = 1.1         input_ids_seq_length = 10         exponential_decay_length_penalty = (penalty_start, penalty_factor)          genera...

[View in documentation](test_configuration_utils.py_docs.md)

### `exponential_decay_processor`

Occurrences: 3

Context: ...enalty, [penalty_start, penalty_factor])          exponential_decay_processor = ExponentialDecayLengthPenalty(             expo...

[View in documentation](test_configuration_utils.py_docs.md)

### `from_model_config`

Occurrences: 1

Context: ...  generation_config_from_model = GenerationConfig.from_model_config(model_config)         default_generation_config =...

[View in documentation](test_configuration_utils.py_docs.md)

### `from_pretrained`

Occurrences: 33

Context: ...ame)             loaded_config = GenerationConfig.from_pretrained(tmp_dir, config_name=config_name)          # Chec...

[View in documentation](test_configuration_utils.py_docs.md)

### `generation_config`

Occurrences: 56

Context: ...eos_token_id)      def test_update(self):         generation_config = GenerationConfig()         update_kwargs = {   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `generation_config_bad_temperature`

Occurrences: 4

Context: ...ptureLogger(logger) as captured_logs:             generation_config_bad_temperature = GenerationConfig(do_sample=False, temperature=0...

[View in documentation](test_configuration_utils.py_docs.md)

### `generation_config_from_model`

Occurrences: 4

Context: ....from_pretrained("openai-community/gpt2")         generation_config_from_model = GenerationConfig.from_model_config(model_config...

[View in documentation](test_configuration_utils.py_docs.md)

### `get_generation_mode`

Occurrences: 6

Context: ...generation_mode(self):         """Tests that the `get_generation_mode` method is working as expected."""         config...

[View in documentation](test_configuration_utils.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...        """         logger = transformers_logging.get_logger("transformers.generation.configuration_utils")   ...

[View in documentation](test_configuration_utils.py_docs.md)

### `greenlist_ratio`

Occurrences: 8

Context: ...       vocab_size = 20         bias = 2.0         greenlist_ratio = 0.5         hashing_key = 10         seeding_sc...

[View in documentation](test_configuration_utils.py_docs.md)

### `greenlist_size`

Occurrences: 1

Context: ...rk.bias, bias)         self.assertEqual(watermark.greenlist_size, int(vocab_size * greenlist_ratio))         self....

[View in documentation](test_configuration_utils.py_docs.md)

### `guidance_scale`

Occurrences: 19

Context: ...erFreeGuidanceLogitsProcessor is initialized with guidance_scale"""         guidance_scale = 2.0         generatio...

[View in documentation](test_configuration_utils.py_docs.md)

### `hash_key`

Occurrences: 1

Context: ...enlist_ratio))         self.assertEqual(watermark.hash_key, hashing_key)         self.assertEqual(watermark....

[View in documentation](test_configuration_utils.py_docs.md)

### `hashing_key`

Occurrences: 8

Context: ... bias = 2.0         greenlist_ratio = 0.5         hashing_key = 10         seeding_scheme = "lefthash"         ...

[View in documentation](test_configuration_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt tempfile import unittest import warnings  from huggingface_hub import create_pull_request from parameterized imp...

[View in documentation](test_configuration_utils.py_docs.md)

### `info_once`

Occurrences: 1

Context: ... logger.warning_once.cache_clear()         logger.info_once.cache_clear()         with LoggingLevel(logging.I...

[View in documentation](test_configuration_utils.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...tyLogitsProcessor is initialized with penalty and input_ids"""         penalty = 2.0         input_ids = torc...

[View in documentation](test_configuration_utils.py_docs.md)

### `input_ids_seq_length`

Occurrences: 4

Context: ...ty_start = 5         penalty_factor = 1.1         input_ids_seq_length = 10         exponential_decay_length_penalty = (...

[View in documentation](test_configuration_utils.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...1          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1], [2, 3]][batch_id]  ...

[View in documentation](test_configuration_utils.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...gger,     LoggingLevel,     TemporaryHubRepo,     is_staging_test,     torch_device, )   class GenerationConfigTest...

[View in documentation](test_configuration_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...AutoConfig, GenerationConfig, WatermarkingConfig, is_torch_available from transformers import logging as transformers_...

[View in documentation](test_configuration_utils.py_docs.md)

### `length_penalty`

Occurrences: 8

Context: ...le=True,             temperature=0.7,             length_penalty=1.0,             bad_words_ids=[[1, 2, 3], [4, 5]...

[View in documentation](test_configuration_utils.py_docs.md)

### `loaded_config`

Occurrences: 12

Context: ...ned(tmp_dir, config_name=config_name)             loaded_config = GenerationConfig.from_pretrained(tmp_dir, confi...

[View in documentation](test_configuration_utils.py_docs.md)

### `logging`

Occurrences: 5

Context: ...imitations under the License.  import copy import logging import os import tempfile import unittest import ...

[View in documentation](test_configuration_utils.py_docs.md)

### `logits_processor`

Occurrences: 5

Context: ...tRaises(ValueError):             GenerationConfig(logits_processor="foo")          # Model-specific parameters will ...

[View in documentation](test_configuration_utils.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...top_k, 50)         self.assertEqual(loaded_config.max_length, 20)         self.assertEqual(loaded_config.max_t...

[View in documentation](test_configuration_utils.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...onConfig()         update_kwargs = {             "max_new_tokens": 1024,             "foo": "bar",         }      ...

[View in documentation](test_configuration_utils.py_docs.md)

### `max_time`

Occurrences: 1

Context: ...ength, 20)         self.assertEqual(loaded_config.max_time, None)      def test_from_model_config(self):    ...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_dist_processor`

Occurrences: 3

Context: ...l(new_config.eos_token_id, eos_token_id)          min_dist_processor = MinLengthLogitsProcessor(             min_lengt...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_k_logits_wrap`

Occurrences: 2

Context: ...elf.assertEqual(new_config.min_p, min_p)          min_k_logits_wrap = MinPLogitsWarper(min_p=new_config.min_p)       ...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_length`

Occurrences: 10

Context: ... and MinLengthLogitsProcessor is initialized with min_length and eos_token_id"""         eos_token_id = 0     ...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_new_tokens`

Occurrences: 10

Context: ...ewTokensLengthLogitsProcessor is initialized with min_new_tokens"""         eos_token_id = 0         min_new_token...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_new_tokens_processor`

Occurrences: 2

Context: ...w_config.min_new_tokens, min_new_tokens)          min_new_tokens_processor = MinNewTokensLengthLogitsProcessor(             ...

[View in documentation](test_configuration_utils.py_docs.md)

### `min_p`

Occurrences: 10

Context: ...rialized and MinPLogitsWarper is initialized with min_p"""         min_p = 0.8          generation_config...

[View in documentation](test_configuration_utils.py_docs.md)

### `model_config`

Occurrences: 3

Context: ...e)      def test_from_model_config(self):         model_config = AutoConfig.from_pretrained("openai-community/gp...

[View in documentation](test_configuration_utils.py_docs.md)

### `new_config`

Occurrences: 92

Context: ...ation_config.save_pretrained(tmp_dir)             new_config = GenerationConfig.from_pretrained(tmp_dir)      ...

[View in documentation](test_configuration_utils.py_docs.md)

### `ngram_size`

Occurrences: 13

Context: ... NoRepeatNGramLogitsProcessor is initialized with ngram_size"""         ngram_size = 2          generation_con...

[View in documentation](test_configuration_utils.py_docs.md)

### `no_bad_words_dist_proc`

Occurrences: 2

Context: ...w_config.bad_words_ids, bad_word_tokens)          no_bad_words_dist_proc = NoBadWordsLogitsProcessor(bad_words_ids=new_con...

[View in documentation](test_configuration_utils.py_docs.md)

### `no_repeat_ngram_proc`

Occurrences: 2

Context: ...config.no_repeat_ngram_size, ngram_size)          no_repeat_ngram_proc = NoRepeatNGramLogitsProcessor(ngram_size=new_con...

[View in documentation](test_configuration_utils.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 3

Context: ...= 2          generation_config = GenerationConfig(no_repeat_ngram_size=ngram_size, do_sample=True)         with tempfile...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_beams`

Occurrences: 14

Context: ...e, False)         self.assertEqual(default_config.num_beams, 1)          config = GenerationConfig(          ...

[View in documentation](test_configuration_utils.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...   GenerationConfig(do_sample=False, num_beams=1, num_return_sequences=2)          # Passing `generate()`-only flags to ...

[View in documentation](test_configuration_utils.py_docs.md)

### `output_scores`

Occurrences: 1

Context: ...  GenerationConfig(return_dict_in_generate=False, output_scores=True)         self.assertNotEqual(len(captured_lo...

[View in documentation](test_configuration_utils.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...m huggingface_hub import create_pull_request from parameterized import parameterized  from transformers import Au...

[View in documentation](test_configuration_utils.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...fig = GenerationConfig(top_k=10, do_sample=False, penalty_alpha=0.6)         self.assertEqual(config.get_generati...

[View in documentation](test_configuration_utils.py_docs.md)

### `penalty_factor`

Occurrences: 3

Context: ...os_token_id = 0         penalty_start = 5         penalty_factor = 1.1         input_ids_seq_length = 10         e...

[View in documentation](test_configuration_utils.py_docs.md)

### `penalty_start`

Occurrences: 3

Context: ...lation_factor"""         eos_token_id = 0         penalty_start = 5         penalty_factor = 1.1         input_id...

[View in documentation](test_configuration_utils.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 2

Context: ...h num_beams"""         num_beams = 1          def prefix_allowed_tokens_fn(batch_id, inputs_ids):             return [[0, 1]...

[View in documentation](test_configuration_utils.py_docs.md)

### `prefix_constrained_logits_proc`

Occurrences: 2

Context: ...rtEqual(new_config.num_beams, num_beams)          prefix_constrained_logits_proc = PrefixConstrainedLogitsProcessor(             p...

[View in documentation](test_configuration_utils.py_docs.md)

### `prompt_length_to_skip`

Occurrences: 3

Context: ...s_token_id = 0         min_new_tokens = 5         prompt_length_to_skip = 2          generation_config = GenerationConfig...

[View in documentation](test_configuration_utils.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...gth_penalty=1.0,             )             config.push_to_hub(tmp_repo.repo_id, token=self._token)             ...

[View in documentation](test_configuration_utils.py_docs.md)

### `regulation_factor`

Occurrences: 2

Context: ...hPenalty is initialized with regulation_start and regulation_factor"""         eos_token_id = 0         penalty_start...

[View in documentation](test_configuration_utils.py_docs.md)

### `regulation_start`

Occurrences: 2

Context: ...ExponentialDecayLengthPenalty is initialized with regulation_start and regulation_factor"""         eos_token_id = 0...

[View in documentation](test_configuration_utils.py_docs.md)

### `rep_penalty_proc`

Occurrences: 7

Context: ...(new_config.repetition_penalty, penalty)          rep_penalty_proc = RepetitionPenaltyLogitsProcessor(penalty=new_co...

[View in documentation](test_configuration_utils.py_docs.md)

### `repetition_penalty`

Occurrences: 4

Context: ...etitionPenaltyLogitsProcessor is initialized with repetition_penalty"""         penalty = 2.0          generation_conf...

[View in documentation](test_configuration_utils.py_docs.md)

### `repo_id`

Occurrences: 14

Context: ...        )             config.push_to_hub(tmp_repo.repo_id, token=self._token)              new_config = Gen...

[View in documentation](test_configuration_utils.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...r) as captured_logs:             GenerationConfig(return_dict_in_generate=False, output_scores=True)         self.assertNot...

[View in documentation](test_configuration_utils.py_docs.md)

### `save_pretrained`

Occurrences: 33

Context: ...mporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir, config_name=config_name)             loa...

[View in documentation](test_configuration_utils.py_docs.md)

### `seeding_scheme`

Occurrences: 9

Context: ...list_ratio = 0.5         hashing_key = 10         seeding_scheme = "lefthash"         context_width = 10         w...

[View in documentation](test_configuration_utils.py_docs.md)

### `sequence_bias`

Occurrences: 8

Context: ...d SequenceBiasLogitsProcessor is initialized with sequence_bias parameter"""         generation_config = Generati...

[View in documentation](test_configuration_utils.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ster(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls._token = TOKEN      def test_pu...

[View in documentation](test_configuration_utils.py_docs.md)

### `suppress_processor`

Occurrences: 5

Context: ..._suppress_tokens, begin_suppress_tokens)          suppress_processor = SuppressTokensAtBeginLogitsProcessor(          ...

[View in documentation](test_configuration_utils.py_docs.md)

### `suppress_token`

Occurrences: 1

Context: ...SuppressTokensLogitsProcessor is initialized with suppress_token"""         suppress_tokens = [220, 50256]        ...

[View in documentation](test_configuration_utils.py_docs.md)

### `suppress_tokens`

Occurrences: 9

Context: ...sor is initialized with suppress_token"""         suppress_tokens = [220, 50256]          generation_config = Gener...

[View in documentation](test_configuration_utils.py_docs.md)

### `temperature_logits_warper`

Occurrences: 2

Context: ...ual(new_config.temperature, temperature)          temperature_logits_warper = TemperatureLogitsWarper(temperature=new_config....

[View in documentation](test_configuration_utils.py_docs.md)

### `tempfile`

Occurrences: 32

Context: ...nse.  import copy import logging import os import tempfile import unittest import warnings  from huggingface...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_from_model_config`

Occurrences: 1

Context: ...ssertEqual(loaded_config.max_time, None)      def test_from_model_config(self):         model_config = AutoConfig.from_pre...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_generation_mode`

Occurrences: 1

Context: ...assertEqual(len(os.listdir(tmp_dir)), 1)      def test_generation_mode(self):         """Tests that the `get_generation_...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_kwarg_init`

Occurrences: 1

Context: ...sertEqual(unused_kwargs, {"foo": "bar"})      def test_kwarg_init(self):         """Tests that we can overwrite att...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub`

Occurrences: 1

Context: ...UpClass(cls):         cls._token = TOKEN      def test_push_to_hub(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_in_organization`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_in_organization(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_in_organization_via_save_pretrained`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_in_organization_via_save_pretrained(self):         with TemporaryHubRepo(namespace="v...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_on_pr_revision`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_on_pr_revision(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_push_to_hub_via_save_pretrained`

Occurrences: 1

Context: ...f.assertEqual(v, getattr(new_config, k))      def test_push_to_hub_via_save_pretrained(self):         with TemporaryHubRepo(token=self._...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_refuse_to_save`

Occurrences: 1

Context: ... generation_config.validate(strict=True)      def test_refuse_to_save(self):         """Tests that we refuse to save a ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_save_load_config`

Occurrences: 1

Context: ...eterized.expand([(None,), ("foo.json",)])     def test_save_load_config(self, config_name):         config = GenerationCo...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_bad_words_ids`

Occurrences: 1

Context: ...epeat_ngram_proc.ngram_size, ngram_size)      def test_serialize_generation_bad_words_ids(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_begin_suppress_tokens`

Occurrences: 1

Context: ...or, exponential_decay_length_penalty[1])      def test_serialize_generation_begin_suppress_tokens(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_bos_token_id`

Occurrences: 1

Context: ...ained_logits_proc._num_beams, num_beams)      def test_serialize_generation_bos_token_id(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_encoder_ngram_size`

Occurrences: 1

Context: ...epeat_ngram_proc.ngram_size, ngram_size)      def test_serialize_generation_encoder_ngram_size(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_encoder_repetition_penalty`

Occurrences: 1

Context: ...Equal(rep_penalty_proc.penalty, penalty)      def test_serialize_generation_encoder_repetition_penalty(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_eos_token_id`

Occurrences: 1

Context: ...ts_processor.bos_token_id, bos_token_id)      def test_serialize_generation_eos_token_id(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_epsilon_cutoff`

Occurrences: 1

Context: ...tEqual(typical_p_logits_wrap.mass, mass)      def test_serialize_generation_epsilon_cutoff(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_eta_cutoff`

Occurrences: 1

Context: ...al(epsilon_logits_wrap.epsilon, epsilon)      def test_serialize_generation_eta_cutoff(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_exponential_decay_length_penalty`

Occurrences: 1

Context: ...ts_processor.eos_token_id, eos_token_id)      def test_serialize_generation_exponential_decay_length_penalty(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_guidance_scale`

Occurrences: 1

Context: ...cessor.suppress_tokens, suppress_tokens)      def test_serialize_generation_guidance_scale(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_guidance_scale_unbatched`

Occurrences: 1

Context: ...rocessor.guidance_scale, guidance_scale)      def test_serialize_generation_guidance_scale_unbatched(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_min_length_eos_token`

Occurrences: 1

Context: ...r.sequence_bias, expected_sequence_bias)      def test_serialize_generation_min_length_eos_token(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_min_new_tokens`

Occurrences: 1

Context: ...st_processor.eos_token_id, eos_token_id)      def test_serialize_generation_min_new_tokens(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_min_p`

Occurrences: 1

Context: ...ertEqual(top_k_logits_wrap.top_k, top_k)      def test_serialize_generation_min_p(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_ngram_size`

Occurrences: 1

Context: ...tEqual(eta_logits_wrap.epsilon, epsilon)      def test_serialize_generation_ngram_size(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_num_beams`

Occurrences: 1

Context: ...dist_proc.bad_word_ids, bad_word_tokens)      def test_serialize_generation_num_beams(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_repetition_penalty`

Occurrences: 1

Context: ..._logits_warper.temperature, temperature)      def test_serialize_generation_repetition_penalty(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_sequence_bias`

Occurrences: 1

Context: ...nfigSerializationTest(unittest.TestCase):     def test_serialize_generation_sequence_bias(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_suppress_tokens`

Occurrences: 1

Context: ...ress_processor.begin_index, begin_index)      def test_serialize_generation_suppress_tokens(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_temperature`

Occurrences: 1

Context: ...rocessor.min_new_tokens, min_new_tokens)      def test_serialize_generation_temperature(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_top_k`

Occurrences: 1

Context: ...sertEqual(rep_penalty_proc.top_p, top_p)      def test_serialize_generation_top_k(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_top_p`

Occurrences: 1

Context: ...nalty_proc.encoder_input_ids, input_ids)      def test_serialize_generation_top_p(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_typical_p`

Occurrences: 1

Context: ...ertEqual(min_k_logits_wrap.min_p, min_p)      def test_serialize_generation_typical_p(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_serialize_generation_watermarking_config`

Occurrences: 1

Context: ...qual(cfg.guidance_scale, guidance_scale)      def test_serialize_generation_watermarking_config(self):         """Tests that GenerationConfig is ...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_static_cache_without_cache_config`

Occurrences: 1

Context: ...o"), GenerationMode.ASSISTED_GENERATION)      def test_static_cache_without_cache_config(self):         """Regression test for #35026 -- s...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_update`

Occurrences: 1

Context: ...eos_token_id, model_config.eos_token_id)      def test_update(self):         generation_config = GenerationConf...

[View in documentation](test_configuration_utils.py_docs.md)

### `test_validate`

Occurrences: 1

Context: ...ed_config.num_beams, 1)  # default value      def test_validate(self):         """         Tests that the `valida...

[View in documentation](test_configuration_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...    WatermarkLogitsProcessor, ) from transformers.testing_utils import (     TOKEN,     CaptureLogger,     Loggin...

[View in documentation](test_configuration_utils.py_docs.md)

### `tmp_dir`

Occurrences: 91

Context: ...  )         with tempfile.TemporaryDirectory() as tmp_dir:             config.save_pretrained(tmp_dir, conf...

[View in documentation](test_configuration_utils.py_docs.md)

### `tmp_repo`

Occurrences: 16

Context: ...      with TemporaryHubRepo(token=self._token) as tmp_repo:             config = GenerationConfig(          ...

[View in documentation](test_configuration_utils.py_docs.md)

### `to_dict`

Occurrences: 5

Context: ...(tmp_repo.repo_id)             for k, v in config.to_dict().items():                 if k != "transformers_...

[View in documentation](test_configuration_utils.py_docs.md)

### `top_k`

Occurrences: 12

Context: ...(defaults)         self.assertEqual(loaded_config.top_k, 50)         self.assertEqual(loaded_config.max_l...

[View in documentation](test_configuration_utils.py_docs.md)

### `top_k_logits_wrap`

Occurrences: 2

Context: ...elf.assertEqual(new_config.top_k, top_k)          top_k_logits_wrap = TopKLogitsWarper(top_k=new_config.top_k)       ...

[View in documentation](test_configuration_utils.py_docs.md)

### `top_p`

Occurrences: 10

Context: ...rialized and TopPLogitsWarper is initialized with top_p"""         top_p = 0.8          generation_config...

[View in documentation](test_configuration_utils.py_docs.md)

### `torch`

Occurrences: 7

Context: ...ers_logging   if is_torch_available():     import torch  from transformers.generation import (     Classi...

[View in documentation](test_configuration_utils.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...l,     TemporaryHubRepo,     is_staging_test,     torch_device, )   class GenerationConfigTest(unittest.TestCase...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...est from parameterized import parameterized  from transformers import AutoConfig, GenerationConfig, Watermarking...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers.generation`

Occurrences: 3

Context: ...  if is_torch_available():     import torch  from transformers.generation import (     ClassifierFreeGuidanceLogitsProcesso...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tsProcessor,     WatermarkLogitsProcessor, ) from transformers.testing_utils import (     TOKEN,     CaptureLogger,     Loggin...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers_logging`

Occurrences: 3

Context: ...rch_available from transformers import logging as transformers_logging   if is_torch_available():     import torch  from...

[View in documentation](test_configuration_utils.py_docs.md)

### `transformers_version`

Occurrences: 5

Context: ...onfig.to_dict().items():                 if k != "transformers_version":                     self.assertEqual(v, getattr...

[View in documentation](test_configuration_utils.py_docs.md)

### `typical_p`

Occurrences: 3

Context: ...0.8          generation_config = GenerationConfig(typical_p=mass, do_sample=True)         with tempfile.Tempo...

[View in documentation](test_configuration_utils.py_docs.md)

### `typical_p_logits_wrap`

Occurrences: 2

Context: ....assertEqual(new_config.typical_p, mass)          typical_p_logits_wrap = TypicalLogitsWarper(mass=new_config.typical_p) ...

[View in documentation](test_configuration_utils.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...y import logging import os import tempfile import unittest import warnings  from huggingface_hub import crea...

[View in documentation](test_configuration_utils.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...wargs_copy = copy.deepcopy(update_kwargs)         unused_kwargs = generation_config.update(**update_kwargs)      ...

[View in documentation](test_configuration_utils.py_docs.md)

### `update_kwargs`

Occurrences: 6

Context: ...   generation_config = GenerationConfig()         update_kwargs = {             "max_new_tokens": 1024,          ...

[View in documentation](test_configuration_utils.py_docs.md)

### `update_kwargs_copy`

Occurrences: 2

Context: ...1024,             "foo": "bar",         }         update_kwargs_copy = copy.deepcopy(update_kwargs)         unused_kwa...

[View in documentation](test_configuration_utils.py_docs.md)

### `valid_org`

Occurrences: 2

Context: ...n(self):         with TemporaryHubRepo(namespace="valid_org", token=self._token) as tmp_repo:             con...

[View in documentation](test_configuration_utils.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ed with WatermarkingConfig parameters"""          vocab_size = 20         bias = 2.0         greenlist_ratio =...

[View in documentation](test_configuration_utils.py_docs.md)

### `warning_once`

Occurrences: 9

Context: ...uration will not throw any warning         logger.warning_once.cache_clear()         with CaptureLogger(logger) ...

[View in documentation](test_configuration_utils.py_docs.md)

### `warnings`

Occurrences: 4

Context: ... import os import tempfile import unittest import warnings  from huggingface_hub import create_pull_request ...

[View in documentation](test_configuration_utils.py_docs.md)

### `watermarking_config`

Occurrences: 13

Context: ...e = "lefthash"         context_width = 10         watermarking_config = WatermarkingConfig(             bias=bias,     ...

[View in documentation](test_configuration_utils.py_docs.md)

