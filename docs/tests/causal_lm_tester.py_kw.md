# Keywords: causal_lm_tester.py

**File**: `tests/causal_lm_tester.py`
**Keywords extracted**: 225

---

## Keyword Index

### `AssertionError`

Occurrences: 6

Context: ...riginal_sin_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_cos_...

[View in documentation](causal_lm_tester.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoModelForCausalLM, PreTrainedConfig, set_seed from transformers.mod...

[View in documentation](causal_lm_tester.py_docs.md)

### `CausalLMModelTest`

Occurrences: 3

Context: ...return config, inputs_dict   @require_torch class CausalLMModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](causal_lm_tester.py_docs.md)

### `CausalLMModelTester`

Occurrences: 6

Context: ...if is_torch_available():     import torch   class CausalLMModelTester:     # If the model follows the standard naming c...

[View in documentation](causal_lm_tester.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...  slow, )  from .test_configuration_common import ConfigTester from .test_modeling_common import (     Generatio...

[View in documentation](causal_lm_tester.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...figTester from .test_modeling_common import (     GenerationTesterMixin,     ModelTesterMixin,     ids_tensor,     is_tor...

[View in documentation](causal_lm_tester.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](causal_lm_tester.py_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...ining", False):             self.skipTest(reason="ModelTester is not configured to run training tests")        ...

[View in documentation](causal_lm_tester.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...ng_common import (     GenerationTesterMixin,     ModelTesterMixin,     ids_tensor,     is_torch_available,     requ...

[View in documentation](causal_lm_tester.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ... torch_device, ) from .test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch   cla...

[View in documentation](causal_lm_tester.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...d  from transformers import AutoModelForCausalLM, PreTrainedConfig, set_seed from transformers.models.auto.auto_fact...

[View in documentation](causal_lm_tester.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...l_class")         if base_model_class is None or "PreTrainedModel" not in str(base_model_class.__mro__):           ...

[View in documentation](causal_lm_tester.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](causal_lm_tester.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ... str(base_model_class.__mro__):             raise ValueError(                 f"You have inherited from `Causa...

[View in documentation](causal_lm_tester.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ssification_class         return mapping      def __init__(         self,         parent,         batch_size...

[View in documentation](causal_lm_tester.py_docs.md)

### `_config_supports_rope_scaling`

Occurrences: 3

Context: ...re_config_and_inputs_for_common()          if not _config_supports_rope_scaling(config):             self.skipTest("This model do...

[View in documentation](causal_lm_tester.py_docs.md)

### `_set_config_rope_params`

Occurrences: 8

Context: ...he two models get the same random weights         _set_config_rope_params(config, {"rope_type": "default", "rope_theta": 10...

[View in documentation](causal_lm_tester.py_docs.md)

### `_verify_and_infer_model_attributes`

Occurrences: 2

Context: ...args = ["pad_token_id"]      @classmethod     def _verify_and_infer_model_attributes(cls):         """         Verifies that the requi...

[View in documentation](causal_lm_tester.py_docs.md)

### `all_model_classes`

Occurrences: 10

Context: ...eys()}."                 )      @property     def all_model_classes(self):         # Models that set `all_model_class...

[View in documentation](causal_lm_tester.py_docs.md)

### `assert_close`

Occurrences: 18

Context: ...ling_type == "dynamic":             torch.testing.assert_close(original_short_output, scaled_short_output, rtol=...

[View in documentation](causal_lm_tester.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](causal_lm_tester.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](causal_lm_tester.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...                tmpdirname, dtype=torch.bfloat16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](causal_lm_tester.py_docs.md)

### `attribute`

Occurrences: 7

Context: ...ot set the `base_model_class` "                 f"attribute to a valid model class. (It's set to `{base_model...

[View in documentation](causal_lm_tester.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...common_name = {v: k for k, v in self.config_class.attribute_map.items()}         for k in self.config_args + self...

[View in documentation](causal_lm_tester.py_docs.md)

### `attributes`

Occurrences: 7

Context: ...    token_classification_class = None     # These attributes are required after the initialization phase of th...

[View in documentation](causal_lm_tester.py_docs.md)

### `auto_factory`

Occurrences: 1

Context: ...nedConfig, set_seed from transformers.models.auto.auto_factory import getattribute_from_module from transformers...

[View in documentation](causal_lm_tester.py_docs.md)

### `available`

Occurrences: 2

Context: ...eds to be set (the others are     # inferred from available public classes).     base_model_class = None     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `base_class_module`

Occurrences: 2

Context: ...model_class.__name__.replace("Model", "")         base_class_module = ".".join(base_model_class.__module__.split(".")...

[View in documentation](causal_lm_tester.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...# named location of the RoPE layer class.         base_model = self.model_tester.base_model_class(config)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `base_model_class`

Occurrences: 19

Context: ...el follows the standard naming conventions, only `base_model_class` needs to be set (the others are     # inferred f...

[View in documentation](causal_lm_tester.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](causal_lm_tester.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...   num_choices=4,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         is_decoder=Fal...

[View in documentation](causal_lm_tester.py_docs.md)

### `causal_lm_class`

Occurrences: 4

Context: ...naming conventions ⚠️     config_class = None     causal_lm_class = None     question_answering_class = None     se...

[View in documentation](causal_lm_tester.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](causal_lm_tester.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `config_args`

Occurrences: 2

Context: ...oken_labels, choice_labels      @property     def config_args(self):         return list(signature(self.config_...

[View in documentation](causal_lm_tester.py_docs.md)

### `config_class`

Occurrences: 8

Context: ...NOT follow the standard naming conventions ⚠️     config_class = None     causal_lm_class = None     question_an...

[View in documentation](causal_lm_tester.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ster = self.model_tester_class(self)         self.config_tester = ConfigTester(self, config_class=self.model_test...

[View in documentation](causal_lm_tester.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...      return self.config_class(**kwargs)      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](causal_lm_tester.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...alLM.from_pretrained(tmpdir, dtype=torch.float32, device_map=torch_device)             inputs_dict["num_items_...

[View in documentation](causal_lm_tester.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](causal_lm_tester.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...   )         self.assertEqual(             result.end_logits.shape,             (self.model_tester.batch_size,...

[View in documentation](causal_lm_tester.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         is_decoder=False,         scope=None, ...

[View in documentation](causal_lm_tester.py_docs.md)

### `even`

Occurrences: 1

Context: ...guments that should be passed to the config class even if not in its signature     forced_config_args = ...

[View in documentation](causal_lm_tester.py_docs.md)

### `expert_interval`

Occurrences: 3

Context: ...    is_decoder=False,         scope=None,         expert_interval=1,         moe_layer_start_index=0,         moe_i...

[View in documentation](causal_lm_tester.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @is_flaky()     @slow     def test_flash_attn...

[View in documentation](causal_lm_tester.py_docs.md)

### `follows`

Occurrences: 3

Context: ...h   class CausalLMModelTester:     # If the model follows the standard naming conventions, only `base_model...

[View in documentation](causal_lm_tester.py_docs.md)

### `forced_config_args`

Occurrences: 2

Context: ...the config class even if not in its signature     forced_config_args = ["pad_token_id"]      @classmethod     def _ver...

[View in documentation](causal_lm_tester.py_docs.md)

### `from`

Occurrences: 18

Context: ...# limitations under the License.  import tempfile from inspect import signature  import pytest from para...

[View in documentation](causal_lm_tester.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...               model_eager = AutoModelForCausalLM.from_config(config, dtype=torch.float32)              model_e...

[View in documentation](causal_lm_tester.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...mpdirname)                 model_fa = model_class.from_pretrained(                     tmpdirname, dtype=torch.bflo...

[View in documentation](causal_lm_tester.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](causal_lm_tester.py_docs.md)

### `getattribute_from_module`

Occurrences: 2

Context: ...from transformers.models.auto.auto_factory import getattribute_from_module from transformers.testing_utils import (     _COM...

[View in documentation](causal_lm_tester.py_docs.md)

### `global_rotary_emb`

Occurrences: 1

Context: ...   "rotary_emb",  # most common case             "global_rotary_emb",             "local_rotary_emb",         ]      ...

[View in documentation](causal_lm_tester.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ..._token_id         self.scope = scope         self.head_dim = self.hidden_size // self.num_attention_heads   ...

[View in documentation](causal_lm_tester.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ue_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](causal_lm_tester.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](causal_lm_tester.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](causal_lm_tester.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...en_states=True)                  logits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden...

[View in documentation](causal_lm_tester.py_docs.md)

### `ids_tensor`

Occurrences: 12

Context: ... GenerationTesterMixin,     ModelTesterMixin,     ids_tensor,     is_torch_available,     require_torch,     t...

[View in documentation](causal_lm_tester.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](causal_lm_tester.py_docs.md)

### `input_dict`

Occurrences: 10

Context: ...support sequence classification")         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](causal_lm_tester.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](causal_lm_tester.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](causal_lm_tester.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ..., _, _ = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](causal_lm_tester.py_docs.md)

### `inspect`

Occurrences: 1

Context: ...itations under the License.  import tempfile from inspect import signature  import pytest from parameterize...

[View in documentation](causal_lm_tester.py_docs.md)

### `instance_attribute`

Occurrences: 4

Context: ... model class         for instance_attribute_name, instance_attribute in cls.__dict__.items():             if (        ...

[View in documentation](causal_lm_tester.py_docs.md)

### `instance_attribute_name`

Occurrences: 4

Context: ...ttributes can be set to a model class         for instance_attribute_name, instance_attribute in cls.__dict__.items():     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...n_heads=2,         num_key_value_heads=2,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](causal_lm_tester.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         _set_config_rope_params(confi...

[View in documentation](causal_lm_tester.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...  bos_token_id=1,         eos_token_id=2,         is_decoder=False,         scope=None,         expert_interva...

[View in documentation](causal_lm_tester.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...g_utils import (     _COMMON_MODEL_NAMES_MAP,     is_flaky,     require_flash_attn,     require_torch_gpu,  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rMixin,     ModelTesterMixin,     ids_tensor,     is_torch_available,     require_torch,     torch_device, ) from .tes...

[View in documentation](causal_lm_tester.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](causal_lm_tester.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](causal_lm_tester.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ..."modernbert"]):         config.rope_parameters = {layer_type: config.rope_parameters.copy() for layer_type in ...

[View in documentation](causal_lm_tester.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...g.rope_parameters.copy() for layer_type in config.layer_types}      for sub_config in config.sub_configs.keys()...

[View in documentation](causal_lm_tester.py_docs.md)

### `linear_cos_long`

Occurrences: 3

Context: ...inear_scaling_rope(x, position_ids_short)         linear_cos_long, linear_sin_long = linear_scaling_rope(x, positio...

[View in documentation](causal_lm_tester.py_docs.md)

### `linear_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, positi...

[View in documentation](causal_lm_tester.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ... scaling_factor, "rope_theta": 10_000.0})         linear_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `linear_sin_long`

Occurrences: 3

Context: ...e(x, position_ids_short)         linear_cos_long, linear_sin_long = linear_scaling_rope(x, position_ids_long)      ...

[View in documentation](causal_lm_tester.py_docs.md)

### `linear_sin_short`

Occurrences: 2

Context: ...onfig).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, position_ids_short)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `local_rotary_emb`

Occurrences: 1

Context: ...ase             "global_rotary_emb",             "local_rotary_emb",         ]         for name, module in base_mode...

[View in documentation](causal_lm_tester.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...ogits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden_states[-1]                 to...

[View in documentation](causal_lm_tester.py_docs.md)

### `long_input`

Occurrences: 3

Context: ... = ids_tensor([1, 10], config.vocab_size)         long_input = ids_tensor([1, int(config.max_position_embeddin...

[View in documentation](causal_lm_tester.py_docs.md)

### `long_input_length`

Occurrences: 3

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](causal_lm_tester.py_docs.md)

### `main_config_has_rope`

Occurrences: 2

Context: ...odel, but should support rope scaling as well     main_config_has_rope = hasattr(config, "rope_parameters")     sub_conf...

[View in documentation](causal_lm_tester.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]                 dummy_input = dummy_input.to(tor...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_chunk_size`

Occurrences: 3

Context: ...  mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,     ):         self._verify_and_infer_model_a...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_d_conv`

Occurrences: 3

Context: ...mba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_si...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_d_state`

Occurrences: 3

Context: ...mba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_expand`

Occurrences: 3

Context: ...mamba_d_state=16,         mamba_d_conv=4,         mamba_expand=2,         mamba_chunk_size=16,     ):         se...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_n_groups`

Occurrences: 3

Context: ...experts_per_tok=2,         num_experts=8,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_stat...

[View in documentation](causal_lm_tester.py_docs.md)

### `mamba_n_heads`

Occurrences: 3

Context: ... num_experts=8,         mamba_n_groups=1,         mamba_n_heads=16,         mamba_d_state=16,         mamba_d_con...

[View in documentation](causal_lm_tester.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_class`

Occurrences: 11

Context: ...is None:                 try:                     model_class = getattribute_from_module(base_class_module, mod...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_class_termination`

Occurrences: 2

Context: ...lit(".")[:-1])         for tester_attribute_name, model_class_termination in _COMMON_MODEL_NAMES_MAP.items():             i...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_eager`

Occurrences: 2

Context: ... with torch.device(torch_device):                 model_eager = AutoModelForCausalLM.from_config(config, dtype=...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_fa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...e set to a valid class (config or model).         model_name = base_model_class.__name__.replace("Model", "") ...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_name_to_common_name`

Occurrences: 4

Context: ...def get_config(self):         kwargs = {}         model_name_to_common_name = {v: k for k, v in self.config_class.attribute_m...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_tester`

Occurrences: 48

Context: ...ster_class attribute."             )         self.model_tester = self.model_tester_class(self)         self.conf...

[View in documentation](causal_lm_tester.py_docs.md)

### `model_tester_class`

Occurrences: 6

Context: ... GenerationTesterMixin, PipelineTesterMixin):     model_tester_class = None     all_model_classes = None     pipeline_...

[View in documentation](causal_lm_tester.py_docs.md)

### `moe_intermediate_size`

Occurrences: 3

Context: ...erval=1,         moe_layer_start_index=0,         moe_intermediate_size=12,         shared_expert_intermediate_size=36,  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `moe_layer_start_index`

Occurrences: 3

Context: ...   scope=None,         expert_interval=1,         moe_layer_start_index=0,         moe_intermediate_size=12,         shar...

[View in documentation](causal_lm_tester.py_docs.md)

### `moe_num_shared_experts`

Occurrences: 3

Context: ...size=36,         shared_expert_gate=True,         moe_num_shared_experts=2,         num_experts_per_tok=2,         num_exp...

[View in documentation](causal_lm_tester.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `must`

Occurrences: 4

Context: ...        # `base_model_class` is mandatory, and it must be a valid model class.         base_model_class ...

[View in documentation](causal_lm_tester.py_docs.md)

### `name`

Occurrences: 5

Context: ... # Infers other model classes from the base class name and available public classes, if the correspondin...

[View in documentation](causal_lm_tester.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...oPE layer class from the base model class. Uses `.named_modules()` to avoid hardcoding the         # named locati...

[View in documentation](causal_lm_tester.py_docs.md)

### `new_position`

Occurrences: 4

Context: ..._sin_long[:, :short_input_length, :])         for new_position in range(0, long_input_length, scaling_factor):  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `ntk_cos_long`

Occurrences: 2

Context: ...= ntk_scaling_rope(x, position_ids_short)         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_...

[View in documentation](causal_lm_tester.py_docs.md)

### `ntk_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids...

[View in documentation](causal_lm_tester.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ... scaling_factor, "rope_theta": 10_000.0})         ntk_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `ntk_sin_long`

Occurrences: 2

Context: ...rope(x, position_ids_short)         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_long)         ...

[View in documentation](causal_lm_tester.py_docs.md)

### `ntk_sin_short`

Occurrences: 2

Context: ...g=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids_short)        ...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key_value_heads=2,         interme...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         bos_token_id=1...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...experts=2,         num_experts_per_tok=2,         num_experts=8,         mamba_n_groups=1,         mamba_n_head...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ...e=True,         moe_num_shared_experts=2,         num_experts_per_tok=2,         num_experts=8,         mamba_n_groups=...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_items_in_batch`

Occurrences: 1

Context: ...device_map=torch_device)             inputs_dict["num_items_in_batch"] = torch.tensor(inputs_dict["input_ids"].shape[0...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ..._layers=2,         num_attention_heads=2,         num_key_value_heads=2,         intermediate_size=37,         hidden_a...

[View in documentation](causal_lm_tester.py_docs.md)

### `num_labels`

Occurrences: 15

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](causal_lm_tester.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_cos_long`

Occurrences: 5

Context: ...rt = original_rope(x, position_ids_short)         original_cos_long, original_sin_long = original_rope(x, position_id...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_cos_short`

Occurrences: 4

Context: ...ope_class(config=config).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_i...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_long_output`

Occurrences: 2

Context: ...inal_model(short_input).last_hidden_state         original_long_output = original_model(long_input).last_hidden_state   ...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_model`

Occurrences: 5

Context: ...ype": "default", "rope_theta": 10_000.0})         original_model = self.model_tester_class.base_model_class(config...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_position`

Occurrences: 3

Context: ..., long_input_length, scaling_factor):             original_position = int(new_position // scaling_factor)            ...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...ype": "default", "rope_theta": 10_000.0})         original_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_short_output`

Occurrences: 3

Context: ...rch_device)         original_model.eval()         original_short_output = original_model(short_input).last_hidden_state  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_sin_long`

Occurrences: 5

Context: ...x, position_ids_short)         original_cos_long, original_sin_long = original_rope(x, position_ids_long)         tor...

[View in documentation](causal_lm_tester.py_docs.md)

### `original_sin_short`

Occurrences: 4

Context: ...fig).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_ids_short)         or...

[View in documentation](causal_lm_tester.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ice)                 outputs = model(dummy_input, output_hidden_states=True)                 outputs_fa = model_fa(dummy...

[View in documentation](causal_lm_tester.py_docs.md)

### `outputs_fa`

Occurrences: 2

Context: ...input, output_hidden_states=True)                 outputs_fa = model_fa(dummy_input, output_hidden_states=True...

[View in documentation](causal_lm_tester.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...f not in its signature     forced_config_args = ["pad_token_id"]      @classmethod     def _verify_and_infer_mod...

[View in documentation](causal_lm_tester.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...from inspect import signature  import pytest from parameterized import parameterized  from transformers import Au...

[View in documentation](causal_lm_tester.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 6

Context: ...lass is not None         ]      @property     def pipeline_model_mapping(self):         # This is the default pipeline map...

[View in documentation](causal_lm_tester.py_docs.md)

### `pos_emb`

Occurrences: 1

Context: ...        possible_rope_attributes = [             "pos_emb",             "rotary_emb",  # most common case  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](causal_lm_tester.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](causal_lm_tester.py_docs.md)

### `possible_rope_attributes`

Occurrences: 2

Context: ...elf.model_tester.base_model_class(config)         possible_rope_attributes = [             "pos_emb",             "rotary_em...

[View in documentation](causal_lm_tester.py_docs.md)

### `potential_name`

Occurrences: 2

Context: ...in base_model.named_modules():             if any(potential_name in name for potential_name in possible_rope_attri...

[View in documentation](causal_lm_tester.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...        self.tie_word_embeddings = False      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](causal_lm_tester.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 10

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config, input_ids, _, input_mask, ...

[View in documentation](causal_lm_tester.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.problem_type = "single_label_classification"         input_ids...

[View in documentation](causal_lm_tester.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...rt tempfile from inspect import signature  import pytest from parameterized import parameterized  from tra...

[View in documentation](causal_lm_tester.py_docs.md)

### `question_answering_class`

Occurrences: 6

Context: ...onfig_class = None     causal_lm_class = None     question_answering_class = None     sequence_classification_class = None  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ... (     _COMMON_MODEL_NAMES_MAP,     is_flaky,     require_flash_attn,     require_torch_gpu,     slow, )  from .test_c...

[View in documentation](causal_lm_tester.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ixin,     ids_tensor,     is_torch_available,     require_torch,     torch_device, ) from .test_pipeline_mixin im...

[View in documentation](causal_lm_tester.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...ES_MAP,     is_flaky,     require_flash_attn,     require_torch_gpu,     slow, )  from .test_configuration_common imp...

[View in documentation](causal_lm_tester.py_docs.md)

### `required_attribute`

Occurrences: 3

Context: ...basic classes set, we raise an error.         for required_attribute in cls._required_attributes:             if getat...

[View in documentation](causal_lm_tester.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ..."input_ids"]             _ = model(**inputs_dict, return_dict=False)   def _config_supports_rope_scaling(config...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_class`

Occurrences: 5

Context: ...ame in possible_rope_attributes):                 rope_class = type(module)                 break          sca...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... well     main_config_has_rope = hasattr(config, "rope_parameters")     sub_config_has_rope = any(         hasattr(...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_params`

Occurrences: 3

Context: ..._set_config_rope_params(config: PreTrainedConfig, rope_params: dict) -> bool:     """Recursively sets RoPE para...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_scaling`

Occurrences: 2

Context: ...ports RoPE scaling parameterization."""     # Has rope_scaling -> model was designed with rope scaling in mind  ...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_theta`

Occurrences: 7

Context: ...fig_rope_params(config, {"rope_type": "default", "rope_theta": 10_000.0})         original_model = self.model_...

[View in documentation](causal_lm_tester.py_docs.md)

### `rope_type`

Occurrences: 6

Context: ...weights         _set_config_rope_params(config, {"rope_type": "default", "rope_theta": 10_000.0})         ori...

[View in documentation](causal_lm_tester.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...ttributes = [             "pos_emb",             "rotary_emb",  # most common case             "global_rotary_...

[View in documentation](causal_lm_tester.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](causal_lm_tester.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](causal_lm_tester.py_docs.md)

### `scaled_long_output`

Occurrences: 2

Context: ...aled_model(short_input).last_hidden_state         scaled_long_output = scaled_model(long_input).last_hidden_state     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `scaled_model`

Occurrences: 5

Context: ... "factor": 10.0, "rope_theta": 10_000.0})         scaled_model = self.model_tester_class.base_model_class(config...

[View in documentation](causal_lm_tester.py_docs.md)

### `scaled_short_output`

Occurrences: 3

Context: ...torch_device)         scaled_model.eval()         scaled_short_output = scaled_model(short_input).last_hidden_state    ...

[View in documentation](causal_lm_tester.py_docs.md)

### `scaling_factor`

Occurrences: 8

Context: ...ass = type(module)                 break          scaling_factor = 10         short_input_length = 10         long...

[View in documentation](causal_lm_tester.py_docs.md)

### `scaling_type`

Occurrences: 3

Context: ...    def test_model_rope_scaling_from_config(self, scaling_type):         """         Tests that we can initializ...

[View in documentation](causal_lm_tester.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](causal_lm_tester.py_docs.md)

### `sequence_classification_class`

Occurrences: 12

Context: ...ss = None     question_answering_class = None     sequence_classification_class = None     token_classification_class = None     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `sequence_labels`

Occurrences: 10

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](causal_lm_tester.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...= None     pipeline_model_mapping = None      def setUp(self):         if self.model_tester_class is None...

[View in documentation](causal_lm_tester.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...rs import AutoModelForCausalLM, PreTrainedConfig, set_seed from transformers.models.auto.auto_factory import...

[View in documentation](causal_lm_tester.py_docs.md)

### `shared_expert_gate`

Occurrences: 3

Context: ...      shared_expert_intermediate_size=36,         shared_expert_gate=True,         moe_num_shared_experts=2,         n...

[View in documentation](causal_lm_tester.py_docs.md)

### `shared_expert_intermediate_size`

Occurrences: 3

Context: ...ndex=0,         moe_intermediate_size=12,         shared_expert_intermediate_size=36,         shared_expert_gate=True,         moe_...

[View in documentation](causal_lm_tester.py_docs.md)

### `short_input`

Occurrences: 3

Context: ...is model does not support RoPE scaling")          short_input = ids_tensor([1, 10], config.vocab_size)         ...

[View in documentation](causal_lm_tester.py_docs.md)

### `short_input_length`

Occurrences: 8

Context: ...       break          scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](causal_lm_tester.py_docs.md)

### `signature`

Occurrences: 3

Context: ...the License.  import tempfile from inspect import signature  import pytest from parameterized import paramete...

[View in documentation](causal_lm_tester.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "single_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...ask)         self.assertEqual(             result.start_logits.shape,             (self.model_tester.batch_size,...

[View in documentation](causal_lm_tester.py_docs.md)

### `sub_config`

Occurrences: 4

Context: ...g_has_rope = any(         hasattr(getattr(config, sub_config), "rope_parameters") for sub_config in config.sub...

[View in documentation](causal_lm_tester.py_docs.md)

### `sub_config_has_rope`

Occurrences: 2

Context: ...has_rope = hasattr(config, "rope_parameters")     sub_config_has_rope = any(         hasattr(getattr(config, sub_config...

[View in documentation](causal_lm_tester.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ...fig), "rope_parameters") for sub_config in config.sub_configs.keys()     )     return main_config_has_rope or s...

[View in documentation](causal_lm_tester.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...ions and # limitations under the License.  import tempfile from inspect import signature  import pytest from...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_causal_lm_can_accept_training_kwargs`

Occurrences: 1

Context: ...logits_fa, logits, atol=3e-2, rtol=3e-2)      def test_causal_lm_can_accept_training_kwargs(self):         if not getattr(self.model_tester, ...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...es = self.model_tester.all_model_classes      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...h_attn,     require_torch_gpu,     slow, )  from .test_configuration_common import ConfigTester from .test_modeling_common im...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_flash_attn_2_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @is_flaky()     @slow     def test_flash_attn_2_equivalence(self):         for model_class in self.all_model_...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ..._output, scaled_long_output, atol=1e-5))      def test_model_rope_scaling_frequencies(self):         """Tests the frequency properties ...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_model_rope_scaling_from_config`

Occurrences: 1

Context: ...d([("linear",), ("dynamic",), ("yarn",)])     def test_model_rope_scaling_from_config(self, scaling_type):         """         Tests th...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...st_configuration_common import ConfigTester from .test_modeling_common import (     GenerationTesterMixin,     ModelTest...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ble,     require_torch,     torch_device, ) from .test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_question_answering_model`

Occurrences: 1

Context: ...self.model_tester.num_labels),         )      def test_question_answering_model(self):         if self.model_tester.question_answ...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_sequence_classification_model`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_sequence_classification_model(self):         if self.model_tester.sequence_clas...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_sequence_classification_model_for_multi_label(self):         if self.model_tester.sequence_clas...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_sequence_classification_model_for_single_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_sequence_classification_model_for_single_label(self):         if self.model_tester.sequence_clas...

[View in documentation](causal_lm_tester.py_docs.md)

### `test_token_classification_model`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_token_classification_model(self):         if self.model_tester.token_classif...

[View in documentation](causal_lm_tester.py_docs.md)

### `tester_attribute_name`

Occurrences: 12

Context: ...del_class.__module__.split(".")[:-1])         for tester_attribute_name, model_class_termination in _COMMON_MODEL_NAMES_M...

[View in documentation](causal_lm_tester.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import getattribute_from_module from transformers.testing_utils import (     _COMMON_MODEL_NAMES_MAP,     is_flak...

[View in documentation](causal_lm_tester.py_docs.md)

### `that`

Occurrences: 10

Context: ...onfig_class", "causal_lm_class")      # Arguments that should be passed to the config class even if not ...

[View in documentation](causal_lm_tester.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ....mamba_chunk_size = mamba_chunk_size         self.tie_word_embeddings = False      def prepare_config_and_inputs(self):...

[View in documentation](causal_lm_tester.py_docs.md)

### `token_classification_class`

Occurrences: 6

Context: ...None     sequence_classification_class = None     token_classification_class = None     # These attributes are required after ...

[View in documentation](causal_lm_tester.py_docs.md)

### `token_labels`

Occurrences: 6

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](causal_lm_tester.py_docs.md)

### `token_type_ids`

Occurrences: 4

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](causal_lm_tester.py_docs.md)

### `torch`

Occurrences: 36

Context: ...TesterMixin   if is_torch_available():     import torch   class CausalLMModelTester:     # If the model f...

[View in documentation](causal_lm_tester.py_docs.md)

### `torch_device`

Occurrences: 27

Context: ...r,     is_torch_available,     require_torch,     torch_device, ) from .test_pipeline_mixin import PipelineTeste...

[View in documentation](causal_lm_tester.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...est from parameterized import parameterized  from transformers import AutoModelForCausalLM, PreTrainedConfig, se...

[View in documentation](causal_lm_tester.py_docs.md)

### `transformers.models.auto.auto_factory`

Occurrences: 1

Context: ...ModelForCausalLM, PreTrainedConfig, set_seed from transformers.models.auto.auto_factory import getattribute_from_module from transformers...

[View in documentation](causal_lm_tester.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...auto_factory import getattribute_from_module from transformers.testing_utils import (     _COMMON_MODEL_NAMES_MAP,     is_flak...

[View in documentation](causal_lm_tester.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](causal_lm_tester.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](causal_lm_tester.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](causal_lm_tester.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](causal_lm_tester.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](causal_lm_tester.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](causal_lm_tester.py_docs.md)

### `yarn_cos_long`

Occurrences: 3

Context: ... yarn_scaling_rope(x, position_ids_short)         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_id...

[View in documentation](causal_lm_tester.py_docs.md)

### `yarn_cos_short`

Occurrences: 3

Context: ...ope_class(config=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_i...

[View in documentation](causal_lm_tester.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ... scaling_factor, "rope_theta": 10_000.0})         yarn_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](causal_lm_tester.py_docs.md)

### `yarn_sin_long`

Occurrences: 3

Context: ...ope(x, position_ids_short)         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_ids_long)        ...

[View in documentation](causal_lm_tester.py_docs.md)

### `yarn_sin_short`

Occurrences: 3

Context: ...=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_ids_short)       ...

[View in documentation](causal_lm_tester.py_docs.md)

