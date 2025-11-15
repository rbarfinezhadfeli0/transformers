# Keywords: test_modeling_bamba.py

**File**: `tests/models/bamba/test_modeling_bamba.py`
**Keywords extracted**: 197

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ytest import mark  from transformers import (     AutoTokenizer,     BambaConfig,     DataCollatorWithFlattening,...

[View in documentation](test_modeling_bamba.py_docs.md)

### `BambaConfig`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     BambaConfig,     DataCollatorWithFlattening,     is_torch_ava...

[View in documentation](test_modeling_bamba.py_docs.md)

### `BambaModel`

Occurrences: 4

Context: ...ormers import (         BambaForCausalLM,         BambaModel,     )     from transformers.models.bamba.modelin...

[View in documentation](test_modeling_bamba.py_docs.md)

### `BambaModelIntegrationTest`

Occurrences: 1

Context: ...w @require_torch @require_torch_accelerator class BambaModelIntegrationTest(unittest.TestCase):     model = None     tokenize...

[View in documentation](test_modeling_bamba.py_docs.md)

### `BambaModelTest`

Occurrences: 1

Context: ...no_past_slice, atol=1e-3))   @require_torch class BambaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bamba.py_docs.md)

### `BambaModelTester`

Occurrences: 2

Context: ...a import HybridMambaAttentionDynamicCache   class BambaModelTester:     config_class = BambaConfig     if is_torch_a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bamba.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ... import (     AutoTokenizer,     BambaConfig,     DataCollatorWithFlattening,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_bamba.py_docs.md)

### `DeviceProperties`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     DeviceProperties,     Expectations,     get_device_properties,    ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...dditionally specifying position_ids, seq_idx, and FlashAttentionKwargs for padding-free training."     )     def test_fl...

[View in documentation](test_modeling_bamba.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bamba.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 7

Context: ...m transformers.models.bamba.modeling_bamba import HybridMambaAttentionDynamicCache   class BambaModelTester:     config_class = Bamb...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_bamba.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._attn_test     @slow     @unittest.skip(         "NotImplementedError: seq_idx support requires fast path support. Plea...

[View in documentation](test_modeling_bamba.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Bamba model."""  import inspect import tempfile i...

[View in documentation](test_modeling_bamba.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...support position_ids")              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_bamba.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     model_tester_class = BambaModelTester     a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...            if len(d) == 0:                 raise ValueError("num_hidden_layers is prime, cannot automatically...

[View in documentation](test_modeling_bamba.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  for_causal_lm_class = BambaForCausalLM      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bamba.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ...value_cache[idx].shape, attention_shape)      def _check_caches_are_equal(         self, cache1: HybridMambaAttentionDynami...

[View in documentation](test_modeling_bamba.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_bamba.py_docs.md)

### `_update_layer_configs`

Occurrences: 2

Context: ... self.seq_length], self.num_labels)          self._update_layer_configs()         config = self.get_config()          ret...

[View in documentation](test_modeling_bamba.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...      # config.is_decoder = True         # config.add_cross_attention = True         model = self.for_causal_lm_class(c...

[View in documentation](test_modeling_bamba.py_docs.md)

### `added_hidden_states`

Occurrences: 2

Context: ...for_class(inputs_dict, model_class))              added_hidden_states = 1             self.assertEqual(out_len + added_...

[View in documentation](test_modeling_bamba.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ..._new_tokens = 30          for model_class in self.all_generative_model_classes:             if not model_class._supports_flash_a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...e):     model_tester_class = BambaModelTester     all_model_classes = (BambaModel, BambaForCausalLM) if is_torch_avai...

[View in documentation](test_modeling_bamba.py_docs.md)

### `assert_close`

Occurrences: 10

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...diate_size=64,         hidden_act="silu",         attention_dropout=0.0,         attn_layer_indices=None,         att...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ...s         inputs_dict = {"input_ids": input_ids, "attention_mask": input_mask}         return config, inputs_dict ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attn_layer_indices`

Occurrences: 9

Context: ...ct="silu",         attention_dropout=0.0,         attn_layer_indices=None,         attn_rotary_emb=8,         max_posi...

[View in documentation](test_modeling_bamba.py_docs.md)

### `attn_rotary_emb`

Occurrences: 5

Context: ...out=0.0,         attn_layer_indices=None,         attn_rotary_emb=8,         max_position_embeddings=512,         t...

[View in documentation](test_modeling_bamba.py_docs.md)

### `batch_accelerator`

Occurrences: 2

Context: ...  batch = data_collator(features)                 batch_accelerator = {k: t.to(torch_device) if torch.is_tensor(t) el...

[View in documentation](test_modeling_bamba.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.assertEqual(output_sentences[0]...

[View in documentation](test_modeling_bamba.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bamba.py_docs.md)

### `begin_of_text`

Occurrences: 9

Context: ...ns(             {                 ("cuda", 8): "<|begin_of_text|>Hey how are you doing on this lovely evening? I ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...           output_hidden_states=True,             cache_position=torch.arange(                 input_ids.shape[1],...

[View in documentation](test_modeling_bamba.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_bamba.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...tentionDynamicCache   class BambaModelTester:     config_class = BambaConfig     if is_torch_available():       ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ster = self.model_tester_class(self)         self.config_tester = ConfigTester(self, config_class=self.model_test...

[View in documentation](test_modeling_bamba.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...h_size, num_heads, seq_length, head_dim)          conv_shape = (             batch_size,             config.ma...

[View in documentation](test_modeling_bamba.py_docs.md)

### `conv_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_states[idx].shape, conv_shape)                 self.asse...

[View in documentation](test_modeling_bamba.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_bamba.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_bamba.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...nk_size,             **kwargs,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_bamba.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ...osition_ids + fa_kwargs + seq_idx                 data_collator = DataCollatorWithFlattening(                    ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `device_properties`

Occurrences: 6

Context: ...ardware we get different logits / generations     device_properties: DeviceProperties = (None, None, None)      @clas...

[View in documentation](test_modeling_bamba.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ice)         out = self.model.generate(input_ids, do_sample=False, max_new_tokens=10)         output_sentence...

[View in documentation](test_modeling_bamba.py_docs.md)

### `dummy_attention_mask`

Occurrences: 3

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 i...

[View in documentation](test_modeling_bamba.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...in padding in their attention mask")              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_bamba.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_bamba.py_docs.md)

### `expected_num_attentions`

Occurrences: 4

Context: ...ester, "key_length", encoder_seq_length)          expected_num_attentions = self.model_tester.num_hidden_layers - len(self....

[View in documentation](test_modeling_bamba.py_docs.md)

### `fa_kwargs`

Occurrences: 1

Context: ...          ]                  # add position_ids + fa_kwargs + seq_idx                 data_collator = DataCol...

[View in documentation](test_modeling_bamba.py_docs.md)

### `first_nonneg_idx`

Occurrences: 2

Context: ... to match the padding-free batch.                 first_nonneg_idx = (labels >= 0).int().argmax(dim=1)              ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     @unittest.skip(         "NotImpleme...

[View in documentation](test_modeling_bamba.py_docs.md)

### `for_causal_lm_class`

Occurrences: 3

Context: ...lable():         model_class = BambaModel         for_causal_lm_class = BambaForCausalLM      def __init__(         sel...

[View in documentation](test_modeling_bamba.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...        model = (                     model_class.from_pretrained(                         tmpdirname,             ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...elf._update_layer_configs()         config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...ort (     DeviceProperties,     Expectations,     get_device_properties,     require_deterministic_for_xpu,     require_f...

[View in documentation](test_modeling_bamba.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...decode(out[0, :])         expected = expectations.get_expectation()         self.assertEqual(output_sentence, expec...

[View in documentation](test_modeling_bamba.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...nput_ids"][~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                 # Ensure inputs_di...

[View in documentation](test_modeling_bamba.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ..._seq_idx_and_fa_kwargs(self):         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_bamba.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...icCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_bamba.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ue_heads=2,         intermediate_size=64,         hidden_act="silu",         attention_dropout=0.0,         at...

[View in documentation](test_modeling_bamba.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bamba.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bamba.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...beddings=512,         type_vocab_size=16,         initializer_range=0.02,         num_labels=3,         pad_token_id=...

[View in documentation](test_modeling_bamba.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_bamba.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ing suite for the PyTorch Bamba model."""  import inspect import tempfile import unittest  import pytest fr...

[View in documentation](test_modeling_bamba.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...n_heads=4,         num_key_value_heads=2,         intermediate_size=64,         hidden_act="silu",         attention_...

[View in documentation](test_modeling_bamba.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...sk,         token_labels,     ):         # config.is_decoder = True         # config.add_cross_attention = Tru...

[View in documentation](test_modeling_bamba.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...tch_accelerator = {k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()}             ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ... BambaConfig,     DataCollatorWithFlattening,     is_torch_available, ) from transformers.testing_utils import (     D...

[View in documentation](test_modeling_bamba.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_bamba.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[idx].shape, attention_shape)                 self...

[View in documentation](test_modeling_bamba.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          expected_num_atten...

[View in documentation](test_modeling_bamba.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_bamba.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...ange(len(past_key_values)):             if config.layers_block_type[idx] == "mamba":                 self.assertEqual...

[View in documentation](test_modeling_bamba.py_docs.md)

### `logits_padded`

Occurrences: 3

Context: ...ree = model(**batch_accelerator)                  logits_padded = res_padded.logits[inputs_dict["attention_mask"]...

[View in documentation](test_modeling_bamba.py_docs.md)

### `logits_padfree`

Occurrences: 3

Context: ...ts_dict["attention_mask"].bool()]                 logits_padfree = res_padfree.logits[0]                  torch.te...

[View in documentation](test_modeling_bamba.py_docs.md)

### `logits_to_keep`

Occurrences: 1

Context: ...         logits = self.model(input_ids=input_ids, logits_to_keep=40).logits              EXPECTED_LOGITS_NO_GRAD =...

[View in documentation](test_modeling_bamba.py_docs.md)

### `loss_padded`

Occurrences: 2

Context: ...its_padfree, rtol=tol, atol=tol)                  loss_padded = res_padded.loss                 loss_padfree = ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `loss_padfree`

Occurrences: 2

Context: ...    loss_padded = res_padded.loss                 loss_padfree = res_padfree.loss                 torch.testing....

[View in documentation](test_modeling_bamba.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]             if dummy_input.dtype in [torch.float...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_chunk_size`

Occurrences: 5

Context: ...  mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 6

Context: ...mba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_si...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_d_head`

Occurrences: 1

Context: ...shape = (batch_size, config.mamba_n_heads, config.mamba_d_head, config.mamba_d_state)          self.assertTrue(c...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_d_state`

Occurrences: 7

Context: ...mba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_expand`

Occurrences: 6

Context: ...mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,         scope=Non...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_n_groups`

Occurrences: 6

Context: ...    num_labels=3,         pad_token_id=0,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_stat...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_n_heads`

Occurrences: 6

Context: ...pad_token_id=0,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_con...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mamba_ssm`

Occurrences: 1

Context: ...upport requires fast path support. Please install mamba_ssm and causal_conv1d"     )     def test_flash_atten...

[View in documentation](test_modeling_bamba.py_docs.md)

### `mark`

Occurrences: 3

Context: ...import unittest  import pytest from pytest import mark  from transformers import (     AutoTokenizer,   ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...chitecture does not support attentions")          max_new_tokens = 30          for model_class in self.all_generat...

[View in documentation](test_modeling_bamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ..._indices=None,         attn_rotary_emb=8,         max_position_embeddings=512,         type_vocab_size=16,         initiali...

[View in documentation](test_modeling_bamba.py_docs.md)

### `model_class`

Occurrences: 15

Context: ... BambaConfig     if is_torch_available():         model_class = BambaModel         for_causal_lm_class = BambaF...

[View in documentation](test_modeling_bamba.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...    @classmethod     def setUpClass(cls):         model_id = "ibm-fms/Bamba-9B"         cls.model = BambaFor...

[View in documentation](test_modeling_bamba.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def _check_past_key_values...

[View in documentation](test_modeling_bamba.py_docs.md)

### `model_tester`

Occurrences: 20

Context: ...m_states[idx])      def setUp(self):         self.model_tester = self.model_tester_class(self)         self.conf...

[View in documentation](test_modeling_bamba.py_docs.md)

### `model_tester_class`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     model_tester_class = BambaModelTester     all_model_classes = (Bamba...

[View in documentation](test_modeling_bamba.py_docs.md)

### `modeling_bamba`

Occurrences: 1

Context: ...baModel,     )     from transformers.models.bamba.modeling_bamba import HybridMambaAttentionDynamicCache   class B...

[View in documentation](test_modeling_bamba.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bamba.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `next_tokens`

Occurrences: 5

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bamba.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         num_key...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         num_key_value_heads=2,         intermediate_size=64,         hidden_a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ..._size=16,         initializer_range=0.02,         num_labels=3,         pad_token_id=0,         mamba_n_groups...

[View in documentation](test_modeling_bamba.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_label...

[View in documentation](test_modeling_bamba.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...  attention_mask=next_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_sentence`

Occurrences: 2

Context: ..._ids, do_sample=False, max_new_tokens=10)         output_sentence = self.tokenizer.decode(out[0, :])         expect...

[View in documentation](test_modeling_bamba.py_docs.md)

### `output_sentences`

Occurrences: 3

Context: ...puts, do_sample=False, max_new_tokens=10)         output_sentences = self.tokenizer.batch_decode(out)         self.a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...ializer_range=0.02,         num_labels=3,         pad_token_id=0,         mamba_n_groups=1,         mamba_n_head...

[View in documentation](test_modeling_bamba.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...s.model.config.pad_token_id         cls.tokenizer.padding_side = "left"          cls.device_properties = get_dev...

[View in documentation](test_modeling_bamba.py_docs.md)

### `past_key_values`

Occurrences: 15

Context: ...ache to be initialized to return a cache!         past_key_values = HybridMambaAttentionDynamicCache(             c...

[View in documentation](test_modeling_bamba.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...aForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_bamba.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...(         "Bamba requires additionally specifying position_ids, seq_idx, and FlashAttentionKwargs for padding-fr...

[View in documentation](test_modeling_bamba.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...self.mamba_chunk_size = mamba_chunk_size      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bamba.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...fig, input_ids, input_mask, token_labels      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_bamba.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...t inspect import tempfile import unittest  import pytest from pytest import mark  from transformers import...

[View in documentation](test_modeling_bamba.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bamba.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 2

Context: ...     Expectations,     get_device_properties,     require_deterministic_for_xpu,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_bamba.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...roperties,     require_deterministic_for_xpu,     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_bamba.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eterministic_for_xpu,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_bamba.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...u,     require_flash_attn,     require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_bamba.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_bamba.py_docs.md)

### `res_padded`

Occurrences: 3

Context: ...lse t for k, t in batch.items()}                  res_padded = model(**inputs_dict)                 res_padfre...

[View in documentation](test_modeling_bamba.py_docs.md)

### `res_padfree`

Occurrences: 3

Context: ...res_padded = model(**inputs_dict)                 res_padfree = model(**batch_accelerator)                  log...

[View in documentation](test_modeling_bamba.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          seq_len = getattr(self.model_test...

[View in documentation](test_modeling_bamba.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...        return_tensors="pt", return_seq_idx=True, return_flash_attn_kwargs=True                 )                 batch = da...

[View in documentation](test_modeling_bamba.py_docs.md)

### `return_seq_idx`

Occurrences: 1

Context: ...ttening(                     return_tensors="pt", return_seq_idx=True, return_flash_attn_kwargs=True              ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...= DataCollatorWithFlattening(                     return_tensors="pt", return_seq_idx=True, return_flash_attn_kwar...

[View in documentation](test_modeling_bamba.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bamba.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # ensure left paddin...

[View in documentation](test_modeling_bamba.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_bamba.py_docs.md)

### `seq_idx`

Occurrences: 4

Context: ...ba requires additionally specifying position_ids, seq_idx, and FlashAttentionKwargs for padding-free traini...

[View in documentation](test_modeling_bamba.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_bamba.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ssm_states[idx], cache2.ssm_states[idx])      def setUp(self):         self.model_tester = self.model_tes...

[View in documentation](test_modeling_bamba.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...es = (None, None, None)      @classmethod     def setUpClass(cls):         model_id = "ibm-fms/Bamba-9B"      ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...           config.mamba_d_conv,         )         ssm_shape = (batch_size, config.mamba_n_heads, config.mamba...

[View in documentation](test_modeling_bamba.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)             else:         ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...he PyTorch Bamba model."""  import inspect import tempfile import unittest  import pytest from pytest import...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_attention_outputs`

Occurrences: 2

Context: ...el_past_large_inputs(*config_and_inputs)      def test_attention_outputs(self):         r"""         Overriding the test_a...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...ngth, encoder_key_length],             )      def test_batching_equivalence(self):         # need to disable the tril input m...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...del_tester.config_class, hidden_size=64)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ..._check_for_causal_lm(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...nKwargs for padding-free training."     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...nKwargs for padding-free training."     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @require_flash_attn     ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_seq_idx_and_fa_kwargs`

Occurrences: 1

Context: ...nstall mamba_ssm and causal_conv1d"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_seq_idx_and_fa_kwargs(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...ut_mask = orig      @pytest.mark.generate     def test_left_padding_compatibility(self):         # TODO: document why a random atte...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_simple_batched_generate_with_padding`

Occurrences: 1

Context: ...ol=1)      @require_deterministic_for_xpu     def test_simple_batched_generate_with_padding(self):         # Key 9 for MI300, Key 8 for A100/...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_simple_generate`

Occurrences: 1

Context: ...ice_properties = get_device_properties()      def test_simple_generate(self):         # fmt: off         expectations = ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bamba.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ning,     is_torch_available, ) from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...h.ones_like(input_ids).to(torch_device))          token_labels = None         if self.use_labels:             to...

[View in documentation](test_modeling_bamba.py_docs.md)

### `torch`

Occurrences: 37

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BambaForC...

[View in documentation](test_modeling_bamba.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...accelerator,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bamba.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...test  import pytest from pytest import mark  from transformers import (     AutoTokenizer,     BambaConfig,     ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `transformers.models.bamba.modeling_bamba`

Occurrences: 1

Context: ...baForCausalLM,         BambaModel,     )     from transformers.models.bamba.modeling_bamba import HybridMambaAttentionDynamicCache   class B...

[View in documentation](test_modeling_bamba.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...torWithFlattening,     is_torch_available, ) from transformers.testing_utils import (     DeviceProperties,     Expectations, ...

[View in documentation](test_modeling_bamba.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...b=8,         max_position_embeddings=512,         type_vocab_size=16,         initializer_range=0.02,         num_l...

[View in documentation](test_modeling_bamba.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... model."""  import inspect import tempfile import unittest  import pytest from pytest import mark  from tran...

[View in documentation](test_modeling_bamba.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ...his test to fail, but a full mask doesn't         unpadded_custom_inputs = {"attention_mask": None}         super().test_l...

[View in documentation](test_modeling_bamba.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...     past_key_values=past_key_values,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_bamba.py_docs.md)

### `use_input_mask`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_bamba.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_bamba.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[idx].shape, attention_shape)      def _check_cach...

[View in documentation](test_modeling_bamba.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_bamba.py_docs.md)

