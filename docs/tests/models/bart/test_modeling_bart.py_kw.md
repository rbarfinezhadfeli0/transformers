# Keywords: test_modeling_bart.py

**File**: `tests/models/bart/test_modeling_bart.py`
**Keywords extracted**: 267

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...          msg = prefix + ": " + msg         raise AssertionError(msg)   def _long_tensor(tok_lst):     return torc...

[View in documentation](test_modeling_bart.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoModelForSequenceClassification,         BartForCausalLM,         BartForConditio...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartConfig`

Occurrences: 9

Context: ...meout_decorator  # noqa  from transformers import BartConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartDecoder`

Occurrences: 5

Context: ...rom transformers.models.bart.modeling_bart import BartDecoder, BartEncoder, shift_tokens_right   def prepare_ba...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartEncoder`

Occurrences: 2

Context: ...ers.models.bart.modeling_bart import BartDecoder, BartEncoder, shift_tokens_right   def prepare_bart_inputs_dic...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 20

Context: ...eClassification,         BartForCausalLM,         BartForConditionalGeneration,         BartForQuestionAnswering,         BartFo...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartForQuestionAnswering`

Occurrences: 5

Context: ...LM,         BartForConditionalGeneration,         BartForQuestionAnswering,         BartForSequenceClassification,         B...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartForSequenceClassification`

Occurrences: 6

Context: ...ration,         BartForQuestionAnswering,         BartForSequenceClassification,         BartModel,         BartTokenizer,       ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartHeadTests`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class BartHeadTests(unittest.TestCase):     vocab_size = 99      def ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartModel`

Occurrences: 7

Context: ...g,         BartForSequenceClassification,         BartModel,         BartTokenizer,         pipeline,     )  ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class BartModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartModelTest`

Occurrences: 1

Context: ...ut_new, output_new).all())   @require_torch class BartModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartModelTester`

Occurrences: 2

Context: ...er_attention_mask": attention_mask,     }   class BartModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BartStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartStandaloneDecoderModelTester`

Occurrences: 2

Context: ...al(generated_sentence, expected_sentence)   class BartStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_bart.py_docs.md)

### `BartTokenizer`

Occurrences: 6

Context: ...equenceClassification,         BartModel,         BartTokenizer,         pipeline,     )     from transformers.mo...

[View in documentation](test_modeling_bart.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_bart.py_docs.md)

### `DomDramg`

Occurrences: 1

Context: ...art-large")         examples = [" Hello world", " DomDramg"]  # need leading spaces for equality         fai...

[View in documentation](test_modeling_bart.py_docs.md)

### `Dusseldorf`

Occurrences: 6

Context: ...       " spokesman for the prosecutor's office in Dusseldorf, Christoph Kumpa, said medical records reveal"   ...

[View in documentation](test_modeling_bart.py_docs.md)

### `FastIntegrationTests`

Occurrences: 1

Context: ...device=torch_device)   @require_torch @slow class FastIntegrationTests(unittest.TestCase):     """These tests are useful...

[View in documentation](test_modeling_bart.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_bart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_bart.py_docs.md)

### `MagicMock`

Occurrences: 1

Context: ...   model.eval()              hook = unittest.mock.MagicMock(return_value=None)             model.get_input_em...

[View in documentation](test_modeling_bart.py_docs.md)

### `Marseille`

Occurrences: 7

Context: ...are of any video footage from on board the plane. Marseille prosecutor"                 ' Brice Robin told CN...

[View in documentation](test_modeling_bart.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_bart.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_bart.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BART model."""  import copy import tempfile impor...

[View in documentation](test_modeling_bart.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_bart.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...-3)   @require_torch class BartHeadTests(unittest.TestCase):     vocab_size = 99      def _get_config_and_da...

[View in documentation](test_modeling_bart.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...tion_mask,     }   class BartModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_bart.py_docs.md)

### `_get_config_and_data`

Occurrences: 7

Context: ...(unittest.TestCase):     vocab_size = 99      def _get_config_and_data(self):         input_ids = torch.tensor(         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `_get_embs`

Occurrences: 3

Context: ...ids, _ = self._get_config_and_data()          def _get_embs(m):             return (m.get_input_embeddings()....

[View in documentation](test_modeling_bart.py_docs.md)

### `_long_tensor`

Occurrences: 5

Context: ...ze = self._get_config_and_data()         labels = _long_tensor([2] * batch_size).to(torch_device)         model ...

[View in documentation](test_modeling_bart.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... input_ids = bart_tokenizer(             article, add_special_tokens=False, truncation=True, max_length=512, return_te...

[View in documentation](test_modeling_bart.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (BartModel, BartForConditionalGenerat...

[View in documentation](test_modeling_bart.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...vice=torch_device         )         torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-3, ato...

[View in documentation](test_modeling_bart.py_docs.md)

### `assert_tensors_close`

Occurrences: 5

Context: ...de(ex, return_tensors="pt").squeeze()             assert_tensors_close(desired_result.long(), bart_toks, prefix=ex)     ...

[View in documentation](test_modeling_bart.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             ma...

[View in documentation](test_modeling_bart.py_docs.md)

### `attention_mask`

Occurrences: 47

Context: ...g,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if ...

[View in documentation](test_modeling_bart.py_docs.md)

### `attention_mask_no_pad`

Occurrences: 2

Context: ...s_no_pad = _long_tensor([example_b[:-1]])         attention_mask_no_pad = input_ids_no_pad.ne(model.config.pad_token_id) ...

[View in documentation](test_modeling_bart.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...).eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_bart.py_docs.md)

### `bart_model`

Occurrences: 2

Context: ...rom_pretrained("facebook/bart-large-cnn")         bart_model = BartForConditionalGeneration.from_pretrained("f...

[View in documentation](test_modeling_bart.py_docs.md)

### `bart_tokenizer`

Occurrences: 3

Context: ...rance is scheduled for May 18."         )         bart_tokenizer = BartTokenizer.from_pretrained("facebook/bart-la...

[View in documentation](test_modeling_bart.py_docs.md)

### `bart_toks`

Occurrences: 2

Context: ...lt in zip(examples, fairseq_results):             bart_toks = tokenizer.encode(ex, return_tensors="pt").squee...

[View in documentation](test_modeling_bart.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_bart.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...generate(**dct, num_beams=4)         result = tok.batch_decode(generated_ids)[0]         assert EXPECTED == resu...

[View in documentation](test_modeling_bart.py_docs.md)

### `batch_encode_plus`

Occurrences: 2

Context: ...."             "</s>"         )         dct = tok.batch_encode_plus(             [PGE_ARTICLE],             max_lengt...

[View in documentation](test_modeling_bart.py_docs.md)

### `batch_size`

Occurrences: 30

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_bart.py_docs.md)

### `batched_logits`

Occurrences: 4

Context: ...nput_ids, attention_mask=attention_mask)          batched_logits = outputs.logits         expected_shape = torch.S...

[View in documentation](test_modeling_bart.py_docs.md)

### `bos_token_id`

Occurrences: 13

Context: ...  eos_token_id=2,         pad_token_id=1,         bos_token_id=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_bart.py_docs.md)

### `building`

Occurrences: 2

Context: ...ay as to effectively"             " block it from building a nuclear weapon. Expect pushback anyway, if the ...

[View in documentation](test_modeling_bart.py_docs.md)

### `cached_property`

Occurrences: 4

Context: ...ittest import unittest.mock from functools import cached_property  import timeout_decorator  # noqa  from transform...

[View in documentation](test_modeling_bart.py_docs.md)

### `call_count`

Occurrences: 1

Context: ...el(**inputs)              self.assertGreater(hook.call_count, 0)      @require_torch_fp16     def test_generat...

[View in documentation](test_modeling_bart.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = BartM...

[View in documentation](test_modeling_bart.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...coder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bart.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=BartConfig)      def test_config(self):         s...

[View in documentation](test_modeling_bart.py_docs.md)

### `config_params`

Occurrences: 2

Context: ...y_stopping": True, "length_penalty": 1.0}         config_params = {k: getattr(config, k, "MISSING") for k, v in e...

[View in documentation](test_modeling_bart.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...model_tester = BartModelTester(self)         self.config_tester = ConfigTester(self, config_class=BartConfig)    ...

[View in documentation](test_modeling_bart.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_bart.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 2

Context: ...e, output_from_no_past_slice, atol=1e-3)      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_bart.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...n_mask,             lm_labels,         )      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_bart.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def create_and_check_decoder_model_past_large_inputs(self, config, inputs_dict):         model = BartM...

[View in documentation](test_modeling_bart.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/contrastive-search",     ...

[View in documentation](test_modeling_bart.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_attention_heads`

Occurrences: 10

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ...oder_input_ids=None,     attention_mask=None,     decoder_attention_mask=None, ):     if attention_mask is None:         a...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 9

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_input_ids`

Occurrences: 17

Context: ..._bart_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=None,     decoder_attent...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...r_decoder          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_layers`

Occurrences: 11

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_seq_length`

Occurrences: 10

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_bart.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...e=3,             early_stopping=True,             decoder_start_token_id=model.config.eos_token_id,         )          dec...

[View in documentation](test_modeling_bart.py_docs.md)

### `default_tokenizer`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_tokenizer(self):         return BartTokenizer.from_pretrain...

[View in documentation](test_modeling_bart.py_docs.md)

### `desired_result`

Occurrences: 2

Context: ...9, 495, 4040, 571, 2]),         ]         for ex, desired_result in zip(examples, fairseq_results):             ba...

[View in documentation](test_modeling_bart.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...erate(             input_ids.clone(),             do_sample=True,             num_return_sequences=1,        ...

[View in documentation](test_modeling_bart.py_docs.md)

### `dummy_inputs`

Occurrences: 1

Context: ...ig).eval().to(torch_device)         model(**model.dummy_inputs)      def test_resize_tokens_embeddings_more(self...

[View in documentation](test_modeling_bart.py_docs.md)

### `early_stopping`

Occurrences: 4

Context: ...      model.generate(num_beams=4, do_sample=True, early_stopping=False, num_return_sequences=3)      def test_dumm...

[View in documentation](test_modeling_bart.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...nfig)         old_type = type(model.model.decoder.embed_tokens)          model.resize_token_embeddings(new_num_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_attention_heads`

Occurrences: 9

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...den_states=encoder_last_hidden_state,             encoder_attention_mask=inputs_dict["attention_mask"],         )[0]      ...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_hidden_states`

Occurrences: 3

Context: ...nputs_dict["decoder_attention_mask"],             encoder_hidden_states=encoder_last_hidden_state,             encoder_at...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_bart.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_bart.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...nput_ids.shape)         self.assertEqual(outputs["end_logits"].shape, input_ids.shape)         self.assertIsIn...

[View in documentation](test_modeling_bart.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )          self.assertEq...

[View in documentation](test_modeling_bart.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ...=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_bart.py_docs.md)

### `example_b`

Occurrences: 3

Context: ... @slow     def test_mnli_inference(self):         example_b = [0, 31414, 232, 328, 740, 1140, 69, 46078, 1588...

[View in documentation](test_modeling_bart.py_docs.md)

### `expected_params`

Occurrences: 3

Context: ...om_pretrained("facebook/bart-large-xsum")         expected_params = {"num_beams": 6, "do_sample": False, "early_sto...

[View in documentation](test_modeling_bart.py_docs.md)

### `expected_results`

Occurrences: 2

Context: ...x["token_str"] for x in plarge(src_text)]         expected_results = [" bathroom", " gym", " wrong", " movies", " ho...

[View in documentation](test_modeling_bart.py_docs.md)

### `expected_sentence`

Occurrences: 2

Context: ... tokenizer.batch_decode(generated_ids)[0]         expected_sentence = "</s><pad><pad><pad><s>UN Chief Says There Is N...

[View in documentation](test_modeling_bart.py_docs.md)

### `expected_shape`

Occurrences: 10

Context: ...coder_input_ids=input_ids, labels=labels)         expected_shape = torch.Size((batch_size, config.num_labels))    ...

[View in documentation](test_modeling_bart.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...assertEqual(output.shape, expected_shape)         expected_slice = torch.tensor(             [[[0.7144, 0.8143, -1...

[View in documentation](test_modeling_bart.py_docs.md)

### `fairseq_results`

Occurrences: 2

Context: ...amg"]  # need leading spaces for equality         fairseq_results = [             torch.tensor([0, 20920, 232, 2]),...

[View in documentation](test_modeling_bart.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_bart.py_docs.md)

### `forced_bos_token_id`

Occurrences: 1

Context: ...Generation.from_pretrained("facebook/bart-large", forced_bos_token_id=0).to(             torch_device         )        ...

[View in documentation](test_modeling_bart.py_docs.md)

### `forced_eos_token_id`

Occurrences: 1

Context: ...oder_decoder=self.is_encoder_decoder,             forced_eos_token_id=None,         )          return (             con...

[View in documentation](test_modeling_bart.py_docs.md)

### `from_pre`

Occurrences: 1

Context: ...         torch_device         )  # eval called in from_pre         attention_mask = input_ids.ne(model.confi...

[View in documentation](test_modeling_bart.py_docs.md)

### `from_pretrained`

Occurrences: 16

Context: ...ned(tmpdirname)             encoder = BartEncoder.from_pretrained(tmpdirname).to(torch_device)          encoder_las...

[View in documentation](test_modeling_bart.py_docs.md)

### `functools`

Occurrences: 1

Context: ...empfile import unittest import unittest.mock from functools import cached_property  import timeout_decorator ...

[View in documentation](test_modeling_bart.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...  lm_model.eval()          max_length = 5         generated_ids = lm_model.generate(             input_ids.clone(...

[View in documentation](test_modeling_bart.py_docs.md)

### `generated_sentence`

Occurrences: 2

Context: ...on_mask=decoder_attention_mask,         )         generated_sentence = tokenizer.batch_decode(generated_ids)[0]       ...

[View in documentation](test_modeling_bart.py_docs.md)

### `generated_summaries`

Occurrences: 2

Context: .../s><pad><pad><pad><pad><pad>",         ]          generated_summaries = tok.batch_decode(hypotheses_batch.tolist())    ...

[View in documentation](test_modeling_bart.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...-community/contrastive-search",         )         generated_text = bart_tokenizer.batch_decode(outputs, skip_speci...

[View in documentation](test_modeling_bart.py_docs.md)

### `get_config`

Occurrences: 3

Context: ..._length], self.vocab_size)          config = self.get_config()         inputs_dict = prepare_bart_inputs_dict(...

[View in documentation](test_modeling_bart.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...s_dict):         model = BartModel(config=config).get_decoder().to(torch_device).eval()         input_ids = inp...

[View in documentation](test_modeling_bart.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_bart.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...          def _get_embs(m):             return (m.get_input_embeddings().weight.data.clone(), m.get_output_embeddings()....

[View in documentation](test_modeling_bart.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ... (m.get_input_embeddings().weight.data.clone(), m.get_output_embeddings().weight.data.clone())          model = BartForCo...

[View in documentation](test_modeling_bart.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...ad_token_id=self.pad_token_id,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_bart.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_bart.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_bart.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_bart.py_docs.md)

### `hypotheses_batch`

Occurrences: 5

Context: ...tensors="pt",         ).to(torch_device)          hypotheses_batch = model.generate(             input_ids=dct["inpu...

[View in documentation](test_modeling_bart.py_docs.md)

### `ids_tensor`

Occurrences: 19

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_bart.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...    def test_generate_fp16(self):         config, input_dict = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_bart.py_docs.md)

### `input_ids`

Occurrences: 96

Context: ...t   def prepare_bart_inputs_dict(     config,     input_ids,     decoder_input_ids=None,     attention_mask=N...

[View in documentation](test_modeling_bart.py_docs.md)

### `input_ids_no_pad`

Occurrences: 3

Context: ...Test that padding does not change results         input_ids_no_pad = _long_tensor([example_b[:-1]])         attentio...

[View in documentation](test_modeling_bart.py_docs.md)

### `input_new`

Occurrences: 3

Context: ...l.resize_token_embeddings(new_vocab_size)         input_new, output_new = _get_embs(model)         self.asser...

[View in documentation](test_modeling_bart.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ...size)          config = self.get_config()         inputs_dict = prepare_bart_inputs_dict(config, input_ids, dec...

[View in documentation](test_modeling_bart.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ... # BartForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_bart.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_bart.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_bart.py_docs.md)

### `is_encoder_decoder`

Occurrences: 9

Context: ...if is_torch_available()         else {}     )     is_encoder_decoder = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...tor  # noqa  from transformers import BartConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_bart.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_labels=False,         vocab_siz...

[View in documentation](test_modeling_bart.py_docs.md)

### `last_hidden_state`

Occurrences: 11

Context: ...t_input_ids, attention_mask=next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, a...

[View in documentation](test_modeling_bart.py_docs.md)

### `length_penalty`

Occurrences: 2

Context: ...length=62,             min_length=11,             length_penalty=1.0,             no_repeat_ngram_size=3,         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `lm_labels`

Occurrences: 10

Context: ... batch_size = self._get_config_and_data()         lm_labels = ids_tensor([batch_size, input_ids.shape[1]], se...

[View in documentation](test_modeling_bart.py_docs.md)

### `lm_model`

Occurrences: 8

Context: ...pe[1]], self.vocab_size).to(torch_device)         lm_model = BartForConditionalGeneration(config)         lm...

[View in documentation](test_modeling_bart.py_docs.md)

### `logits_arr`

Occurrences: 2

Context: ..., 1.4342, -1.0289]], device=torch_device)         logits_arr = batched_logits[0].detach()          # Test that...

[View in documentation](test_modeling_bart.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...to(torch_device)         lm_model.eval()          max_length = 5         generated_ids = lm_model.generate(   ...

[View in documentation](test_modeling_bart.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...put_ids,             use_cache=False,             max_new_tokens=20,             decoder_input_ids=decoder_input_i...

[View in documentation](test_modeling_bart.py_docs.md)

### `max_position_embeddings`

Occurrences: 14

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=50,         eos_token_id=2,         pad_token_id=...

[View in documentation](test_modeling_bart.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...m_beams=2,             max_length=62,             min_length=11,             length_penalty=1.0,             n...

[View in documentation](test_modeling_bart.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_l...

[View in documentation](test_modeling_bart.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_bart.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...decoder = True      def setUp(self):         self.model_tester = BartModelTester(self)         self.config_teste...

[View in documentation](test_modeling_bart.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...pipeline,     )     from transformers.models.bart.modeling_bart import BartDecoder, BartEncoder, shift_tokens_rig...

[View in documentation](test_modeling_bart.py_docs.md)

### `n_beams`

Occurrences: 1

Context: ...at we don't add any hypotheses outside of the top n_beams         IRAN_ARTICLE = (             " (CNN)The U...

[View in documentation](test_modeling_bart.py_docs.md)

### `n_pad_after`

Occurrences: 2

Context: ...ad_before = input_ids.eq(1).float().sum()         n_pad_after = shifted.eq(1).float().sum()         self.assert...

[View in documentation](test_modeling_bart.py_docs.md)

### `n_pad_before`

Occurrences: 2

Context: ...ted = shift_tokens_right(input_ids, 1, 2)         n_pad_before = input_ids.eq(1).float().sum()         n_pad_aft...

[View in documentation](test_modeling_bart.py_docs.md)

### `new_num_tokens`

Occurrences: 1

Context: ...ed_tokens)          model.resize_token_embeddings(new_num_tokens=config.vocab_size)          new_type = type(model...

[View in documentation](test_modeling_bart.py_docs.md)

### `new_type`

Occurrences: 2

Context: ...ddings(new_num_tokens=config.vocab_size)          new_type = type(model.model.decoder.embed_tokens)         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `new_vocab_size`

Occurrences: 4

Context: ...assertTrue(torch.eq(input, output).all())         new_vocab_size = 45         model.resize_token_embeddings(new_vo...

[View in documentation](test_modeling_bart.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_attn_mask], dim...

[View in documentation](test_modeling_bart.py_docs.md)

### `next_attn_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_attn_mask = ids_tensor((self.batch_size, 3), 2)          # ...

[View in documentation](test_modeling_bart.py_docs.md)

### `next_input_ids`

Occurrences: 11

Context: ...te hypothetical multiple next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_bart.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...e next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 3), config.vocab_s...

[View in documentation](test_modeling_bart.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      @unitt...

[View in documentation](test_modeling_bart.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 2

Context: ...sequences=1,             num_beams=2,             no_repeat_ngram_size=3,             max_length=max_length,         )  ...

[View in documentation](test_modeling_bart.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_bart.py_docs.md)

### `num_beams`

Occurrences: 9

Context: ...,             num_return_sequences=1,             num_beams=2,             no_repeat_ngram_size=3,           ...

[View in documentation](test_modeling_bart.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...   vocab_size=99,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_bart.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...  expected_shape = torch.Size((batch_size, config.num_labels))         self.assertEqual(outputs["logits"].shap...

[View in documentation](test_modeling_bart.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ....clone(),             do_sample=True,             num_return_sequences=1,             num_beams=2,             no_repeat...

[View in documentation](test_modeling_bart.py_docs.md)

### `old_type`

Occurrences: 2

Context: ...el = BartForConditionalGeneration(config)         old_type = type(model.model.decoder.embed_tokens)         ...

[View in documentation](test_modeling_bart.py_docs.md)

### `only_first`

Occurrences: 1

Context: ...    padding="max_length",             truncation="only_first",             return_tensors="pt",         )     ...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...attention_mask, next_attn_mask], dim=-1)          output_from_no_past = model(next_input_ids, attention_mask=next_atten...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -3:, random_slice_idx].d...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...next_attention_mask)["last_hidden_state"]         output_from_past = model(next_tokens, attention_mask=next_attentio...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...o_past[:, -3:, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, :, random_slice_idx].detach...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_bart.py_docs.md)

### `output_new`

Occurrences: 3

Context: ...ken_embeddings(new_vocab_size)         input_new, output_new = _get_embs(model)         self.assertEqual(input...

[View in documentation](test_modeling_bart.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_bart.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_bart.py_docs.md)

### `pad_token_id`

Occurrences: 19

Context: ...one:         attention_mask = input_ids.ne(config.pad_token_id)     if decoder_attention_mask is None:         d...

[View in documentation](test_modeling_bart.py_docs.md)

### `padding_size`

Occurrences: 2

Context: ..._tensors="pt").input_ids.to(torch_device)         padding_size = 3         decoder_input_ids = torch.tensor(    ...

[View in documentation](test_modeling_bart.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...=attention_mask, use_cache=True)          output, past_key_values = outputs.to_tuple()          # create hypothetic...

[View in documentation](test_modeling_bart.py_docs.md)

### `pct_different`

Occurrences: 2

Context: ...    raise Exception     except Exception:         pct_different = (torch.gt((a - b).abs(), atol)).float().mean()....

[View in documentation](test_modeling_bart.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...odel.generate(             input_ids,             penalty_alpha=0.5,             top_k=5,             max_length=...

[View in documentation](test_modeling_bart.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_bart.py_docs.md)

### `prepare_bart_inputs_dict`

Occurrences: 2

Context: ...artDecoder, BartEncoder, shift_tokens_right   def prepare_bart_inputs_dict(     config,     input_ids,     decoder_input_ids...

[View in documentation](test_modeling_bart.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 12

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_bart.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...g.vocab_size = 300         return config      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_bart.py_docs.md)

### `prepare_config_and_inputs_for_decoder`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def prepare_config_and_inputs_for_decoder(self):         (             config,             ...

[View in documentation](test_modeling_bart.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_bart.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_bart.py_docs.md)

### `random_slice_idx`

Occurrences: 9

Context: ...         ]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_bart.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...ue=None)             model.get_input_embeddings().register_forward_hook(hook)              inputs = copy.deepcopy(self._p...

[View in documentation](test_modeling_bart.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_bart.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     s...

[View in documentation](test_modeling_bart.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_bart.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ....all())         new_vocab_size = 45         model.resize_token_embeddings(new_vocab_size)         input_new, output_new = _...

[View in documentation](test_modeling_bart.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...ts):             bart_toks = tokenizer.encode(ex, return_tensors="pt").squeeze()             assert_tensors_close(...

[View in documentation](test_modeling_bart.py_docs.md)

### `return_value`

Occurrences: 1

Context: ...val()              hook = unittest.mock.MagicMock(return_value=None)             model.get_input_embeddings().re...

[View in documentation](test_modeling_bart.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_bart.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = BartEncoder.fro...

[View in documentation](test_modeling_bart.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...ester.prepare_config_and_inputs()          config.scale_embedding = True         model = BartForConditionalGenerati...

[View in documentation](test_modeling_bart.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_labels=F...

[View in documentation](test_modeling_bart.py_docs.md)

### `sequence_labels`

Occurrences: 3

Context: ... batch_size = self._get_config_and_data()         sequence_labels = ids_tensor([batch_size], 2).to(torch_device)   ...

[View in documentation](test_modeling_bart.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e {}     )     is_encoder_decoder = True      def setUp(self):         self.model_tester = BartModelTeste...

[View in documentation](test_modeling_bart.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...rt.modeling_bart import BartDecoder, BartEncoder, shift_tokens_right   def prepare_bart_inputs_dict(     config,     i...

[View in documentation](test_modeling_bart.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...rated_text = bart_tokenizer.batch_decode(outputs, skip_special_tokens=True)          self.assertListEqual(             ...

[View in documentation](test_modeling_bart.py_docs.md)

### `src_text`

Occurrences: 4

Context: ...="fill-mask", model="facebook/bart-base")         src_text = [" I went to the <mask>."]         results = [x...

[View in documentation](test_modeling_bart.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...els,         )          self.assertEqual(outputs["start_logits"].shape, input_ids.shape)         self.assertEqua...

[View in documentation](test_modeling_bart.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...del(             input_ids=input_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_bart.py_docs.md)

### `suicidal`

Occurrences: 9

Context: ...ds reveal"                 " Lubitz suffered from suicidal tendencies at some point before his aviation care...

[View in documentation](test_modeling_bart.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...or the PyTorch BART model."""  import copy import tempfile import unittest import unittest.mock from functoo...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_base_mask_filling`

Occurrences: 1

Context: ...d_slice, rtol=1e-3, atol=1e-3)      @slow     def test_base_mask_filling(self):         pbase = pipeline(task="fill-mask",...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_cnn_summarization_same_as_fairseq`

Occurrences: 1

Context: ...xpected_params, config_params)      @slow     def test_cnn_summarization_same_as_fairseq(self):         hf = BartForConditionalGeneration....

[View in documentation](test_modeling_bart.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...figTester(self, config_class=BartConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_contrastive_search_bart`

Occurrences: 1

Context: ... manuel: remove this in v4.62.0     @slow     def test_contrastive_search_bart(self):         article = (             " New York...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_decoder_attention_mask`

Occurrences: 1

Context: ...s in"             ],         )      @slow     def test_decoder_attention_mask(self):         model = BartForConditionalGenerati...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_decoder_model_attn_mask_past`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_attn_mask_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_dummy_inputs`

Occurrences: 1

Context: ..._stopping=False, num_return_sequences=3)      def test_dummy_inputs(self):         config, *_ = self._get_config_and_...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_encoder_equiv`

Occurrences: 1

Context: ...the crash."             "</s>"         )      def test_encoder_equiv(self):         # test batch          batch = self...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_flex_attention_with_grads():         return ...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_generate_beam_search`

Occurrences: 1

Context: ...outputs["logits"].shape, expected_shape)      def test_generate_beam_search(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_generate_fp16`

Occurrences: 2

Context: ...toks, prefix=ex)      @require_torch_fp16     def test_generate_fp16(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...trained("facebook/bart-large")      @slow     def test_inference_no_head(self):         model = BartModel.from_pretrained(...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_input_embeddings_support_forward_hook`

Occurrences: 1

Context: ...always uses self.shared so not working.")     def test_input_embeddings_support_forward_hook(self):         # Make sure that registering hooks...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_large_mask_filling`

Occurrences: 1

Context: ... assert " bathroom" in results      @slow     def test_large_mask_filling(self):         plarge = pipeline(task="fill-mask"...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_lm_forward`

Occurrences: 1

Context: ...float)      @timeout_decorator.timeout(1)     def test_lm_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_lm_uneven_forward`

Occurrences: 1

Context: ...sInstance(outputs["loss"].item(), float)      def test_lm_uneven_forward(self):         config = BartConfig(             v...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      def test_resize_embeddin...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...able() else ()     is_encoder_decoder = False     test_missing_keys = False      def setUp(         self,     ):     ...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_mnli_inference`

Occurrences: 1

Context: ...ual(results, expected_results)      @slow     def test_mnli_inference(self):         example_b = [0, 31414, 232, 328, 7...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_question_answering_forward`

Occurrences: 1

Context: ...sInstance(outputs["loss"].item(), float)      def test_question_answering_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_resize_embeddings_persists_embeddings_type`

Occurrences: 1

Context: ...without_tied_weights(self):         pass      def test_resize_embeddings_persists_embeddings_type(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_resize_tokens_embeddings_more`

Occurrences: 1

Context: ...ice)         model(**model.dummy_inputs)      def test_resize_tokens_embeddings_more(self):         config, input_ids, _ = self._get_c...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_sequence_classification_forward`

Occurrences: 1

Context: ...    return config, input_ids, batch_size      def test_sequence_classification_forward(self):         config, input_ids, batch_size = se...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_shift_tokens_right`

Occurrences: 1

Context: ...shape, (input_ids.shape[0], max_length))      def test_shift_tokens_right(self):         input_ids = torch.tensor([[71, 82,...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_tokenization`

Occurrences: 1

Context: ...ch.eq(shifted[:, 0], 2).all())      @slow     def test_tokenization(self):         tokenizer = BartTokenizer.from_pre...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_xsum_1_1_batch_generation`

Occurrences: 1

Context: ...ds)[0]         assert EXPECTED == result      def test_xsum_1_1_batch_generation(self):         # test batch          batch = self...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_xsum_1_1_generation`

Occurrences: 1

Context: ...trained("sshleifer/distilbart-xsum-1-1")      def test_xsum_1_1_generation(self):         hf = self.xsum_1_1_model         t...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_xsum_config_generation_params`

Occurrences: 1

Context: ...ssertEqual(EXPECTED_SUMMARY, decoded[0])      def test_xsum_config_generation_params(self):         config = BartConfig.from_pretraine...

[View in documentation](test_modeling_bart.py_docs.md)

### `test_xsum_summarization_same_as_fairseq`

Occurrences: 1

Context: ..._slice, logits_arr, atol=1e-3)      @slow     def test_xsum_summarization_same_as_fairseq(self):         model = BartForConditionalGenerati...

[View in documentation](test_modeling_bart.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... BartConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `timeout_decorator`

Occurrences: 2

Context: ...ock from functools import cached_property  import timeout_decorator  # noqa  from transformers import BartConfig, is_...

[View in documentation](test_modeling_bart.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...=True)          output, past_key_values = outputs.to_tuple()          # create hypothetical multiple next to...

[View in documentation](test_modeling_bart.py_docs.md)

### `tok_lst`

Occurrences: 2

Context: ...     raise AssertionError(msg)   def _long_tensor(tok_lst):     return torch.tensor(tok_lst, dtype=torch.lo...

[View in documentation](test_modeling_bart.py_docs.md)

### `token_str`

Occurrences: 2

Context: ... [" I went to the <mask>."]         results = [x["token_str"] for x in pbase(src_text)]         assert " bath...

[View in documentation](test_modeling_bart.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...t_ids,             penalty_alpha=0.5,             top_k=5,             max_length=64,             num_bea...

[View in documentation](test_modeling_bart.py_docs.md)

### `torch`

Occurrences: 46

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AutoModel...

[View in documentation](test_modeling_bart.py_docs.md)

### `torch_device`

Occurrences: 45

Context: ...uire_torch,     require_torch_fp16,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_bart.py_docs.md)

### `transformers`

Occurrences: 6

Context: ..._property  import timeout_decorator  # noqa  from transformers import BartConfig, is_torch_available from transf...

[View in documentation](test_modeling_bart.py_docs.md)

### `transformers.models.bart.modeling_bart`

Occurrences: 1

Context: ...  BartTokenizer,         pipeline,     )     from transformers.models.bart.modeling_bart import BartDecoder, BartEncoder, shift_tokens_rig...

[View in documentation](test_modeling_bart.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ormers import BartConfig, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_bart.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...x_length=64,             num_beams=1,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_bart.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...ART model."""  import copy import tempfile import unittest import unittest.mock from functools import cached...

[View in documentation](test_modeling_bart.py_docs.md)

### `unittest.mock`

Occurrences: 2

Context: ...mport copy import tempfile import unittest import unittest.mock from functools import cached_property  import tim...

[View in documentation](test_modeling_bart.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_bart.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...= model(input_ids, attention_mask=attention_mask, use_cache=True)          output, past_key_values = outputs....

[View in documentation](test_modeling_bart.py_docs.md)

### `use_labels`

Occurrences: 7

Context: ...  seq_length=7,         is_training=True,         use_labels=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_bart.py_docs.md)

### `vocab_size`

Occurrences: 33

Context: ..._training=True,         use_labels=False,         vocab_size=99,         hidden_size=16,         num_hidden_la...

[View in documentation](test_modeling_bart.py_docs.md)

### `xsum_1_1_model`

Occurrences: 4

Context: ...cebook/bart-large")      @cached_property     def xsum_1_1_model(self):         return BartForConditionalGeneratio...

[View in documentation](test_modeling_bart.py_docs.md)

