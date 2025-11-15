# Keywords: test_candidate_generator.py

**File**: `tests/generation/test_candidate_generator.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AssistantToTargetTranslator`

Occurrences: 2

Context: ...rmers.generation.candidate_generator import (     AssistantToTargetTranslator,     AssistantVocabTranslatorCache,     Universal...

[View in documentation](test_candidate_generator.py_docs.md)

### `AssistantVocabTranslatorCache`

Occurrences: 14

Context: ...tor import (     AssistantToTargetTranslator,     AssistantVocabTranslatorCache,     UniversalSpeculativeDecodingGenerator, ) fro...

[View in documentation](test_candidate_generator.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...MagicMock  import torch  from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationC...

[View in documentation](test_candidate_generator.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...sformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationConfig, pipeline from transformers.gen...

[View in documentation](test_candidate_generator.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ... for IDs 0, 1, 2         assistant_logits = torch.FloatTensor([[[0.1, 0.2, 0.3, 0.4, self.translator.FILTER_VAL...

[View in documentation](test_candidate_generator.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ... AutoConfig, AutoModelForCausalLM, AutoTokenizer, GenerationConfig, pipeline from transformers.generation.candidate_...

[View in documentation](test_candidate_generator.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...idate IDs."""         assistant_input_ids = torch.LongTensor([[0, 1, 2]]).to(             self.assistant_model...

[View in documentation](test_candidate_generator.py_docs.md)

### `MagicMock`

Occurrences: 5

Context: ...unittest import weakref from unittest.mock import MagicMock  import torch  from transformers import AutoConfi...

[View in documentation](test_candidate_generator.py_docs.md)

### `MockTokenizer`

Occurrences: 9

Context: ...l_target_logits, expected_target_logits))   class MockTokenizer:     """A simple mock tokenizer class that suppor...

[View in documentation](test_candidate_generator.py_docs.md)

### `TestAssistantToTargetTranslator`

Occurrences: 1

Context: ...equire_torch, torch_device   @require_torch class TestAssistantToTargetTranslator(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_candidate_generator.py_docs.md)

### `TestAssistantVocabTranslatorCache`

Occurrences: 1

Context: ...n {"input_ids": input_ids}   @require_torch class TestAssistantVocabTranslatorCache(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_candidate_generator.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ch class TestAssistantToTargetTranslator(unittest.TestCase):     def setUp(self):         # Create mock toke...

[View in documentation](test_candidate_generator.py_docs.md)

### `TestUniversalSpeculativeDecoding`

Occurrences: 1

Context: ...due to strong references")   @require_torch class TestUniversalSpeculativeDecoding(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_candidate_generator.py_docs.md)

### `UniversalSpeculativeDecodingGenerator`

Occurrences: 2

Context: ...ranslator,     AssistantVocabTranslatorCache,     UniversalSpeculativeDecodingGenerator, ) from transformers.testing_utils import require...

[View in documentation](test_candidate_generator.py_docs.md)

### `__call__`

Occurrences: 2

Context: ..._vocab(self):         return self._vocab      def __call__(self, text, add_special_tokens=True):         # M...

[View in documentation](test_candidate_generator.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... class that supports weak references."""      def __init__(self, vocab=None):         self._vocab = vocab or...

[View in documentation](test_candidate_generator.py_docs.md)

### `actual_mapping`

Occurrences: 2

Context: ...EN_ID, self.translator.SUPPRESS_TOKEN_ID]         actual_mapping = self.translator._assistant_to_target_input_ids....

[View in documentation](test_candidate_generator.py_docs.md)

### `actual_suppress_ids`

Occurrences: 2

Context: ...""         expected_suppress_ids = [3, 4]         actual_suppress_ids = self.translator._get_suppress_input_ids().tolis...

[View in documentation](test_candidate_generator.py_docs.md)

### `actual_target_ids`

Occurrences: 2

Context: ...since it does not exist in target vocab)          actual_target_ids = self.translator.get_target_ids(             ass...

[View in documentation](test_candidate_generator.py_docs.md)

### `actual_target_logits`

Occurrences: 2

Context: ...r' token in target vocab remains at -inf          actual_target_logits = self.translator.get_target_logits(assistant_log...

[View in documentation](test_candidate_generator.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... return self._vocab      def __call__(self, text, add_special_tokens=True):         # Mock implementation of the __cal...

[View in documentation](test_candidate_generator.py_docs.md)

### `all_special_tokens`

Occurrences: 1

Context: ...           and token not in self.target_tokenizer.all_special_tokens             and "reserved_" not in token         ...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant`

Occurrences: 8

Context: ...input_ids(self):         """Test the mapping from assistant tokens to target tokens."""         expected_mapp...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_candidate_ids`

Occurrences: 2

Context: ...  # 'hello world foo' in target tokenizer         assistant_candidate_ids = torch.LongTensor([[0, 1, 2, 4]]).to(           ...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_input_ids`

Occurrences: 2

Context: ...candidate IDs to target candidate IDs."""         assistant_input_ids = torch.LongTensor([[0, 1, 2]]).to(             s...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_logits`

Occurrences: 2

Context: ...       # Assistant logits for IDs 0, 1, 2         assistant_logits = torch.FloatTensor([[[0.1, 0.2, 0.3, 0.4, self.t...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_model`

Occurrences: 28

Context: ...lf.assistant_tokenizer = MagicMock()         self.assistant_model = MagicMock(device=torch_device)          # Defin...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_name`

Occurrences: 4

Context: ...testing/tiny-random-LlamaForCausalLM"         cls.assistant_name = "hf-internal-testing/tiny-random-PhiForCausalLM...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_prune_lm_head`

Occurrences: 7

Context: ...assistant_model=self.assistant_model,             assistant_prune_lm_head=False,         )      def test_get_assistant_to_t...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_ref`

Occurrences: 2

Context: ... return refs          translator_ref, target_ref, assistant_ref = create_translator()          # Force garbage co...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_tokenizer`

Occurrences: 27

Context: ... self.target_tokenizer = MagicMock()         self.assistant_tokenizer = MagicMock()         self.assistant_model = Magi...

[View in documentation](test_candidate_generator.py_docs.md)

### `assistant_vocab`

Occurrences: 2

Context: ...: 0, "world": 1, "foo": 2, "bar": 3}         self.assistant_vocab = {"hello": 0, "world": 1, "foo": 2, "baz": 4}   ...

[View in documentation](test_candidate_generator.py_docs.md)

### `atm_translator`

Occurrences: 3

Context: ...lf.input_ids).to(torch_device),         }         atm_translator = AssistantVocabTranslatorCache.get_translator(  ...

[View in documentation](test_candidate_generator.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...evice)         self.model_kwargs = {             "attention_mask": torch.ones_like(self.input_ids).to(torch_device...

[View in documentation](test_candidate_generator.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...zer.eos_token_id         if self.target_tokenizer.bos_token_id is None:             self.target_tokenizer.bos_to...

[View in documentation](test_candidate_generator.py_docs.md)

### `candidate_generator`

Occurrences: 1

Context: ...tionConfig, pipeline from transformers.generation.candidate_generator import (     AssistantToTargetTranslator,     Ass...

[View in documentation](test_candidate_generator.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... input_ids = torch.tensor([[self.target_tokenizer.convert_tokens_to_ids(missing_token)]])         self.generator.input_id...

[View in documentation](test_candidate_generator.py_docs.md)

### `create_translator`

Occurrences: 2

Context: ...tokenizers are garbage collected."""          def create_translator():             target_tokenizer = MockTokenizer({...

[View in documentation](test_candidate_generator.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...a_output = pipe_vanilla(prompt, max_new_tokens=5, do_sample=False)         vanilla_text = pipe_vanilla_output...

[View in documentation](test_candidate_generator.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...et_tokenizer.pad_token_id = self.target_tokenizer.eos_token_id         if self.target_tokenizer.bos_token_id is ...

[View in documentation](test_candidate_generator.py_docs.md)

### `expected_mapping`

Occurrences: 2

Context: ...rom assistant tokens to target tokens."""         expected_mapping = [0, 1, 2, self.translator.SUPPRESS_TOKEN_ID, se...

[View in documentation](test_candidate_generator.py_docs.md)

### `expected_suppress_ids`

Occurrences: 2

Context: ... not present in the target vocabulary."""         expected_suppress_ids = [3, 4]         actual_suppress_ids = self.trans...

[View in documentation](test_candidate_generator.py_docs.md)

### `expected_target_ids`

Occurrences: 2

Context: ...lo world foo baz' in assistant tokenizer          expected_target_ids = torch.LongTensor(             [[0, 1, 2, self.t...

[View in documentation](test_candidate_generator.py_docs.md)

### `expected_target_logits`

Occurrences: 5

Context: ...ted target logits (target_vocab_size = 4)         expected_target_logits = torch.full((1, 1, self.target_vocab_size), self...

[View in documentation](test_candidate_generator.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...f):         self.target_tokenizer = AutoTokenizer.from_pretrained(self.target_name)         self.target_config = Au...

[View in documentation](test_candidate_generator.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...e)         vanilla_text = pipe_vanilla_output[0]["generated_text"]          pipe_usd = pipeline(             "text...

[View in documentation](test_candidate_generator.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...rom_pretrained(self.assistant_name)          self.generation_config = GenerationConfig()          # Ensure required t...

[View in documentation](test_candidate_generator.py_docs.md)

### `get_candidates`

Occurrences: 4

Context: ...t_ids         candidates, scores = self.generator.get_candidates(input_ids)          self.assertIsNotNone(candidat...

[View in documentation](test_candidate_generator.py_docs.md)

### `get_target_ids`

Occurrences: 1

Context: ...cab)          actual_target_ids = self.translator.get_target_ids(             assistant_input_ids, target_input_id...

[View in documentation](test_candidate_generator.py_docs.md)

### `get_target_logits`

Occurrences: 1

Context: ...f          actual_target_logits = self.translator.get_target_logits(assistant_logits)         self.assertTrue(torch.e...

[View in documentation](test_candidate_generator.py_docs.md)

### `get_translator`

Occurrences: 7

Context: ...      translator1 = AssistantVocabTranslatorCache.get_translator(             self.target_tokenizer,             s...

[View in documentation](test_candidate_generator.py_docs.md)

### `get_vocab`

Occurrences: 5

Context: ...foo": 2, "baz": 4}          self.target_tokenizer.get_vocab.return_value = self.target_vocab         self.ass...

[View in documentation](test_candidate_generator.py_docs.md)

### `initial_cache_size`

Occurrences: 3

Context: ...he cache uses weak references as keys."""         initial_cache_size = len(AssistantVocabTranslatorCache._cache)      ...

[View in documentation](test_candidate_generator.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...ll__ method         tokens = text.split()         input_ids = [self._vocab.get(token, 0) for token in tokens]...

[View in documentation](test_candidate_generator.py_docs.md)

### `input_text`

Occurrences: 2

Context: ..."Test basic speculative decoding works"""         input_text = "The quick brown fox"         input_ids = self....

[View in documentation](test_candidate_generator.py_docs.md)

### `is_tensor`

Occurrences: 2

Context: ...rtIsNotNone(scores)         self.assertTrue(torch.is_tensor(candidates))         self.assertTrue(torch.is_ten...

[View in documentation](test_candidate_generator.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...       pipe_vanilla_output = pipe_vanilla(prompt, max_new_tokens=5, do_sample=False)         vanilla_text = pipe_v...

[View in documentation](test_candidate_generator.py_docs.md)

### `missing_token`

Occurrences: 2

Context: ...izer but in         # the main tokenizer.         missing_token = next(             token             for token i...

[View in documentation](test_candidate_generator.py_docs.md)

### `model_kwargs`

Occurrences: 3

Context: ...tensor([[1, 2, 3]]).to(torch_device)         self.model_kwargs = {             "attention_mask": torch.ones_like...

[View in documentation](test_candidate_generator.py_docs.md)

### `num_assistant_tokens`

Occurrences: 1

Context: ...r depth in [1, 8, 17]:             self.generator.num_assistant_tokens = depth             candidates, _ = self.generato...

[View in documentation](test_candidate_generator.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...el_kwargs = {             "attention_mask": torch.ones_like(self.input_ids).to(torch_device),         }      ...

[View in documentation](test_candidate_generator.py_docs.md)

### `other_assistant_tokenizer`

Occurrences: 2

Context: ... MockTokenizer({"foo": 2, "bar": 3})         self.other_assistant_tokenizer = MockTokenizer({"baz": 4, "qux": 5})         sel...

[View in documentation](test_candidate_generator.py_docs.md)

### `other_target_tokenizer`

Occurrences: 2

Context: ...({"hello": 0, "world": 1, "foo": 2})         self.other_target_tokenizer = MockTokenizer({"foo": 2, "bar": 3})         sel...

[View in documentation](test_candidate_generator.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...red tokens exist         if self.target_tokenizer.pad_token_id is None:             self.target_tokenizer.pad_to...

[View in documentation](test_candidate_generator.py_docs.md)

### `pipe_usd`

Occurrences: 2

Context: ...pipe_vanilla_output[0]["generated_text"]          pipe_usd = pipeline(             "text-generation",       ...

[View in documentation](test_candidate_generator.py_docs.md)

### `pipe_usd_output`

Occurrences: 2

Context: ...stant_model=cls.assistant_name,         )         pipe_usd_output = pipe_usd(prompt, max_new_tokens=5, do_sample=Tr...

[View in documentation](test_candidate_generator.py_docs.md)

### `pipe_vanilla`

Occurrences: 2

Context: ...nearly 0"""         prompt = "Test text"          pipe_vanilla = pipeline(             "text-generation",       ...

[View in documentation](test_candidate_generator.py_docs.md)

### `pipe_vanilla_output`

Occurrences: 2

Context: ...         model=cls.target_name,         )         pipe_vanilla_output = pipe_vanilla(prompt, max_new_tokens=5, do_sampl...

[View in documentation](test_candidate_generator.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...nerator, ) from transformers.testing_utils import require_torch, torch_device   @require_torch class TestAssistan...

[View in documentation](test_candidate_generator.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ut_ids = self.target_tokenizer.encode(input_text, return_tensors="pt")         self.generator.input_ids = input_id...

[View in documentation](test_candidate_generator.py_docs.md)

### `return_value`

Occurrences: 2

Context: ...baz": 4}          self.target_tokenizer.get_vocab.return_value = self.target_vocab         self.assistant_tokeni...

[View in documentation](test_candidate_generator.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...antToTargetTranslator(unittest.TestCase):     def setUp(self):         # Create mock tokenizers with pred...

[View in documentation](test_candidate_generator.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ding(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.target_name = "hf-internal-test...

[View in documentation](test_candidate_generator.py_docs.md)

### `suppress_tokens_id`

Occurrences: 1

Context: ...arget tokenizer (baz is mapped to self.translator.suppress_tokens_id since it does not exist in target vocab)         ...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_config`

Occurrences: 2

Context: ...er.from_pretrained(self.target_name)         self.target_config = AutoConfig.from_pretrained(self.target_name)   ...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_input_ids`

Occurrences: 2

Context: ... 'hello world foo' in assistant tokenizer         target_input_ids = torch.LongTensor([[0, 1, 2]]).to(             s...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_name`

Occurrences: 5

Context: ...@classmethod     def setUpClass(cls):         cls.target_name = "hf-internal-testing/tiny-random-LlamaForCausal...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_ref`

Occurrences: 2

Context: ...             return refs          translator_ref, target_ref, assistant_ref = create_translator()          # F...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_tokenizer`

Occurrences: 31

Context: ...enizers with predefined vocabularies         self.target_tokenizer = MagicMock()         self.assistant_tokenizer = ...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_vocab`

Occurrences: 2

Context: ...mock vocabularies for the tokenizers         self.target_vocab = {"hello": 0, "world": 1, "foo": 2, "bar": 3}   ...

[View in documentation](test_candidate_generator.py_docs.md)

### `target_vocab_size`

Occurrences: 19

Context: ....return_value = self.assistant_vocab         self.target_vocab_size = 6          # Instantiate the class under test  ...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_basic_generation`

Occurrences: 1

Context: ...atm_translator=atm_translator,         )      def test_basic_generation(self):         """Test basic speculative decoding...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_cache_with_weakref_key`

Occurrences: 1

Context: ...should differ for different tokenizers")      def test_cache_with_weakref_key(self):         """Ensure that the cache uses weak...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_device_consistency`

Occurrences: 1

Context: ...es.shape[1] - input_ids.shape[1], depth)      def test_device_consistency(self):         """Test handling of inputs on diff...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_different_instances_for_different_tokenizers`

Occurrences: 1

Context: ...slators should be cached and identical")      def test_different_instances_for_different_tokenizers(self):         """Test that different tokenizers ...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_get_assistant_to_target_input_ids`

Occurrences: 1

Context: ...assistant_prune_lm_head=False,         )      def test_get_assistant_to_target_input_ids(self):         """Test the mapping from assistant...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_get_suppress_input_ids`

Occurrences: 1

Context: ...tEqual(actual_mapping, expected_mapping)      def test_get_suppress_input_ids(self):         """Test the suppression of assista...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_get_target_ids`

Occurrences: 1

Context: ...ual_suppress_ids, expected_suppress_ids)      def test_get_target_ids(self):         """Test the translation of assista...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_get_target_logits`

Occurrences: 1

Context: ...actual_target_ids, expected_target_ids))      def test_get_target_logits(self):         """Test the conversion of assistan...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_mismatched_vocabularies`

Occurrences: 1

Context: ...self.assertTrue(torch.is_tensor(scores))      def test_mismatched_vocabularies(self):         """Test handling of mismatched voc...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_same_instance_for_same_tokenizers`

Occurrences: 1

Context: ...ice)          self.target_vocab_size = 6      def test_same_instance_for_same_tokenizers(self):         """Test that the same translator i...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_speculation_depth`

Occurrences: 1

Context: ...        self.assertIsNotNone(candidates)      def test_speculation_depth(self):         """Test different speculation dept...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_usd_vs_vanilla_sampling`

Occurrences: 1

Context: ...ual(candidates.device, input_ids.device)      def test_usd_vs_vanilla_sampling(cls):         """Test that USD matches vanilla sa...

[View in documentation](test_candidate_generator.py_docs.md)

### `test_weakref_cache_cleanup`

Occurrences: 1

Context: ...orCache._cache), initial_cache_size + 1)      def test_weakref_cache_cleanup(self):         """Test that the cache cleans up t...

[View in documentation](test_candidate_generator.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...SpeculativeDecodingGenerator, ) from transformers.testing_utils import require_torch, torch_device   @require_tor...

[View in documentation](test_candidate_generator.py_docs.md)

### `that`

Occurrences: 8

Context: ...ckTokenizer:     """A simple mock tokenizer class that supports weak references."""      def __init__(se...

[View in documentation](test_candidate_generator.py_docs.md)

### `torch`

Occurrences: 15

Context: ...akref from unittest.mock import MagicMock  import torch  from transformers import AutoConfig, AutoModelFo...

[View in documentation](test_candidate_generator.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... transformers.testing_utils import require_torch, torch_device   @require_torch class TestAssistantToTargetTrans...

[View in documentation](test_candidate_generator.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...nittest.mock import MagicMock  import torch  from transformers import AutoConfig, AutoModelForCausalLM, AutoToke...

[View in documentation](test_candidate_generator.py_docs.md)

### `transformers.generation.candidate_generator`

Occurrences: 1

Context: ...M, AutoTokenizer, GenerationConfig, pipeline from transformers.generation.candidate_generator import (     AssistantToTargetTranslator,     Ass...

[View in documentation](test_candidate_generator.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...    UniversalSpeculativeDecodingGenerator, ) from transformers.testing_utils import require_torch, torch_device   @require_tor...

[View in documentation](test_candidate_generator.py_docs.md)

### `translator_ref`

Occurrences: 2

Context: ...  del translator             return refs          translator_ref, target_ref, assistant_ref = create_translator() ...

[View in documentation](test_candidate_generator.py_docs.md)

### `under`

Occurrences: 1

Context: ...t_vocab_size = 6          # Instantiate the class under test         self.translator = AssistantToTargetT...

[View in documentation](test_candidate_generator.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...import gc import unittest import weakref from unittest.mock import MagicMoc...

[View in documentation](test_candidate_generator.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import gc import unittest import weakref from unittest.mock import MagicMock  import torch  from transformers...

[View in documentation](test_candidate_generator.py_docs.md)

### `usd_text`

Occurrences: 2

Context: ...temperature=1e-9)  # Nearly 0 temperature         usd_text = pipe_usd_output[0]["generated_text"]          #...

[View in documentation](test_candidate_generator.py_docs.md)

### `vanilla_text`

Occurrences: 2

Context: ...rompt, max_new_tokens=5, do_sample=False)         vanilla_text = pipe_vanilla_output[0]["generated_text"]       ...

[View in documentation](test_candidate_generator.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...             target_vocab_size=self.target_config.vocab_size,         )         self.generator = UniversalSpec...

[View in documentation](test_candidate_generator.py_docs.md)

### `weakref`

Occurrences: 4

Context: ...import gc import unittest import weakref from unittest.mock import MagicMock  import torch...

[View in documentation](test_candidate_generator.py_docs.md)

