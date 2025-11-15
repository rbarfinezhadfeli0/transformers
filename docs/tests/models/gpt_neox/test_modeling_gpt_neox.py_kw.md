# Keywords: test_modeling_gpt_neox.py

**File**: `tests/models/gpt_neox/test_modeling_gpt_neox.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import AutoTokenizer, DynamicCache, GPTNeoXConfig, is_torch_available ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...unittest  from transformers import AutoTokenizer, DynamicCache, GPTNeoXConfig, is_torch_available from transform...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `GPTNeoXLanguageGenerationTest`

Occurrences: 1

Context: ...unking(self):         pass   @require_torch class GPTNeoXLanguageGenerationTest(unittest.TestCase):     @slow     def test_lm_gen...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `GPTNeoXModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GPTNeoXModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `GPTNeoXModelTester`

Occurrences: 2

Context: ...assification,         GPTNeoXModel,     )   class GPTNeoXModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GPTNeoX model."""  import unittest  from transfor...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...XModel,     )   class GPTNeoXModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...f, config, input_ids, input_mask):         config.add_cross_attention = True         model = GPTNeoXModel(config)      ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             GPTNeoXModel,          ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...ystem\nA chat between')         input_ids = torch.as_tensor(input_ids)[None].to(torch_device)         outputs...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...s)["logits"][:, -1][0, :30]         torch.testing.assert_close(EXPECTED_LOGITS, outputs, rtol=1e-5, atol=1e-5) ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...        model.eval()         _ = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...                "EleutherAI/pythia-410m-deduped", attn_implementation="flex_attention"             )             self.a...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...new_tokens=20)             output_str = tokenizer.batch_decode(output_ids)[0]              self.assertEqual(outp...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `cache_inputs`

Occurrences: 2

Context: ...s(size=input_ids.size()).to(torch_device)         cache_inputs = {"input_ids": input_ids[:, :cached_len], "atten...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `cache_outputs`

Occurrences: 2

Context: ... cache, otherwise it is modified in-place         cache_outputs = model(**cache_inputs)         cache = cache_out...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `cached_len`

Occurrences: 4

Context: ..._cache input, needs a full attention mask         cached_len = input_ids.shape[-1] // 2         input_mask = t...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GPTNeoXConfig, hidden_size=64, num_attention_head...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = GPTNeoXModelTester(self)         self.config_tester = ConfigTester(self, config_class=GPTNeoXConfig, ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `copy_cache`

Occurrences: 3

Context: ...len:], "attention_mask": input_mask}          def copy_cache(cache: DynamicCache):             """Deep copy a ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_cached_forward_with_and_without_attention_mask`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_cached_forward_with_and_without_attention_mask(self, config, input_ids, *args):         # Releva...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_decoder_model_past_large_inputs(self, config, input_ids, input_mask):         con...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(self, config, input_ids, input_mask, token_labels...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_question_answering(self, config, input_ids, input_mask, token_labels...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_for_sequence_classification(self, config, input_ids, input_mask, token_labels...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(self, config, input_ids, input_mask, token_labels...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...fig, input_ids, input_mask, token_labels      def create_and_check_model(self, config, input_ids, input_mask):         mod...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(self, config, input_ids, input_mask):         con...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...            output_ids = model.generate(**inputs, do_sample=False, max_new_tokens=20)             output_str ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...m/huggingface/transformers/pull/24193             expected_output = "My favorite food is a good old-fashioned, old-...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...therAI/pythia-410m-deduped", attn_implementation="flex_attention"             )             self.assertTrue(model....

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..._gptneox(self):         tokenizer = AutoTokenizer.from_pretrained("EleutherAI/pythia-410m-deduped")         for che...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `full_outputs_with_attention_mask`

Occurrences: 2

Context: ...    cache = cache_outputs.past_key_values         full_outputs_with_attention_mask = model(             **non_cache_inputs, past_key...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `full_outputs_without_attention_mask`

Occurrences: 2

Context: ..._cache(cache)         ).last_hidden_state         full_outputs_without_attention_mask = model(             non_cache_inputs["input_ids"...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 2

Context: ..._enable()             else:                 model.gradient_checkpointing_disable()             model.to(torch_device)             ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...          if checkpointing:                 model.gradient_checkpointing_enable()             else:                 model.gradien...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...       output_from_no_past = output_from_no_past["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `im_start`

Occurrences: 1

Context: ..., 12939, 875]         # alternative: tokenizer('<|im_start|>system\nA chat between')         input_ids = tor...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `input_ids`

Occurrences: 44

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `input_mask`

Occurrences: 34

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ut_mask, token_labels = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...mport AutoTokenizer, DynamicCache, GPTNeoXConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...t_ids = model.generate(**inputs, do_sample=False, max_new_tokens=20)             output_str = tokenizer.batch_deco...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...)      def pythia_integration_test(self):         model_name_or_path = "EleutherAI/pythia-70m"         model = GPTNeoX...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...g_keys = False      def setUp(self):         self.model_tester = GPTNeoXModelTester(self)         self.config_te...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `new_cache`

Occurrences: 3

Context: ...reuse the same one multiple times."""             new_cache = cache             for i in range(len(cache)):  ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `non_cache`

Occurrences: 1

Context: ...ulations."         )          # Prepare cache and non_cache input, needs a full attention mask         cached...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `non_cache_inputs`

Occurrences: 3

Context: ...ention_mask": input_mask[:, :cached_len]}         non_cache_inputs = {"input_ids": input_ids[:, cached_len:], "atten...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...= output_from_no_past["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...xt_input_ids, attention_mask=next_attention_mask, output_hidden_states=True)         output_from_no_past = output_from_n...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...ned, old-fashioned.\n\nI'm not sure"              output_ids = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `output_str`

Occurrences: 4

Context: ..., do_sample=False, max_new_tokens=20)             output_str = tokenizer.batch_decode(output_ids)[0]          ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.pad_token_id = vocab_size - 1      def prepare_config_and_inpu...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `past_key_values`

Occurrences: 7

Context: ...ttention_mask=input_mask, use_cache=True)         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...      self.pad_token_id = vocab_size - 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...out_attention_mask, atol=1e-5)         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 3

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_decoder(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `pythia_integration_test`

Occurrences: 1

Context: ...assertEqual(output_str, expected_output)      def pythia_integration_test(self):         model_name_or_path = "EleutherAI/p...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        inputs = tokenizer("My favorite food is", return_tensors="pt").to(torch_device)             # The hub repo...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config, inpu...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `sequence_labels`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         sequence_labels = ids_tensor([self.batch_size], self.type_sequenc...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... {}     )      test_missing_keys = False      def setUp(self):         self.model_tester = GPTNeoXModelTe...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...nput_mask)         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_cached_forward_with_and_without_attention_mask`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_cached_forward_with_and_without_attention_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..., hidden_size=64, num_attention_heads=8)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_decoder_model_past_large_inputs`

Occurrences: 1

Context: ...s_decoder(config, input_ids, input_mask)      def test_decoder_model_past_large_inputs(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass   @require_torch class GPTNeo...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_lm_generate_flex_attn_gptneox`

Occurrences: 1

Context: ...l(output_str, expected_output)      @slow     def test_lm_generate_flex_attn_gptneox(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_lm_generate_gptneox`

Occurrences: 1

Context: ...erationTest(unittest.TestCase):     @slow     def test_lm_generate_gptneox(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...eck_model(config, input_ids, input_mask)      def test_model_as_decoder(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...s_decoder(config, input_ids, input_mask)      def test_model_as_decoder_with_default_input_mask(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_for_causal_lm`

Occurrences: 1

Context: ...ge_inputs(config, input_ids, input_mask)      def test_model_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_for_question_answering`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_model_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_for_sequence_classification`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_model_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_model_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_model_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...TNeoXConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `token_labels`

Occurrences: 16

Context: ...mask([self.batch_size, self.seq_length])          token_labels = None         if self.use_labels:             to...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         GPTNeoXFo...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... PyTorch GPTNeoX model."""  import unittest  from transformers import AutoTokenizer, DynamicCache, GPTNeoXConfig...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...amicCache, GPTNeoXConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...g suite for the PyTorch GPTNeoX model."""  import unittest  from transformers import AutoTokenizer, DynamicC...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...uts = model(input_ids, attention_mask=input_mask, use_cache=True)         past_key_values = outputs.past_key_...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         num_hidden_la...

[View in documentation](test_modeling_gpt_neox.py_docs.md)

