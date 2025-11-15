# Keywords: test_modeling_gpt_neo.py

**File**: `tests/models/gpt_neo/test_modeling_gpt_neo.py`
**Keywords extracted**: 169

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...test_missing_keys = False      # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `GPTNeoConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import GPTNeoConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `GPTNeoModelLanguageGenerationTest`

Occurrences: 1

Context: ..._probs[:, :, 5, :2] == 0))   @require_torch class GPTNeoModelLanguageGenerationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `GPTNeoModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GPTNeoModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `GPTNeoModelTester`

Occurrences: 2

Context: ...lassification,         GPTNeoModel,     )   class GPTNeoModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GPT Neo model."""  import unittest from functools...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eoModel,     )   class GPTNeoModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `_get_hidden_states`

Occurrences: 2

Context: ...and_inputs, gradient_checkpointing=True)      def _get_hidden_states(self):         return torch.tensor(             [...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...     # special case for DoubleHeads model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             GPTNeoModel,           ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...ward pass         output, past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypotheti...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `attention_types`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         attention_types=[[["global", "local"], 1]],         num_attention...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `attn_probs`

Occurrences: 6

Context: ...mask = (1.0 - attention_mask) * -10000.0          attn_probs = layer(hidden_states, attention_mask=attention_m...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         non_pa...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `batch_out_sentence`

Occurrences: 2

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `batch_size`

Occurrences: 27

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      self.num_choices = num_choices         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ... model."""  import unittest from functools import cached_property  from transformers import GPTNeoConfig, is_torch_...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `config_and_inputs`

Occurrences: 20

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GPTNeoConfig, n_embd=37)      def test_config(sel...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = GPTNeoModelTester(self)         self.config_tester = ConfigTester(self, config_class=GPTNeoConfig, n...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_gpt_neo_for_question_answering(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_for_sequence_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_gpt_neo_for_sequence_classification(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_gpt_neo_for_token_classification(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_model`

Occurrences: 2

Context: ...g.vocab_size = 300         return config      def create_and_check_gpt_neo_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gpt_neo_model_attention_mask_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_model_past`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_gpt_neo_model_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_gpt_neo_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_gpt_neo_model_past_large_inputs(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...           output_ids = model.generate(input_ids, do_sample=False)             self.assertListEqual(output_id...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...n = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_token_id = model.config....

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...lection of essays by the late author,             expected_output_ids = [464, 3290, 12, 3380, 4866, 286, 262, 1492, 11,...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `expected_output_sentence`

Occurrences: 3

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little bit of...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...cal_attn_probs(self):         model = GPTNeoModel.from_pretrained("valhalla/gpt-neo-random-tiny").eval()         la...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `functools`

Occurrences: 1

Context: ...e PyTorch GPT Neo model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...on_types=self.attention_types,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ig, input_ids, input_mask, token_type_ids, *args, gradient_checkpointing=False     ):         model = GPTNeoForCausalLM(co...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ..._enable()             else:                 model.gradient_checkpointing_disable()             input_ids = torch.tensor([[464, 329...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()         model.to(torch_device)          result ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         attentio...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...odel.h[1].attn.attention.to(torch_device)         hidden_states = self._get_hidden_states()         hidden_states...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `ids_tensor`

Occurrences: 18

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `input_ids`

Occurrences: 51

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `input_mask`

Occurrences: 18

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `inputs_non_padded`

Occurrences: 3

Context: ...ntion_mask"].to(torch_device),         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...al"], 1]],         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ..._property  from transformers import GPTNeoConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...        tokenizer = self.tokenizer          torch.manual_seed(0)         tokenized = tokenizer("Today is a nice...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `mask_tokens`

Occurrences: 5

Context: ...size, seq_length, _ = hidden_states.shape         mask_tokens = 2         attention_mask = torch.ones(batch_siz...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `max_length`

Occurrences: 2

Context: ..._padded = model.generate(input_ids=inputs_padded, max_length=model.config.max_length - num_paddings)          ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         window_size=7,         type_vocab_si...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `mc_token_ids`

Occurrences: 7

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `model`

Occurrences: 69

Context: ...License. """Testing suite for the PyTorch GPT Neo model."""  import unittest from functools import cached...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "EleutherAI/gpt-neo-1.3B"         model = GPTNe...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `model_tester`

Occurrences: 19

Context: ...rn inputs_dict      def setUp(self):         self.model_tester = GPTNeoModelTester(self)         self.config_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...r = ConfigTester(self, config_class=GPTNeoConfig, n_embd=37)      def test_config(self):         self.conf...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...t.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_gpt_neo_model_past(sel...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...oken_type_ids, next_token_types], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...elf.batch_size, 3], self.type_vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_token_type_ids`

Occurrences: 4

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_token_type_ids = torch.cat([token_type_ids, next_token_types], d...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_token_types`

Occurrences: 6

Context: ...((self.batch_size, 1), config.vocab_size)         next_token_types = ids_tensor([self.batch_size, 1], self.type_voca...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...tention_types=[[["global", "local"], 1]],         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...   num_layers=self.num_hidden_layers,             num_heads=self.num_attention_heads,             max_positio...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         attention_types=[[["global", "local"],...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.par...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             num_layers=self.num_hidden_layers,             num_heads=sel...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `num_paddings`

Occurrences: 2

Context: ...el.generate(input_ids=inputs_non_padded)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...yer(hidden_states, attention_mask=attention_mask, output_attentions=True)[-1]          # the last 2 tokens are masked...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ken_type_ids, next_token_types], dim=-1)          output_from_no_past = model(next_input_ids, token_type_ids=next_token...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_from_past`

Occurrences: 10

Context: ...next_token_type_ids)["last_hidden_state"]         output_from_past = model(next_tokens, token_type_ids=next_token_ty...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_from_past_slice`

Occurrences: 6

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...16, 262, 2739, 1772, 11]  # fmt: skip             output_ids = model.generate(input_ids, do_sample=False)     ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded)    ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...model.generate(input_ids, do_sample=True)         output_str = tokenizer.decode(output_ids[0], skip_special_to...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...input_ids, token_type_ids=token_type_ids)         outputs_no_past = model(input_ids, token_type_ids=token_type_ids,...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ..._type_ids=token_type_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids, token_type_ids=token_type_ids)...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...e PAD Token = EOS Token = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_to...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1         self.attention_types = a...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...    tokenizer = self.tokenizer          tokenizer.padding_side = "left"          # Define PAD Token = EOS Token ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ze, self.seq_length, self.hidden_size))         # past_key_values is not implemented         # self.parent.assertEq...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...  self.attention_types = attention_types      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... tokenized = tokenizer("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...r("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_ids = tokenized.input_ids.to(...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_gpt_neo_model(self):         conf...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `seq_length`

Occurrences: 17

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `sequence_labels`

Occurrences: 8

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...eturn_labels)         return inputs_dict      def setUp(self):         self.model_tester = GPTNeoModelTes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...     output_str = tokenizer.decode(output_ids[0], skip_special_tokens=True)          EXPECTED_OUTPUT_STR = "Today is a ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ..._type_ids)         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...tput_str, EXPECTED_OUTPUT_STR)      @slow     def test_batch_generation(self):         model = self.model         tokeniz...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...f, config_class=GPTNeoConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_gradient_checkpointing`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_gpt_neo_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_gpt_neo_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_gpt_neo_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_model_att_mask_past`

Occurrences: 1

Context: ...k_gpt_neo_model_past(*config_and_inputs)      def test_gpt_neo_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_model_past`

Occurrences: 1

Context: ..._check_gpt_neo_model(*config_and_inputs)      def test_gpt_neo_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_gpt_neo_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_question_answering_model`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_gpt_neo_question_answering_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_sample`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_gpt_neo_sample(self):         model = self.model         tokeniz...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_sequence_classification_model`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_gpt_neo_sequence_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_gpt_neo_token_classification_model`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_gpt_neo_token_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_lm_generate_gpt_neo`

Occurrences: 1

Context: ...ned("EleutherAI/gpt-neo-1.3B")      @slow     def test_lm_generate_gpt_neo(self):         for checkpointing in [True, False]...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_local_attn_probs`

Occurrences: 1

Context: ...          device=torch_device,         )      def test_local_attn_probs(self):         model = GPTNeoModel.from_pretraine...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_missing_keys = False      # special case for DoubleHeads model...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_model_from_pretrained(self):         model_name = "EleutherAI/gpt-neo-1...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...PTNeoConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...uts_no_past) + 1)          output, past = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `token_type_ids`

Occurrences: 45

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `tokenizer`

Occurrences: 16

Context: ...").to(torch_device)      @cached_property     def tokenizer(self):         return GPT2Tokenizer.from_pretrain...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `torch`

Occurrences: 26

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         GPT2Token...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `torch_device`

Occurrences: 22

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ttest from functools import cached_property  from transformers import GPTNeoConfig, is_torch_available from tran...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import GPTNeoConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...indow_size=7,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...on_embeddings=512,         window_size=7,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch GPT Neo model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...eddings=self.max_position_embeddings,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `vocab_size`

Occurrences: 17

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

### `window_size`

Occurrences: 7

Context: ...0.1,         max_position_embeddings=512,         window_size=7,         type_vocab_size=16,         type_seque...

[View in documentation](test_modeling_gpt_neo.py_docs.md)

