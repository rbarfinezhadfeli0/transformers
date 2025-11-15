# Keywords: test_modeling_falcon_mamba.py

**File**: `tests/models/falcon_mamba/test_modeling_falcon_mamba.py`
**Keywords extracted**: 182

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 6

Context: ...afe_repr  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, FalconMambaCo...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, FalconMambaConfig, is_torch_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, FalconMambaConfig, is_torch_available from trans...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMamba`

Occurrences: 2

Context: ...s.tests.models.mamba.MambaModelTester with Mamba->FalconMamba,mamba->falcon_mamba class FalconMambaModelTester:...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaCache`

Occurrences: 4

Context: ....models.falcon_mamba.modeling_falcon_mamba import FalconMambaCache   # Copied from transformers.tests.models.mamba.M...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaConfig`

Occurrences: 3

Context: ...elForCausalLM, AutoTokenizer, BitsAndBytesConfig, FalconMambaConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaForCausalLM`

Occurrences: 5

Context: ...):     import torch      from transformers import FalconMambaForCausalLM, FalconMambaModel     from transformers.models.fa...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaIntegrationTests`

Occurrences: 1

Context: ...uire_torch @require_torch_accelerator @slow class FalconMambaIntegrationTests(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaModel`

Occurrences: 7

Context: ... from transformers import FalconMambaForCausalLM, FalconMambaModel     from transformers.models.falcon_mamba.modelin...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaModelTest`

Occurrences: 1

Context: ...->falcon_mamba,FalconMambaCache->MambaCache class FalconMambaModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `FalconMambaModelTester`

Occurrences: 2

Context: ...with Mamba->FalconMamba,mamba->falcon_mamba class FalconMambaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `MambaCache`

Occurrences: 1

Context: ...mba->Falcon,mamba->falcon_mamba,FalconMambaCache->MambaCache class FalconMambaModelTest(ModelTesterMixin, Gene...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `MambaModelTest`

Occurrences: 1

Context: ...rch # Copied from transformers.tests.models.mamba.MambaModelTest with Mamba->Falcon,mamba->falcon_mamba,FalconMamb...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `MambaModelTester`

Occurrences: 1

Context: ...e   # Copied from transformers.tests.models.mamba.MambaModelTester with Mamba->FalconMamba,mamba->falcon_mamba class...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      # On T4, get `NotImplementedError: Cannot copy out of meta tensor; no data!`     @r...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FalconMambaModel, Falc...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ot isinstance(container, list):             raise TypeError("container should be a list or tuple")         el...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...      elif len(container) != 2:             raise ValueError("container should have 2 elements")          expe...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...alcon_mamba class FalconMambaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...en_size", "num_hidden_layers"]         )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...rmediate_size=self.intermediate_size,             activation_function=self.hidden_act,             n_positions=self.max...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (FalconMambaModel, FalconMambaForCausalLM) if i...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `assertInterval`

Occurrences: 1

Context: ...values.ssm_states[idx].shape, ssm_shape)      def assertInterval(self, member, container, msg=None):         r""" ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...     self.assertEqual(             self.tokenizer.batch_decode(out, skip_special_tokens=False)[0],             E...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...m_choices         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `cache_params`

Occurrences: 3

Context: ...[:, -1:],             use_cache=True,             cache_params=outputs.cache_params,             cache_position=...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...[:, :-1],             use_cache=True,             cache_position=torch.arange(0, config.conv_kernel, device=input_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `check_equivalence`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `choice_labels`

Occurrences: 6

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ... self, config_class=FalconMambaConfig, n_embd=37, common_properties=["hidden_size", "num_hidden_layers"]         )   ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...)      def test_falcon_mamba_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...f.config_tester = ConfigTester(             self, config_class=FalconMambaConfig, n_embd=37, common_properties=[...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ester = FalconMambaModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Fa...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `conv_kernel`

Occurrences: 5

Context: ...            cache_position=torch.arange(0, config.conv_kernel, device=input_ids.device),         )         outp...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...tance(past_key_values, FalconMambaCache)          conv_shape = (batch_size, config.intermediate_size, config.c...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `conv_states`

Occurrences: 5

Context: ...rue(config.num_hidden_layers, len(past_key_values.conv_states))          for idx in range(len(past_key_values.c...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `create_and_check_causal_lm`

Occurrences: 2

Context: ...n_states), config.num_hidden_layers + 1)      def create_and_check_causal_lm(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `create_and_check_falcon_mamba_cached_slow_forward_and_backwards`

Occurrences: 2

Context: ...decoding more than 1 token neither do we      def create_and_check_falcon_mamba_cached_slow_forward_and_backwards(         self, config, input_ids, *args, gradient...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `create_and_check_falcon_mamba_lm_head_forward_and_backwards`

Occurrences: 2

Context: ...lf.hidden_size))         loss.backward()      def create_and_check_falcon_mamba_lm_head_forward_and_backwards(         self, config, input_ids, *args, gradient...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `create_and_check_falcon_mamba_model`

Occurrences: 2

Context: ...ls,             choice_labels,         )      def create_and_check_falcon_mamba_model(self, config, input_ids, *args):         config.o...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `create_and_check_state_equivalency`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_state_equivalency(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...om_pretrained(self.model_id, dtype=torch.float16, device_map="auto")          inputs = self.tokenizer(self.tex...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `dict_inputs`

Occurrences: 10

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `dict_object`

Occurrences: 9

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...out = model.generate(**inputs, max_new_tokens=20, do_sample=False)          EXPECTED_OUTPUTS = Expectations( ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `expected_max`

Occurrences: 2

Context: ...r should have 2 elements")          expected_min, expected_max = container          is_inside_interval = (min_va...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `expected_min`

Occurrences: 2

Context: ...rror("container should have 2 elements")          expected_min, expected_max = container          is_inside_inte...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `falcon_mamba`

Occurrences: 3

Context: ...LM, FalconMambaModel     from transformers.models.falcon_mamba.modeling_falcon_mamba import FalconMambaCache   #...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...retrained(self):         model = FalconMambaModel.from_pretrained("tiiuae/falcon-mamba-7b", dtype=torch.float16)   ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...xt = "Hello today"          cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...: skip         EXPECTED_OUTPUT = EXPECTED_OUTPUTS.get_expectation()          self.assertEqual(             self.tok...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...orch.no_grad():             inputs_embeds = model.get_input_embeddings()(inputs.pop("input_ids"))          inputs["input...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...ings=self.tie_word_embeddings,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 10

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          # create cache         cache = model(i...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...aForCausalLM) if is_torch_available() else ()     has_attentions = False  # FalconMamba does not support attention...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...n_layers=2,         intermediate_size=32,         hidden_act="silu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...diate_size=32,         hidden_act="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermed...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...size))         self.parent.assertEqual(len(result.hidden_states), config.num_hidden_layers + 1)      def create_a...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `inputs_dict`

Occurrences: 11

Context: ...     ) = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...PUT)          # We test the same generations with inputs_embeds         with torch.no_grad():             inputs_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...den_size=32,         num_hidden_layers=2,         intermediate_size=32,         hidden_act="silu",         hidden_dro...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `is_inside_interval`

Occurrences: 2

Context: ...  expected_min, expected_max = container          is_inside_interval = (min_value >= expected_min) and (max_value <= e...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...Tokenizer, BitsAndBytesConfig, FalconMambaConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `lm_logits`

Occurrences: 3

Context: ...tch_decode(logits)          model.train()         lm_logits = model(**inputs).logits         next_token = tor...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...ch_device)         out = model.generate(**inputs, max_new_tokens=20, do_sample=False)          EXPECTED_OUTPUTS = ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...="silu",         hidden_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `max_value`

Occurrences: 3

Context: ... if isinstance(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().it...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `min_value`

Occurrences: 3

Context: ...nce(member, torch.Tensor):             max_value, min_value = member.max().item(), member.min().item()       ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...ive_check(tuple_output, dict_output)          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...test.TestCase):     def setUp(self):         self.model_id = "tiiuae/falcon-mamba-7b"         self.tokenizer...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ... else {}     )      def setUp(self):         self.model_tester = FalconMambaModelTester(self)         self.confi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `modeling_falcon_mamba`

Occurrences: 1

Context: ...baModel     from transformers.models.falcon_mamba.modeling_falcon_mamba import FalconMambaCache   # Copied from transform...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...            self, config_class=FalconMambaConfig, n_embd=37, common_properties=["hidden_size", "num_hidden...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ... activation_function=self.hidden_act,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `next_token`

Occurrences: 2

Context: ...       lm_logits = model(**inputs).logits         next_token = torch.argmax(lm_logits, dim=-1)          out_tr...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ts, additional_kwargs={}):             with torch.no_grad():                 tuple_output = model(**tuple_i...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...uence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,         tie_word_embedding...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         intermediate_size=32,         hidden_a...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...e=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `out_no_training`

Occurrences: 2

Context: ...h.argmax(model(**inputs).logits, dim=-1)          out_no_training = tokenizer.batch_decode(logits)          model.t...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `out_training`

Occurrences: 2

Context: ..._token = torch.argmax(lm_logits, dim=-1)          out_training = tokenizer.batch_decode(next_token)          # J...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...l(self, config, input_ids, *args):         config.output_hidden_states = True         model = FalconMambaModel(config=co...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `output_one`

Occurrences: 2

Context: ...rnel, device=input_ids.device),         )         output_one = outputs.last_hidden_state          # Using the ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `output_two`

Occurrences: 2

Context: ... + 1, device=input_ids.device),         )         output_two = outputs.last_hidden_state          self.parent....

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `output_whole`

Occurrences: 2

Context: ...val()          outputs = model(input_ids)         output_whole = outputs.last_hidden_state          outputs = mo...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1         self.tie_word_embeddings...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ort attentions     test_missing_keys = False      pipeline_model_mapping = (         {"feature-extraction": FalconMambaMod...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...ie_word_embeddings = tie_word_embeddings      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         (             config,             ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 1

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...ttest from unittest.util import safe_repr  import pytest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...bytes     def test_generation_4bit(self):         quantization_config = BitsAndBytesConfig(load_in_4bit=True)         m...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `recursive_check`

Occurrences: 6

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 4

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_deterministic_for_xpu,     require_t...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 2

Context: ...tions,     cleanup,     require_bitsandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ire_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...lerator,     require_torch_large_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...             tuple_output = model(**tuple_inputs, return_dict=False, **additional_kwargs)                 dict_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)             dict_inputs = self._prepare_for...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...uto")          inputs = self.tokenizer(self.text, return_tensors="pt").to(torch_device)         out = model.genera...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...s = tok(texts, return_tensors="pt", padding=True, return_token_type_ids=False).to(torch_device)         model = AutoModel...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_falcon_mamba_model(self):        ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `safe_repr`

Occurrences: 3

Context: ...ense.   import unittest from unittest.util import safe_repr  import pytest  from transformers import AutoMode...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_labels=T...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ...r([self.batch_size, self.seq_length], 1)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = FalconMambaMod...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...ual(             self.tokenizer.batch_decode(out, skip_special_tokens=False)[0],             EXPECTED_OUTPUT,         )...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `slow_forward`

Occurrences: 1

Context: ...nput_ids)         outputs = model.layers[0].mixer.slow_forward(             token_emb, cache, cache_position=tor...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ssm_shape`

Occurrences: 2

Context: ...ig.intermediate_size, config.conv_kernel)         ssm_shape = (batch_size, config.intermediate_size, config.s...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `ssm_states`

Occurrences: 3

Context: ...ape)             self.assertEqual(past_key_values.ssm_states[idx].shape, ssm_shape)      def assertInterval(se...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `state_size`

Occurrences: 1

Context: ...e = (batch_size, config.intermediate_size, config.state_size)          self.assertTrue(config.num_hidden_layer...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_batched_generation`

Occurrences: 1

Context: ...    )      @require_deterministic_for_xpu     def test_batched_generation(self):         model_id = "tiiuae/falcon-mamba-7b...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...l(self._formatMessage(msg, standardMsg))      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_falcon_mamba_cached_slow_forward_and_backwards`

Occurrences: 1

Context: ...ck_state_equivalency(*config_and_inputs)      def test_falcon_mamba_cached_slow_forward_and_backwards(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_falcon_mamba_lm_head_forward_and_backwards`

Occurrences: 1

Context: ...orward_and_backwards(*config_and_inputs)      def test_falcon_mamba_lm_head_forward_and_backwards(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_falcon_mamba_lm_head_model`

Occurrences: 1

Context: ...k_falcon_mamba_model(*config_and_inputs)      def test_falcon_mamba_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_falcon_mamba_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_falcon_mamba_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_generation_4bit`

Occurrences: 1

Context: ...PUT,         )      @require_bitsandbytes     def test_generation_4bit(self):         quantization_config = BitsAndBytes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_generation_fp16`

Occurrences: 1

Context: ...ta!`     @require_torch_large_accelerator     def test_generation_fp16(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_generation_torch_compile`

Occurrences: 1

Context: ...   )      @pytest.mark.torch_compile_test     def test_generation_torch_compile(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...se  # FalconMamba does not support attentions     test_missing_keys = False      pipeline_model_mapping = (         {...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._and_inputs)      @slow     # Ignore copy     def test_model_from_pretrained(self):         model = FalconMambaModel.from_pret...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...t16)         self.assertIsNotNone(model)      def test_model_outputs_equivalence(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ....skip("Mamba models do not support DDP.")     def test_multi_gpu_data_parallel_forward(self):         pass   @require_torch @require_tor...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_state_equivalency`

Occurrences: 1

Context: ..._and_check_causal_lm(*config_and_inputs)      def test_state_equivalency(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_training_kernel`

Occurrences: 1

Context: ...UT)      @require_torch_multi_accelerator     def test_training_kernel(self):         model_id = "tiiuae/falcon-mamba-7b...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...MambaConfig, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         tie_word_embeddings=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `token_emb`

Occurrences: 2

Context: ...       cache.reset()          # use cache         token_emb = model.embeddings(input_ids)         outputs = m...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `token_labels`

Occurrences: 6

Context: ...ngth], 1)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `torch`

Occurrences: 27

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import FalconMambaForCausa...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...g trouble with the ",         )      @pytest.mark.torch_compile_test     def test_generation_torch_compile(self):     ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ittest.util import safe_repr  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, BitsA...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `transformers.models.falcon_mamba.modeling_falcon_mamba`

Occurrences: 1

Context: ...FalconMambaForCausalLM, FalconMambaModel     from transformers.models.falcon_mamba.modeling_falcon_mamba import FalconMambaCache   # Copied from transform...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...onfig, FalconMambaConfig, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `transformers.tests.models.mamba.MambaModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from transformers.tests.models.mamba.MambaModelTest with Mamba->Falcon,mamba->falcon_mamba,FalconMamb...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `transformers.tests.models.mamba.MambaModelTester`

Occurrences: 1

Context: ...con_mamba import FalconMambaCache   # Copied from transformers.tests.models.mamba.MambaModelTester with Mamba->FalconMamba,mamba->falcon_mamba class...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tuple_inputs`

Occurrences: 10

Context: ...or_common()          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...  # MODIFIED PART END                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tuple_object`

Occurrences: 13

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         n...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ons and # limitations under the License.   import unittest from unittest.util import safe_repr  import pytes...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `unittest.util`

Occurrences: 1

Context: ...tations under the License.   import unittest from unittest.util import safe_repr  import pytest  from transformer...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...type_vocab_size=self.type_vocab_size,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...s_training=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_falcon_mamba.py_docs.md)

