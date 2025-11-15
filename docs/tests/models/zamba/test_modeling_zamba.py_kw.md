# Keywords: test_modeling_zamba.py

**File**: `tests/models/zamba/test_modeling_zamba.py`
**Keywords extracted**: 173

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, ZambaConfig, is_torch_availa...

[View in documentation](test_modeling_zamba.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...t pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, ZambaConfig, is_torch_available from transformer...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_zamba.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_zamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_zamba.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Zamba model."""  import math import tempfile impo...

[View in documentation](test_modeling_zamba.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_zamba.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...che2, ZambaHybridDynamicCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaConfig`

Occurrences: 3

Context: ...formers import AutoTokenizer, BitsAndBytesConfig, ZambaConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaForSequenceClassification`

Occurrences: 5

Context: ...ormers import (         ZambaForCausalLM,         ZambaForSequenceClassification,         ZambaModel,     )     from transformers....

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaHybridDynamicCache`

Occurrences: 7

Context: ...mers.models.zamba.modeling_zamba import (         ZambaHybridDynamicCache,     )   class ZambaModelTester:     def __init__...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaModel`

Occurrences: 4

Context: ...,         ZambaForSequenceClassification,         ZambaModel,     )     from transformers.models.zamba.modelin...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaModelIntegrationTest`

Occurrences: 1

Context: ...mask=dummy_attention_mask)   @require_torch class ZambaModelIntegrationTest(unittest.TestCase):     model = None     tokenize...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ZambaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ZambaModelTester`

Occurrences: 2

Context: ... (         ZambaHybridDynamicCache,     )   class ZambaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...micCache,     )   class ZambaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_zamba.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ...value_cache[idx].shape, attention_shape)      def _check_caches_are_equal(self, cache1: ZambaHybridDynamicCache, cache2: Za...

[View in documentation](test_modeling_zamba.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_zamba.py_docs.md)

### `_get_input_ids_and_config`

Occurrences: 1

Context: ...ngth, encoder_key_length],             )      def _get_input_ids_and_config(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...:         config.is_decoder = True         config.add_cross_attention = True         model = ZambaForCausalLM(config=co...

[View in documentation](test_modeling_zamba.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...elf.model.to(torch_device)         self.tokenizer.add_special_tokens({"pad_token": "[PAD]"})         self.model.resize...

[View in documentation](test_modeling_zamba.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...h FA2         """         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             ZambaModel,            ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attention_head_dim`

Occurrences: 1

Context: ...ention_heads)         head_dim = getattr(config, "attention_head_dim")         attention_shape = (batch_size, num_head...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...m = getattr(config, "attention_head_dim")         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attn_layer_offset`

Occurrences: 6

Context: ..._dt_rank=32,         num_hidden_layers=5,         attn_layer_offset=1,         attn_layer_period=8,         num_atten...

[View in documentation](test_modeling_zamba.py_docs.md)

### `attn_layer_period`

Occurrences: 6

Context: ...en_layers=5,         attn_layer_offset=1,         attn_layer_period=8,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_zamba.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.assertEqual(             output...

[View in documentation](test_modeling_zamba.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_zamba.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...           output_hidden_states=True,             cache_position=torch.arange(                 input_ids.shape[1],...

[View in documentation](test_modeling_zamba.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_zamba.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ZambaConfig, hidden_size=37)      def test_config...

[View in documentation](test_modeling_zamba.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = ZambaModelTester(self)         self.config_tester = ConfigTester(self, config_class=ZambaConfig, hi...

[View in documentation](test_modeling_zamba.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ... config.mamba_expand * config.hidden_size         conv_shape = (batch_size, intermediate_size, config.mamba_d_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `conv_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_states[idx].shape, conv_shape)                 self.asse...

[View in documentation](test_modeling_zamba.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_zamba.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_zamba.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_sequence_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_zamba.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ls,             choice_labels,         )      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_zamba.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ice)         out = self.model.generate(input_ids, do_sample=False, max_new_tokens=10)         output_sentence...

[View in documentation](test_modeling_zamba.py_docs.md)

### `dummy_attention_mask`

Occurrences: 3

Context: ...nputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_dict.get("attention_mask", torch.ones_li...

[View in documentation](test_modeling_zamba.py_docs.md)

### `dummy_input`

Occurrences: 4

Context: ...odel.save_pretrained(tmpdirname)                  dummy_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_zamba.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_zamba.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...ester, "key_length", encoder_seq_length)          expected_num_attentions = (             math.ceil(                 (self....

[View in documentation](test_modeling_zamba.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ch_gpu     @require_bitsandbytes     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self)...

[View in documentation](test_modeling_zamba.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...k[:, -1] = 1                  model = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_zamba.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ba_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_mamba_act="silu",         ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_mamba_act="silu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `hidden_mamba_act`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_mamba_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=64,         mamba_dt_rank=32,         num_hidden_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_zamba.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_zamba.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `input_mask`

Occurrences: 19

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `inputs_dict`

Occurrences: 14

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_zamba.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...y_value_heads=4,         n_mamba_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_mam...

[View in documentation](test_modeling_zamba.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=True,             initializer_range=self.initiali...

[View in documentation](test_modeling_zamba.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t AutoTokenizer, BitsAndBytesConfig, ZambaConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_zamba.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[idx].shape, attention_shape)                 self...

[View in documentation](test_modeling_zamba.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          expected_num_atten...

[View in documentation](test_modeling_zamba.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_zamba.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...ange(len(past_key_values)):             if config.layers_block_type[idx] == "mamba":                 self.assertEqual...

[View in documentation](test_modeling_zamba.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...                  dummy_input = inputs_dict[model.main_input_name]                 dummy_attention_mask = inputs_di...

[View in documentation](test_modeling_zamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 1

Context: ...nv_shape = (batch_size, intermediate_size, config.mamba_d_conv)         ssm_shape = (batch_size, config.n_mamba_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `mamba_d_state`

Occurrences: 1

Context: ...intermediate_size // config.n_mamba_heads, config.mamba_d_state)          self.assertTrue(config.num_hidden_layer...

[View in documentation](test_modeling_zamba.py_docs.md)

### `mamba_dt_rank`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=64,         mamba_dt_rank=32,         num_hidden_layers=5,         attn_lay...

[View in documentation](test_modeling_zamba.py_docs.md)

### `mamba_expand`

Occurrences: 1

Context: ...th, head_dim)          intermediate_size = config.mamba_expand * config.hidden_size         conv_shape = (batch_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `math`

Occurrences: 2

Context: ...ing suite for the PyTorch Zamba model."""  import math import tempfile import unittest  import pytest  f...

[View in documentation](test_modeling_zamba.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...= self.model.generate(input_ids, do_sample=False, max_new_tokens=10)         output_sentence = self.tokenizer.deco...

[View in documentation](test_modeling_zamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_zamba.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...         )             + 1         )          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_zamba.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...method     @slow     def setUpClass(cls):         model_id = "Zyphra/Zamba-7B-v1"         cls.model = ZambaF...

[View in documentation](test_modeling_zamba.py_docs.md)

### `model_tester`

Occurrences: 20

Context: ...m_states[idx])      def setUp(self):         self.model_tester = ZambaModelTester(self)         self.config_test...

[View in documentation](test_modeling_zamba.py_docs.md)

### `modeling_zamba`

Occurrences: 1

Context: ...baModel,     )     from transformers.models.zamba.modeling_zamba import (         ZambaHybridDynamicCache,     )  ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `n_mamba_heads`

Occurrences: 7

Context: ...n_heads=4,         num_key_value_heads=4,         n_mamba_heads=2,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_zamba.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...         )                  for _, param in model.named_parameters():                     # upcast only layer norms ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_zamba.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `next_tokens`

Occurrences: 5

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_zamba.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...er_offset=1,         attn_layer_period=8,         num_attention_heads=4,         num_key_value_heads=4,         n_mamba...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...hidden_size=64,         mamba_dt_rank=32,         num_hidden_layers=5,         attn_layer_offset=1,         attn_laye...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ..._period=8,         num_attention_heads=4,         num_key_value_heads=4,         n_mamba_heads=2,         intermediate_...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...on_mask = inputs_dict.get("attention_mask", torch.ones_like(dummy_input))                 # NOTE: Zamba does ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...  attention_mask=next_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_sentence`

Occurrences: 2

Context: ..._ids, do_sample=False, max_new_tokens=10)         output_sentence = self.tokenizer.decode(out[0, :])         self.a...

[View in documentation](test_modeling_zamba.py_docs.md)

### `output_sentences`

Occurrences: 3

Context: ...puts, do_sample=False, max_new_tokens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.a...

[View in documentation](test_modeling_zamba.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...vice)         self.tokenizer.add_special_tokens({"pad_token": "[PAD]"})         self.model.resize_token_embed...

[View in documentation](test_modeling_zamba.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...ache to be initialized to return a cache!         past_key_values = ZambaHybridDynamicCache(config, input_ids.shape...

[View in documentation](test_modeling_zamba.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": Z...

[View in documentation](test_modeling_zamba.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_zamba.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_zamba.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...      use_mamba_kernels=False,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...port math import tempfile import unittest  import pytest  from transformers import AutoTokenizer, BitsAndB...

[View in documentation](test_modeling_zamba.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...entation="flash_attention_2",                     quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_zamba.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_zamba.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_zamba.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...ting_utils import (     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_zamba.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_zamba.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_zamba.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...tokens({"pad_token": "[PAD]"})         self.model.resize_token_embeddings(len(self.tokenizer))          inputs = self.token...

[View in documentation](test_modeling_zamba.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_zamba.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...("Hey how are you doing on this lovely evening?", return_tensors="pt")[             "input_ids"         ].to(torch...

[View in documentation](test_modeling_zamba.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_zamba.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  dummy_input = inputs...

[View in documentation](test_modeling_zamba.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_zamba.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_zamba.py_docs.md)

### `sequence_labels`

Occurrences: 12

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_zamba.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ssm_states[idx], cache2.ssm_states[idx])      def setUp(self):         self.model_tester = ZambaModelTest...

[View in documentation](test_modeling_zamba.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...enizer = None      @classmethod     @slow     def setUpClass(cls):         model_id = "Zyphra/Zamba-7B-v1"    ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ..., intermediate_size, config.mamba_d_conv)         ssm_shape = (batch_size, config.n_mamba_heads, intermediate...

[View in documentation](test_modeling_zamba.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)             else:         ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...r the PyTorch Zamba model."""  import math import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...el_past_large_inputs(*config_and_inputs)      def test_attention_outputs(self):         r"""         Overriding the test_a...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...onfig_class=ZambaConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 2

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_fp32_ln(self):         r"""         Overriding the test_f...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_simple_batched_generate_with_padding`

Occurrences: 1

Context: ...NO_GRAD, rtol=1e-3, atol=1e-3)      @slow     def test_simple_batched_generate_with_padding(self):         self.model.to(torch_device)       ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...izer.from_pretrained(model_id)      @slow     def test_simple_generate(self):         self.model.to(torch_device)       ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_zamba.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ZambaConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_zamba.py_docs.md)

### `token_labels`

Occurrences: 13

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_zamba.py_docs.md)

### `torch`

Occurrences: 29

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         ZambaForC...

[View in documentation](test_modeling_zamba.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_zamba.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ort tempfile import unittest  import pytest  from transformers import AutoTokenizer, BitsAndBytesConfig, ZambaCo...

[View in documentation](test_modeling_zamba.py_docs.md)

### `transformers.models.zamba.modeling_zamba`

Occurrences: 1

Context: ...lassification,         ZambaModel,     )     from transformers.models.zamba.modeling_zamba import (         ZambaHybridDynamicCache,     )  ...

[View in documentation](test_modeling_zamba.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...BytesConfig, ZambaConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_zamba.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_zamba.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_zamba.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...mba model."""  import math import tempfile import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_zamba.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...     past_key_values=past_key_values,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_zamba.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_zamba.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_zamba.py_docs.md)

### `use_mamba_kernels`

Occurrences: 2

Context: ...ializer_range=self.initializer_range,             use_mamba_kernels=False,         )      def prepare_config_and_inpu...

[View in documentation](test_modeling_zamba.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[idx].shape, attention_shape)      def _check_cach...

[View in documentation](test_modeling_zamba.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=64,         mamba_dt_rank...

[View in documentation](test_modeling_zamba.py_docs.md)

