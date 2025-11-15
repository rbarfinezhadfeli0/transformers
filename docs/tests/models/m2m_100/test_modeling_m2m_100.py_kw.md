# Keywords: test_modeling_m2m_100.py

**File**: `tests/models/m2m_100/test_modeling_m2m_100.py`
**Keywords extracted**: 164

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100Config`

Occurrences: 4

Context: ...property  import pytest  from transformers import M2M100Config, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100Decoder`

Occurrences: 2

Context: ...ansformers.models.m2m_100.modeling_m2m_100 import M2M100Decoder, M2M100Encoder   def prepare_m2m_100_inputs_dict(...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100ForConditionalGeneration`

Occurrences: 10

Context: ...):     import torch      from transformers import M2M100ForConditionalGeneration, M2M100Model, M2M100Tokenizer     from transforme...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100ModelIntegrationTests`

Occurrences: 1

Context: ...ire_sentencepiece @require_tokenizers @slow class M2M100ModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100ModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class M2M100ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `M2M100ModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class M2M100ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch M2M100 model."""  import copy import tempfile imp...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `TranslationPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "TranslationPipelineTests":             # Get `ValueError: Translation requ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...== "TranslationPipelineTests":             # Get `ValueError: Translation requires a `src_lang` and a `tgt_lan...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...on_mask,     }   class M2M100ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `_long_tensor`

Occurrences: 5

Context: ...ve_without_tied_weights(self):         pass   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             M2M100Model,           ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ice=torch_device,         )         torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=TOLERANCE...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             en...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         encoder_layerdrop=0.0,         decod...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...m_pretrained(             "facebook/m2m100_418M", attn_implementation="flash_attention_2", dtype=torch.float16         ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... "</s>",         ]          generated = tokenizer.batch_decode(hypotheses_batch)         assert generated == exp...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import cached_property  import pytest  from transformers import M2M100Co...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-2))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = M2M10...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(             hypotheses_batch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = M2M100ModelTester(self)         self.config_tester = ConfigTester(self, config_class=M2M100Config)  ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = M2M10...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...  decoder_input_ids,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_input_ids`

Occurrences: 17

Context: ...m_100_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None,     decoder_attention_m...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_layerdrop`

Occurrences: 5

Context: ..._prob=0.1,         encoder_layerdrop=0.0,         decoder_layerdrop=0.0,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `default_tokenizer`

Occurrences: 1

Context: ...(unittest.TestCase):     @cached_property     def default_tokenizer(self):         return M2M100Tokenizer.from_pretra...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.ski...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_layerdrop`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         encoder_layerdrop=0.0,         decoder_layerdrop=0.0,         max_p...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...=0.0,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `expected_en`

Occurrences: 4

Context: ...d=tokenizer.get_lang_id("en"),         )          expected_en = [             "</s> __en__ "             "The N...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...         output = model(**inputs_dict)[0]         expected_shape = torch.Size((1, 11, 1024))         self.assertEq...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...         # change to expected output here         expected_slice = torch.tensor(             [[[-0.7780, -0.1676, ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_seq_to_seq_ge...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `forced_bos_token_id`

Occurrences: 2

Context: ...rch_device),             num_beams=5,             forced_bos_token_id=tokenizer.get_lang_id("en"),         )          e...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...d(tmpdirname)             encoder = M2M100Encoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  import pytest  from trans...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...amp(self.pad_token_id + 1)          config = self.get_config()         inputs_dict = prepare_m2m_100_inputs_di...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...dict):         model = M2M100Model(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ecoder_input_ids", None)              wte = model.get_input_embeddings()             if not self.is_encoder_decoder:    ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `get_lang_id`

Occurrences: 2

Context: ...eams=5,             forced_bos_token_id=tokenizer.get_lang_id("en"),         )          expected_en = [        ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="relu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `hypotheses_batch`

Occurrences: 4

Context: ...c_fr, padding=True, return_tensors="pt")          hypotheses_batch = model.generate(             input_ids=dct["inpu...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `input_ids`

Occurrences: 34

Context: ... def prepare_m2m_100_inputs_dict(     config,     input_ids,     decoder_input_ids,     attention_mask=None, ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `inputs_dict`

Occurrences: 21

Context: ... + 1)          config = self.get_config()         inputs_dict = prepare_m2m_100_inputs_dict(config, input_ids, ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... self.is_encoder_decoder:                 inputs["inputs_embeds"] = wte(input_ids)             else:             ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="relu",         hidden_drop...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True     test_missing_keys = False      # TODO:...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...= False      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rt pytest  from transformers import M2M100Config, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...rdrop=0.0,         decoder_layerdrop=0.0,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...  return False      def setUp(self):         self.model_tester = M2M100ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `n_beams`

Occurrences: 2

Context: ...at we don't add any hypotheses outside of the top n_beams         dct = tokenizer(src_fr, padding=True, ret...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `next_input_ids`

Occurrences: 3

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `next_tokens`

Occurrences: 4

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @requi...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...ntion_mask=attention_mask)         model.generate(num_beams=4, do_sample=True, early_stopping=False, num_retu...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `num_pad_tokens`

Occurrences: 2

Context: ...        # and the seq_length here is seq_length - num_pad_tokens         # but when using past, there is no way of...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...um_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      @unittest.skip(         reason="This arch...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `output_from_past_slice`

Occurrences: 3

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ... between         # this is because for M2M100 the position_ids are prepared such that         # all pad tokens h...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ad_token_id=self.pad_token_id,         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `prepare_m2m_100_inputs_dict`

Occurrences: 4

Context: ...m2m_100 import M2M100Decoder, M2M100Encoder   def prepare_m2m_100_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Tr...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...est from functools import cached_property  import pytest  from transformers import M2M100Config, is_torch_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_flash_attn,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...esting_utils import (     require_flash_attn,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...equire_flash_attn,     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     r...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     require_torch_gpu,  ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_torch,     require_torch_fp16,     require_torch_gpu,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ams         dct = tokenizer(src_fr, padding=True, return_tensors="pt")          hypotheses_batch = model.generate(...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = M2M100Encoder.f...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = M2M100ModelTes...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...atch.tolist(), clean_up_tokenization_spaces=True, skip_special_tokens=True         )         assert generated == expect...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `src_fr`

Occurrences: 4

Context: ...100_418M", src_lang="fr", tgt_lang="en")          src_fr = [             "L'affaire NSA souligne l'absence...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `src_lang`

Occurrences: 3

Context: ...       # Get `ValueError: Translation requires a `src_lang` and a `tgt_lang` for this model`.             # ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... the PyTorch M2M100 model."""  import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...gTester(self, config_class=M2M100Config)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_flash_attn_2_seq_to_seq_generation`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_seq_to_seq_generation(self):         """         Overwriting the common...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_generate_fp16`

Occurrences: 1

Context: ...del(**inputs)[0]      @require_torch_fp16     def test_generate_fp16(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_inference_head`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_inference_head(self):         model = M2M100ForConditionalGenera...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ....from_pretrained("facebook/m2m100_418M")      def test_inference_no_head(self):         model = M2M100Model.from_pretraine...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass   def _long_tensor(tok_lst): ...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...  else {}     )     is_encoder_decoder = True     test_missing_keys = False      # TODO: Fix the failed tests     def...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_seq_to_seq_generation(self):         model = M2M100ForConditionalGenera...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...2M100Config, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_sent...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `tgt_lang`

Occurrences: 3

Context: ...ueError: Translation requires a `src_lang` and a `tgt_lang` for this model`.             # `M2M100Config` wa...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...ed_weights(self):         pass   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import M2M100ForConditiona...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ..._torch_fp16,     require_torch_gpu,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...tools import cached_property  import pytest  from transformers import M2M100Config, is_torch_available from tran...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100`

Occurrences: 1

Context: ...Generation, M2M100Model, M2M100Tokenizer     from transformers.models.m2m_100.modeling_m2m_100 import M2M100Decoder, M2M100Encoder   def prepare...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import M2M100Config, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_sent...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...100 model."""  import copy import tempfile import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_m2m_100.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_m2m_100.py_docs.md)

