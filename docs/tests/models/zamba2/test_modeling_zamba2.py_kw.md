# Keywords: test_modeling_zamba2.py

**File**: `tests/models/zamba2/test_modeling_zamba2.py`
**Keywords extracted**: 180

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ed import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, Zamba2Config, is_torch_avail...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...eterized  from transformers import AutoTokenizer, BitsAndBytesConfig, Zamba2Config, is_torch_available from transforme...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Zamba model."""  import tempfile import unittest ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...he2, Zamba2HybridDynamicCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `Zamba2ModelIntegrationTest`

Occurrences: 1

Context: ... _ = model(**dummy_inputs)   @require_torch class Zamba2ModelIntegrationTest(unittest.TestCase):     model = None     tokenize...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `Zamba2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Zamba2ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `Zamba2ModelTester`

Occurrences: 2

Context: ...(         Zamba2HybridDynamicCache,     )   class Zamba2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...icCache,     )   class Zamba2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ...value_cache[idx].shape, attention_shape)      def _check_caches_are_equal(self, cache1: Zamba2HybridDynamicCache, cache2: Z...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `_get_input_ids_and_config`

Occurrences: 1

Context: ...ngth, encoder_key_length],             )      def _get_input_ids_and_config(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...:         config.is_decoder = True         config.add_cross_attention = False         model = Zamba2ForCausalLM(config=...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...h FA2         """         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             Zamba2Model,           ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.assertEqual(             output...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...           output_hidden_states=True,             cache_position=torch.arange(                 input_ids.shape[1],...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `chunk_size`

Occurrences: 5

Context: ... hidden_size=16,         mamba_d_state=2,         chunk_size=8,         mamba_dt_rank="auto",         num_hidd...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Zamba2Config, hidden_size=37)      @unittest.skip...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = Zamba2ModelTester(self)         self.config_tester = ConfigTester(self, config_class=Zamba2Config, h...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ... config.mamba_expand * config.hidden_size         conv_shape = (             batch_size,             intermedi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `conv_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_states[idx].shape, conv_shape)                 self.asse...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_sequence_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ls,             choice_labels,         )      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ..."].to(torch_device)                 dummy_inputs["decoder_attention_mask"] = inputs_dict["decoder_attention_mask"].to(torc...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...is_encoder_decoder:                 dummy_inputs["decoder_input_ids"] = inputs_dict["decoder_input_ids"].to(torch_dev...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...])     def test_new_cache_format(self, num_beams, do_sample):         pass      @require_torch_accelerator   ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `dummy_attention_mask`

Occurrences: 3

Context: ...nputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_dict.get("attention_mask", torch.ones_li...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `dummy_input`

Occurrences: 4

Context: ...odel.save_pretrained(tmpdirname)                  dummy_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `dummy_inputs`

Occurrences: 4

Context: ... some do not specify their main input             dummy_inputs = {model.main_input_name: inputs_dict[model.main_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ch_gpu     @require_bitsandbytes     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self)...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `flex_attention`

Occurrences: 2

Context: ...mmon()             config._attn_implementation = "flex_attention"              model = model_class(config).to(devi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...k[:, -1] = 1                  model = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...TED_LOGITS_NO_GRAD_1 = EXPECTED_LOGITS_NO_GRAD_1S.get_expectation()          torch.testing.assert_close(logits[0, -...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...a_ngroups=8,         intermediate_size=4,         hidden_act="gelu",         hidden_mamba_act="silu",         ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_mamba_act="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `hidden_mamba_act`

Occurrences: 5

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_mamba_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=16,         mamba_d_state=2,         chunk_size=8...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `input_mask`

Occurrences: 19

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...n_mamba_heads=8,         mamba_ngroups=8,         intermediate_size=4,         hidden_act="gelu",         hidden_mamb...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=True,             initializer_range=self.initiali...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...put_name].to(torch_device)}             if config.is_encoder_decoder:                 dummy_inputs["decoder_input_ids"...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... AutoTokenizer, BitsAndBytesConfig, Zamba2Config, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[idx].shape, attention_shape)                 self...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `layers_block_type`

Occurrences: 6

Context: ...       num_choices=4,         scope=None,         layers_block_type=["mamba", "hybrid"],         num_mem_blocks=1,   ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...                  dummy_input = inputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_di...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_d_conv`

Occurrences: 1

Context: ...groups * config.mamba_d_state,             config.mamba_d_conv,         )         ssm_shape = (batch_size, confi...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_d_state`

Occurrences: 7

Context: ...   vocab_size=99,         hidden_size=16,         mamba_d_state=2,         chunk_size=8,         mamba_dt_rank="a...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_dt_rank`

Occurrences: 5

Context: ...   mamba_d_state=2,         chunk_size=8,         mamba_dt_rank="auto",         num_hidden_layers=2,         num_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_expand`

Occurrences: 1

Context: ...th, head_dim)          intermediate_size = config.mamba_expand * config.hidden_size         conv_shape = (      ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_headdim`

Occurrences: 1

Context: ...shape = (batch_size, config.n_mamba_heads, config.mamba_headdim, config.mamba_d_state)          self.assertTrue(c...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `mamba_ngroups`

Occurrences: 6

Context: ...tention_heads=2,         n_mamba_heads=8,         mamba_ngroups=8,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...= self.model.generate(input_ids, do_sample=False, max_new_tokens=10)         output_sentence = self.tokenizer.deco...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...r, "key_length", encoder_seq_length)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...method     @slow     def setUpClass(cls):         model_id = "Zyphra/Zamba2-1.2B"         cls.model = Zamba2...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...m_states[idx])      def setUp(self):         self.model_tester = Zamba2ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `n_mamba_heads`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=2,         n_mamba_heads=8,         mamba_ngroups=8,         intermediate_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...         )                  for _, param in model.named_parameters():                     # upcast only layer norms ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 1), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 1), vocab_size=2) ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `next_tokens`

Occurrences: 5

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...rank="auto",         num_hidden_layers=2,         num_attention_heads=2,         n_mamba_heads=8,         mamba_ngroups...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ... (4, False)])     def test_new_cache_format(self, num_beams, do_sample):         pass      @require_torch_acc...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         layers_block_type=...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...unk_size=8,         mamba_dt_rank="auto",         num_hidden_layers=2,         num_attention_heads=2,         n_mamba...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `num_mem_blocks`

Occurrences: 5

Context: ...   layers_block_type=["mamba", "hybrid"],         num_mem_blocks=1,         use_mem_rope=True,     ):         self...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...on_mask = inputs_dict.get("attention_mask", torch.ones_like(dummy_input))                 # NOTE: Zamba2 does...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1:, random_slice_idx].d...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -1:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...  attention_mask=next_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_sentence`

Occurrences: 2

Context: ..._ids, do_sample=False, max_new_tokens=10)         output_sentence = self.tokenizer.decode(out[0, :])         self.a...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `output_sentences`

Occurrences: 3

Context: ...puts, do_sample=False, max_new_tokens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.a...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ...port tempfile import unittest  import pytest from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...ache to be initialized to return a cache!         past_key_values = Zamba2HybridDynamicCache(config, input_ids.shap...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": Z...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...amba2Config, hidden_size=37)      @unittest.skip("position_ids cannot be used to pad due to Mamba2 layers")     ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...        self.use_mem_rope = use_mem_rope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...se_mem_rope=self.use_mem_rope,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...odel."""  import tempfile import unittest  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...entation="flash_attention_2",                     quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...(     Expectations,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...("Hey how are you doing on this lovely evening?", return_tensors="pt")[             "input_ids"         ].to(torch...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  dummy_input = inputs...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `self_attentions`

Occurrences: 2

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertList...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `sequence_labels`

Occurrences: 12

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ssm_states[idx], cache2.ssm_states[idx])      def setUp(self):         self.model_tester = Zamba2ModelTes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...enizer = None      @classmethod     @slow     def setUpClass(cls):         model_id = "Zyphra/Zamba2-1.2B"    ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...           config.mamba_d_conv,         )         ssm_shape = (batch_size, config.n_mamba_heads, config.mamba...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)             else:         ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ing suite for the PyTorch Zamba model."""  import tempfile import unittest  import pytest from parameterized...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...el_past_large_inputs(*config_and_inputs)      def test_attention_outputs(self):         r"""         Overriding the test_a...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ata_parallel_forward(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...not be used to pad due to Mamba2 layers")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(reason="Z...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 2

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self):         r"""         Overriding the test_f...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...     pass      @require_torch_accelerator     def test_flex_attention_with_grads(self):         """         Overwriting as the bas...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 1

Context: ...t.skip(reason="Zamba2 has hybrid cache.")     def test_generate_continue_from_inputs_embeds(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...ould be necessary (and costly) for that")     def test_multi_gpu_data_parallel_forward(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_new_cache_format`

Occurrences: 1

Context: ...pand([(1, False), (1, True), (4, False)])     def test_new_cache_format(self, num_beams, do_sample):         pass      @r...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_simple_batched_generate_with_padding`

Occurrences: 1

Context: ...nd([(torch_device,), ("cpu",)])     @slow     def test_simple_batched_generate_with_padding(self, torch_device):         self.model.to(torch_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...nd([(torch_device,), ("cpu",)])     @slow     def test_simple_generate(self, torch_device):         self.model.to(torch_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...amba2Config, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `token_labels`

Occurrences: 13

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `torch`

Occurrences: 33

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Zamba2For...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `torch_device`

Occurrences: 21

Context: ...accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...est from parameterized import parameterized  from transformers import AutoTokenizer, BitsAndBytesConfig, Zamba2C...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `transformers.models.zamba2.modeling_zamba2`

Occurrences: 1

Context: ...assification,         Zamba2Model,     )     from transformers.models.zamba2.modeling_zamba2 import (         Zamba2HybridDynamicCache,     ) ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ytesConfig, Zamba2Config, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...e PyTorch Zamba model."""  import tempfile import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...     past_key_values=past_key_values,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `use_mamba_kernels`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             use_mamba_kernels=False,             layers_block_type=self.layers_...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `use_mem_rope`

Occurrences: 5

Context: ...ba", "hybrid"],         num_mem_blocks=1,         use_mem_rope=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[idx].shape, attention_shape)      def _check_cach...

[View in documentation](test_modeling_zamba2.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=16,         mamba_d_state...

[View in documentation](test_modeling_zamba2.py_docs.md)

