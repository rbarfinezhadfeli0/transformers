# Keywords: test_modeling_bert_generation.py

**File**: `tests/models/bert_generation/test_modeling_bert_generation.py`
**Keywords extracted**: 131

---

## Keyword Index

### `BertGenerationConfig`

Occurrences: 3

Context: ...empfile import unittest  from transformers import BertGenerationConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationDecoder`

Occurrences: 6

Context: ...):     import torch      from transformers import BertGenerationDecoder, BertGenerationEncoder, DataCollatorWithFlattenin...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationDecoderIntegrationTest`

Occurrences: 1

Context: ...ice, rtol=1e-4, atol=1e-4)   @require_torch class BertGenerationDecoderIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationEncoder`

Occurrences: 7

Context: ...  from transformers import BertGenerationDecoder, BertGenerationEncoder, DataCollatorWithFlattening   class BertGeneratio...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationEncoderIntegrationTest`

Occurrences: 1

Context: ...dfree, rtol=tol, atol=tol)   @require_torch class BertGenerationEncoderIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationEncoderTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BertGenerationEncoderTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `BertGenerationEncoderTester`

Occurrences: 2

Context: ...rationEncoder, DataCollatorWithFlattening   class BertGenerationEncoderTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `DataCollatorWithFlattening`

Occurrences: 2

Context: ...ort BertGenerationDecoder, BertGenerationEncoder, DataCollatorWithFlattening   class BertGenerationEncoderTester:     def __in...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... position ids as input              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (BertGenerationEncoder,...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ning   class BertGenerationEncoderTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...ion_mask,         **kwargs,     ):         config.add_cross_attention = True         model = BertGenerationEncoder(conf...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...attn",         }          for model_class in self.all_generative_model_classes:             if attn_implementation != "eager" an...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (BertGenerationEncoder, BertGenerationDecoder) ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...er")         self.assertIsNotNone(model)      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `attn_implementation`

Occurrences: 8

Context: ...hes_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """ ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=BertGenerationConfig, hidden_size=37)      def te...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ... = BertGenerationEncoderTester(self)         self.config_tester = ConfigTester(self, config_class=BertGenerationC...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `create_and_check_for_causal_lm`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_for_causal_lm(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...       encoder_attention_mask,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `create_and_check_model_as_decoder`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_model_as_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `data_collator`

Occurrences: 2

Context: ... add position_ids + fa_kwargs                     data_collator = DataCollatorWithFlattening(return_tensors="pt",...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `dummy_attention_mask`

Occurrences: 6

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 d...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `dummy_input_ids`

Occurrences: 5

Context: ... have enough positions for generation             dummy_input_ids = inputs_dict["input_ids"]             if hasattr...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...size, self.seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `encoder_hidden_states`

Occurrences: 16

Context: ...nputs()          config.is_decoder = True         encoder_hidden_states = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...             output = model(input_ids)[0]         expected_shape = torch.Size([1, 8, 1024])         self.assertEqu...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[[0.1775, 0.0083, -0...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `fa_kwargs`

Occurrences: 4

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         """         Overwrit...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ined(self):         model = BertGenerationEncoder.from_pretrained("google/bert_for_seq_generation_L-24_bbc_encoder"...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ..._input_ids[~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ... on position ids.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...e_input_mask=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...            output_hidden_states=True,         )["hidden_states"][0]         output_from_past = model(           ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `ids_tensor`

Occurrences: 7

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...=0.1,         max_position_embeddings=50,         initializer_range=0.02,         use_labels=True,         scope=None...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `input_mask`

Occurrences: 22

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...labels = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ons and # limitations under the License.   import inspect import tempfile import unittest  from transformer...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...eddings=self.max_position_embeddings,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...fig_and_inputs_for_common()             if config.is_encoder_decoder:                 self.skipTest("Model is an encod...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...                   k: t.to(torch_device) if torch.is_tensor(t) else t for k, t in batch.items()              ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...t  from transformers import BertGenerationConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         vocab_...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[dummy_attention_mask.bool()] ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...gits[dummy_attention_mask.bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...chitecture does not support attentions")          max_new_tokens = 30         support_flag = {             "sdpa":...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         initializer_range=0.02,         use_l...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...": "_supports_flash_attn",         }          for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...config, inputs      def setUp(self):         self.model_tester = BertGenerationEncoderTester(self)         self....

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...tester.prepare_config_and_inputs()         config.model_type = "bert"         self.model_tester.create_and_che...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([input_mask, next_mask], dim=-1)     ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...026, 3899, 2003, 10140, 102]])         with torch.no_grad():             output = model(input_ids)[0]      ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...rch.cat([input_mask, next_mask], dim=-1)          output_from_no_past = model(             next_input_ids,             ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...tates=True,         )["hidden_states"][0]         output_from_past = model(             next_tokens,             att...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ttention_mask=encoder_attention_mask,             output_hidden_states=True,         )["hidden_states"][0]         outpu...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...attention_mask.bool()] = config.get_text_config().pad_token_id                  # Main difference to other model...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...tch = data_collator(features)                     padfree_inputs_dict = {                         k: t.to(torch_device)...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...sk,             use_cache=True,         )         past_key_values = outputs.past_key_values          # create hypot...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ationDecoder) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": BertGeneration...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...      model = model_class(config)             if "position_ids" not in inspect.signature(model.forward).paramete...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ... = use_labels         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def prepare_config_and_inputs_for_common(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 5

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ...   # Overwriting to add `is_decoder` flag     def prepare_config_and_inputs_for_generate(self, batch_size=2):         config, inputs = sup...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...tates"][0]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...ed SDPA/flex/eager attention path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `return_flash_attn_kwargs`

Occurrences: 1

Context: ...= DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)                     batch = data_collator(f...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       data_collator = DataCollatorWithFlattening(return_tensors="pt", return_flash_attn_kwargs=True)             ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Drop all keys exce...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...der = True         return config, inputs      def setUp(self):         self.model_tester = BertGeneration...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `support_flag`

Occurrences: 2

Context: ...attentions")          max_new_tokens = 30         support_flag = {             "sdpa": "_supports_sdpa",        ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ations under the License.   import inspect import tempfile import unittest  from transformers import BertGen...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ss=BertGenerationConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...eck_model_as_decoder(*config_and_inputs)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_for_causal_lm`

Occurrences: 1

Context: ...       encoder_attention_mask,         )      def test_for_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_inference_no_head_absolute_embedding`

Occurrences: 2

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head_absolute_embedding(self):         model = BertGenerationEncoder.from...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_model_as_bert`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_as_bert(self):         config, input_ids, input_mask, tok...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_model_as_decoder`

Occurrences: 1

Context: ...ig, input_ids, input_mask, token_labels)      def test_model_as_decoder(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_model_as_decoder_with_default_input_mask`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_model_as_decoder_with_default_input_mask(self):         (             config,             ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._causal_lm(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model = BertGenerationEncoder.from...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ationConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `token_labels`

Occurrences: 14

Context: ...length])          if self.use_labels:             token_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import BertGenerationDecod...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ort inspect import tempfile import unittest  from transformers import BertGenerationConfig, is_torch_available f...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ort BertGenerationConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... License.   import inspect import tempfile import unittest  from transformers import BertGenerationConfig, i...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ttention_mask=encoder_attention_mask,             use_cache=True,         )         past_key_values = outputs...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...dings=50,         initializer_range=0.02,         use_labels=True,         scope=None,     ):         self.par...

[View in documentation](test_modeling_bert_generation.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...aining=True,         use_input_mask=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_bert_generation.py_docs.md)

