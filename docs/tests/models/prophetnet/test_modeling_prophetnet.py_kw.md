# Keywords: test_modeling_prophetnet.py

**File**: `tests/models/prophetnet/test_modeling_prophetnet.py`
**Keywords extracted**: 227

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...NoneType' object has no attribute 'new_ones'` or `AssertionError`.             # `ProphetNetConfig` was never used...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...ionPipelineTests":             # Get `ValueError: AttributeError: 'NoneType' object has no attribute 'new_ones'` o...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...  )     from transformers.modeling_outputs import BaseModelOutput   class ProphetNetModelTester:     def __init__( ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Inc. team, The Microsoft Research team. # # Licen...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `NoneType`

Occurrences: 1

Context: ...:             # Get `ValueError: AttributeError: 'NoneType' object has no attribute 'new_ones'` or `Assertio...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetConfig`

Occurrences: 9

Context: ...empfile import unittest  from transformers import ProphetNetConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetDecoder`

Occurrences: 4

Context: ...ort torch      from transformers import (         ProphetNetDecoder,         ProphetNetEncoder,         ProphetNetFor...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetEncoder`

Occurrences: 2

Context: ...rmers import (         ProphetNetDecoder,         ProphetNetEncoder,         ProphetNetForCausalLM,         ProphetNe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetForConditionalGeneration`

Occurrences: 12

Context: ...etEncoder,         ProphetNetForCausalLM,         ProphetNetForConditionalGeneration,         ProphetNetModel,         ProphetNetToken...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetModel`

Occurrences: 7

Context: ...      ProphetNetForConditionalGeneration,         ProphetNetModel,         ProphetNetTokenizer,     )     from tran...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetModelIntegrationTest`

Occurrences: 1

Context: ..._tester.run_common_tests()   @require_torch class ProphetNetModelIntegrationTest(unittest.TestCase):     @slow     def test_pretra...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ProphetNetModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetModelTester`

Occurrences: 2

Context: ...s.modeling_outputs import BaseModelOutput   class ProphetNetModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetStandaloneDecoderModelTest`

Occurrences: 1

Context: ...e(encoder_attentions.grad)   @require_torch class ProphetNetStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetStandaloneDecoderModelTester`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class ProphetNetStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetStandaloneEncoderModelTest`

Occurrences: 1

Context: ...ions(self):         return   @require_torch class ProphetNetStandaloneEncoderModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetStandaloneEncoderModelTester`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class ProphetNetStandaloneEncoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ProphetNetTokenizer`

Occurrences: 3

Context: ...ionalGeneration,         ProphetNetModel,         ProphetNetTokenizer,     )     from transformers.modeling_outputs imp...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...g).to(torch_device).eval()          with tempfile.TemporaryDirectory() as tmp_dirname:             model.save_pretrain...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (ProphetNetModel, Proph...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `TextGenerationPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "TextGenerationPipelineTests":             # Get `ValueError: AttributeError: ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..."TextGenerationPipelineTests":             # Get `ValueError: AttributeError: 'NoneType' object has no attribu...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...odelOutput   class ProphetNetModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `add_cross_attention`

Occurrences: 12

Context: ...er=True,         use_attention_mask=True,         add_cross_attention=False,         use_cache=False,         use_label...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `added_hidden_states`

Occurrences: 4

Context: ...ster, "num_hidden_states_types"):                 added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (ProphetNetModel, ProphetNetForConditionalGener...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...ls=lm_labels,             )         torch.testing.assert_close(result.loss, torch.tensor(4.5892, device=torch_de...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `attn_mask`

Occurrences: 7

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `base_model_out_len`

Occurrences: 3

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 7         self.num_hidden_states_types = 3  # e...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ing=True)         generated_questions = tokenizer.batch_decode(gen_output, skip_special_tokens=True)          EX...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         hidden_size=16,         encoder_seq_l...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `bos_token_id`

Occurrences: 15

Context: ...der_decoder=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         ngram=2,      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `check_causal_lm_from_pretrained`

Occurrences: 2

Context: ...      atol=1e-2,             )         )      def check_causal_lm_from_pretrained(         self, config, input_ids, decoder_input_i...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `check_fast_integration`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def check_fast_integration(         self,         config,         *args,    ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `check_model_with_attn_mask`

Occurrences: 2

Context: ...ected_logit_slice, atol=1e-2, rtol=1e-2)      def check_model_with_attn_mask(self, config, input_ids, decoder_input_ids, *args...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `chunk_length`

Occurrences: 7

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `config_and_inputs`

Occurrences: 30

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...tester = ProphetNetModelTester(self)         self.config_tester = ConfigTester(self, config_class=ProphetNetConfi...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 2

Context: ...nerated_titles = [             " ".join(tokenizer.convert_ids_to_tokens(g, skip_special_tokens=True)) for g in summary_id...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `correct_outlen`

Occurrences: 3

Context: ...)             out_len = len(outputs)              correct_outlen = 7              # loss is at first position     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_causal_lm_decoder`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_causal_lm_decoder(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_decoder_generate_with_past_key_value_states`

Occurrences: 2

Context: ...ast_cache == output_without_past_cache))      def create_and_check_decoder_generate_with_past_key_value_states(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_generate_with_past_key_value_states`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_generate_with_past_key_value_states(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 2

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...tention + uni-directional self-attention      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `dec_outputs`

Occurrences: 2

Context: ...er_input_ids=decoder_input_ids,         )         dec_outputs = decoder(encoder_hidden_states=encoder_hidden_st...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_attention_idx`

Occurrences: 3

Context: ...encoder, decoder_main, decoder_ngram         self.decoder_attention_idx = 2      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_attention_mask`

Occurrences: 27

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 15

Context: ...2,         num_encoder_attention_heads=4,         decoder_ffn_dim=32,         num_decoder_layers=2,         num_dec...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_input_ids`

Occurrences: 40

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_key_length`

Occurrences: 6

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_main`

Occurrences: 2

Context: ...     self.num_hidden_states_types = 3  # encoder, decoder_main, decoder_ngram         self.decoder_attention_idx...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_ngram`

Occurrences: 2

Context: ...hidden_states_types = 3  # encoder, decoder_main, decoder_ngram         self.decoder_attention_idx = 2      def p...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_outputs`

Occurrences: 2

Context: ...ce, atol=1e-4)          # decoder outputs         decoder_outputs = model.prophetnet.decoder(decoder_prev_ids, enco...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_prev_ids`

Occurrences: 3

Context: ...            ]         ).to(torch_device)          decoder_prev_ids = torch.tensor([[102, 2129, 2116, 2372, 2024, 200...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_seq_length`

Occurrences: 26

Context: ...en_size=16,         encoder_seq_length=7,         decoder_seq_length=9,         # For common tests         is_training...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `decoder_start_token_id`

Occurrences: 17

Context: ...ntion_mask=True,         use_labels=True,         decoder_start_token_id=0,         encoder_ffn_dim=32,         num_encode...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `disable_ngram_loss`

Occurrences: 15

Context: ...ts=32,         relative_max_distance=128,         disable_ngram_loss=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `early_stopping`

Occurrences: 3

Context: ...ms=4, length_penalty=1.0, no_repeat_ngram_size=3, early_stopping=True         )         EXPECTED_SUMMARIZE_512 = (...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_attention_mask`

Occurrences: 4

Context: ...lf.encoder_seq_length, self.hidden_size])         encoder_attention_mask = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 15

Context: ...s=True,         decoder_start_token_id=0,         encoder_ffn_dim=32,         num_encoder_layers=2,         num_enc...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...    ) = self.prepare_config_and_inputs()          encoder_hidden_states = floats_tensor([self.batch_size, self.encoder_se...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_ids`

Occurrences: 3

Context: ...evice)          # encoder-decoder outputs         encoder_ids = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_key_length`

Occurrences: 6

Context: ..."decoder_key_length", decoder_seq_length)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...state          model_outputs = model(             encoder_outputs=BaseModelOutput(last_hidden_state=encoder_hidden_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `encoder_seq_length`

Occurrences: 30

Context: ...   batch_size=13,         hidden_size=16,         encoder_seq_length=7,         decoder_seq_length=9,         # For co...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `eos_token_id`

Occurrences: 16

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         ngram=2,         num_buckets=32,      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `expected_encoder_outputs_slice`

Occurrences: 3

Context: ... model.prophetnet.encoder(encoder_ids)[0]         expected_encoder_outputs_slice = torch.tensor(             [[[-0.2526, -0.1951, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `expected_logit_slice`

Occurrences: 2

Context: ...ice=torch_device), atol=1e-2, rtol=1e-2)          expected_logit_slice = torch.tensor(             [-0.0184, 0.0758, -0....

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...       output_predited_logits = output[0]         expected_shape = torch.Size((1, 12, 30522))         self.assertE...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `expected_shape_encoder`

Occurrences: 2

Context: ...65, -0.6652]]]         ).to(torch_device)         expected_shape_encoder = torch.Size((1, 28, 1024))         self.assertEq...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ...ut_predited_logits.shape, expected_shape)         expected_slice = torch.tensor(             [[[-7.7729, -8.0343, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...name)             decoder = ProphetNetForCausalLM.from_pretrained(tmp_dirname).to(torch_device)          encoder_hi...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `gen_output`

Occurrences: 2

Context: ...  input_ids = input_ids.to(torch_device)          gen_output = model.generate(input_ids, num_beams=5, early_st...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `generated_questions`

Occurrences: 2

Context: ...ut_ids, num_beams=5, early_stopping=True)         generated_questions = tokenizer.batch_decode(gen_output, skip_special...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `generated_titles`

Occurrences: 4

Context: ...16 national key universities ."         )         generated_titles = [             " ".join(tokenizer.convert_ids_to...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...    vocab_size=99,         batch_size=13,         hidden_size=16,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ids_tensor`

Occurrences: 19

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `input_ids`

Occurrences: 80

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `inputs_dict`

Occurrences: 18

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...or common tests         is_training=True,         is_decoder=True,         use_attention_mask=True,         ad...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 22

Context: ...ds=4,         max_position_embeddings=30,         is_encoder_decoder=True,         pad_token_id=0,         bos_token_i...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ... = True      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...ttest  from transformers import ProphetNetConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `is_training`

Occurrences: 11

Context: ..._seq_length=9,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `last_hidden_state_ngram`

Occurrences: 2

Context: ...  torch.allclose(                 outputs_no_mask.last_hidden_state_ngram[0, :5, 0],                 outputs_with_mask.last...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `length_penalty`

Occurrences: 2

Context: ...del.generate(             input_ids, num_beams=4, length_penalty=1.0, no_repeat_ngram_size=3, early_stopping=True ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...12, -1)         predicting_streams_logits = model.lm_head(predicting_streams)         next_first_stream_log...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `lm_labels`

Occurrences: 33

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `manual_seed`

Occurrences: 5

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 15

Context: ...2,         num_decoder_attention_heads=4,         max_position_embeddings=30,         is_encoder_decoder=True,         pad_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...ength * self.model_tester.num_hashes          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...net.encoder(input_ids).last_hidden_state          model_outputs = model(             encoder_outputs=BaseModelOut...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `model_tester`

Occurrences: 52

Context: ...  return False      def setUp(self):         self.model_tester = ProphetNetModelTester(self)         self.config...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ... ProphetNetTokenizer,     )     from transformers.modeling_outputs import BaseModelOutput   class ProphetNetModelTes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `new_ones`

Occurrences: 2

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `next_first_stream_logits`

Occurrences: 3

Context: ...ogits = model.lm_head(predicting_streams)         next_first_stream_logits = predicting_streams_logits[:, 0]         #      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `next_input_ids`

Occurrences: 8

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `next_tokens`

Occurrences: 6

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(                 in...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 2

Context: ...      input_ids, num_beams=4, length_penalty=1.0, no_repeat_ngram_size=3, early_stopping=True         )         EXPECTED...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...lf.encoder_ffn_dim = encoder_ffn_dim         self.num_attention_heads = num_decoder_attention_heads         self.num_en...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_beams`

Occurrences: 7

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_buckets`

Occurrences: 15

Context: ...         eos_token_id=2,         ngram=2,         num_buckets=32,         relative_max_distance=128,         di...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_decoder_attention_heads`

Occurrences: 18

Context: ...ffn_dim=32,         num_decoder_layers=2,         num_decoder_attention_heads=4,         max_position_embeddings=30,         is...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_decoder_layers`

Occurrences: 19

Context: ...tion_heads=4,         decoder_ffn_dim=32,         num_decoder_layers=2,         num_decoder_attention_heads=4,        ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_encoder_attention_heads`

Occurrences: 15

Context: ...ffn_dim=32,         num_encoder_layers=2,         num_encoder_attention_heads=4,         decoder_ffn_dim=32,         num_decode...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_encoder_layers`

Occurrences: 15

Context: ...t_token_id=0,         encoder_ffn_dim=32,         num_encoder_layers=2,         num_encoder_attention_heads=4,        ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...      self.hidden_size = hidden_size         self.num_hidden_layers = num_decoder_layers         self.num_encoder_lay...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_hidden_states_types`

Occurrences: 5

Context: ...         self.base_model_out_len = 7         self.num_hidden_states_types = 3  # encoder, decoder_main, decoder_ngram      ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...th, self.hidden_size))         # There should be `num_layers` key value embeddings stored in decoder_past     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ..._input_ids[:, :5])         attention_mask = torch.ones_like(input_ids)         decoder_attention_mask = torch...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ncoder_key_length],                 )             out_len = len(outputs)              correct_outlen = 7   ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_from_no_past`

Occurrences: 4

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 4

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, next_input_ids.shape[-1]...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_from_past`

Occurrences: 6

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_from_past_slice`

Occurrences: 4

Context: ...shape[-1] - 1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             model = model_class(config)...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_predited_logits`

Occurrences: 4

Context: ...der_input_ids=decoder_prev_ids,         )         output_predited_logits = output[0]         expected_shape = torch.Size((...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_with_past_cache`

Occurrences: 4

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `output_without_past_cache`

Occurrences: 4

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `outputs_no_mask`

Occurrences: 4

Context: ...el.to(torch_device)         model.eval()          outputs_no_mask = model(input_ids=input_ids[:, :5], decoder_input...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `outputs_with_mask`

Occurrences: 4

Context: ..._ids)          attention_mask[:, 5:] = 0          outputs_with_mask = model(             input_ids=input_ids,        ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...ings=30,         is_encoder_decoder=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `past_key_values`

Occurrences: 9

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `predicting_streams`

Occurrences: 2

Context: ...s, encoder_hidden_states=encoder_outputs)         predicting_streams = decoder_outputs[1].view(1, model.config.ngram, ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `predicting_streams_logits`

Occurrences: 2

Context: ...ts[1].view(1, model.config.ngram, 12, -1)         predicting_streams_logits = model.lm_head(predicting_streams)         next_...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 21

Context: ...m         self.decoder_attention_idx = 2      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...      atol=1e-3,             )         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 2

Context: ...coder=self.is_encoder_decoder,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Te...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `random_slice_idx`

Occurrences: 6

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `relative_max_distance`

Occurrences: 15

Context: ...         ngram=2,         num_buckets=32,         relative_max_distance=128,         disable_ngram_loss=False,         sc...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...coder_attentions[0]         encoder_hidden_states.retain_grad()         encoder_attentions.retain_grad()       ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(encoder_hidde...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...tokenizer([ARTICLE_TO_SUMMARIZE], max_length=511, return_tensors="pt").input_ids          input_ids = input_ids.to...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...raryDirectory() as tmp_dirname:             model.save_pretrained(tmp_dirname)             decoder = ProphetNetForC...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `self_attentions`

Occurrences: 4

Context: ...+ added_hidden_states, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...r.prepare_config_and_inputs_for_common()          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...       return True          return False      def setUp(self):         self.model_tester = ProphetNetMode...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...      " ".join(tokenizer.convert_ids_to_tokens(g, skip_special_tokens=True)) for g in summary_ids         ]         sel...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `summary_ids`

Occurrences: 4

Context: ...  input_ids = input_ids.to(torch_device)          summary_ids = model.generate(             input_ids, num_beam...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...ions and # limitations under the License.  import tempfile import unittest  from transformers import Prophet...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...write method in `test_modeling_common.py`     def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_attn_mask_model`

Occurrences: 1

Context: ...ast_key_value_states(*config_and_inputs)      def test_attn_mask_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_causal_lm_from_pretrained`

Occurrences: 1

Context: ....assertFalse(config.add_cross_attention)      def test_causal_lm_from_pretrained(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_cnndm_inference`

Occurrences: 1

Context: ...3], expected_slice, atol=1e-4)      @slow     def test_cnndm_inference(self):         model = ProphetNetForConditionalGe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...ter(self, config_class=ProphetNetConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_config_save`

Occurrences: 1

Context: ...model_with_attn_mask(*config_and_inputs)      def test_config_save(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_decoder_model_generate`

Occurrences: 1

Context: ...solution. TODO Fix me @patrickvonplaten")     def test_decoder_model_generate(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_encoder_decoder_model_generate`

Occurrences: 1

Context: ...ast_key_value_states(*config_and_inputs)      def test_encoder_decoder_model_generate(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_fast_integration`

Occurrences: 1

Context: ...changes, this is weird but now failing.")     def test_fast_integration(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_fp16_forward`

Occurrences: 1

Context: ...vice == "cpu", "Can't do half precision")     def test_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_lm_model`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_lm_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_only_decoder_causal_model`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_only_decoder_causal_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_pretrained_checkpoint_hidden_states`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_pretrained_checkpoint_hidden_states(self):         model = ProphetNetForConditionalGe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_question_gen_inference`

Occurrences: 1

Context: ...   generated_titles,         )      @slow     def test_question_gen_inference(self):         model = ProphetNetForConditionalGe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 3

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     is_encoder_decoder = True      # TODO...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ..., encoder_key_length],                 )      def test_retain_grad_hidden_states_attentions(self):         # decoder cannot keep gradients   ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_shift_labels_via_shift_left`

Occurrences: 1

Context: ...eck_fast_integration(*config_and_inputs)      def test_shift_labels_via_shift_left(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...etNetConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `tmp_dirname`

Occurrences: 6

Context: ...()          with tempfile.TemporaryDirectory() as tmp_dirname:             model.save_pretrained(tmp_dirname)  ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `torch`

Occurrences: 55

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         ProphetNe...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `torch_device`

Occurrences: 38

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...e License.  import tempfile import unittest  from transformers import ProphetNetConfig, is_torch_available from ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ...odel,         ProphetNetTokenizer,     )     from transformers.modeling_outputs import BaseModelOutput   class ProphetNetModelTes...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import ProphetNetConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add casaul pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...ations under the License.  import tempfile import unittest  from transformers import ProphetNetConfig, is_to...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `use_attention_mask`

Occurrences: 12

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         decoder_st...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ...s[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.manual_seed(0)     ...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `use_labels`

Occurrences: 11

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         decoder_start_token_id=0,         e...

[View in documentation](test_modeling_prophetnet.py_docs.md)

### `vocab_size`

Occurrences: 32

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         hidden_size=16...

[View in documentation](test_modeling_prophetnet.py_docs.md)

