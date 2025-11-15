# Keywords: test_modeling_olmoe.py

**File**: `tests/models/olmoe/test_modeling_olmoe.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gp...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `GPTNeoXTokenizerFast`

Occurrences: 3

Context: ...models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `OlmoeConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import OlmoeConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `OlmoeIntegrationTest`

Occurrences: 1

Context: ..._model(*config_and_inputs)   @require_torch class OlmoeIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `OlmoeModel`

Occurrences: 4

Context: ...ormers import (         OlmoeForCausalLM,         OlmoeModel,     )   class OlmoeModelTester:     def __init__...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `OlmoeModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class OlmoeModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `OlmoeModelTester`

Occurrences: 2

Context: ...moeForCausalLM,         OlmoeModel,     )   class OlmoeModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch OLMoE model."""  import unittest  from transforme...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OlmoeModel, OlmoeForCa...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...moeModel,     )   class OlmoeModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `add_eos_token`

Occurrences: 4

Context: ...          original_add_eos_token = fast_tokenizer.add_eos_token          fast_tokenizer.add_eos_token = False    ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (OlmoeModel, OlmoeForCausalLM) if is_torch_avai...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...2.7941, -2.9312, -2.8309]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=OlmoeConfig, hidden_size=37)      def test_config...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = OlmoeModelTester(self)         self.config_tester = ConfigTester(self, config_class=OlmoeConfig, hi...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...oef=self.router_aux_loss_coef,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...salLM.from_pretrained("allenai/OLMoE-1B-7B-0924", device_map="auto")         out = model(torch.tensor(input_id...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `fast_tokenizer`

Occurrences: 7

Context: ...s     def test_fast_special_tokens(self):         fast_tokenizer = GPTNeoXTokenizerFast.from_pretrained("allenai/O...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...310, 2834, 338]]         model = OlmoeForCausalLM.from_pretrained("allenai/OLMoE-1B-7B-0924", device_map="auto")   ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...to")          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=64, to...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...uto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenize...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         hidden_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...ntion_heads=4,         hidden_act="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...alse,         router_aux_loss_coef=0.001,         intermediate_size=12,     ):         self.parent = parent         s...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t unittest  from transformers import OlmoeConfig, is_torch_available from transformers.models.auto.tokenization_auto i...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)  ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         s...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = OlmoeModelTester(self)         self.config_test...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `norm_topk_prob`

Occurrences: 5

Context: ...experts_per_tok=2,         num_experts=8,         norm_topk_prob=False,         output_router_logits=False,       ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_act="silu",         hidden_drop...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_experts`

Occurrences: 5

Context: ...cope=None,         num_experts_per_tok=2,         num_experts=8,         norm_topk_prob=False,         output_r...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...      pad_token_id=0,         scope=None,         num_experts_per_tok=2,         num_experts=8,         norm_topk_prob=...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `original_add_eos_token`

Occurrences: 2

Context: ...m_pretrained("allenai/OLMoE-1B-7B-0924")          original_add_eos_token = fast_tokenizer.add_eos_token          fast_toke...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `output_router_logits`

Occurrences: 5

Context: ..._experts=8,         norm_topk_prob=False,         output_router_logits=False,         router_aux_loss_coef=0.001,       ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,         num_experts_per_to...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...eForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": O...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...ter_aux_loss_coef = router_aux_loss_coef      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...Fast from transformers.testing_utils import (     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...esting_utils import (     require_tokenizers,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt")         model = OlmoeForCausalLM.from_pretr...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 5

Context: ...alse,         output_router_logits=False,         router_aux_loss_coef=0.001,         intermediate_size=12,     ):      ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `rust_tokenizer`

Occurrences: 13

Context: ...     def test_simple_encode_decode(self):         rust_tokenizer = GPTNeoXTokenizerFast.from_pretrained("allenai/O...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = OlmoeModelTest...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...onfig_class=OlmoeConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_fast_special_tokens`

Occurrences: 1

Context: ...OMPLETION, text)      @require_tokenizers     def test_fast_special_tokens(self):         fast_tokenizer = GPTNeoXTokenizerF...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_model_7b_greedy_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_greedy_generation(self):         EXPECTED_TEXT_COMPLETION = """Simp...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_simple_encode_decode`

Occurrences: 1

Context: ...al_add_eos_token      @require_tokenizers     def test_simple_encode_decode(self):         rust_tokenizer = GPTNeoXTokenizerF...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ast import GPTNeoXTokenizerFast from transformers.testing_utils import (     require_tokenizers,     require_torc...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ... is_torch_available from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `tokenization_gpt_neox_fast`

Occurrences: 1

Context: ...t AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.tes...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         tex...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `torch`

Occurrences: 8

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         OlmoeForC...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...he PyTorch OLMoE model."""  import unittest  from transformers import OlmoeConfig, is_torch_available from trans...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `transformers.models.auto.tokenization_auto`

Occurrences: 1

Context: ...rmers import OlmoeConfig, is_torch_available from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.models.gpt...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `transformers.models.gpt_neox.tokenization_gpt_neox_fast`

Occurrences: 1

Context: ....auto.tokenization_auto import AutoTokenizer from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.tes...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...on_gpt_neox_fast import GPTNeoXTokenizerFast from transformers.testing_utils import (     require_tokenizers,     require_torc...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch OLMoE model."""  import unittest  from transformers import OlmoeConfig, is_torch_a...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_olmoe.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_olmoe.py_docs.md)

