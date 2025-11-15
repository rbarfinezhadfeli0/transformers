# Keywords: test_modeling_gptj.py

**File**: `tests/models/gptj/test_modeling_gptj.py`
**Keywords extracted**: 172

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...ort torch      from transformers import (         AutoTokenizer,         GPTJForCausalLM,         GPTJForQuestion...

[View in documentation](test_modeling_gptj.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gptj.py_docs.md)

### `DeepMind`

Occurrences: 7

Context: ...arch_gptj(self):         article = (             "DeepMind Technologies is a British artificial intelligence...

[View in documentation](test_modeling_gptj.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...rue          return False      # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_gptj.py_docs.md)

### `GPTJConfig`

Occurrences: 3

Context: ...ense.   import unittest  from transformers import GPTJConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_gptj.py_docs.md)

### `GPTJModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class GPTJModelLanguageGenerationTest(unittest.TestCase):     @tooslow     def test_lm_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `GPTJModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GPTJModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_gptj.py_docs.md)

### `GPTJModelTester`

Occurrences: 2

Context: ...eClassification,         GPTJModel,     )   class GPTJModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gptj.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_gptj.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_gptj.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (GPTJModel, G...

[View in documentation](test_modeling_gptj.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...GPTJModel,     )   class GPTJModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gptj.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...     # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_gptj.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (GPTJModel, GPTJForCausalLM, GPTJForS...

[View in documentation](test_modeling_gptj.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...ward pass         output, past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypotheti...

[View in documentation](test_modeling_gptj.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_gptj.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ...paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         batch_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `batch_out_sentence`

Occurrences: 3

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_gptj.py_docs.md)

### `batch_out_sentence_tt`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         batch_out_sentence_tt = tokenizer.batch_decode(outputs_tt, skip_special...

[View in documentation](test_modeling_gptj.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_gptj.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...um_choices         self.scope = None         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_gptj.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_gptj.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_gptj.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = GPTJModelTester(self)         self.config_tester = ConfigTester(self, config_class=GPTJConfig, n_e...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_gptj_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_gptj_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_gptj_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gptj_model_attention_mask_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_gptj_model_past`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_gptj_model_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_gptj_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gptj_model_past_large_inputs(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/contrastive-search",     ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...           output_ids = model.generate(input_ids, do_sample=False)             self.assertListEqual(output_id...

[View in documentation](test_modeling_gptj.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...n = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_token_id = model.config....

[View in documentation](test_modeling_gptj.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_gptj.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...a loyal companion, and it is a friend             expected_output_ids = [464, 3290, 318, 257, 582, 338, 1266, 1545, 13,...

[View in documentation](test_modeling_gptj.py_docs.md)

### `expected_output_sentence`

Occurrences: 3

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little over a...

[View in documentation](test_modeling_gptj.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ow due to GPU OOM         model = GPTJForCausalLM.from_pretrained("EleutherAI/gpt-j-6B", revision="float16", dtype=...

[View in documentation](test_modeling_gptj.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...-community/contrastive-search",         )         generated_text = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_gptj.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...   rotary_dim=self.rotary_dim,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ig, input_ids, input_mask, token_type_ids, *args, gradient_checkpointing=False     ):         model = GPTJForCausalLM(conf...

[View in documentation](test_modeling_gptj.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ..._enable()             else:                 model.gradient_checkpointing_disable()             model.to(torch_device)             ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()         model.to(torch_device)          result ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.0,         attention_probs_dropout_prob=0.0,   ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         rotary_dim=4,         num_hidden_laye...

[View in documentation](test_modeling_gptj.py_docs.md)

### `ids_tensor`

Occurrences: 18

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_gptj.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_gptj.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gptj.py_docs.md)

### `input_ids`

Occurrences: 59

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `input_mask`

Occurrences: 12

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_gptj.py_docs.md)

### `inputs_non_padded`

Occurrences: 3

Context: ...token_type_ids=token_type_ids,         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_gptj.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_gptj.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_gptj.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import GPTJConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_gptj.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_gptj.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...16)         model.to(torch_device)          torch.manual_seed(0)         tokenized = tokenizer("Today is a nice...

[View in documentation](test_modeling_gptj.py_docs.md)

### `max_length`

Occurrences: 3

Context: ..._padded = model.generate(input_ids=inputs_padded, max_length=model.config.max_length - num_paddings)          ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_gptj.py_docs.md)

### `mc_token_ids`

Occurrences: 4

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_gptj.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "EleutherAI/gpt-j-6B"         model = GPTJModel...

[View in documentation](test_modeling_gptj.py_docs.md)

### `model_tester`

Occurrences: 13

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = GPTJModelTester(self)         self.config_teste...

[View in documentation](test_modeling_gptj.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_gptj.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             intermediat...

[View in documentation](test_modeling_gptj.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_gptj.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_gptj.py_docs.md)

### `new_full`

Occurrences: 2

Context: ...orch.cat(             [                 input_ids.new_full((input_ids.shape[0], input_ids.shape[1] - 1), 0),...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...oken_type_ids, next_token_types], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...elf.batch_size, 3], self.type_vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_token_type_ids`

Occurrences: 4

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_token_type_ids = torch.cat([token_type_ids, next_token_types], d...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_token_types`

Occurrences: 6

Context: ...((self.batch_size, 1), config.vocab_size)         next_token_types = ids_tensor([self.batch_size, 1], self.type_voca...

[View in documentation](test_modeling_gptj.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gptj.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...ode(outputs_tt, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...otary_dim=4,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    hidden_size=32,         rotary_dim=4,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.par...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_paddings`

Occurrences: 2

Context: ...el.generate(input_ids=inputs_non_padded)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_gptj.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ...del.generate(input_ids=input_ids, do_sample=True, num_return_sequences=5)         output_seq_tt = model.generate(       ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ken_type_ids, next_token_types], dim=-1)          output_from_no_past = model(next_input_ids, token_type_ids=next_token...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_from_past`

Occurrences: 10

Context: ...next_token_type_ids)["last_hidden_state"]         output_from_past = model(next_tokens, token_type_ids=next_token_ty...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_from_past_slice`

Occurrences: 6

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...90, 340, 318, 257, 1545]  # fmt: skip             output_ids = model.generate(input_ids, do_sample=False)     ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded)    ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_seq`

Occurrences: 2

Context: ...tokenized.token_type_ids.to(torch_device)         output_seq = model.generate(input_ids=input_ids, do_sample=T...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_seq_strs`

Occurrences: 2

Context: ...le=True, num_return_sequences=5         )         output_seq_strs = tokenizer.batch_decode(output_seq, skip_special...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_seq_tt`

Occurrences: 2

Context: ..., do_sample=True, num_return_sequences=5)         output_seq_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_seq_tt_strs`

Occurrences: 3

Context: ...ode(output_seq, skip_special_tokens=True)         output_seq_tt_strs = tokenizer.batch_decode(output_seq_tt, skip_spec...

[View in documentation](test_modeling_gptj.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...model.generate(input_ids, do_sample=True)         output_str = tokenizer.decode(output_ids[0], skip_special_to...

[View in documentation](test_modeling_gptj.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...input_ids, token_type_ids=token_type_ids)         outputs_no_past = model(input_ids, token_type_ids=token_type_ids,...

[View in documentation](test_modeling_gptj.py_docs.md)

### `outputs_tt`

Occurrences: 2

Context: ...ntion_mask"].to(torch_device),         )          outputs_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_gptj.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ..._type_ids=token_type_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids, token_type_ids=token_type_ids)...

[View in documentation](test_modeling_gptj.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...e PAD Token = EOS Token = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_to...

[View in documentation](test_modeling_gptj.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1      def prepare_config_and_inpu...

[View in documentation](test_modeling_gptj.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_gptj.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...gpt-j-6B", revision="float16")          tokenizer.padding_side = "left"          # Define PAD Token = EOS Token ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_gptj_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...odel.generate(             input_ids,             penalty_alpha=0.6,             top_k=4,             max_length=...

[View in documentation](test_modeling_gptj.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_gptj.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_gptj.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...      self.pad_token_id = vocab_size - 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_gptj.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_gptj.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_gptj.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_gptj.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gptj.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_gptj.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     require_torch,     slow,     tooslow,     torch_device, )  from...

[View in documentation](test_modeling_gptj.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_gptj.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...         ]          inputs = tokenizer(sentences, return_tensors="pt", padding=True)         input_ids = inputs["i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...r("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_ids = tokenized.input_ids.to(...

[View in documentation](test_modeling_gptj.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         rotary_dim=4,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_gptj.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_gptj_model(self):         config_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_gptj.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_gptj.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...eturn_labels)         return inputs_dict      def setUp(self):         self.model_tester = GPTJModelTeste...

[View in documentation](test_modeling_gptj.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...ch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         batch_out_sentence_tt = tokenizer.b...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...radient_checkpointing=True)      @tooslow     def test_batch_generation(self):         # Marked as @tooslow due to GPU OO...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...elf, config_class=GPTJConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_contrastive_search_gptj`

Occurrences: 1

Context: ...nuel: remove this in v4.62.0     @tooslow     def test_contrastive_search_gptj(self):         article = (             "DeepMind ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_gradient_checkpointing`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_gptj_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_gptj_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_gptj_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_model_att_mask_past`

Occurrences: 1

Context: ...heck_gptj_model_past(*config_and_inputs)      def test_gptj_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_model_past`

Occurrences: 1

Context: ...and_check_gptj_model(*config_and_inputs)      def test_gptj_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_gptj_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_gptj_sample`

Occurrences: 1

Context: ...ist(), expected_output_ids)      @tooslow     def test_gptj_sample(self):         # Marked as @tooslow due to GPU OO...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_lm_generate_gptj`

Occurrences: 1

Context: ...tionTest(unittest.TestCase):     @tooslow     def test_lm_generate_gptj(self):         # Marked as @tooslow due to GPU OO...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_model_from_pretrained(self):         model_name = "EleutherAI/gpt-j-6B"...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_gptj.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ... tooslow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gptj.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... GPTJConfig, is_torch_available from transformers.testing_utils import (     require_torch,     slow,     tooslow...

[View in documentation](test_modeling_gptj.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...uts_no_past) + 1)          output, past = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_gptj.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_gptj.py_docs.md)

### `token_type_ids`

Occurrences: 45

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_gptj.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_gptj.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...t_ids,             penalty_alpha=0.6,             top_k=4,             max_length=256,             trust_...

[View in documentation](test_modeling_gptj.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_gptj.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...t (     require_torch,     slow,     tooslow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_gptj.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ations under the License.   import unittest  from transformers import GPTJConfig, is_torch_available from transf...

[View in documentation](test_modeling_gptj.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import GPTJConfig, is_torch_available from transformers.testing_utils import (     require_torch,     slow,     tooslow...

[View in documentation](test_modeling_gptj.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ... top_k=4,             max_length=256,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_gptj.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gptj.py_docs.md)

### `type_vocab_size`

Occurrences: 8

Context: ...0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gptj.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest  from transformers import GPTJConfig, is_torch_av...

[View in documentation](test_modeling_gptj.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ializer_range=self.initializer_range,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_gptj.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_gptj.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_gptj.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_gptj.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_gptj.py_docs.md)

### `vocab_size`

Occurrences: 17

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         rotary_dim=4,...

[View in documentation](test_modeling_gptj.py_docs.md)

