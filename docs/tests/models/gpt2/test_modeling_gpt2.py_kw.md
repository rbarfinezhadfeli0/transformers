# Keywords: test_modeling_gpt2.py

**File**: `tests/models/gpt2/test_modeling_gpt2.py`
**Keywords extracted**: 137

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...test_modeling_common...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `DeepMind`

Occurrences: 4

Context: ...arch_gpt2(self):         article = (             "DeepMind Technologies is a British artificial intelligence...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `DoubleHeads`

Occurrences: 1

Context: ...s=False):         # Overwritten: special case for DoubleHeads model         inputs_dict = super()._prepare_for_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `GPT2ModelLanguageGenerationTest`

Occurrences: 1

Context: ...original_all_model_classes   @require_torch class GPT2ModelLanguageGenerationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `GPT2ModelTest`

Occurrences: 1

Context: ..._attention_mask,         )   @require_torch class GPT2ModelTest(CausalLMModelTest, unittest.TestCase):     # `all...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `GPT2ModelTester`

Occurrences: 2

Context: ...  GPT2Model,         GPT2Tokenizer,     )   class GPT2ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ean-up as much as possible GPU memory occupied by PyTorch         cleanup(torch_device, gc_collect=True)   ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...h class GPT2ModelTest(CausalLMModelTest, unittest.TestCase):     # `all_model_classes` is overwritten becaus...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...       causal_lm_class = GPT2LMHeadModel      def __init__(         self,         parent,         use_token_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...    model_tester_class = GPT2ModelTester      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `_test_lm_generate_gpt2_helper`

Occurrences: 5

Context: ...  cleanup(torch_device, gc_collect=True)      def _test_lm_generate_gpt2_helper(         self,         gradient_checkpointing=Fal...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `all_model_classes`

Occurrences: 15

Context: ...est(CausalLMModelTest, unittest.TestCase):     # `all_model_classes` is overwritten because of `GPT2DoubleHeadsModel`...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...       "mc_token_ids": mc_token_ids,             "attention_mask": multiple_choice_input_mask,             "token_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...etrained(             "gpt2", device_map={"": 0}, attn_implementation="flash_attention_2", dtype=torch.float16         ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = GPT2Model         causal_lm_class = GPT2LMHeadM...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `batch_decode`

Occurrences: 9

Context: ...=20         )         output_seq_strs = tokenizer.batch_decode(output_seq, skip_special_tokens=True)         out...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `batch_out_sentence`

Occurrences: 6

Context: ...=model.config.max_length - num_paddings)          batch_out_sentence = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `batch_out_sentence_tt`

Occurrences: 4

Context: ...decode(outputs, skip_special_tokens=True)         batch_out_sentence_tt = tokenizer.batch_decode(outputs_tt, skip_special...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...puts:             mc_token_ids = ids_tensor([self.batch_size, self.num_choices], self.seq_length)             ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...e():         base_model_class = GPT2Model         causal_lm_class = GPT2LMHeadModel      def __init__(         self...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...e_ids, input_mask, sequence_labels, token_labels, choice_labels) = (             super().prepare_config_and_input...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `config_and_inputs`

Occurrences: 11

Context: ..., self.num_choices], self.seq_length)             config_and_inputs = (                 config,                 input...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/contrastive-search",     ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...2LMHeadModel.from_pretrained(             "gpt2", device_map={"": 0}, attn_implementation="flash_attention_2",...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...ip         output_ids = model.generate(input_ids, do_sample=False, max_length=20)         if verify_outputs: ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...decoder(self):         # Extra function: used in `encoder_decoder` tests         (             config,             ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...are_config_and_inputs(extra_inputs=True)          encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `eos_token`

Occurrences: 3

Context: ... = "left"         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer(texts, return_tensors...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...         model.config.pad_token_id = model.config.eos_token_id          # use different length sentences to test...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ..._2 = tokenizer.batch_decode(output_fa_2)          expected_output = [             "<|endoftext|><|endoftext|><|endo...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...tion of West and West Streets.\n\nThe dog         expected_output_ids = [464, 3290, 373, 1043, 287, 257, 2214, 1474, 26...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `expected_output_sentence`

Occurrences: 6

Context: ...put_padded[0], skip_special_tokens=True)          expected_output_sentence = [             "Hello, my dog is a little bit of...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `expected_outputs`

Occurrences: 2

Context: ...output_seq_tt, skip_special_tokens=True)          expected_outputs = Expectations(             {                 ("r...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `extra_inputs`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(         self, extra_inputs=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_generate_padd...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...LMModelTester from ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...puts=True,     ):         model = GPT2LMHeadModel.from_pretrained(             "openai-community/gpt2",            ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      def _test_lm_generate_gpt2_helper(    ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...community/contrastive-search",         )          generated_text = gpt2_tokenizer.batch_decode(outputs, skip_speci...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...oice_labels,             )          config = self.get_config(             scale_attn_by_inverse_layer_idx=scal...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...: skip         EXPECTED_OUTPUT = expected_outputs.get_expectation()         self.assertEqual(output_str, EXPECTED_O...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...st_lm_generate_gpt2_helper(         self,         gradient_checkpointing=False,         reorder_and_upcast_attn=False,    ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `gradient_checkpointing_disable`

Occurrences: 1

Context: ...pointing_enable()         else:             model.gradient_checkpointing_disable()         model.to(torch_device)          # The d...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()         else:             model.gradient_checkp...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ts_tensor([self.batch_size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([se...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...rom ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `input_ids`

Occurrences: 60

Context: ...bleHeadsModel` uses extra inputs         (config, input_ids, token_type_ids, input_mask, sequence_labels, tok...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...nputs         (config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels) = ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ..._type_ids, _, _, _, _ = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `inputs_non_padded`

Occurrences: 6

Context: ...ds,             max_length=20,         )          inputs_non_padded = tokenizer(sentences[0], return_tensors="pt").in...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `inputs_padded`

Occurrences: 4

Context: ..."attention_mask"][-1].long().sum().item()         inputs_padded = tokenizer(sentences[1], return_tensors="pt").in...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...unittest  import pytest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...2")         model.to(torch_device)          torch.manual_seed(0)         tokenized = tokenizer("Today is a nice...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `max_length`

Occurrences: 15

Context: ..._ids = model.generate(input_ids, do_sample=False, max_length=20)         if verify_outputs:             self.a...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...         output_native = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_native = toke...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `mc_labels`

Occurrences: 1

Context: ...e,                 )                 inputs_dict["mc_labels"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `mc_logits`

Occurrences: 1

Context: ...     ),         )         self.assertEqual(result.mc_logits.shape, (self.model_tester.batch_size, self.model_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `mc_token_ids`

Occurrences: 6

Context: ...)         )          if extra_inputs:             mc_token_ids = ids_tensor([self.batch_size, self.num_choices],...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...er      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # Overwritten: spe...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `model_tester`

Occurrences: 24

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.num_choices, self.m...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...  else {}     )     test_missing_keys = False     model_tester_class = GPT2ModelTester      def _prepare_for_class(sel...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...odel_tester.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.model_t...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 3

Context: ...el.to(torch_device)         model.eval()          multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.model_te...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...odel_tester.num_choices, -1).contiguous()         multiple_choice_token_type_ids = (             token_type_ids.unsqueeze(1).expan...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `new_full`

Occurrences: 4

Context: ...orch.cat(             [                 input_ids.new_full((input_ids.shape[0], input_ids.shape[1] - 1), 0),...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `non_padded_sentence`

Occurrences: 4

Context: ...ode(outputs_tt, skip_special_tokens=True)         non_padded_sentence = tokenizer.decode(output_non_padded[0], skip_spe...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `num_choices`

Occurrences: 11

Context: ... parent,         use_token_type_ids=True,         num_choices=4,         **kwargs,     ):         super().__ini...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `num_paddings`

Occurrences: 4

Context: ...ut_ids=inputs_non_padded, max_length=20)          num_paddings = inputs_non_padded.shape[-1] - inputs["attention...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `num_return_sequences`

Occurrences: 2

Context: ...del.generate(input_ids=input_ids, do_sample=True, num_return_sequences=5, max_length=20)         output_seq_tt = model.g...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `original_all_model_classes`

Occurrences: 6

Context: ... fails this test, non-standard class         self.original_all_model_classes = self.all_model_classes         self.all_model_c...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...2, 13, 198, 198, 464, 3290,]  # fmt: skip         output_ids = model.generate(input_ids, do_sample=False, max_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_native`

Occurrences: 5

Context: ...return_tensors="pt", padding=True).to(0)          output_native = model.generate(**inputs, max_new_tokens=20, do_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_non_padded`

Occurrences: 4

Context: ..._tensors="pt").input_ids.to(torch_device)         output_non_padded = model.generate(input_ids=inputs_non_padded, max...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_padded`

Occurrences: 4

Context: ..._tensors="pt").input_ids.to(torch_device)         output_padded = model.generate(input_ids=inputs_padded, max_len...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_seq`

Occurrences: 2

Context: ...tokenized.token_type_ids.to(torch_device)         output_seq = model.generate(input_ids=input_ids, do_sample=T...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_seq_strs`

Occurrences: 2

Context: ...turn_sequences=5, max_length=20         )         output_seq_strs = tokenizer.batch_decode(output_seq, skip_special...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_seq_tt`

Occurrences: 2

Context: ...e, num_return_sequences=5, max_length=20)         output_seq_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_seq_tt_strs`

Occurrences: 3

Context: ...ode(output_seq, skip_special_tokens=True)         output_seq_tt_strs = tokenizer.batch_decode(output_seq_tt, skip_spec...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...input_ids, do_sample=True, max_length=20)         output_str = tokenizer.decode(output_ids[0], skip_special_to...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `outputs_tt`

Occurrences: 4

Context: ...e),             max_length=20,         )          outputs_tt = model.generate(             input_ids=input_ids...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...tokenizer.padding_side = "left"         tokenizer.pad_token = tokenizer.eos_token          inputs = tokenizer...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ..._token = tokenizer.eos_token         model.config.pad_token_id = model.config.eos_token_id          # use differ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `padded_sentence`

Occurrences: 4

Context: ..._non_padded[0], skip_special_tokens=True)         padded_sentence = tokenizer.decode(output_padded[0], skip_special...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...this is a very long sentence"]          tokenizer.padding_side = "left"         tokenizer.pad_token = tokenizer....

[View in documentation](test_modeling_gpt2.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...odel.generate(             input_ids,             penalty_alpha=0.6,             top_k=4,             max_length=...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...ble()         else ()     )     # We need to set `pipeline_model_mapping` because we overwrite `all_model_classes`     pip...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 7

Context: ...)         self.num_choices = num_choices      def prepare_config_and_inputs(         self, extra_inputs=False, scale_attn_by_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...er_and_upcast_attn         return config      def prepare_config_and_inputs_for_common(self):         # Overwritten: we want `token_type...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 1

Context: ..._ids}         return config, inputs_dict      def prepare_config_and_inputs_for_decoder(self):         # Extra function: used in `encoder...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...tions under the License.  import unittest  import pytest  from transformers import is_torch_available from...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 11

Context: ...uts=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         # Overwritten: `GPT2DoubleHe...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tations,     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         # Overwritten: special case for D...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ... tokenized = tokenizer("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_i...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...r("Today is a nice day and", return_tensors="pt", return_token_type_ids=True)         input_ids = tokenized.input_ids.to(...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 11

Context: ...fig_and_inputs(         self, extra_inputs=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ..._tensor([self.batch_size, self.num_choices], self.seq_length)             config_and_inputs = (               ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ...  (config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels) = (             sup...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `skip_special_tokens`

Occurrences: 12

Context: ...     output_str = tokenizer.decode(output_ids[0], skip_special_tokens=True)          token_type_ids = tokenized.token_t...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...anguageGenerationTest(unittest.TestCase):     def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...utput_native, expected_output)      @slow     def test_batch_generation(self):         model = GPT2LMHeadModel.from_pretr...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_batch_generation_2heads`

Occurrences: 1

Context: ...ed_sentence, padded_sentence])      @slow     def test_batch_generation_2heads(self):         model = GPT2DoubleHeadsModel.from_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_contrastive_search_gpt2`

Occurrences: 1

Context: ... manuel: remove this in v4.62.0     @slow     def test_contrastive_search_gpt2(self):         article = (             "DeepMind ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_flash_attn_2_generate_padding_left`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_generate_padding_left(self):         """         Overwriting the common...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_gpt2_double_lm_head_model`

Occurrences: 1

Context: ...            )         return inputs_dict      def test_gpt2_double_lm_head_model(self):         # extra test: model-specific class...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_gpt2_reorder_and_upcast_attn`

Occurrences: 1

Context: ...        )         result.loss.backward()      def test_gpt2_reorder_and_upcast_attn(self):         # extra test: model-specific flag ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_gpt2_sample`

Occurrences: 1

Context: ...dx=True, verify_outputs=False)      @slow     def test_gpt2_sample(self):         tokenizer = GPT2Tokenizer.from_pre...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_gpt2_scale_attn_by_inverse_layer_idx`

Occurrences: 1

Context: ...ch_size, self.model_tester.num_choices))      def test_gpt2_scale_attn_by_inverse_layer_idx(self):         # extra test: model-specific flag ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_lm_generate_gpt2`

Occurrences: 1

Context: ...tolist(), expected_output_ids)      @slow     def test_lm_generate_gpt2(self):         self._test_lm_generate_gpt2_helper...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_lm_generate_gpt2_with_gradient_checkpointing`

Occurrences: 1

Context: ...test_lm_generate_gpt2_helper()      @slow     def test_lm_generate_gpt2_with_gradient_checkpointing(self):         self._test_lm_generate_gpt2_helper...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_lm_generate_gpt2_with_reorder_and_upcast_attn`

Occurrences: 1

Context: ...r(gradient_checkpointing=True)      @slow     def test_lm_generate_gpt2_with_reorder_and_upcast_attn(self):         self._test_lm_generate_gpt2_helper...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_lm_generate_gpt2_with_scale_attn_by_inverse_layer_idx`

Occurrences: 1

Context: ...(reorder_and_upcast_attn=True)      @slow     def test_lm_generate_gpt2_with_scale_attn_by_inverse_layer_idx(self):         self._test_lm_generate_gpt2_helper...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_missing_keys = False     model_tester_class = GPT2ModelTester ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...rt CausalLMModelTest, CausalLMModelTester from ...test_modeling_common import floats_tensor, ids_tensor   if is_torch_av...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 2

Context: ...        )         result.loss.backward()      def test_training_gradient_checkpointing(self):         # overwritten: GPT2DoubleHeadsMode...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...lasses = self.original_all_model_classes      def test_training_gradient_checkpointing_use_reentrant(self):         # overwritten: GPT2DoubleHeadsMode...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...lasses = self.original_all_model_classes      def test_training_gradient_checkpointing_use_reentrant_false(self):         # overwritten: GPT2DoubleHeadsMode...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...ids, token_type_ids, input_mask, sequence_labels, token_labels, choice_labels) = (             super().prepare_c...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `token_type_ids`

Occurrences: 32

Context: ...el` uses extra inputs         (config, input_ids, token_type_ids, input_mask, sequence_labels, token_labels, choic...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...t_ids,             penalty_alpha=0.6,             top_k=4,             max_length=256,             trust_...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `torch`

Occurrences: 14

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import (         GPT2Doubl...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `torch_device`

Occurrences: 27

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...he License.  import unittest  import pytest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ... top_k=4,             max_length=256,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import pytest  from transformers import is_torch...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...f __init__(         self,         parent,         use_token_type_ids=True,         num_choices=4,         **kwargs,   ...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `verify_outputs`

Occurrences: 3

Context: ...   scale_attn_by_inverse_layer_idx=False,         verify_outputs=True,     ):         model = GPT2LMHeadModel.from...

[View in documentation](test_modeling_gpt2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... = ids_tensor([self.batch_size, self.seq_length], vocab_size=2)          return (             config,         ...

[View in documentation](test_modeling_gpt2.py_docs.md)

