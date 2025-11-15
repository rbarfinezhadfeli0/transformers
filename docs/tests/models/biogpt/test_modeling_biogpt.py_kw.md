# Keywords: test_modeling_biogpt.py

**File**: `tests/models/biogpt/test_modeling_biogpt.py`
**Keywords extracted**: 157

---

## Keyword Index

### `BioGpt`

Occurrences: 2

Context: ....test_opt_sequence_classification_model with OPT->BioGpt,opt->biogpt,prepare_config_and_inputs->prepare_co...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptConfig`

Occurrences: 3

Context: ...rt math import unittest  from transformers import BioGptConfig, is_sacremoses_available, is_torch_available from...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptForSequenceClassification`

Occurrences: 6

Context: ...rmers import (         BioGptForCausalLM,         BioGptForSequenceClassification,         BioGptForTokenClassification,         Bi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptForTokenClassification`

Occurrences: 4

Context: ...         BioGptForSequenceClassification,         BioGptForTokenClassification,         BioGptModel,         BioGptTokenizer,   ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptModel`

Occurrences: 8

Context: ...on,         BioGptForTokenClassification,         BioGptModel,         BioGptTokenizer,     )   class BioGptMod...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptModelIntegrationTest`

Occurrences: 1

Context: ....model_tester.num_labels))   @require_torch class BioGptModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BioGptModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptModelTester`

Occurrences: 2

Context: ...oGptModel,         BioGptTokenizer,     )   class BioGptModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `BioGptTokenizer`

Occurrences: 3

Context: ...TokenClassification,         BioGptModel,         BioGptTokenizer,     )   class BioGptModelTester:     def __init_...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BioGPT model."""  import math import unittest  fr...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (BioGptModel,...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...kenizer,     )   class BioGptModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (BioGptModel, BioGptForCausalLM, BioG...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....8826, 5.5325]]]         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         non_pa...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `batch_out_sentence`

Occurrences: 2

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...   for key in model.state_dict():             if "c_proj" in key and "weight" in key:                 self...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=BioGptConfig, hidden_size=37)      def test_confi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = BioGptModelTester(self)         self.config_tester = ConfigTester(self, config_class=BioGptConfig, h...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_biogpt_for_token_classification`

Occurrences: 2

Context: ...n(model.state_dict()[key]) - 0.0), 0.01)      def create_and_check_biogpt_for_token_classification(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_biogpt_model_attention_mask_past`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_biogpt_model_attention_mask_past(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_biogpt_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_biogpt_model_past_large_inputs(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_biogpt_weight_initialization`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def create_and_check_biogpt_weight_initialization(self, config, *args):         model = BioGptModel...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...length=1024,             num_beams=5,             early_stopping=True,         )         output_str = tokenizer.de...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...n = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_token_id = model.config....

[View in documentation](test_modeling_biogpt.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...         model.config.pad_token_id = model.config.eos_token_id         model.generation_config.pad_token_id = mo...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `expected_output_sentence`

Occurrences: 3

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little bit bi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...nput_ids)[0]          vocab_size = 42384          expected_shape = torch.Size((1, 5, vocab_size))         self.ass...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[[-9.5236, -9.8918, ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...neration(self):         model = BioGptForCausalLM.from_pretrained("microsoft/biogpt")         model.to(torch_device...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...oken_id = model.config.eos_token_id         model.generation_config.pad_token_id = model.generation_config.eos_token_...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...ig, input_ids, input_mask, token_type_ids, *args, gradient_checkpointing=False     ):         model = BioGptForCausalLM(co...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          result = model(input_ids, labels=input...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ...uence_classification_model(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `input_mask`

Occurrences: 12

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `inputs_non_padded`

Occurrences: 3

Context: ...            max_new_tokens=10,         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `is_sacremoses_available`

Occurrences: 2

Context: ... unittest  from transformers import BioGptConfig, is_sacremoses_available, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ers import BioGptConfig, is_sacremoses_available, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...t")         model.to(torch_device)          torch.manual_seed(0)         tokenized = tokenizer("COVID-19 is", r...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `math`

Occurrences: 2

Context: ...ng suite for the PyTorch BioGPT model."""  import math import unittest  from transformers import BioGptC...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `max_length`

Occurrences: 3

Context: ..._padded = model.generate(input_ids=inputs_padded, max_length=model.config.max_length - num_paddings)          ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...s["attention_mask"].to(torch_device),             max_new_tokens=10,         )          inputs_non_padded = tokeni...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...el.generate(             **tokenized,             min_length=100,             max_length=1024,             num...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/biogpt"         model = BioGptModel....

[View in documentation](test_modeling_biogpt.py_docs.md)

### `model_std`

Occurrences: 2

Context: ...rgs):         model = BioGptModel(config)         model_std = model.config.initializer_range / math.sqrt(2 * ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `model_tester`

Occurrences: 23

Context: ... else {}     )      def setUp(self):         self.model_tester = BioGptModelTester(self)         self.config_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...fig.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids = input_dict["input_ids"]     ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `next_input_ids`

Occurrences: 6

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `next_tokens`

Occurrences: 7

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...gth=100,             max_length=1024,             num_beams=5,             early_stopping=True,         )    ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `num_paddings`

Occurrences: 2

Context: ...ds=inputs_non_padded, max_new_tokens=10)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...   )          # get two different outputs         output_from_no_past = model(next_input_ids, attention_mask=attn_mask)...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 4

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_from_past`

Occurrences: 6

Context: ...tion_mask=attn_mask)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past, attent...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_from_past_slice`

Occurrences: 5

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...s", return_tensors="pt").to(torch_device)         output_ids = model.generate(             **tokenized,       ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded, max...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...           early_stopping=True,         )         output_str = tokenizer.decode(output_ids[0])          EXPECT...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...e PAD Token = EOS Token = 50256         tokenizer.pad_token = tokenizer.eos_token         model.config.pad_to...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ..._token = tokenizer.eos_token         model.config.pad_token_id = model.config.eos_token_id         model.generat...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...pretrained("microsoft/biogpt")          tokenizer.padding_side = "left"          # Define PAD Token = EOS Token ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...e"]         output_from_past = model(next_tokens, past_key_values=past, attention_mask=attn_mask)["last_hidden_stat...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...size, self.seq_length, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `problem_type`

Occurrences: 1

Context: ...on()         config.num_labels = 3         config.problem_type = "multi_label_classification"         input_ids ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `random_slice_idx`

Occurrences: 6

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...         ]          inputs = tokenizer(sentences, return_tensors="pt", padding=True)         input_ids = inputs["i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `sequence_labels`

Occurrences: 9

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...emoses_available()         else {}     )      def setUp(self):         self.model_tester = BioGptModelTes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...ch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.dec...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...onfig.num_hidden_layers)         for key in model.state_dict():             if "c_proj" in key and "weight" in...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...sification(*config_and_inputs)      @slow     def test_batch_generation(self):         model = BioGptForCausalLM.from_pre...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_generation_beam_search`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_biogpt_generation_beam_search(self):         tokenizer = BioGptTokenizer.from_p...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_gradient_checkpointing`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_biogpt_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_model_att_mask_past`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_biogpt_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_model_past_with_large_inputs`

Occurrences: 1

Context: ...and_inputs, gradient_checkpointing=True)      def test_biogpt_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_sequence_classification_model`

Occurrences: 1

Context: ...uts->prepare_config_and_inputs_for_common     def test_biogpt_sequence_classification_model(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...uts->prepare_config_and_inputs_for_common     def test_biogpt_sequence_classification_model_for_multi_label(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_token_classification_model`

Occurrences: 1

Context: ...eight_initialization(*config_and_inputs)      def test_biogpt_token_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_biogpt_weight_initialization`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_biogpt_weight_initialization(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfig_class=BioGptConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_inference_lm_head_model`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_lm_head_model(self):         model = BioGptForCausalLM.from_pre...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/biogpt"   ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_modeling_opt`

Occurrences: 2

Context: ...otNone(model)      # Copied from tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_mod...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_opt_sequence_classification_model`

Occurrences: 1

Context: ...m tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model with OPT->BioGpt,opt->biogpt,prepare_config_and_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_opt_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...m tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model_for_multi_label with OPT->BioGpt,opt->biogpt,prepare_config_and_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s_available, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_biogpt.py_docs.md)

### `tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model`

Occurrences: 1

Context: ...   self.assertIsNotNone(model)      # Copied from tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model with OPT->BioGpt,opt->biogpt,prepare_config_and_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model_for_multi_label`

Occurrences: 1

Context: ...self.model_tester.num_labels))      # Copied from tests.models.opt.test_modeling_opt.OPTModelTest.test_opt_sequence_classification_model_for_multi_label with OPT->BioGpt,opt->biogpt,prepare_config_and_i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `token_type_ids`

Occurrences: 11

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         BioGptFor...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `torch_device`

Occurrences: 20

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...oGPT model."""  import math import unittest  from transformers import BioGptConfig, is_sacremoses_available, is_...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... is_sacremoses_available, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_biogpt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 6

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... the PyTorch BioGPT model."""  import math import unittest  from transformers import BioGptConfig, is_sacrem...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_biogpt.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_biogpt.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_biogpt.py_docs.md)

