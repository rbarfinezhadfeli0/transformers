# Keywords: test_modeling_umt5.py

**File**: `tests/models/umt5/test_modeling_umt5.py`
**Keywords extracted**: 141

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...onal as F      from transformers import (         AutoTokenizer,         UMT5EncoderModel,         UMT5ForConditi...

[View in documentation](test_modeling_umt5.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_umt5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_umt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_umt5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_umt5.py_docs.md)

### `NllbMoe`

Occurrences: 1

Context: ...ad token in between         # this is because for NllbMoe the position_ids are prepared such that         #...

[View in documentation](test_modeling_umt5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_umt5.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (UMT5Model, U...

[View in documentation](test_modeling_umt5.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 1

Context: ...his model)         if pipeline_test_case_name == "TokenClassificationPipelineTests" and not tokenizer_name.endswith("Fast"):        ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `UMT5Config`

Occurrences: 5

Context: ...rt copy import unittest  from transformers import UMT5Config, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_umt5.py_docs.md)

### `UMT5EncoderOnlyModelTest`

Occurrences: 2

Context: ...ing_t5.T5EncoderOnlyModelTest with T5->UMT5 class UMT5EncoderOnlyModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_umt5.py_docs.md)

### `UMT5EncoderOnlyModelTester`

Occurrences: 2

Context: ...g_t5.T5EncoderOnlyModelTester with T5->UMT5 class UMT5EncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `UMT5ModelTest`

Occurrences: 1

Context: ...utputs["loss"].size(), ())   @require_torch class UMT5ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_umt5.py_docs.md)

### `UMT5ModelTester`

Occurrences: 2

Context: ...est_modeling_t5.T5ModelTester with T5->UMT5 class UMT5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `Umt5IntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class Umt5IntegrationTest(unittest.TestCase):     @slow     @unittest.skip(...

[View in documentation](test_modeling_umt5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ster with T5->UMT5 class UMT5ModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_umt5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ntion_mask(self):         for model_class in self.all_generative_model_classes:             config, input_dict = self.model_test...

[View in documentation](test_modeling_umt5.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (UMT5Model, UMT5ForConditionalGenerat...

[View in documentation](test_modeling_umt5.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_umt5.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...    input_ids,         decoder_input_ids,         attention_mask=None,         decoder_attention_mask=None,     ):...

[View in documentation](test_modeling_umt5.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...pad><pad>",         ]         filling = tokenizer.batch_decode(generated_ids)         self.assertEqual(filling, ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_umt5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_umt5.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ..._with_sequence_classification_head(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_umt5.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...r = UMT5EncoderOnlyModelTester(self)         self.config_tester = ConfigTester(self, config_class=UMT5Config, d_m...

[View in documentation](test_modeling_umt5.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_umt5.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...d=self.decoder_start_token_id,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_umt5.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 4

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_model_fp16_forward(         self,         config,         input_dict...

[View in documentation](test_modeling_umt5.py_docs.md)

### `create_and_check_with_sequence_classification_head`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_with_sequence_classification_head(         self,         config,         input_dict...

[View in documentation](test_modeling_umt5.py_docs.md)

### `create_and_check_with_token_classification_head`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_with_token_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_umt5.py_docs.md)

### `d_ff`

Occurrences: 12

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...ze=166,  # t5 forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 9

Context: ...r_input_ids,         attention_mask=None,         decoder_attention_mask=None,     ):         if attention_mask is None:  ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 20

Context: ... self,         config,         input_ids,         decoder_input_ids,         attention_mask=None,         decoder_att...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_seq_length`

Occurrences: 6

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For common tests         is_training...

[View in documentation](test_modeling_umt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_umt5.py_docs.md)

### `dropout_rate`

Occurrences: 12

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_umt5.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...        config = self.get_config()         config.encoder_attention_heads = config.num_attention_heads         input_dict =...

[View in documentation](test_modeling_umt5.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_umt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_umt5.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_umt5.py_docs.md)

### `encoder_seq_length`

Occurrences: 12

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For co...

[View in documentation](test_modeling_umt5.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_umt5.py_docs.md)

### `feature_extractor_name`

Occurrences: 2

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_umt5.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..."""          model = UMT5ForConditionalGeneration.from_pretrained("google/umt5-small", return_dict=True).to(torch_d...

[View in documentation](test_modeling_umt5.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ng.assert_close(input_ids, EXPECTED_IDS)          generated_ids = model.generate(input_ids.to(torch_device))     ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...amp(self.pad_token_id + 1)          config = self.get_config()         config.encoder_attention_heads = config...

[View in documentation](test_modeling_umt5.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def get_pipeline_config(self):         return UMT5Config(             voc...

[View in documentation](test_modeling_umt5.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...tion_mask=True,         use_labels=False,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_umt5.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_umt5.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_umt5.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_umt5.py_docs.md)

### `input_dict`

Occurrences: 9

Context: ...ention_heads = config.num_attention_heads         input_dict = self.prepare_inputs_dict(config, input_ids, dec...

[View in documentation](test_modeling_umt5.py_docs.md)

### `input_ids`

Occurrences: 45

Context: ...nputs_dict(         self,         config,         input_ids,         decoder_input_ids,         attention_mas...

[View in documentation](test_modeling_umt5.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...mt5-small", use_fast=False, legacy=False)         input_text = [             "Bonjour monsieur <extra_id_0> bi...

[View in documentation](test_modeling_umt5.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...nfig_and_inputs_for_common(self):         config, inputs_dict = self.prepare_config_and_inputs()         return...

[View in documentation](test_modeling_umt5.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ... # UMT5ForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_umt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 8

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      test_missing_keys = True     # The sm...

[View in documentation](test_modeling_umt5.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 2

Context: ...y` (where this test fails for this model)     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...rt unittest  from transformers import UMT5Config, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._seq_length=7,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_umt5.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `lm_labels`

Occurrences: 1

Context: ...ion_mask,         decoder_attention_mask,         lm_labels,     ):         model = UMT5Model(config=config) ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_umt5.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_umt5.py_docs.md)

### `model_architecture`

Occurrences: 2

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_umt5.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()          for model_class in (UMT5Model, UMT5ForConditionalGeneration, UMT5...

[View in documentation](test_modeling_umt5.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...del needs higher percentages for CPU/MP tests     model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_umt5.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = UMT5ModelTester(self)      # `QAPipelineTests` ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      # over...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ...use_labels=False,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...utputs["logits"].size(), (self.batch_size, config.num_labels))         self.parent.assertEqual(outputs["loss"]...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_umt5.py_docs.md)

### `num_pad_tokens`

Occurrences: 2

Context: ...        # and the seq_length here is seq_length - num_pad_tokens         # but when using past, there is no way of...

[View in documentation](test_modeling_umt5.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_umt5.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_umt5.py_docs.md)

### `pad_token_id`

Occurrences: 19

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scop...

[View in documentation](test_modeling_umt5.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_umt5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": U...

[View in documentation](test_modeling_umt5.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 4

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_umt5.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...between         # this is because for NllbMoe the position_ids are prepared such that         # all pad tokens h...

[View in documentation](test_modeling_umt5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...mask": decoder_attention_mask,         }      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_umt5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...t_ids)         return config, input_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_umt5.py_docs.md)

### `prepare_inputs_dict`

Occurrences: 2

Context: ...    self.decoder_layers = decoder_layers      def prepare_inputs_dict(         self,         config,         input_ids,...

[View in documentation](test_modeling_umt5.py_docs.md)

### `processor_name`

Occurrences: 2

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "QA...

[View in documentation](test_modeling_umt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 12

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_umt5.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_umt5.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_umt5.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_umt5.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...alGeneration.from_pretrained("google/umt5-small", return_dict=True).to(torch_device)         tokenizer = AutoTo...

[View in documentation](test_modeling_umt5.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...      ]         input_ids = tokenizer(input_text, return_tensors="pt", padding=True).input_ids         # fmt: off ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_umt5.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_umt5.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = UMT5ModelTeste...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test.models.t5.test_modeling_t5.T5ModelTester`

Occurrences: 1

Context: ...ication,         UMT5Model,     )   # Copied from test.models.t5.test_modeling_t5.T5ModelTester with T5->UMT5 class UMT5ModelTester:     def __in...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...lf, config_class=UMT5Config, d_model=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ... else {}     )     is_encoder_decoder = True      test_missing_keys = True     # The small UMT5 model needs higher pe...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 2

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ssification) if is_torch_available() else ()      test_resize_embeddings = False     pipeline_model_mapping = (         { ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_small_integration_test`

Occurrences: 1

Context: ...ansformers/pull/23909 to be merged"     )     def test_small_integration_test(self):         """         For comparison run the...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   # Copied from tests.models....

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_with_sequence_classification_head`

Occurrences: 1

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-4)      def test_with_sequence_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_umt5.py_docs.md)

### `test_with_token_classification_head`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_with_token_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_umt5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... UMT5Config, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_umt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTest`

Occurrences: 1

Context: ...       return config, inputs_dict   # Copied from tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTest with T5->UMT5 class UMT5EncoderOnlyModelTest(Mode...

[View in documentation](test_modeling_umt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTester`

Occurrences: 1

Context: ...entrant_false(self):         pass   # Copied from tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTester with T5->UMT5 class UMT5EncoderOnlyModelTester:  ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `tokenizer_name`

Occurrences: 5

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_umt5.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_umt5.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Auto...

[View in documentation](test_modeling_umt5.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_umt5.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...r the License.  import copy import unittest  from transformers import UMT5Config, is_torch_available from transf...

[View in documentation](test_modeling_umt5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import UMT5Config, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_umt5.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...imitations under the License.  import copy import unittest  from transformers import UMT5Config, is_torch_av...

[View in documentation](test_modeling_umt5.py_docs.md)

### `use_attention_mask`

Occurrences: 7

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=False,         hidden_si...

[View in documentation](test_modeling_umt5.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...utoTokenizer.from_pretrained("google/umt5-small", use_fast=False, legacy=False)         input_text = [      ...

[View in documentation](test_modeling_umt5.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...ng=True,         use_attention_mask=True,         use_labels=False,         hidden_size=32,         num_hidden...

[View in documentation](test_modeling_umt5.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_umt5.py_docs.md)

