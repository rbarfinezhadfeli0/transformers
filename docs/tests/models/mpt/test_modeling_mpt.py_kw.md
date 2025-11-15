# Keywords: test_modeling_mpt.py

**File**: `tests/models/mpt/test_modeling_mpt.py`
**Keywords extracted**: 174

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...ort torch      from transformers import (         AutoTokenizer,         MptForCausalLM,         MptForQuestionAn...

[View in documentation](test_modeling_mpt.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 5

Context: ...rt math import unittest  from transformers import BitsAndBytesConfig, MptConfig, is_torch_available from transformers....

[View in documentation](test_modeling_mpt.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_mpt.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...bit=True),         )          dummy_input = torch.LongTensor([[1, 2, 3, 4, 5]]).to(torch_device)          outp...

[View in documentation](test_modeling_mpt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptConfig`

Occurrences: 3

Context: ...est  from transformers import BitsAndBytesConfig, MptConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptConfigTester`

Occurrences: 2

Context: ..._ids}          return config, inputs_dict   class MptConfigTester(ConfigTester):     def __init__(self, parent, con...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptForQuestionAnswering`

Occurrences: 3

Context: ...   AutoTokenizer,         MptForCausalLM,         MptForQuestionAnswering,         MptForSequenceClassification,         Mp...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptForSequenceClassification`

Occurrences: 5

Context: ...ausalLM,         MptForQuestionAnswering,         MptForSequenceClassification,         MptForTokenClassification,         MptMo...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptForTokenClassification`

Occurrences: 4

Context: ...ng,         MptForSequenceClassification,         MptForTokenClassification,         MptModel,     )   @require_torch class M...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptIntegrationTests`

Occurrences: 1

Context: ...ire_torch_accelerator @require_bitsandbytes class MptIntegrationTests(unittest.TestCase):     def test_generation_8k(se...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptModel`

Occurrences: 9

Context: ...ation,         MptForTokenClassification,         MptModel,     )   @require_torch class MptModelTester:    ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptModelTest`

Occurrences: 1

Context: ...super().run_common_tests()   @require_torch class MptModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mpt.py_docs.md)

### `MptModelTester`

Occurrences: 2

Context: ...n,         MptModel,     )   @require_torch class MptModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `__init__`

Occurrences: 3

Context: ... )   @require_torch class MptModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mpt.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             MptModel,             M...

[View in documentation](test_modeling_mpt.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...hidden_states[-1][0, 0, :3]         torch.testing.assert_close(expected_slice, predicted_slice, rtol=1e-3, atol=...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...den_dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_dropout_prob,             n_positi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attention_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...t forward pass         outputs = model(input_ids, attention_mask=torch.ones_like(input_ids), use_cache=True)      ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attn_config`

Occurrences: 3

Context: ...   config = self.config_class(**self.inputs_dict, attn_config={"attn_impl": "flash", "softmax_scale": None})   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attn_impl`

Occurrences: 2

Context: ...lf.config_class(**self.inputs_dict, attn_config={"attn_impl": "flash", "softmax_scale": None})         self.p...

[View in documentation](test_modeling_mpt.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_mpt.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...w_tokens=20)          decoded_outputs = tokenizer.batch_decode(outputs, skip_special_tokens=True)         for i,...

[View in documentation](test_modeling_mpt.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_mpt.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...um_choices         self.scope = None         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_mpt.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...   for key in model.state_dict():             if "c_proj" in key and "weight" in key:                 self...

[View in documentation](test_modeling_mpt.py_docs.md)

### `common_properties`

Occurrences: 2

Context: ...arent, config_class=None, has_text_modality=True, common_properties=None, **kwargs):         super().__init__(parent,...

[View in documentation](test_modeling_mpt.py_docs.md)

### `config_and_inputs`

Occurrences: 23

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          confi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...ter(ConfigTester):     def __init__(self, parent, config_class=None, has_text_modality=True, common_properties=N...

[View in documentation](test_modeling_mpt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = MptModelTester(self)         self.config_tester = MptConfigTester(self, config_class=MptConfig, n...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, *ar...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_mpt_model`

Occurrences: 3

Context: ...,             dtype="float32",         )      def create_and_check_mpt_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_mpt_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_mpt_model_attention_mask_past(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_mpt_model_past`

Occurrences: 2

Context: ...esult.past_key_values), config.n_layers)      def create_and_check_mpt_model_past(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_mpt_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_mpt_model_past_large_inputs(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_mpt_weight_initialization`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def create_and_check_mpt_weight_initialization(self, config, *args):         model = MptModel(co...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_sequence_classification_model`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_sequence_classification_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `create_and_check_token_classification_model`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_token_classification_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `decoded_output`

Occurrences: 4

Context: ...el.generate(**inputs, max_new_tokens=20)          decoded_output = tokenizer.decode(outputs[0], skip_special_token...

[View in documentation](test_modeling_mpt.py_docs.md)

### `decoded_outputs`

Occurrences: 2

Context: ...el.generate(**inputs, max_new_tokens=20)          decoded_outputs = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_mpt.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...id,             dtype=torch.bfloat16,             device_map={"": 0},             quantization_config=BitsAndB...

[View in documentation](test_modeling_mpt.py_docs.md)

### `dummy_input`

Occurrences: 2

Context: ...ytesConfig(load_in_4bit=True),         )          dummy_input = torch.LongTensor([[1, 2, 3, 4, 5]]).to(torch_de...

[View in documentation](test_modeling_mpt.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1         self.pad_token_id = voca...

[View in documentation](test_modeling_mpt.py_docs.md)

### `expected_output`

Occurrences: 6

Context: ...out the \"B\" in",         })  # fmt: off         expected_output = expected_outputs.get_expectation()          inp...

[View in documentation](test_modeling_mpt.py_docs.md)

### `expected_outputs`

Occurrences: 6

Context: ...,         )          input_text = "Hello"         expected_outputs = Expectations({             (None, None): "Hello...

[View in documentation](test_modeling_mpt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ....1309, -0.1562]),             }         )         expected_slice = expected_slices.get_expectation().to(torch_devi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `expected_slices`

Occurrences: 2

Context: ...(dummy_input, output_hidden_states=True)          expected_slices = Expectations(             {                 (No...

[View in documentation](test_modeling_mpt.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...name = "mosaicml/mpt-7b"         model = MptModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config(gradient_checkpointing=gradient_checkpointing)   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `get_expectation`

Occurrences: 4

Context: ...t: off         expected_output = expected_outputs.get_expectation()          inputs = tokenizer(input_text, return_...

[View in documentation](test_modeling_mpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 9

Context: ...size - 1      def prepare_config_and_inputs(self, gradient_checkpointing=False):         input_ids = ids_tensor([self.batc...

[View in documentation](test_modeling_mpt.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          result = model(input_ids, labels=input...

[View in documentation](test_modeling_mpt.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_mpt.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...    def __init__(self, parent, config_class=None, has_text_modality=True, common_properties=None, **kwargs):         ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...    n_heads=self.num_attention_heads,             hidden_dropout=self.hidden_dropout_prob,             attention_d...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_dropout_prob=0.1,         ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=48,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...hidden_states_from_no_past = output_from_no_past["hidden_states"][0]          output_from_past = model(          ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_states_from_no_past`

Occurrences: 2

Context: ...     output_hidden_states=True,         )         hidden_states_from_no_past = output_from_no_past["hidden_states"][0]        ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `hidden_states_from_past`

Occurrences: 3

Context: ...     output_hidden_states=True,         )         hidden_states_from_past = output_from_past["hidden_states"][0]          #...

[View in documentation](test_modeling_mpt.py_docs.md)

### `ids_tensor`

Occurrences: 12

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_mpt.py_docs.md)

### `input_ids`

Occurrences: 37

Context: ...puts(self, gradient_checkpointing=False):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `input_mask`

Occurrences: 16

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...ytesConfig(load_in_4bit=True),         )          input_text = "Hello"         expected_outputs = Expectations...

[View in documentation](test_modeling_mpt.py_docs.md)

### `input_texts`

Occurrences: 2

Context: ...ytesConfig(load_in_4bit=True),         )          input_texts = ["Hello my name is", "Today I am going at the g...

[View in documentation](test_modeling_mpt.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...ask, sequence_labels = config_and_inputs          inputs_dict = {"input_ids": input_ids}          return config...

[View in documentation](test_modeling_mpt.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_mpt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ransformers import BitsAndBytesConfig, MptConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mpt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_mpt.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_mpt.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ttest.skip(reason="For backward compatibility the lm_head is not in the model's state dict on the Hub.")   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `math`

Occurrences: 2

Context: ...ns and # limitations under the License. #  import math import unittest  from transformers import BitsAnd...

[View in documentation](test_modeling_mpt.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...evice)         outputs = model.generate(**inputs, max_new_tokens=20)          decoded_output = tokenizer.decode(ou...

[View in documentation](test_modeling_mpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...=0.1,         attention_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_mpt.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...tCase):     def test_generation_8k(self):         model_id = "mosaicml/mpt-7b-8k"         tokenizer = AutoTo...

[View in documentation](test_modeling_mpt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "mosaicml/mpt-7b"         model = MptModel.from...

[View in documentation](test_modeling_mpt.py_docs.md)

### `model_std`

Occurrences: 2

Context: ... *args):         model = MptModel(config)         model_std = model.config.initializer_range / math.sqrt(2 * ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ... else {}     )      def setUp(self):         self.model_tester = MptModelTester(self)         self.config_tester...

[View in documentation](test_modeling_mpt.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...r = MptConfigTester(self, config_class=MptConfig, n_embd=37)      def test_config(self):         self.conf...

[View in documentation](test_modeling_mpt.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...     n_layers=self.num_hidden_layers,             n_heads=self.num_attention_heads,             hidden_drop...

[View in documentation](test_modeling_mpt.py_docs.md)

### `n_layers`

Occurrences: 3

Context: ...        hidden_size=self.hidden_size,             n_layers=self.num_hidden_layers,             n_heads=self....

[View in documentation](test_modeling_mpt.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ..._dropout=self.attention_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_mpt.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_mpt.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mpt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=48,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_mpt.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_mpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=48,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_mpt.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,     ):         self.par...

[View in documentation](test_modeling_mpt.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...  outputs = model(input_ids, attention_mask=torch.ones_like(input_ids), use_cache=True)         outputs_use_c...

[View in documentation](test_modeling_mpt.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_mpt.py_docs.md)

### `output_from_past`

Occurrences: 8

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past)["last_...

[View in documentation](test_modeling_mpt.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_mpt.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...  attention_mask=next_attention_mask,             output_hidden_states=True,         )         hidden_states_from_no_pas...

[View in documentation](test_modeling_mpt.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...ttention_mask=torch.ones_like(input_ids))         outputs_no_past = model(input_ids, use_cache=False, attention_mas...

[View in documentation](test_modeling_mpt.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...rch.ones_like(input_ids), use_cache=True)         outputs_use_cache_conf = model(input_ids, attention_mask=torch.ones_like...

[View in documentation](test_modeling_mpt.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  self.eos_token_id = vocab_size - 1         self.pad_token_id = vocab_size - 1      def prepare_config_and_inpu...

[View in documentation](test_modeling_mpt.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...ken_id = tokenizer.eos_token_id         tokenizer.padding_side = "left"          inputs = tokenizer(input_texts,...

[View in documentation](test_modeling_mpt.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layers)      def create_and_check_mpt_...

[View in documentation](test_modeling_mpt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...else ()     )      test_missing_keys = False      pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_mpt.py_docs.md)

### `predicted_output`

Occurrences: 2

Context: ...outputs, skip_special_tokens=True)         for i, predicted_output in enumerate(decoded_outputs):             self.a...

[View in documentation](test_modeling_mpt.py_docs.md)

### `predicted_slice`

Occurrences: 2

Context: ...tation().to(torch_device, torch.bfloat16)         predicted_slice = outputs.hidden_states[-1][0, 0, :3]         tor...

[View in documentation](test_modeling_mpt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...      self.pad_token_id = vocab_size - 1      def prepare_config_and_inputs(self, gradient_checkpointing=False):         inpu...

[View in documentation](test_modeling_mpt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...n(model.state_dict()[key]) - 0.0), 0.01)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mpt.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...at16,             device_map={"": 0},             quantization_config=BitsAndBytesConfig(load_in_4bit=True),         ) ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mpt.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mpt.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_mpt.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_deterministic_for_xpu,     require_t...

[View in documentation](test_modeling_mpt.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 2

Context: ...(     Expectations,     require_bitsandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mpt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_mpt.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ire_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_mpt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ctation()          inputs = tokenizer(input_text, return_tensors="pt").to(torch_device)         outputs = model.ge...

[View in documentation](test_modeling_mpt.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...onfig.attn_config.softmax_scale is None)      def run_common_tests(self):         self.test_attn_config_as_dict()   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_mpt.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_mpt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = MptModelTester...

[View in documentation](test_modeling_mpt.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...    decoded_output = tokenizer.decode(outputs[0], skip_special_tokens=True)         self.assertEqual(decoded_output, ex...

[View in documentation](test_modeling_mpt.py_docs.md)

### `softmax_scale`

Occurrences: 2

Context: ....inputs_dict, attn_config={"attn_impl": "flash", "softmax_scale": None})         self.parent.assertTrue(config.at...

[View in documentation](test_modeling_mpt.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...* model.config.n_layers)         for key in model.state_dict():             if "c_proj" in key and "weight" in...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_attn_config_as_dict`

Occurrences: 2

Context: ...t_modality, common_properties, **kwargs)      def test_attn_config_as_dict(self):         config = self.config_class(**self....

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...self, config_class=MptConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_generation(self):         model_id = "mosaicml/mpt-7b"      ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_generation_8k`

Occurrences: 1

Context: ...s MptIntegrationTests(unittest.TestCase):     def test_generation_8k(self):         model_id = "mosaicml/mpt-7b-8k"   ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_generation_batched`

Occurrences: 1

Context: ...tput)      @require_deterministic_for_xpu     def test_generation_batched(self):         model_id = "mosaicml/mpt-7b"      ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...f is_torch_available()         else ()     )      test_missing_keys = False      pipeline_model_mapping = (         {...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_weights(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "mosaicml/mpt-7b"    ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_model_logits`

Occurrences: 1

Context: ...al(predicted_output, expected_output[i])      def test_model_logits(self):         model_id = "mosaicml/mpt-7b"      ...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_model_weights_reload_no_missing_tied_weights`

Occurrences: 1

Context: ...t in the model's state dict on the Hub.")     def test_model_weights_reload_no_missing_tied_weights(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_gradient_checkpointing`

Occurrences: 1

Context: ...classification_model(*config_and_inputs)      def test_mpt_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_mpt_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mpt_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_model_alibi_tensor`

Occurrences: 1

Context: ..._and_check_mpt_model(*config_and_inputs)      def test_mpt_model_alibi_tensor(self):         # test creation of alibi tensor wh...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_model_att_mask_past`

Occurrences: 1

Context: ...check_mpt_model_past(*config_and_inputs)      def test_mpt_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_model_past`

Occurrences: 1

Context: ..._and_check_mpt_model(*config_and_inputs)      def test_mpt_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_mpt_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_sequence_classification_model`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_mpt_sequence_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_token_classification_model`

Occurrences: 1

Context: ...classification_model(*config_and_inputs)      def test_mpt_token_classification_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_mpt_weight_initialization`

Occurrences: 1

Context: ...and_inputs, gradient_checkpointing=True)      def test_mpt_weight_initialization(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mpt.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., MptConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_mpt.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_mpt.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...cab_size)          # append to next input_ids and token_type_ids         next_input_ids = torch.cat([input_ids, ne...

[View in documentation](test_modeling_mpt.py_docs.md)

### `torch`

Occurrences: 29

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_mpt.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mpt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...the License. #  import math import unittest  from transformers import BitsAndBytesConfig, MptConfig, is_torch_av...

[View in documentation](test_modeling_mpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ndBytesConfig, MptConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_mpt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_mpt.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_mpt.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...itations under the License. #  import math import unittest  from transformers import BitsAndBytesConfig, Mpt...

[View in documentation](test_modeling_mpt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ializer_range=self.initializer_range,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_mpt.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...g=True,         use_token_type_ids=False,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_mpt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...e_ids=False,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_mpt.py_docs.md)

### `use_mc_token_ids`

Occurrences: 3

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_mpt.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=False,         use_input_mask=True,         use_l...

[View in documentation](test_modeling_mpt.py_docs.md)

### `vocab_size`

Occurrences: 16

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=48,         num_hidden_la...

[View in documentation](test_modeling_mpt.py_docs.md)

