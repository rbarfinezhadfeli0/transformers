# Keywords: test_modeling_codegen.py

**File**: `tests/models/codegen/test_modeling_codegen.py`
**Keywords extracted**: 167

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...):     import torch      from transformers import AutoTokenizer, CodeGenForCausalLM, CodeGenModel   class CodeGen...

[View in documentation](test_modeling_codegen.py_docs.md)

### `CodeGenConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import CodeGenConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_codegen.py_docs.md)

### `CodeGenModel`

Occurrences: 8

Context: ...formers import AutoTokenizer, CodeGenForCausalLM, CodeGenModel   class CodeGenModelTester:     def __init__(    ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `CodeGenModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class CodeGenModelLanguageGenerationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `CodeGenModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CodeGenModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_codegen.py_docs.md)

### `CodeGenModelTester`

Occurrences: 2

Context: ...kenizer, CodeGenForCausalLM, CodeGenModel   class CodeGenModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_codegen.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...test_missing_keys = False      # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_codegen.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_codegen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_codegen.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_codegen.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CodeGenModel, CodeGenF...

[View in documentation](test_modeling_codegen.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... CodeGenModel   class CodeGenModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_codegen.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...     # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_codegen.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CodeGenModel, CodeGenForCausalLM) if is_torch_...

[View in documentation](test_modeling_codegen.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...ward pass         output, past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypotheti...

[View in documentation](test_modeling_codegen.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_codegen.py_docs.md)

### `backend_manual_seed`

Occurrences: 2

Context: ..._available from transformers.testing_utils import backend_manual_seed, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_codegen.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ...paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         batch_...

[View in documentation](test_modeling_codegen.py_docs.md)

### `batch_out_sentence`

Occurrences: 3

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_codegen.py_docs.md)

### `batch_out_sentence_tt`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         batch_out_sentence_tt = tokenizer.batch_decode(outputs_tt, skip_special...

[View in documentation](test_modeling_codegen.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_codegen.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...um_choices         self.scope = None         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_codegen.py_docs.md)

### `cached_model`

Occurrences: 3

Context: ...codegen-350M-mono")      @cached_property     def cached_model(self):         return CodeGenForCausalLM.from_pre...

[View in documentation](test_modeling_codegen.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ... License.   import unittest from functools import cached_property  from transformers import CodeGenConfig, is_torch...

[View in documentation](test_modeling_codegen.py_docs.md)

### `cached_tokenizer`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def cached_tokenizer(self):         return AutoTokenizer.from_pretrain...

[View in documentation](test_modeling_codegen.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_codegen.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=CodeGenConfig, n_embd=37)      def test_config(se...

[View in documentation](test_modeling_codegen.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = CodeGenModelTester(self)         self.config_tester = ConfigTester(self, config_class=CodeGenConfig, ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_codegen_model`

Occurrences: 2

Context: ...   rotary_dim=self.rotary_dim,         )      def create_and_check_codegen_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_codegen_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_codegen_model_attention_mask_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_codegen_model_past`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_codegen_model_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_codegen_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_codegen_model_past_large_inputs(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_codegen.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...            output_ids = model.generate(**inputs, do_sample=False)             output_str = tokenizer.batch_d...

[View in documentation](test_modeling_codegen.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...n = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_token_id = model.config....

[View in documentation](test_modeling_codegen.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_codegen.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...return_tensors="pt").to(torch_device)             expected_output = 'def hello_world():\n    print("Hello World")\n...

[View in documentation](test_modeling_codegen.py_docs.md)

### `expected_output_sentence`

Occurrences: 3

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             'def hello_world():\n    print("H...

[View in documentation](test_modeling_codegen.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...neration(self):         tokenizer = AutoTokenizer.from_pretrained("Salesforce/codegen-350M-mono")         model = C...

[View in documentation](test_modeling_codegen.py_docs.md)

### `functools`

Occurrences: 1

Context: ...tations under the License.   import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ig, input_ids, input_mask, token_type_ids, *args, gradient_checkpointing=False     ):         model = CodeGenForCausalLM(c...

[View in documentation](test_modeling_codegen.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ..._enable()             else:                 model.gradient_checkpointing_disable()             model.to(torch_device)             ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()         model.to(torch_device)          result ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `greet`

Occurrences: 2

Context: ...g         sentences = ["def hello_world():", "def greet(name):"]          inputs = tokenizer(sentences, r...

[View in documentation](test_modeling_codegen.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_codegen.py_docs.md)

### `hello_world`

Occurrences: 7

Context: ...tences to test batching         sentences = ["def hello_world():", "def greet(name):"]          inputs = tokeni...

[View in documentation](test_modeling_codegen.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...c_token_ids=True,         vocab_size=256,         hidden_size=32,         rotary_dim=4,         num_hidden_laye...

[View in documentation](test_modeling_codegen.py_docs.md)

### `ids_tensor`

Occurrences: 18

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_codegen.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_codegen.py_docs.md)

### `input_ids`

Occurrences: 54

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `input_mask`

Occurrences: 12

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_codegen.py_docs.md)

### `inputs_non_padded`

Occurrences: 3

Context: ...token_type_ids=token_type_ids,         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_codegen.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_codegen.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_codegen.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...property  from transformers import CodeGenConfig, is_torch_available from transformers.testing_utils import backend_ma...

[View in documentation](test_modeling_codegen.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_codegen.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_codegen.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...del         model.to(torch_device)          torch.manual_seed(0)         backend_manual_seed(torch_device, 0)  ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `max_length`

Occurrences: 2

Context: ..._padded = model.generate(input_ids=inputs_padded, max_length=model.config.max_length - num_paddings)          ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_codegen.py_docs.md)

### `mc_token_ids`

Occurrences: 4

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_codegen.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/codegen-350M-nl"         model = Co...

[View in documentation](test_modeling_codegen.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = CodeGenModelTester(self)         self.config_te...

[View in documentation](test_modeling_codegen.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_codegen.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             intermediat...

[View in documentation](test_modeling_codegen.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_codegen.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_codegen.py_docs.md)

### `new_full`

Occurrences: 2

Context: ...orch.cat(             [                 input_ids.new_full((input_ids.shape[0], input_ids.shape[1] - 1), 0),...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...oken_type_ids, next_token_types], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...elf.batch_size, 3], self.type_vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_token_type_ids`

Occurrences: 4

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_token_type_ids = torch.cat([token_type_ids, next_token_types], d...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_token_types`

Occurrences: 6

Context: ...((self.batch_size, 1), config.vocab_size)         next_token_types = ids_tensor([self.batch_size, 1], self.type_voca...

[View in documentation](test_modeling_codegen.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_codegen.py_docs.md)

### `nhello_world`

Occurrences: 1

Context: ...= 'def hello_world():\n    print("Hello World")\n\nhello_world()\n\n'              output_ids = model.generate(*...

[View in documentation](test_modeling_codegen.py_docs.md)

### `nhellow_world`

Occurrences: 1

Context: ...  'def hello_world():\n    print("Hello World")\n\nhellow_world()',             'def greet(name):\n    print(f"He...

[View in documentation](test_modeling_codegen.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...ode(outputs_tt, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...otary_dim=4,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    hidden_size=32,         rotary_dim=4,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.par...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_paddings`

Occurrences: 2

Context: ...el.generate(input_ids=inputs_non_padded)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_codegen.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ...del.generate(input_ids=input_ids, do_sample=True, num_return_sequences=5)         output_seq_tt = model.generate(       ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ken_type_ids, next_token_types], dim=-1)          output_from_no_past = model(next_input_ids, token_type_ids=next_token...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_from_past`

Occurrences: 10

Context: ...next_token_type_ids)["last_hidden_state"]         output_from_past = model(next_tokens, token_type_ids=next_token_ty...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_from_past_slice`

Occurrences: 6

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ..."Hello World")\n\nhello_world()\n\n'              output_ids = model.generate(**inputs, do_sample=False)      ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded)    ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_seq`

Occurrences: 2

Context: ...tokenized.token_type_ids.to(torch_device)         output_seq = model.generate(input_ids=input_ids, do_sample=T...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_seq_strs`

Occurrences: 2

Context: ...le=True, num_return_sequences=5         )         output_seq_strs = tokenizer.batch_decode(output_seq, skip_special...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_seq_tt`

Occurrences: 2

Context: ..., do_sample=True, num_return_sequences=5)         output_seq_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_seq_tt_strs`

Occurrences: 3

Context: ...ode(output_seq, skip_special_tokens=True)         output_seq_tt_strs = tokenizer.batch_decode(output_seq_tt, skip_spec...

[View in documentation](test_modeling_codegen.py_docs.md)

### `output_str`

Occurrences: 4

Context: ...l.generate(**inputs, do_sample=False)             output_str = tokenizer.batch_decode(output_ids)[0]          ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...input_ids, token_type_ids=token_type_ids)         outputs_no_past = model(input_ids, token_type_ids=token_type_ids,...

[View in documentation](test_modeling_codegen.py_docs.md)

### `outputs_tt`

Occurrences: 2

Context: ...ntion_mask"].to(torch_device),         )          outputs_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_codegen.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ..._type_ids=token_type_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids, token_type_ids=token_type_ids)...

[View in documentation](test_modeling_codegen.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...e PAD Token = EOS Token = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_to...

[View in documentation](test_modeling_codegen.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1      def prepare_config_and_inpu...

[View in documentation](test_modeling_codegen.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_codegen.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...        model.to(torch_device)          tokenizer.padding_side = "left"          # Define PAD Token = EOS Token ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_codeg...

[View in documentation](test_modeling_codegen.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...nForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": CodeGenModel, ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...      self.pad_token_id = vocab_size - 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_codegen.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_codegen.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_codegen.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_codegen.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_codegen.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...formers.testing_utils import backend_manual_seed, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_codegen.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_codegen.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...t(name):"]          inputs = tokenizer(sentences, return_tensors="pt", padding=True)         input_ids = inputs["i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...enizer("def hello_world():", return_tensors="pt", return_token_type_ids=True)         input_ids = tokenized.input_ids.to(...

[View in documentation](test_modeling_codegen.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...  vocab_size=256,         hidden_size=32,         rotary_dim=4,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_codegen.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_codegen_model(self):         conf...

[View in documentation](test_modeling_codegen.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_codegen.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_codegen.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...eturn_labels)         return inputs_dict      def setUp(self):         self.model_tester = CodeGenModelTe...

[View in documentation](test_modeling_codegen.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...ch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         batch_out_sentence_tt = tokenizer.b...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ..., gradient_checkpointing=True)      @slow     def test_batch_generation(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_gradient_checkpointing`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_codegen_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_codegen_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_codegen_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_model_att_mask_past`

Occurrences: 1

Context: ...k_codegen_model_past(*config_and_inputs)      def test_codegen_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_model_past`

Occurrences: 1

Context: ..._check_codegen_model(*config_and_inputs)      def test_codegen_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_codegen_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_codegen_sample`

Occurrences: 1

Context: ...l(output_str, expected_output)      @slow     def test_codegen_sample(self):         tokenizer = self.cached_tokenizer ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..., config_class=CodeGenConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_lm_generate_codegen`

Occurrences: 1

Context: ...Salesforce/codegen-350M-mono")      @slow     def test_lm_generate_codegen(self):         tokenizer = self.cached_tokenizer ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...salLM} if is_torch_available() else {}     )      test_missing_keys = False      # special case for DoubleHeads model...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/codegen-3...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_codegen.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_codegen.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...deGenConfig, is_torch_available from transformers.testing_utils import backend_manual_seed, require_torch, slow, ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...uts_no_past) + 1)          output, past = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_codegen.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_codegen.py_docs.md)

### `token_type_ids`

Occurrences: 45

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import AutoTokenizer, Code...

[View in documentation](test_modeling_codegen.py_docs.md)

### `torch_device`

Occurrences: 22

Context: ... import backend_manual_seed, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_codegen.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import CodeGenConfig, is_torch_available from tra...

[View in documentation](test_modeling_codegen.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import CodeGenConfig, is_torch_available from transformers.testing_utils import backend_manual_seed, require_torch, slow, ...

[View in documentation](test_modeling_codegen.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_codegen.py_docs.md)

### `type_vocab_size`

Occurrences: 8

Context: ...0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_codegen.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_codegen.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ializer_range=self.initializer_range,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_codegen.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_codegen.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_codegen.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=256,         hidden_size...

[View in documentation](test_modeling_codegen.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_codegen.py_docs.md)

### `vocab_size`

Occurrences: 16

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=256,         hidden_size=32,         rotary_dim=4...

[View in documentation](test_modeling_codegen.py_docs.md)

