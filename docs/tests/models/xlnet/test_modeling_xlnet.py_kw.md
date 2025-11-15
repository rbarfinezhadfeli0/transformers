# Keywords: test_modeling_xlnet.py

**File**: `tests/models/xlnet/test_modeling_xlnet.py`
**Keywords extracted**: 176

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `XLNetConfig`

Occurrences: 3

Context: ... random import unittest  from transformers import XLNetConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `XLNetModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class XLNetModelLanguageGenerationTest(unittest.TestCase):     @slow     def test_lm_gen...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `XLNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XLNetModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `XLNetModelTester`

Occurrences: 2

Context: ...NetLMHeadModel,         XLNetModel,     )   class XLNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...NetModel,     )   class XLNetModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 1

Context: ...yer_hidden_states.shape, expected_shape)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 1

Context: ...am)                 weight.data.fill_(3)      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `_mock_init_weights`

Occurrences: 1

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...t the correct labels for one of them here     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             XLNetModel,            ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...k=input_mask)         result = model(input_ids_1, attention_mask=input_mask)         result = model(input_ids_1, t...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `attentions_item`

Occurrences: 2

Context: ... - prompt_length))          for generated_length, attentions_item in enumerate(attentions):             for iter_at...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `base_model_output`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         base_model_output = model(input_ids_1)         self.parent.assertEq...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `batch_size`

Occurrences: 40

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         mem_len=10,    ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `bi_data`

Occurrences: 4

Context: ...rs=2,         type_sequence_label_size=2,         bi_data=False,         same_length=False,         initial...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...       seed=1,         type_vocab_size=2,         bos_token_id=1,         eos_token_id=2,         pad_token_id=5...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `causal_mask`

Occurrences: 9

Context: ...odel.eval()          # first forward pass         causal_mask = torch.ones(             input_ids_1.shape[0],  ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `clamp_len`

Occurrences: 4

Context: ...        seq_length=7,         mem_len=10,         clamp_len=-1,         reuse_len=15,         is_training=Tru...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `cls_index`

Occurrences: 2

Context: ...       end_positions=sequence_labels,             cls_index=sequence_labels,             is_impossible=is_imp...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `cls_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.cls_logits.shape, (self.batch_size,))         self.parent.as...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...odel_tester = XLNetModelTester(self)         self.config_tester = ConfigTester(self, config_class=XLNetConfig, d_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_use_mems_train`

Occurrences: 2

Context: ...ze)] * self.num_hidden_layers,         )      def create_and_check_use_mems_train(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_base_model`

Occurrences: 2

Context: ...ed)         torch.manual_seed(self.seed)      def create_and_check_xlnet_base_model(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_base_model_with_att_output`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_xlnet_base_model_with_att_output(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_lm_head`

Occurrences: 2

Context: ...ons[0][0].shape, attentions[0][0].shape)      def create_and_check_xlnet_lm_head(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_model_use_mems`

Occurrences: 2

Context: ...elf.parent.assertIsNotNone(outputs.loss)      def create_and_check_xlnet_model_use_mems(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_qa`

Occurrences: 2

Context: ...ze)] * self.num_hidden_layers,         )      def create_and_check_xlnet_qa(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_sequence_classif`

Occurrences: 2

Context: ...ze)] * self.num_hidden_layers,         )      def create_and_check_xlnet_sequence_classif(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `create_and_check_xlnet_token_classif`

Occurrences: 2

Context: ...ze)] * self.num_hidden_layers,         )      def create_and_check_xlnet_token_classif(         self,         config,         input_ids_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `d_inner`

Occurrences: 5

Context: ...n_size=32,         num_attention_heads=4,         d_inner=128,         num_hidden_layers=2,         type_se...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             n_head=self.num_att...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `decoder_past_key_values`

Occurrences: 1

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         self.assertIsInstance(attentions, ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...t_ids = model.generate(input_ids, max_length=200, do_sample=False)         self.assertListEqual(output_ids[0]...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...o need one more                     # else offset+dummy_token when using cache                     model_output...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `end_n_top`

Occurrences: 2

Context: ...tch_size, model.config.start_n_top * model.config.end_n_top)         )         self.parent.assertEqual(      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `end_positions`

Occurrences: 4

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,             cls_index=sequence_l...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `end_top_index`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.end_top_index.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `end_top_log_probs`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.end_top_log_probs.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ype_vocab_size=2,         bos_token_id=1,         eos_token_id=2,         pad_token_id=5,         num_choices=4,...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...for his blessing. """          # fmt: off         expected_output_ids = [             67, 2840, 19, 18, 1484, 20, 965, ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ... if generated_length == 0 else 3                  expected_shape = (batch_size, model_output_length, config.hidden...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `extra`

Occurrences: 1

Context: ...ates):                 # every 2nd tensor is from extra stream                 if i % 2 != 0:            ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lnet/xlnet-base-cased"         model = XLNetModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `generated_length`

Occurrences: 5

Context: ...s), (output_length - prompt_length))          for generated_length, iter_hidden_states in enumerate(hidden_states): ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...th], self.type_vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...ab_size=99,         cutoffs=[10, 50, 80],         hidden_size=32,         num_attention_heads=4,         d_inne...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...en_states_for_generate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `ids_tensor`

Occurrences: 11

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...bi_data=False,         same_length=False,         initializer_range=0.05,         seed=1,         type_vocab_size=2, ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ... range(train_size // batch_size + 1):             input_ids = input_ids_1[i : (i + 1) * batch_size]          ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `input_ids_q`

Occurrences: 12

Context: ...mask([self.batch_size, self.seq_length])          input_ids_q = ids_tensor([self.batch_size, self.seq_length + ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ..., self.seq_length], self.type_vocab_size)         input_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids_1}         return confi...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `is_impossible`

Occurrences: 2

Context: ...           cls_index=sequence_labels,             is_impossible=is_impossible_labels,             p_mask=input_ma...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `is_impossible_labels`

Occurrences: 14

Context: ...ce_labels = None         lm_labels = None         is_impossible_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t unittest  from transformers import XLNetConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `is_training`

Occurrences: 2

Context: ...      clamp_len=-1,         reuse_len=15,         is_training=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `iter_attentions`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, tuple) for iter_attentions in attentions], [True...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `iter_hidden_states`

Occurrences: 4

Context: ...    self.assertListEqual(             [isinstance(iter_hidden_states, tuple) for iter_hidden_states in hidden_states],...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `key_len`

Occurrences: 1

Context: ...ngth = 7         self.mem_len = 10         # self.key_len = seq_length + mem_len         self.clamp_len = -...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...tput), 2)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `layer_attention`

Occurrences: 2

Context: ...       self.assertListEqual(                     [layer_attention.shape for layer_attention in iter_attentions],   ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `layer_hidden_states`

Occurrences: 2

Context: ...           # check hidden size             for i, layer_hidden_states in enumerate(iter_hidden_states):                ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `lm_labels`

Occurrences: 14

Context: ...ast token          sequence_labels = None         lm_labels = None         is_impossible_labels = None       ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...lf):         random.seed(self.seed)         torch.manual_seed(self.seed)      def create_and_check_xlnet_base_m...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `mask_emb`

Occurrences: 1

Context: ..."r_r_bias", "r_s_bias", "r_w_bias", "seg_embed", "mask_emb"]:             if hasattr(module, param) and geta...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...m          output_ids = model.generate(input_ids, max_length=200, do_sample=False)         self.assertListEqua...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `mem_len`

Occurrences: 7

Context: ...     batch_size=14,         seq_length=7,         mem_len=10,         clamp_len=-1,         reuse_len=15,  ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...ere     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_input_length`

Occurrences: 4

Context: ...er_attentions in attentions_item:                 model_input_length = prompt_length                  # for first item...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "xlnet/xlnet-base-cased"         model = XLNetM...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_output_length`

Occurrences: 3

Context: ...               if i % 2 != 0:                     model_output_length = 1                 else:                     # f...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `model_tester`

Occurrences: 26

Context: ...sitions"] = torch.zeros(                     self.model_tester.batch_size, dtype=torch.long, device=torch_device...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             n_head=self.num_attention_heads,             d_inner=sel...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...ds,             d_inner=self.d_inner,             n_layer=self.num_hidden_layers,             mem_len=self....

[View in documentation](test_modeling_xlnet.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `next_tokens`

Occurrences: 3

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ffs=[10, 50, 80],         hidden_size=32,         num_attention_heads=4,         d_inner=128,         num_hidden_layers...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `num_choices`

Occurrences: 2

Context: ...  eos_token_id=2,         pad_token_id=5,         num_choices=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...m_attention_heads=4,         d_inner=128,         num_hidden_layers=2,         type_sequence_label_size=2,         bi...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             num_labels=self.type_sequence_label_size,             bos_to...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...model(input_ids_1, target_mapping=target_mapping, output_attentions=True)["attentions"]          self.parent.assertEq...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...ch_device)          # second forward pass         output_from_no_past = model(next_input_ids, perm_mask=causal_mask)["l...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...rm_mask=causal_mask)["last_hidden_state"]         output_from_past = model(next_tokens, mems=mems, perm_mask=single_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_from_past_slice`

Occurrences: 2

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ... the Virgin Mary. He is asked to perform          output_ids = model.generate(input_ids, max_length=200, do_sa...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `output_length`

Occurrences: 4

Context: ...  self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=False     ):         self.asse...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `outputs_cache`

Occurrences: 4

Context: ...ask = torch.triu(causal_mask, diagonal=0)         outputs_cache = model(input_ids_1, use_mems=True, perm_mask=cau...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `outputs_conf`

Occurrences: 2

Context: ...1, use_mems=False, perm_mask=causal_mask)         outputs_conf = model(input_ids_1)          self.parent.assertT...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `outputs_no_cache`

Occurrences: 2

Context: ..._1, use_mems=True, perm_mask=causal_mask)         outputs_no_cache = model(input_ids_1, use_mems=False, perm_mask=ca...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `p_mask`

Occurrences: 1

Context: ...  is_impossible=is_impossible_labels,             p_mask=input_mask,         )          result_with_labels...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...  bos_token_id=1,         eos_token_id=2,         pad_token_id=5,         num_choices=4,     ):         self.par...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `perm_mask`

Occurrences: 18

Context: ...e, self.seq_length + 1], self.vocab_size)         perm_mask = torch.zeros(             self.batch_size,      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": X...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...oken_id = 5         self.num_choices = 4      def prepare_config_and_inputs(self):         input_ids_1 = ids_tensor([self.bat...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ze)] * self.num_hidden_layers,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `prompt_length`

Occurrences: 7

Context: ...enerate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=False     ):   ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...          model_input_length = 3                  query_length = prompt_length + generated_length + 1           ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `r_r_bias`

Occurrences: 1

Context: ...          for param in ["q", "k", "v", "o", "r", "r_r_bias", "r_s_bias", "r_w_bias", "seg_embed", "mask_emb"...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `r_s_bias`

Occurrences: 1

Context: ...r param in ["q", "k", "v", "o", "r", "r_r_bias", "r_s_bias", "r_w_bias", "seg_embed", "mask_emb"]:          ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `r_w_bias`

Occurrences: 1

Context: ..."q", "k", "v", "o", "r", "r_r_bias", "r_s_bias", "r_w_bias", "seg_embed", "mask_emb"]:             if hasatt...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `random`

Occurrences: 3

Context: ...ions and # limitations under the License.  import random import unittest  from transformers import XLNetCo...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `result_with_labels`

Occurrences: 6

Context: ...l()          result = model(input_ids_1)          result_with_labels = model(             input_ids_1,             sta...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...tputs = model(input_ids=input_ids, labels=labels, return_dict=True)             self.parent.assertIsNone(output...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `reuse_len`

Occurrences: 4

Context: ...        mem_len=10,         clamp_len=-1,         reuse_len=15,         is_training=True,         use_labels=...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_xlnet_base_model(self):         s...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `same_length`

Occurrences: 4

Context: ...ence_label_size=2,         bi_data=False,         same_length=False,         initializer_range=0.05,         se...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `seg_embed`

Occurrences: 1

Context: ...", "o", "r", "r_r_bias", "r_s_bias", "r_w_bias", "seg_embed", "mask_emb"]:             if hasattr(module, par...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `segment_ids`

Occurrences: 14

Context: ..._size, self.seq_length], self.vocab_size)         segment_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `seq_length`

Occurrences: 22

Context: ...f,         parent,         batch_size=14,         seq_length=7,         mem_len=10,         clamp_len=-1,     ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `sequence_labels`

Occurrences: 22

Context: ...ng[:, 0, -1] = 1.0  # predict last token          sequence_labels = None         lm_labels = None         is_imposs...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = XLNetModelTest...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `set_seed`

Occurrences: 8

Context: ...os_token_id=self.eos_token_id,         )      def set_seed(self):         random.seed(self.seed)         tor...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `single_mask`

Occurrences: 2

Context: ...ask = torch.triu(causal_mask, diagonal=0)         single_mask = torch.ones(input_ids_1.shape[0], 1, 1, dtype=to...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `start_n_top`

Occurrences: 4

Context: ...p_log_probs.shape, (self.batch_size, model.config.start_n_top))         self.parent.assertEqual(result.start_to...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `start_positions`

Occurrences: 4

Context: ...els = model(             input_ids_1,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `start_top_index`

Occurrences: 1

Context: ...rt_n_top))         self.parent.assertEqual(result.start_top_index.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `start_top_log_probs`

Occurrences: 1

Context: ...shape, ())         self.parent.assertEqual(result.start_top_log_probs.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `target_mapping`

Occurrences: 16

Context: ...0  # Previous tokens don't see last token         target_mapping = torch.zeros(             self.batch_size,      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...f, config_class=XLNetConfig, d_inner=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_lm_generate_xlnet_base_cased`

Occurrences: 1

Context: ...erationTest(unittest.TestCase):     @slow     def test_lm_generate_xlnet_base_cased(self):         model = XLNetLMHeadModel.from_pret...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...attentions),                 )      @slow     def test_model_from_pretrained(self):         model_name = "xlnet/xlnet-base-cas...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...radients in attentions or hidden states")     def test_retain_grad_hidden_states_attentions(self):         return      # overwrite from test_...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_seq_classification_use_mems_train`

Occurrences: 1

Context: ...xlnet_model_use_mems(*config_and_inputs)      def test_seq_classification_use_mems_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_base_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_xlnet_base_model(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_base_model_use_mems`

Occurrences: 1

Context: ...eck_xlnet_base_model(*config_and_inputs)      def test_xlnet_base_model_use_mems(self):         # checking that in auto-regressive...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_base_model_with_att_output`

Occurrences: 1

Context: ...check_use_mems_train(*config_and_inputs)      def test_xlnet_base_model_with_att_output(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_lm_head`

Occurrences: 1

Context: ...odel_with_att_output(*config_and_inputs)      def test_xlnet_lm_head(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_qa`

Occurrences: 1

Context: ..._xlnet_token_classif(*config_and_inputs)      def test_xlnet_qa(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_sequence_classif`

Occurrences: 1

Context: ..._check_xlnet_lm_head(*config_and_inputs)      def test_xlnet_sequence_classif(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `test_xlnet_token_classif`

Occurrences: 1

Context: ...net_sequence_classif(*config_and_inputs)      def test_xlnet_token_classif(self):         self.model_tester.set_seed()      ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...XLNetConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_xlnet.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...cache) + 1)          output, mems = outputs_cache.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `token_labels`

Occurrences: 13

Context: ... None         is_impossible_labels = None         token_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `token_type_ids`

Occurrences: 4

Context: ...k=input_mask)         result = model(input_ids_1, token_type_ids=segment_ids)         result = model(input_ids_1) ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `tokenizer_name`

Occurrences: 2

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `torch`

Occurrences: 22

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         XLNetForM...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `total_loss`

Occurrences: 2

Context: ...possible=is_impossible_labels,         )          total_loss, mems = result_with_labels.to_tuple()          re...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `train_size`

Occurrences: 2

Context: ...l.to(torch_device)         model.train()          train_size = input_ids_1.shape[0]          batch_size = 4   ...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...the License.  import random import unittest  from transformers import XLNetConfig, is_torch_available from trans...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import XLNetConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_xlnet.py_docs.md)

### `type_sequence_label_size`

Occurrences: 6

Context: ...d_inner=128,         num_hidden_layers=2,         type_sequence_label_size=2,         bi_data=False,         same_length=Fal...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...  initializer_range=0.05,         seed=1,         type_vocab_size=2,         bos_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...itations under the License.  import random import unittest  from transformers import XLNetConfig, is_torch_a...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...den_states, prompt_length, output_length, config, use_cache=False     ):         self.assertIsInstance(hidden...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...  reuse_len=15,         is_training=True,         use_labels=True,         vocab_size=99,         cutoffs=[10,...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `use_mems`

Occurrences: 3

Context: ...nal=0)         outputs_cache = model(input_ids_1, use_mems=True, perm_mask=causal_mask)         outputs_no_c...

[View in documentation](test_modeling_xlnet.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...s_training=True,         use_labels=True,         vocab_size=99,         cutoffs=[10, 50, 80],         hidden_...

[View in documentation](test_modeling_xlnet.py_docs.md)

