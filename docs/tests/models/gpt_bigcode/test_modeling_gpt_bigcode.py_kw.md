# Keywords: test_modeling_gpt_bigcode.py

**File**: `tests/models/gpt_bigcode/test_modeling_gpt_bigcode.py`
**Keywords extracted**: 196

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         GPT2TokenizerFast,         GPTBigCodeFor...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...e      multi_query = True      # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeAttention`

Occurrences: 2

Context: ...rs.models.gpt_bigcode.modeling_gpt_bigcode import GPTBigCodeAttention   class GPTBigCodeModelTester:     def __init__( ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeConfig`

Occurrences: 4

Context: ...ed import parameterized  from transformers import GPTBigCodeConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeMHAModelTest`

Occurrences: 1

Context: ...zation(*config_and_inputs)   @require_torch class GPTBigCodeMHAModelTest(GPTBigCodeModelTest):     # `parameterized_class`...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeMQATest`

Occurrences: 1

Context: ...sentence, expected_output)   @require_torch class GPTBigCodeMQATest(unittest.TestCase):     def get_attention(self, m...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeModelLanguageGenerationTest`

Occurrences: 1

Context: ... multi_query = False   @slow @require_torch class GPTBigCodeModelLanguageGenerationTest(unittest.TestCase):     def test_generate_simple(...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeModelTest`

Occurrences: 2

Context: ...return config, inputs_dict   @require_torch class GPTBigCodeModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeModelTester`

Occurrences: 2

Context: ...ng_gpt_bigcode import GPTBigCodeAttention   class GPTBigCodeModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         cleanup(torch_device)      def test_confi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     # TODO: Update the tests to use valid pretr...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...eAttention   class GPTBigCodeModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...     # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...      n_inner=self.intermediate_size,             activation_function=self.hidden_act,             resid_pdrop=self.hid...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...ate the tests to use valid pretrained models.     all_model_classes = (         (             GPTBigCodeModel,       ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...AT ALL OUTPUTS ARE THE SAME         torch.testing.assert_close(attention_mha_result, attention_mqa_result, rtol=...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...ward pass         output, past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypotheti...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_mha`

Occurrences: 7

Context: ... attention_mqa = self.get_attention(True)         attention_mha = self.get_attention(False)          # ENFORCE MA...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_mha_result`

Occurrences: 2

Context: ...s = torch.randn(1, num_tokens, embed_dim)         attention_mha_result = attention_mha(hidden_states)[0]         attenti...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_mqa`

Occurrences: 12

Context: ...          # CREATE MQA AND MHA ATTENTIONS         attention_mqa = self.get_attention(True)         attention_mha ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_mqa_result`

Occurrences: 2

Context: ..._result = attention_mha(hidden_states)[0]         attention_mqa_result = attention_mqa(hidden_states)[0]          # CHEC...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `attn_pdrop`

Occurrences: 2

Context: ...resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=self.attention_probs_dropout_prob,             n_...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el.generate(**inputs)         outputs = tokenizer.batch_decode(outputs, skip_special_tokens=True)          expec...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...um_choices         self.scope = None         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `c_attn`

Occurrences: 6

Context: ..._grad():             mqa_q_weight = attention_mqa.c_attn.weight[:embed_dim, :].view(num_heads, 1, head_dim...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `c_proj`

Occurrences: 5

Context: ...   for key in model.state_dict():             if "c_proj" in key and "weight" in key:                 self...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `cleanup`

Occurrences: 2

Context: ..._available from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `config_and_inputs`

Occurrences: 22

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GPTBigCodeConfig, n_embd=37)      def tearDown(se...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...(self, multi_query=self.multi_query)         self.config_tester = ConfigTester(self, config_class=GPTBigCodeConfi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 3

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_forward_and_backwards(         self,         config,         input_ids,...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_for_sequence_classification`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def create_and_check_gpt_bigcode_for_sequence_classification(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_gpt_bigcode_for_token_classification(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_gpt_bigcode_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gpt_bigcode_model_attention_mask_past(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_model_past`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_gpt_bigcode_model_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gpt_bigcode_model_past_large_inputs(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_gpt_bigcode_weight_initialization`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_gpt_bigcode_weight_initialization(self, config, *args):         model = GPTBigCodeM...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ce = model.generate(input_ids, max_new_tokens=20, do_sample=False)         output_sentence = tokenizer.decode...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `embed_dim`

Occurrences: 11

Context: ...      num_heads = attention_mqa.num_heads         embed_dim = attention_mqa.embed_dim         head_dim = atte...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...tacoder")         tokenizer.pad_token = tokenizer.eos_token         tokenizer.padding_side = "left"          ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 2         self.pad_token_id = voca...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `expected_output`

Occurrences: 6

Context: ...t_sequence[0], skip_special_tokens=True)          expected_output = 'def print_hello_world():\n    print("Hello Wor...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...mple(self):         model = GPTBigCodeForCausalLM.from_pretrained("bigcode/gpt_bigcode-santacoder").to(torch_device...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `get_attention`

Occurrences: 3

Context: ...ass GPTBigCodeMQATest(unittest.TestCase):     def get_attention(self, multi_query):         config = GPTBigCodeCo...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ... multi_query=self.multi_query,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `gpt_bigcode`

Occurrences: 6

Context: ...TBigCodeModel,     )     from transformers.models.gpt_bigcode.modeling_gpt_bigcode import GPTBigCodeAttention  ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `gradient_checkpointing`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...      embed_dim = attention_mqa.embed_dim         head_dim = attention_mqa.head_dim          with torch.no_g...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="relu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...THROUGH THE MODELS         num_tokens = 5         hidden_states = torch.randn(1, num_tokens, embed_dim)         a...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `ids_tensor`

Occurrences: 18

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `input_mask`

Occurrences: 16

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="relu",         hidden_dro...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rized  from transformers import GPTBigCodeConfig, is_torch_available from transformers.testing_utils import cleanup, r...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `is_train_mode`

Occurrences: 5

Context: ...ention(config)      @parameterized.expand([(seed, is_train_mode) for seed in range(5) for is_train_mode in [True,...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ha(self, seed, is_train_mode=True):         torch.manual_seed(seed)          # CREATE MQA AND MHA ATTENTIONS   ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `math`

Occurrences: 2

Context: ...sions and # limitations under the License. import math import unittest  from parameterized import parame...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      output_sequence = model.generate(input_ids, max_new_tokens=20, do_sample=False)         output_sentence = to...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mc_token_ids`

Occurrences: 6

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mha_c_bias`

Occurrences: 2

Context: ...bias[embed_dim:].view(1, 2, head_dim)             mha_c_bias = torch.cat([mqa_q_bias, mqa_kv_bias.expand(num_h...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mha_c_weight`

Occurrences: 2

Context: ...:, :].view(1, 2, head_dim, embed_dim)             mha_c_weight = torch.cat(                 [mqa_q_weight, mqa_k...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `model_std`

Occurrences: 2

Context: ...:         model = GPTBigCodeModel(config)         model_std = model.config.initializer_range / math.sqrt(2 * ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = GPTBigCodeModelTester(self, multi_query=self.mu...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `modeling_gpt_bigcode`

Occurrences: 1

Context: ...l,     )     from transformers.models.gpt_bigcode.modeling_gpt_bigcode import GPTBigCodeAttention   class GPTBigCodeMode...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mqa_kv_bias`

Occurrences: 2

Context: ...bed_dim].view(num_heads, 1, head_dim)             mqa_kv_bias = attention_mqa.c_attn.bias[embed_dim:].view(1, 2...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mqa_kv_weight`

Occurrences: 2

Context: ...ew(num_heads, 1, head_dim, embed_dim)             mqa_kv_weight = attention_mqa.c_attn.weight[embed_dim:, :].view...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mqa_q_bias`

Occurrences: 2

Context: ...3 * num_heads * head_dim, embed_dim)              mqa_q_bias = attention_mqa.c_attn.bias[:embed_dim].view(num_...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `mqa_q_weight`

Occurrences: 2

Context: ...ad_dim          with torch.no_grad():             mqa_q_weight = attention_mqa.c_attn.weight[:embed_dim, :].view...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `multi_query`

Occurrences: 12

Context: ...     num_labels=3,         num_choices=4,         multi_query=True,         scope=None,     ):         self.par...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             n_inner=sel...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `n_inner`

Occurrences: 1

Context: ...     n_head=self.num_attention_heads,             n_inner=self.intermediate_size,             activation_fu...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `n_layer`

Occurrences: 3

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...op=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...oken_type_ids, next_token_types], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...elf.batch_size, 3], self.type_vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_token_type_ids`

Occurrences: 4

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_token_type_ids = torch.cat([token_type_ids, next_token_types], d...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_token_types`

Occurrences: 6

Context: ...((self.batch_size, 1), config.vocab_size)         next_token_types = ids_tensor([self.batch_size, 1], self.type_voca...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._dim = attention_mqa.head_dim          with torch.no_grad():             mqa_q_weight = attention_mqa.c_att...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `nsay_hello`

Occurrences: 1

Context: ...'def say_hello():\n    print("Hello, World!")\n\n\nsay_hello()\n',         ]         self.assertListEqual(outp...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         multi_query=True,         scope=None, ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...alse)          # ENFORCE MATCHING WEIGHTS         num_heads = attention_mqa.num_heads         embed_dim = att...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         multi_query=Tru...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...        # RUN AN INPUT THROUGH THE MODELS         num_tokens = 5         hidden_states = torch.randn(1, num_to...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ken_type_ids, next_token_types], dim=-1)          output_from_no_past = model(next_input_ids, token_type_ids=next_token...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_from_past`

Occurrences: 10

Context: ...next_token_type_ids)["last_hidden_state"]         output_from_past = model(next_tokens, token_type_ids=next_token_ty...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_from_past_slice`

Occurrences: 6

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_sentence`

Occurrences: 4

Context: ...tput_sequence = model.generate(input_ids)         output_sentence = tokenizer.decode(output_sequence[0], skip_speci...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `output_sequence`

Occurrences: 4

Context: ...tensors="pt").input_ids.to(torch_device)          output_sequence = model.generate(input_ids)         output_senten...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...input_ids, token_type_ids=token_type_ids)         outputs_no_past = model(input_ids, token_type_ids=token_type_ids,...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ..._type_ids=token_type_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids, token_type_ids=token_type_ids)...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...igcode/gpt_bigcode-santacoder")         tokenizer.pad_token = tokenizer.eos_token         tokenizer.padding_s...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...  self.eos_token_id = vocab_size - 2         self.pad_token_id = vocab_size - 3         self.multi_query = multi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...pad_token = tokenizer.eos_token         tokenizer.padding_side = "left"          model = GPTBigCodeForCausalLM.f...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...er the License. import math import unittest  from parameterized import parameterized  from transformers import GP...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `parameterized_class`

Occurrences: 1

Context: ...TBigCodeMHAModelTest(GPTBigCodeModelTest):     # `parameterized_class` breaks with mixins, so we use inheritance instea...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_gpt_b...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...3         self.multi_query = multi_query      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...n(model.state_dict()[key]) - 0.0), 0.01)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `print_hello_world`

Occurrences: 4

Context: ...-santacoder")          input_ids = tokenizer("def print_hello_world():", return_tensors="pt").input_ids.to(torch_devi...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `print_hello_world_with_args`

Occurrences: 2

Context: ...ello_world():\n    print("Hello World!")\n\n\ndef print_hello_world_with_args(name'  # fmt: skip         self.assertEqual(outpu...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 7

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...e from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ... activation_function=self.hidden_act,             resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `retain_grad`

Occurrences: 1

Context: ...unittest.skip(reason="MQA models does not support retain_grad")     def test_retain_grad_hidden_states_attentio...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...input_ids = tokenizer("def print_hello_world():", return_tensors="pt").input_ids.to(torch_device)          output_...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="MQA models does not...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `say_hello`

Occurrences: 2

Context: ...uts = tokenizer(["def print_hello_world():", "def say_hello():"], return_tensors="pt", padding=True).to(     ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 7

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `sequence_labels`

Occurrences: 7

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...turn_labels)          return inputs_dict      def setUp(self):         self.model_tester = GPTBigCodeMode...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...t_sentence = tokenizer.decode(output_sequence[0], skip_special_tokens=True)          expected_output = 'def print_hello...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ... * model.config.n_layer)         for key in model.state_dict():             if "c_proj" in key and "weight" in...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...onfig_class=GPTBigCodeConfig, n_embd=37)      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...by PyTorch         cleanup(torch_device)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...- tiny models keep hitting corner cases")     def test_cpu_offload(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_disk_offload`

Occurrences: 1

Context: ...- tiny models keep hitting corner cases")     def test_disk_offload(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_generate_batched`

Occurrences: 1

Context: ...tEqual(output_sentence, expected_output)      def test_generate_batched(self):         tokenizer = GPT2TokenizerFast.from...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 1

Context: ...d KV cache format and breaks this test.")     def test_generate_continue_from_inputs_embeds(self):         pass      def test_gpt_bigcode_mod...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_generate_simple`

Occurrences: 1

Context: ...anguageGenerationTest(unittest.TestCase):     def test_generate_simple(self):         model = GPTBigCodeForCausalLM.from...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_gpt_bigcode_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_model`

Occurrences: 1

Context: ...e_from_inputs_embeds(self):         pass      def test_gpt_bigcode_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_model_att_mask_past`

Occurrences: 1

Context: ...t_bigcode_model_past(*config_and_inputs)      def test_gpt_bigcode_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_model_past`

Occurrences: 1

Context: ...ck_gpt_bigcode_model(*config_and_inputs)      def test_gpt_bigcode_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_gpt_bigcode_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_reorder_and_upcast_attn`

Occurrences: 1

Context: ...orward_and_backwards(*config_and_inputs)      def test_gpt_bigcode_reorder_and_upcast_attn(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_scale_attn_by_inverse_layer_idx`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_gpt_bigcode_scale_attn_by_inverse_layer_idx(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_sequence_classification_model`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_gpt_bigcode_sequence_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_token_classification_model`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_gpt_bigcode_token_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_gpt_bigcode_weight_initialization`

Occurrences: 1

Context: ...orward_and_backwards(*config_and_inputs)      def test_gpt_bigcode_weight_initialization(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_missing_keys = False      multi_query = True      # special ca...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_mqa_reduces_to_mha`

Occurrences: 1

Context: ...e(5) for is_train_mode in [True, False]])     def test_mqa_reduces_to_mha(self, seed, is_train_mode=True):         torch.ma...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_newline_regression`

Occurrences: 1

Context: ...ssertListEqual(outputs, expected_output)      def test_newline_regression(self):         """Added to prevent regressions re...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_past_key_values_format`

Occurrences: 1

Context: ...GPT has a non-standard KV cache format.")     def test_past_key_values_format(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...MQA models does not support retain_grad")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...gCodeConfig, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `tiny_starcoder_py`

Occurrences: 2

Context: ...okenizer = AutoTokenizer.from_pretrained("bigcode/tiny_starcoder_py")         model = GPTBigCodeForCausalLM.from_pret...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...uts_no_past) + 1)          output, past = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `token_type_ids`

Occurrences: 42

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `torch`

Occurrences: 23

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...esting_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...st  from parameterized import parameterized  from transformers import GPTBigCodeConfig, is_torch_available from ...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `transformers.models.gpt_bigcode.modeling_gpt_bigcode`

Occurrences: 1

Context: ...fication,         GPTBigCodeModel,     )     from transformers.models.gpt_bigcode.modeling_gpt_bigcode import GPTBigCodeAttention   class GPTBigCodeMode...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import GPTBigCodeConfig, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `type_vocab_size`

Occurrences: 8

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...limitations under the License. import math import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ializer_range=self.initializer_range,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

### `vocab_size`

Occurrences: 17

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_gpt_bigcode.py_docs.md)

