# Keywords: test_modeling_xlm.py

**File**: `tests/models/xlm/test_modeling_xlm.py`
**Keywords extracted**: 146

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_xlm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_xlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_xlm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_xlm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `XLMConfig`

Occurrences: 4

Context: ...cense.  import unittest  from transformers import XLMConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_xlm.py_docs.md)

### `XLMModelLanguageGenerationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class XLMModelLanguageGenerationTest(unittest.TestCase):     @slow     def test_lm_gen...

[View in documentation](test_modeling_xlm.py_docs.md)

### `XLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class XLMModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_xlm.py_docs.md)

### `XLMModelTester`

Occurrences: 2

Context: ...g_xlm import create_sinusoidal_embeddings   class XLMModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...soidal_embeddings   class XLMModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_xlm.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 2

Context: ..._for_multiple_choice(*config_and_inputs)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_xlm.py_docs.md)

### `_check_hidden_states_for_generate`

Occurrences: 2

Context: ...onfig, decoder_past_key_values         )      def _check_hidden_states_for_generate(         self, batch_size, hidden_states, prompt_...

[View in documentation](test_modeling_xlm.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...t the correct labels for one of them here     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_xlm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             XLMModel,             X...

[View in documentation](test_modeling_xlm.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ge...

[View in documentation](test_modeling_xlm.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...  model.eval()          result = model(input_ids, attention_mask=input_mask, labels=token_labels)         self.par...

[View in documentation](test_modeling_xlm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...heads=4,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_xlm.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...       use_proj=True,         scope=None,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_xlm.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ..._tensor([self.batch_size], 2).float()             choice_labels = ids_tensor([self.batch_size], self.num_choices)...

[View in documentation](test_modeling_xlm.py_docs.md)

### `cls_index`

Occurrences: 2

Context: ...       end_positions=sequence_labels,             cls_index=sequence_labels,             is_impossible=is_imp...

[View in documentation](test_modeling_xlm.py_docs.md)

### `cls_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.cls_logits.shape, (self.batch_size,))      def create_and_ch...

[View in documentation](test_modeling_xlm.py_docs.md)

### `config_and_inputs`

Occurrences: 16

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_xlm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = XLMModelTester(self)         self.config_tester = ConfigTester(self, config_class=XLMConfig, emb_...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_xlm_for_multiple_choice(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_lm_head`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_xlm_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_model`

Occurrences: 2

Context: ...os_token_id=self.bos_token_id,         )      def create_and_check_xlm_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_qa`

Occurrences: 2

Context: ...ape, (self.batch_size, self.seq_length))      def create_and_check_xlm_qa(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_sequence_classif`

Occurrences: 2

Context: ...lt.cls_logits.shape, (self.batch_size,))      def create_and_check_xlm_sequence_classif(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_simple_qa`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_xlm_simple_qa(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_and_check_xlm_token_classif`

Occurrences: 2

Context: ...ch_size, self.type_sequence_label_size))      def create_and_check_xlm_token_classif(         self,         config,         input_ids,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 2

Context: ... from transformers.models.xlm.modeling_xlm import create_sinusoidal_embeddings   class XLMModelTester:     def __init__(        ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `decoder_past_key_values`

Occurrences: 2

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         # adds PAD dummy token, expected s...

[View in documentation](test_modeling_xlm.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ce         output_ids = model.generate(input_ids, do_sample=False)         self.assertListEqual(output_ids[0]...

[View in documentation](test_modeling_xlm.py_docs.md)

### `emb_dim`

Occurrences: 4

Context: ...            n_special=self.n_special,             emb_dim=self.hidden_size,             n_layers=self.num_h...

[View in documentation](test_modeling_xlm.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_xlm.py_docs.md)

### `end_n_top`

Occurrences: 2

Context: ...tch_size, model.config.start_n_top * model.config.end_n_top)         )         self.parent.assertEqual(      ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `end_positions`

Occurrences: 5

Context: ...model(input_ids, start_positions=sequence_labels, end_positions=sequence_labels)         result = outputs        ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `end_top_index`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.end_top_index.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlm.py_docs.md)

### `end_top_log_probs`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.end_top_log_probs.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlm.py_docs.md)

### `expected_output_ids`

Occurrences: 2

Context: ...ng, device=torch_device)  # the president         expected_output_ids = [             14,             447,             ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if (     ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ebookAI/xlm-mlm-en-2048"         model = XLMModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `gelu_activation`

Occurrences: 5

Context: ...n_type_ids=True,         use_labels=True,         gelu_activation=True,         sinusoidal_embeddings=False,       ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...      vocab_size=99,         n_special=0,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_xlm.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...en_states_for_generate(         self, batch_size, hidden_states, prompt_length, output_length, config, use_cache=...

[View in documentation](test_modeling_xlm.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_xlm.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_xlm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...=512,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=2,         num_choices=4...

[View in documentation](test_modeling_xlm.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `input_lengths`

Occurrences: 13

Context: ...mask([self.batch_size, self.seq_length])          input_lengths = None         if self.use_input_lengths:        ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ..._size, self.seq_length], self.vocab_size)         input_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_xlm.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...input_mask,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "token_type_ids": toke...

[View in documentation](test_modeling_xlm.py_docs.md)

### `is_impossible`

Occurrences: 2

Context: ...           cls_index=sequence_labels,             is_impossible=is_impossible_labels,             p_mask=input_ma...

[View in documentation](test_modeling_xlm.py_docs.md)

### `is_impossible_labels`

Occurrences: 13

Context: ...labels = None         token_labels = None         is_impossible_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_xlm.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort unittest  from transformers import XLMConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_xlm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_lengths=True,         use...

[View in documentation](test_modeling_xlm.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_xlm.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_sequence_label_size=2,         ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_xlm.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...ere     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_xlm.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "FacebookAI/xlm-mlm-en-2048"         model = XL...

[View in documentation](test_modeling_xlm.py_docs.md)

### `model_tester`

Occurrences: 18

Context: ...sitions"] = torch.zeros(                     self.model_tester.batch_size, dtype=torch.long, device=torch_device...

[View in documentation](test_modeling_xlm.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ...HeadModel,     )     from transformers.models.xlm.modeling_xlm import create_sinusoidal_embeddings   class XLMMo...

[View in documentation](test_modeling_xlm.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_xlm.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_xlm.py_docs.md)

### `multiple_choice_token_type_ids`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_token_type_ids = token_type_ids.unsqueeze(1).expand(-1, self.num...

[View in documentation](test_modeling_xlm.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...     n_layers=self.num_hidden_layers,             n_heads=self.num_attention_heads,             dropout=sel...

[View in documentation](test_modeling_xlm.py_docs.md)

### `n_langs`

Occurrences: 6

Context: ...         causal=False,         asm=False,         n_langs=2,         vocab_size=99,         n_special=0,   ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...            emb_dim=self.hidden_size,             n_layers=self.num_hidden_layers,             n_heads=self....

[View in documentation](test_modeling_xlm.py_docs.md)

### `n_special`

Occurrences: 5

Context: ...        n_langs=2,         vocab_size=99,         n_special=0,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_xlm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_dropout_prob=0.1,         atten...

[View in documentation](test_modeling_xlm.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ializer_range=0.02,         num_labels=2,         num_choices=4,         summary_type="last",         use_proj=...

[View in documentation](test_modeling_xlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...     n_special=0,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         hidden_...

[View in documentation](test_modeling_xlm.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...l_size=2,         initializer_range=0.02,         num_labels=2,         num_choices=4,         summary_type="l...

[View in documentation](test_modeling_xlm.py_docs.md)

### `output_ids`

Occurrences: 2

Context: ...not be made for auto-regressive inference         output_ids = model.generate(input_ids, do_sample=False)     ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `output_length`

Occurrences: 6

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         #...

[View in documentation](test_modeling_xlm.py_docs.md)

### `p_mask`

Occurrences: 1

Context: ...  is_impossible=is_impossible_labels,             p_mask=input_mask,         )          result_with_labels...

[View in documentation](test_modeling_xlm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": X...

[View in documentation](test_modeling_xlm.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_xlm.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ....model_tester.parent.assertTrue(torch.equal(model.position_embeddings.weight, sinusoidal_pos_embds))      def test_xlm_...

[View in documentation](test_modeling_xlm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_xlm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_xlm.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if (             pipeline_test_ca...

[View in documentation](test_modeling_xlm.py_docs.md)

### `prompt_length`

Occurrences: 6

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_xlm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_xlm.py_docs.md)

### `result_with_labels`

Occurrences: 6

Context: ...val()          result = model(input_ids)          result_with_labels = model(             input_ids,             start...

[View in documentation](test_modeling_xlm.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_xlm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_xlm_model(self):         config_a...

[View in documentation](test_modeling_xlm.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_le...

[View in documentation](test_modeling_xlm.py_docs.md)

### `sequence_labels`

Occurrences: 22

Context: ...ch_size, self.seq_length], self.n_langs)          sequence_labels = None         token_labels = None         is_imp...

[View in documentation](test_modeling_xlm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = XLMModelTester...

[View in documentation](test_modeling_xlm.py_docs.md)

### `sinusoidal_embeddings`

Occurrences: 6

Context: ...abels=True,         gelu_activation=True,         sinusoidal_embeddings=False,         causal=False,         asm=False,  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `sinusoidal_pos_embds`

Occurrences: 3

Context: ...)         model = XLMModel(config=config)         sinusoidal_pos_embds = torch.empty((config.max_position_embeddings, co...

[View in documentation](test_modeling_xlm.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ... = outputs         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `start_n_top`

Occurrences: 4

Context: ...p_log_probs.shape, (self.batch_size, model.config.start_n_top))         self.parent.assertEqual(result.start_to...

[View in documentation](test_modeling_xlm.py_docs.md)

### `start_positions`

Occurrences: 5

Context: ...el(input_ids)          outputs = model(input_ids, start_positions=sequence_labels, end_positions=sequence_labels)  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `start_top_index`

Occurrences: 1

Context: ...rt_n_top))         self.parent.assertEqual(result.start_top_index.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlm.py_docs.md)

### `start_top_log_probs`

Occurrences: 1

Context: ...shape, ())         self.parent.assertEqual(result.start_top_log_probs.shape, (self.batch_size, model.config.start_n_top...

[View in documentation](test_modeling_xlm.py_docs.md)

### `summary_type`

Occurrences: 5

Context: ...     num_labels=2,         num_choices=4,         summary_type="last",         use_proj=True,         scope=None...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...elf, config_class=XLMConfig, emb_dim=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_lm_generate_xlm_mlm_en_2048`

Occurrences: 1

Context: ...erationTest(unittest.TestCase):     @slow     def test_lm_generate_xlm_mlm_en_2048(self):         model = XLMWithLMHeadModel.from_pr...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...h, config, use_cache         )      @slow     def test_model_from_pretrained(self):         model_name = "FacebookAI/xlm-mlm-e...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_modeling_distilbert`

Occurrences: 1

Context: ...nputs)      # Copied from tests/models/distilbert/test_modeling_distilbert.py with Distilbert->XLM     def test_xlm_model_wi...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_for_multiple_choice`

Occurrences: 1

Context: ...ck_xlm_token_classif(*config_and_inputs)      def test_xlm_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_lm_head`

Occurrences: 1

Context: ...mbeddings.weight, sinusoidal_pos_embds))      def test_xlm_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_xlm_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_model_with_sinusoidal_encodings`

Occurrences: 1

Context: ...deling_distilbert.py with Distilbert->XLM     def test_xlm_model_with_sinusoidal_encodings(self):         config = XLMConfig(sinusoidal_embe...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_qa`

Occurrences: 1

Context: ..._check_xlm_simple_qa(*config_and_inputs)      def test_xlm_qa(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_sequence_classif`

Occurrences: 1

Context: ...ate_and_check_xlm_qa(*config_and_inputs)      def test_xlm_sequence_classif(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_simple_qa`

Occurrences: 1

Context: ...nd_check_xlm_lm_head(*config_and_inputs)      def test_xlm_simple_qa(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `test_xlm_token_classif`

Occurrences: 1

Context: ...xlm_sequence_classif(*config_and_inputs)      def test_xlm_token_classif(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_xlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t XLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_xlm.py_docs.md)

### `tests`

Occurrences: 3

Context: ...        else {}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,  ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...    )          (total_loss,) = result_with_labels.to_tuple()          result_with_labels = model(input_ids, ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `token_labels`

Occurrences: 13

Context: ....n_langs)          sequence_labels = None         token_labels = None         is_impossible_labels = None       ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `token_type_ids`

Occurrences: 19

Context: ...      )  # small variation of seq_length          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_xlm.py_docs.md)

### `torch`

Occurrences: 10

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         XLMForMul...

[View in documentation](test_modeling_xlm.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_xlm.py_docs.md)

### `total_loss`

Occurrences: 2

Context: ...ossible=is_impossible_labels,         )          (total_loss,) = result_with_labels.to_tuple()          result...

[View in documentation](test_modeling_xlm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...tations under the License.  import unittest  from transformers import XLMConfig, is_torch_available from transfo...

[View in documentation](test_modeling_xlm.py_docs.md)

### `transformers.models.xlm.modeling_xlm`

Occurrences: 1

Context: ...Model,         XLMWithLMHeadModel,     )     from transformers.models.xlm.modeling_xlm import create_sinusoidal_embeddings   class XLMMo...

[View in documentation](test_modeling_xlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import XLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_xlm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_xlm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  from transformers import XLMConfig, is_torch_ava...

[View in documentation](test_modeling_xlm.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...den_states, prompt_length, output_length, config, use_cache=False     ):         # adds PAD dummy token, expe...

[View in documentation](test_modeling_xlm.py_docs.md)

### `use_input_lengths`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_lengths=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_xlm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...hs=True,         use_token_type_ids=True,         use_labels=True,         gelu_activation=True,         sinus...

[View in documentation](test_modeling_xlm.py_docs.md)

### `use_proj`

Occurrences: 5

Context: ...m_choices=4,         summary_type="last",         use_proj=True,         scope=None,         bos_token_id=0,...

[View in documentation](test_modeling_xlm.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...ing=True,         use_input_lengths=True,         use_token_type_ids=True,         use_labels=True,         gelu_activ...

[View in documentation](test_modeling_xlm.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...se,         asm=False,         n_langs=2,         vocab_size=99,         n_special=0,         hidden_size=32, ...

[View in documentation](test_modeling_xlm.py_docs.md)

