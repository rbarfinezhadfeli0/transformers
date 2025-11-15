# Keywords: test_modeling_doge.py

**File**: `tests/models/doge/test_modeling_doge.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import AutoTokenizer, DogeConfig, is_torch_available, set_seed from tr...

[View in documentation](test_modeling_doge.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeConfig`

Occurrences: 3

Context: ...unittest  from transformers import AutoTokenizer, DogeConfig, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeForSequenceClassification`

Occurrences: 7

Context: ...formers import (         DogeForCausalLM,         DogeForSequenceClassification,         DogeModel,     )   class DogeModelTester...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeIntegrationTest`

Occurrences: 1

Context: ...blematic_keys)   @require_torch_accelerator class DogeIntegrationTest(unittest.TestCase):     # This variable is used t...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeModel`

Occurrences: 5

Context: ...M,         DogeForSequenceClassification,         DogeModel,     )   class DogeModelTester:     def __init__(...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DogeModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_doge.py_docs.md)

### `DogeModelTester`

Occurrences: 2

Context: ...eClassification,         DogeModel,     )   class DogeModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_doge.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_doge.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_doge.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_doge.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_doge.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Doge model."""  import unittest  from transformer...

[View in documentation](test_modeling_doge.py_docs.md)

### `SmallDoge`

Occurrences: 2

Context: ...       tokenizer = AutoTokenizer.from_pretrained("SmallDoge/Doge-20M")         model = DogeForCausalLM.from_p...

[View in documentation](test_modeling_doge.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_doge.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...DogeModel,     )   class DogeModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_doge.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...    encoder_attention_mask,     ):         config.add_cross_attention = True         model = DogeModel(config)         ...

[View in documentation](test_modeling_doge.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     all_generative_model_classes = (DogeForCausalLM,) if is_torch_available() else...

[View in documentation](test_modeling_doge.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DogeModel,             ...

[View in documentation](test_modeling_doge.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_doge.py_docs.md)

### `attribute`

Occurrences: 1

Context: ...matches_params()         # Put them back in class attribute         config.base_model_tp_plan.update(problema...

[View in documentation](test_modeling_doge.py_docs.md)

### `base_model_tp_plan`

Occurrences: 2

Context: ...r key in problematic_keys:                 config.base_model_tp_plan.pop(key)         super().test_tp_plan_matches_par...

[View in documentation](test_modeling_doge.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         batch_size=8,         seq_length=16,         is_training=Tru...

[View in documentation](test_modeling_doge.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_doge.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...keys = {             "layers.*.mlp.router_gate": "colwise_rep",             "layers.*.mlp.down_embed": "rowwise...

[View in documentation](test_modeling_doge.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_doge.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DogeConfig, hidden_size=32)      def test_config(...

[View in documentation](test_modeling_doge.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = DogeModelTester(self)         self.config_tester = ConfigTester(self, config_class=DogeConfig, hid...

[View in documentation](test_modeling_doge.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 1

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_doge.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_doge.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ad_token_id=self.pad_token_id,         )      def create_and_check_model(self, config, input_ids, token_type_ids, input_ma...

[View in documentation](test_modeling_doge.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_doge.py_docs.md)

### `cuda_compute_capability_major_version`

Occurrences: 2

Context: ...ardware we get different logits / generations     cuda_compute_capability_major_version = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_modeling_doge.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ForCausalLM.from_pretrained("SmallDoge/Doge-20M", device_map="auto", dtype=torch.bfloat16)         input_text ...

[View in documentation](test_modeling_doge.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...model.generate(**model_inputs, max_new_tokens=20, do_sample=False)         generated_text = tokenizer.decode(...

[View in documentation](test_modeling_doge.py_docs.md)

### `down_embed`

Occurrences: 1

Context: ...r_gate": "colwise_rep",             "layers.*.mlp.down_embed": "rowwise_rep",             "layers.*.mlp.up_emb...

[View in documentation](test_modeling_doge.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...en_labels,         encoder_hidden_states,         encoder_attention_mask,     ):         config.add_cross_attention = True...

[View in documentation](test_modeling_doge.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...   sequence_labels,         token_labels,         encoder_hidden_states,         encoder_attention_mask,     ):         c...

[View in documentation](test_modeling_doge.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... very popular"          tokenizer = AutoTokenizer.from_pretrained("SmallDoge/Doge-20M")         model = DogeForCaus...

[View in documentation](test_modeling_doge.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...t, return_tensors="pt").to(model.device)          generated_ids = model.generate(**model_inputs, max_new_tokens=2...

[View in documentation](test_modeling_doge.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...puts, max_new_tokens=20, do_sample=False)         generated_text = tokenizer.decode(generated_ids[0], skip_special...

[View in documentation](test_modeling_doge.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_doge.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...uda_compute_capability_major_version = torch.cuda.get_device_capability()[0]      @slow     @require_read_token     def t...

[View in documentation](test_modeling_doge.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     has_attentions = False      # Need to use `0.8` instead of `0.9`...

[View in documentation](test_modeling_doge.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=64,         hidden_act="silu",         max_position_embeddings=512,     ...

[View in documentation](test_modeling_doge.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... use_labels=True,         vocab_size=128,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_doge.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_doge.py_docs.md)

### `ids_tensor`

Occurrences: 11

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_doge.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         pad_token_id=...

[View in documentation](test_modeling_doge.py_docs.md)

### `input_dict`

Occurrences: 6

Context: ...uence_classification_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_doge.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_doge.py_docs.md)

### `input_mask`

Occurrences: 16

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_doge.py_docs.md)

### `input_text`

Occurrences: 2

Context: ... device_map="auto", dtype=torch.bfloat16)         input_text = ["Here's everything I know about dogs. Dogs is ...

[View in documentation](test_modeling_doge.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_doge.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=64,         hidden_act="silu",         max_positi...

[View in documentation](test_modeling_doge.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...):         if is_torch_available() and torch.cuda.is_available():             # 8 is for A100 / A10 and 7 for T4...

[View in documentation](test_modeling_doge.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_doge.py_docs.md)

### `is_moe`

Occurrences: 2

Context: ...re valid but not always used, depending on config.is_moe flag (the modules are not the same in both cases)...

[View in documentation](test_modeling_doge.py_docs.md)

### `is_torch_available`

Occurrences: 7

Context: ...om transformers import AutoTokenizer, DogeConfig, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_doge.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=8,         seq_length=16,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_doge.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_doge.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...   generated_ids = model.generate(**model_inputs, max_new_tokens=20, do_sample=False)         generated_text = tok...

[View in documentation](test_modeling_doge.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...diate_size=64,         hidden_act="silu",         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_doge.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ... best animal in the"]         set_seed(0)         model_inputs = tokenizer(input_text, return_tensors="pt").to(m...

[View in documentation](test_modeling_doge.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_doge.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...le() else None      def setUp(self):         self.model_tester = DogeModelTester(self)         self.config_teste...

[View in documentation](test_modeling_doge.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_doge.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_doge.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_doge.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_doge.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_doge.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=64,         hidden_a...

[View in documentation](test_modeling_doge.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...  vocab_size=128,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_doge.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_doge.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_doge.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_doge.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_doge.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_doge.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_doge.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_doge.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_doge.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_doge.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ForCausalLM,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": D...

[View in documentation](test_modeling_doge.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_doge.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ..., output_from_no_past_slice, atol=1e-3))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_doge.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...on()         config.num_labels = 3         config.problem_type = "single_label_classification"         input_ids...

[View in documentation](test_modeling_doge.py_docs.md)

### `problematic_keys`

Occurrences: 3

Context: ...e modules are not the same in both cases)         problematic_keys = {             "layers.*.mlp.router_gate": "colw...

[View in documentation](test_modeling_doge.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_doge.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...seed from transformers.testing_utils import (     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_doge.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...esting_utils import (     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_doge.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_doge.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...d(0)         model_inputs = tokenizer(input_text, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_doge.py_docs.md)

### `router_gate`

Occurrences: 1

Context: ...   problematic_keys = {             "layers.*.mlp.router_gate": "colwise_rep",             "layers.*.mlp.down_e...

[View in documentation](test_modeling_doge.py_docs.md)

### `rowwise_rep`

Occurrences: 2

Context: ...ise_rep",             "layers.*.mlp.down_embed": "rowwise_rep",             "layers.*.mlp.up_embed": "rowwise_r...

[View in documentation](test_modeling_doge.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_doge.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...lf,         parent,         batch_size=8,         seq_length=16,         is_training=True,         use_input_m...

[View in documentation](test_modeling_doge.py_docs.md)

### `sequence_labels`

Occurrences: 14

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_doge.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def setUp(self):         self.model_tester = DogeModelTeste...

[View in documentation](test_modeling_doge.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ty_major_version = None      @classmethod     def setUpClass(cls):         if is_torch_available() and torch.c...

[View in documentation](test_modeling_doge.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...rt AutoTokenizer, DogeConfig, is_torch_available, set_seed from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_doge.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "single_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_doge.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...nerated_text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(generated_text, EX...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_Doge_20M_hard`

Occurrences: 1

Context: ...y()[0]      @slow     @require_read_token     def test_Doge_20M_hard(self):         """         An integration test fo...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=DogeConfig, hidden_size=32)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...se      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_doge_sequence_classification_model`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_doge_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_doge_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_doge_sequence_classification_model_for_multi_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_doge_sequence_classification_model_for_single_label`

Occurrences: 1

Context: ...tch_size, self.model_tester.num_labels))      def test_doge_sequence_classification_model_for_single_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_save_load_fast_init_from_base`

Occurrences: 1

Context: ...complex numbers, which breaks this test")     def test_save_load_fast_init_from_base(self):         pass      def test_tp_plan_matches...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = DogeForCausalLM i...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_tp_plan_matches_params`

Occurrences: 2

Context: ..._fast_init_from_base(self):         pass      def test_tp_plan_matches_params(self):         """Need to overwrite as the plan c...

[View in documentation](test_modeling_doge.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_doge.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g, is_torch_available, set_seed from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_doge.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...cab_size)          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_doge.py_docs.md)

### `token_type_ids`

Occurrences: 8

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_doge.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         DogeForCa...

[View in documentation](test_modeling_doge.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_doge.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...the PyTorch Doge model."""  import unittest  from transformers import AutoTokenizer, DogeConfig, is_torch_availa...

[View in documentation](test_modeling_doge.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...er, DogeConfig, is_torch_available, set_seed from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_doge.py_docs.md)

### `type_sequence_label_size`

Occurrences: 7

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_doge.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...lu",         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_doge.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ting suite for the PyTorch Doge model."""  import unittest  from transformers import AutoTokenizer, DogeConf...

[View in documentation](test_modeling_doge.py_docs.md)

### `up_embed`

Occurrences: 1

Context: ..._embed": "rowwise_rep",             "layers.*.mlp.up_embed": "rowwise_rep",         }         if not config....

[View in documentation](test_modeling_doge.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_doge.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=16,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_doge.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=128,         hidden_size...

[View in documentation](test_modeling_doge.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_doge.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ..._type_ids=False,         use_labels=True,         vocab_size=128,         hidden_size=32,         num_hidden_l...

[View in documentation](test_modeling_doge.py_docs.md)

