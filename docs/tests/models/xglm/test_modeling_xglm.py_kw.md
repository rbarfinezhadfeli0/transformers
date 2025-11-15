# Keywords: test_modeling_xglm.py

**File**: `tests/models/xglm/test_modeling_xglm.py`
**Keywords extracted**: 160

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_xglm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_xglm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_xglm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_xglm.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...)             )  # the first logits could contain NaNs if it fails      @slow     def test_loss_with_pad...

[View in documentation](test_modeling_xglm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         cleanup(torch_device, gc_collect=True)   ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (XGLMModel, XGLMForCaus...

[View in documentation](test_modeling_xglm.py_docs.md)

### `XGLMConfig`

Occurrences: 3

Context: ...rt math import unittest  from transformers import XGLMConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_xglm.py_docs.md)

### `XGLMForCausalLM`

Occurrences: 10

Context: ...):     import torch      from transformers import XGLMForCausalLM, XGLMModel, XGLMTokenizer   class XGLMModelTester...

[View in documentation](test_modeling_xglm.py_docs.md)

### `XGLMModelLanguageGenerationTest`

Occurrences: 1

Context: ...).test_model_parallelism()   @require_torch class XGLMModelLanguageGenerationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `XGLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XGLMModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_xglm.py_docs.md)

### `XGLMModelTester`

Occurrences: 2

Context: ...XGLMForCausalLM, XGLMModel, XGLMTokenizer   class XGLMModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...l, XGLMTokenizer   class XGLMModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xglm.py_docs.md)

### `_test_lm_generate_xglm_helper`

Occurrences: 3

Context: ...  cleanup(torch_device, gc_collect=True)      def _test_lm_generate_xglm_helper(         self,         gradient_checkpointing=Fal...

[View in documentation](test_modeling_xglm.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...m=37,         activation_function="gelu",         activation_dropout=0.1,         attention_dropout=0.1,         max_p...

[View in documentation](test_modeling_xglm.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...um_attention_heads=4,         ffn_dim=37,         activation_function="gelu",         activation_dropout=0.1,         a...

[View in documentation](test_modeling_xglm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (XGLMModel, XGLMForCausalLM) if is_torch_availa...

[View in documentation](test_modeling_xglm.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...labels=labels_padded).loss          torch.testing.assert_close(loss_non_padded, loss_padded, rtol=1e-3, atol=1e-...

[View in documentation](test_modeling_xglm.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...n="gelu",         activation_dropout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...   num_layers=self.num_hidden_layers,             attention_heads=self.num_attention_heads,             ffn_dim=sel...

[View in documentation](test_modeling_xglm.py_docs.md)

### `attention_mask`

Occurrences: 12

Context: ...ward pass         output, past = model(input_ids, attention_mask=attn_mask).to_tuple()          # create hypotheti...

[View in documentation](test_modeling_xglm.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_xglm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=12)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         non_pa...

[View in documentation](test_modeling_xglm.py_docs.md)

### `batch_out_sentence`

Occurrences: 2

Context: ...ut_ids=inputs_padded, max_new_tokens=12)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_xglm.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_xglm.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...izer_range         self.scope = None         self.bos_token_id = 0         self.eos_token_id = 2         self.pa...

[View in documentation](test_modeling_xglm.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...   for key in model.state_dict():             if "c_proj" in key and "weight" in key:                 self...

[View in documentation](test_modeling_xglm.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=XGLMConfig, n_embd=37)      def test_config(self)...

[View in documentation](test_modeling_xglm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...model_tester = XGLMModelTester(self)         self.config_tester = ConfigTester(self, config_class=XGLMConfig, n_e...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_forward_and_backwards(         self, config, input_ids, input_mask, *ar...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_lm_head_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_xglm_model`

Occurrences: 2

Context: ...inting=gradient_checkpointing,         )      def create_and_check_xglm_model(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_xglm_model_attention_mask_past`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_xglm_model_attention_mask_past(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_xglm_model_past`

Occurrences: 2

Context: ...t_key_values), config.num_hidden_layers)      def create_and_check_xglm_model_past(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_xglm_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_xglm_model_past_large_inputs(self, config, input_ids, input_mask, *args):     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `create_and_check_xglm_weight_initialization`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def create_and_check_xglm_weight_initialization(self, config, *args):         model = XGLMModel(c...

[View in documentation](test_modeling_xglm.py_docs.md)

### `cuda_expectation`

Occurrences: 3

Context: ...f is_torch_greater_or_equal("2.7.0"):             cuda_expectation = (                 "Today is a nice day and the ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...  use_labels=True,         vocab_size=99,         d_model=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_xglm.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ip         output_ids = model.generate(input_ids, do_sample=False, num_beams=1)         if verify_outputs:   ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...= None         self.bos_token_id = 0         self.eos_token_id = 2         self.pad_token_id = 1      def prepar...

[View in documentation](test_modeling_xglm.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...affectionate and loves to play with other         expected_output_ids = [2, 268, 9865, 67, 11, 1988, 57252, 9865, 5, 98...

[View in documentation](test_modeling_xglm.py_docs.md)

### `expected_output_sentence`

Occurrences: 3

Context: ...           }         )         #  fmt: on         expected_output_sentence = expected_output_sentences.get_expectation()    ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `expected_output_sentences`

Occurrences: 2

Context: ...special_tokens=True)          #  fmt: off         expected_output_sentences = Expectations(             {                 ("x...

[View in documentation](test_modeling_xglm.py_docs.md)

### `expected_output_strings`

Occurrences: 2

Context: ...e fresh coffee. This place looks like a"          expected_output_strings = Expectations(             {                 ("x...

[View in documentation](test_modeling_xglm.py_docs.md)

### `ffn_dim`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         ffn_dim=37,         activation_function="gelu",         a...

[View in documentation](test_modeling_xglm.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ... = "facebook/xglm-564M"         model = XGLMModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      def _test_lm_generate_xglm_helper(    ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config(gradient_checkpointing=gradient_checkpointing)   ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...ected_output_sentence = expected_output_sentences.get_expectation()          self.assertListEqual(expected_output_s...

[View in documentation](test_modeling_xglm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 12

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_xglm.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ...pointing_enable()         else:             model.gradient_checkpointing_disable()         model.to(torch_device)         input_id...

[View in documentation](test_modeling_xglm.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()          result = model(input_ids, labels=input...

[View in documentation](test_modeling_xglm.py_docs.md)

### `half_seq_length`

Occurrences: 2

Context: ...e, dtype=torch.long, device=torch_device)         half_seq_length = self.seq_length // 2         attn_mask[:, half_...

[View in documentation](test_modeling_xglm.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...        self.vocab_size = vocab_size         self.hidden_size = d_model         self.num_hidden_layers = num_hi...

[View in documentation](test_modeling_xglm.py_docs.md)

### `ids_tensor`

Occurrences: 9

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_xglm.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_xglm.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `input_mask`

Occurrences: 12

Context: ...f.seq_length], self.vocab_size).clamp(3)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...nput_mask,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,         }...

[View in documentation](test_modeling_xglm.py_docs.md)

### `inputs_non_padded`

Occurrences: 2

Context: ...rch_device), max_new_tokens=12         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_xglm.py_docs.md)

### `inputs_padded`

Occurrences: 2

Context: ...ds=inputs_non_padded, max_new_tokens=12)          inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_xglm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt unittest  from transformers import XGLMConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_xglm.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     is_torch_greater_or_equal,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_xglm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_xglm.py_docs.md)

### `labels_non_padded`

Occurrences: 2

Context: ...    tokenized_non_padded.to(torch_device)         labels_non_padded = tokenized_non_padded.input_ids.clone()         ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `labels_padded`

Occurrences: 4

Context: ...        tokenized_padded.to(torch_device)         labels_padded = tokenized_padded.input_ids.clone()         labe...

[View in documentation](test_modeling_xglm.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_xglm.py_docs.md)

### `loss_non_padded`

Occurrences: 2

Context: ... = tokenized_non_padded.input_ids.clone()         loss_non_padded = model(**tokenized_non_padded, labels=labels_non...

[View in documentation](test_modeling_xglm.py_docs.md)

### `loss_padded`

Occurrences: 2

Context: ..._padded == tokenizer.pad_token_id] = -100         loss_padded = model(**tokenized_padded, labels=labels_padded)...

[View in documentation](test_modeling_xglm.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...m_pretrained("facebook/xglm-564M")          torch.manual_seed(0)         tokenized = tokenizer("Today is a nice...

[View in documentation](test_modeling_xglm.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math import unittest  from transformers import XGLMCon...

[View in documentation](test_modeling_xglm.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...  tokenized_padded = tokenizer(sequence, padding="max_length", max_length=16, return_tensors="pt")         tok...

[View in documentation](test_modeling_xglm.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...n_mask=inputs["attention_mask"].to(torch_device), max_new_tokens=12         )          inputs_non_padded = tokeniz...

[View in documentation](test_modeling_xglm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_xglm.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/xglm-564M"         model = XGLMModel....

[View in documentation](test_modeling_xglm.py_docs.md)

### `model_std`

Occurrences: 2

Context: ...*args):         model = XGLMModel(config)         model_std = model.config.initializer_range / math.sqrt(2 * ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...g_keys = False      def setUp(self):         self.model_tester = XGLMModelTester(self)         self.config_teste...

[View in documentation](test_modeling_xglm.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=XGLMConfig, n_embd=37)      def test_config(self):         self.conf...

[View in documentation](test_modeling_xglm.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_xglm.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=1) ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_xglm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ntion_mask"].to(torch_device)          with torch.no_grad():             outputs = model(input_ids, attenti...

[View in documentation](test_modeling_xglm.py_docs.md)

### `non_padded_sentence`

Occurrences: 2

Context: ...decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_xglm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... d_model=32,         num_hidden_layers=2,         num_attention_heads=4,         ffn_dim=37,         activation_functio...

[View in documentation](test_modeling_xglm.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ..._ids = model.generate(input_ids, do_sample=False, num_beams=1)         if verify_outputs:             self.as...

[View in documentation](test_modeling_xglm.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...       vocab_size=99,         d_model=32,         num_hidden_layers=2,         num_attention_heads=4,         ffn_dim...

[View in documentation](test_modeling_xglm.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             num_layers=self.num_hidden_layers,             attention_hea...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_from_past`

Occurrences: 10

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past)["last_...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_from_past_slice`

Occurrences: 6

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...7, 278, 1581, 72616, 5, 984]  # fmt: skip         output_ids = model.generate(input_ids, do_sample=False, num_...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_non_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded, max...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_padded`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_new...

[View in documentation](test_modeling_xglm.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...e(input_ids, do_sample=True, num_beams=1)         output_str = tokenizer.decode(output_ids[0], skip_special_to...

[View in documentation](test_modeling_xglm.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_xglm.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...id = 0         self.eos_token_id = 2         self.pad_token_id = 1      def prepare_config_and_inputs(         s...

[View in documentation](test_modeling_xglm.py_docs.md)

### `padded_sentence`

Occurrences: 2

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_xglm.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...etrained("facebook/xglm-564M")          tokenizer.padding_side = "left"          # use different length sentence...

[View in documentation](test_modeling_xglm.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.num_hidden_layers)      def create_and_c...

[View in documentation](test_modeling_xglm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...MForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": XGLMModel, "te...

[View in documentation](test_modeling_xglm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...ken_id = 2         self.pad_token_id = 1      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_xglm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...n(model.state_dict()[key]) - 0.0), 0.01)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_xglm.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_xglm.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_xglm.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 2

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_xglm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...,     cleanup,     is_torch_greater_or_equal,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_xglm.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...is_torch_greater_or_equal,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_xglm.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...         ]          inputs = tokenizer(sentences, return_tensors="pt", padding=True)         input_ids = inputs["i...

[View in documentation](test_modeling_xglm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_xglm_model(self):         config_...

[View in documentation](test_modeling_xglm.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 2

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_xglm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...e {}     )     test_missing_keys = False      def setUp(self):         self.model_tester = XGLMModelTeste...

[View in documentation](test_modeling_xglm.py_docs.md)

### `skip_special_tokens`

Occurrences: 4

Context: ...ch_out_sentence = tokenizer.batch_decode(outputs, skip_special_tokens=True)         non_padded_sentence = tokenizer.dec...

[View in documentation](test_modeling_xglm.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...onfig.num_hidden_layers)         for key in model.state_dict():             if "c_proj" in key and "weight" in...

[View in documentation](test_modeling_xglm.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...anguageGenerationTest(unittest.TestCase):     def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_batch_generation(self):         model = XGLMForCausalLM.from_pretr...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_batched_nan_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_batched_nan_fp16(self):         model_name = "facebook/xglm-564M" ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...elf, config_class=XGLMConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_lm_generate_xglm`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_lm_generate_xglm(self):         self._test_lm_generate_xglm_helper...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_lm_generate_xglm_with_gradient_checkpointing`

Occurrences: 1

Context: ...test_lm_generate_xglm_helper()      @slow     def test_lm_generate_xglm_with_gradient_checkpointing(self):         self._test_lm_generate_xglm_helper...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_loss_with_padding`

Occurrences: 1

Context: ...could contain NaNs if it fails      @slow     def test_loss_with_padding(self):         tokenizer = XGLMTokenizer.from_pre...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...usalLM} if is_torch_available() else {}     )     test_missing_keys = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ialization(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/xglm-564M" ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_model_parallelism`

Occurrences: 2

Context: ...ny model as we keep hitting edge cases.")     def test_model_parallelism(self):         super().test_model_parallelism()  ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_gradient_checkpointing`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_xglm_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_lm_head_model`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_xglm_lm_head_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_xglm_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_model_att_mask_past`

Occurrences: 1

Context: ...heck_xglm_model_past(*config_and_inputs)      def test_xglm_model_att_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_model_past`

Occurrences: 1

Context: ...and_check_xglm_model(*config_and_inputs)      def test_xglm_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_model_past_large_inputs`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_xglm_model_past_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_sample`

Occurrences: 1

Context: ...r(gradient_checkpointing=True)      @slow     def test_xglm_sample(self):         tokenizer = XGLMTokenizer.from_pre...

[View in documentation](test_modeling_xglm.py_docs.md)

### `test_xglm_weight_initialization`

Occurrences: 1

Context: ...and_inputs, gradient_checkpointing=True)      def test_xglm_weight_initialization(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xglm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... XGLMConfig, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     is_to...

[View in documentation](test_modeling_xglm.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...uts_no_past) + 1)          output, past = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_xglm.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...cab_size)          # append to next input_ids and token_type_ids         next_input_ids = torch.cat([input_ids, ne...

[View in documentation](test_modeling_xglm.py_docs.md)

### `tokenized_non_padded`

Occurrences: 4

Context: ...= "right"          sequence = "Sequence"          tokenized_non_padded = tokenizer(sequence, return_tensors="pt")       ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `tokenized_padded`

Occurrences: 4

Context: ...n_padded, labels=labels_non_padded).loss          tokenized_padded = tokenizer(sequence, padding="max_length", max_l...

[View in documentation](test_modeling_xglm.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import XGLMForCausalLM, XG...

[View in documentation](test_modeling_xglm.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_xglm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...r the License.  import math import unittest  from transformers import XGLMConfig, is_torch_available from transf...

[View in documentation](test_modeling_xglm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import XGLMConfig, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     is_to...

[View in documentation](test_modeling_xglm.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...imitations under the License.  import math import unittest  from transformers import XGLMConfig, is_torch_av...

[View in documentation](test_modeling_xglm.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...ializer_range=self.initializer_range,             use_cache=True,             bos_token_id=self.bos_token_id,...

[View in documentation](test_modeling_xglm.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...nizer = XGLMTokenizer.from_pretrained(model_name, use_fast=False, padding_side="left")          model = XGLM...

[View in documentation](test_modeling_xglm.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_xglm.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         d_model=32, ...

[View in documentation](test_modeling_xglm.py_docs.md)

### `verify_outputs`

Occurrences: 2

Context: ...lf,         gradient_checkpointing=False,         verify_outputs=True,     ):         model = XGLMForCausalLM.from...

[View in documentation](test_modeling_xglm.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         d_model=32,         num_hidden_layers...

[View in documentation](test_modeling_xglm.py_docs.md)

