# Keywords: test_modeling_t5.py

**File**: `tests/models/t5/test_modeling_t5.py`
**Keywords extracted**: 318

---

## Keyword Index

### `AutoModelForSeq2SeqLM`

Occurrences: 4

Context: ...= 2.4 to run.")          from transformers import AutoModelForSeq2SeqLM, T5ForConditionalGeneration         from transfor...

[View in documentation](test_modeling_t5.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...onal as F      from transformers import (         AutoTokenizer,         ByT5Tokenizer,         T5EncoderModel,  ...

[View in documentation](test_modeling_t5.py_docs.md)

### `ByteVocabulary`

Occurrences: 1

Context: ...tch_size=1, tpu=None)         >>> vocab = t5.data.ByteVocabulary()         >>> score = t5_model.score(inputs=["Hel...

[View in documentation](test_modeling_t5.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_t5.py_docs.md)

### `DenseReluDense`

Occurrences: 12

Context: ...  self.assertTrue(model.decoder.block[0].layer[2].DenseReluDense.wo.weight.dtype == torch.float32)             sel...

[View in documentation](test_modeling_t5.py_docs.md)

### `Dusseldorf`

Occurrences: 2

Context: ...an for the prosecutor\'s office in'             " Dusseldorf, Christoph Kumpa, said medical records reveal Lub...

[View in documentation](test_modeling_t5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_t5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 Google T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_t5.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...k                 else:                     raise ImportError             return orig_import(name, *args, **kwa...

[View in documentation](test_modeling_t5.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ....TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_t5.py_docs.md)

### `Marseille`

Occurrences: 3

Context: ...         FRANCE_ARTICLE = (  # @noqa             "Marseille, France (CNN)The French prosecutor leading an inv...

[View in documentation](test_modeling_t5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_t5.py_docs.md)

### `MtfModel`

Occurrences: 3

Context: ...th = '<fill_in>'         >>> t5_model = t5.models.MtfModel(model_dir=path_to_mtf_small_t5_checkpoint, batch_...

[View in documentation](test_modeling_t5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_t5.py_docs.md)

### `SentencePieceVocabulary`

Occurrences: 4

Context: ... >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_to_mtf_small_t5_checkpoint = '<...

[View in documentation](test_modeling_t5.py_docs.md)

### `Seq2SeqLMDecoderExportableModuleWithStaticCache`

Occurrences: 2

Context: ... from transformers.integrations.executorch import Seq2SeqLMDecoderExportableModuleWithStaticCache          model_id = "google-t5/t5-small"         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `Seq2SeqLMEncoderExportableModule`

Occurrences: 2

Context: ... from transformers.integrations.executorch import Seq2SeqLMEncoderExportableModule          model_id = "google-t5/t5-small"         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `Seq2SeqLMExportableModule`

Occurrences: 2

Context: ... from transformers.integrations.executorch import Seq2SeqLMExportableModule          device = torch_device         batch_size...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5Config`

Occurrences: 8

Context: ...property  import pytest  from transformers import T5Config, is_torch_available from transformers.pytorch_uti...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5EncoderOnlyModelTest`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class T5EncoderOnlyModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5EncoderOnlyModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class T5EncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5ModelFp16Tests`

Occurrences: 1

Context: ...equire_accelerate @require_tokenizers @slow class T5ModelFp16Tests(unittest.TestCase):     def test_fp16_fp32_conver...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5ModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class T5ModelIntegrationTests(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class T5ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_t5.py_docs.md)

### `T5ModelTester`

Occurrences: 3

Context: ...      T5Model,         T5Tokenizer,     )   class T5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_t5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...g and loading are equal             with tempfile.TemporaryDirectory() as tmpdirname:                 tied_model.save_...

[View in documentation](test_modeling_t5.py_docs.md)

### `TestAsymmetricT5`

Occurrences: 1

Context: ...summary, original_summary)   @require_torch class TestAsymmetricT5(unittest.TestCase):     def build_model_and_check...

[View in documentation](test_modeling_t5.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (T5Model, T5F...

[View in documentation](test_modeling_t5.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 1

Context: ...his model)         if pipeline_test_case_name == "TokenClassificationPipelineTests" and not tokenizer_name.endswith("Fast"):        ...

[View in documentation](test_modeling_t5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...T5Tokenizer,     )   class T5ModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_t5.py_docs.md)

### `accelerate_available`

Occurrences: 2

Context: ...      if name == "accelerate":                 if accelerate_available:                     return accelerate_mock      ...

[View in documentation](test_modeling_t5.py_docs.md)

### `accelerate_mock`

Occurrences: 2

Context: ...     """         orig_import = __import__         accelerate_mock = unittest.mock.Mock()          # mock import of ...

[View in documentation](test_modeling_t5.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...   input_ids = t5_tokenizer(             article, add_special_tokens=False, truncation=True, max_length=512, return_te...

[View in documentation](test_modeling_t5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ntion_mask(self):         for model_class in self.all_generative_model_classes:             config, input_dict = self.model_test...

[View in documentation](test_modeling_t5.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (T5Model, T5ForConditionalGeneration,...

[View in documentation](test_modeling_t5.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_t5.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_t5.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...nerate(input_ids)          output_str = tokenizer.batch_decode(sequences, skip_special_tokens=True)[0]         s...

[View in documentation](test_modeling_t5.py_docs.md)

### `batch_size`

Occurrences: 38

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_t5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_t5.py_docs.md)

### `build_model_and_check_forward_pass`

Occurrences: 3

Context: ...lass TestAsymmetricT5(unittest.TestCase):     def build_model_and_check_forward_pass(self, **kwargs):         tester = T5ModelTester(s...

[View in documentation](test_modeling_t5.py_docs.md)

### `building`

Occurrences: 1

Context: ...ay as to effectively"             " block it from building a nuclear weapon. Expect pushback anyway, if the ...

[View in documentation](test_modeling_t5.py_docs.md)

### `cache_buffers`

Occurrences: 3

Context: ...Verify cache buffers existence and shapes         cache_buffers = [             (name, buffer)             for na...

[View in documentation](test_modeling_t5.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, cache_implementation="static"         )         static_text = tokenize...

[View in documentation](test_modeling_t5.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ncoder_sequence_length_dim},                     "cache_position": None,                 },                 strict...

[View in documentation](test_modeling_t5.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  import pytest  from transformers import T5Config...

[View in documentation](test_modeling_t5.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...d=self.decoder_start_token_id,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `check_resize_embeddings_t5_v1_1`

Occurrences: 2

Context: ...                     )                 )      def check_resize_embeddings_t5_v1_1(         self,         config,     ):         pre...

[View in documentation](test_modeling_t5.py_docs.md)

### `config_and_inputs`

Occurrences: 36

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...)         self.config_tester = ConfigTester(self, config_class=T5Config, d_model=37)      # `QAPipelineTests` is...

[View in documentation](test_modeling_t5.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...f.model_tester = T5ModelTester(self)         self.config_tester = ConfigTester(self, config_class=T5Config, d_mod...

[View in documentation](test_modeling_t5.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 4

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_with_sequence_classification_head`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_with_sequence_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `create_and_check_with_token_classification_head`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_with_token_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_t5.py_docs.md)

### `custom_generate`

Occurrences: 1

Context: ...,             trust_remote_code=True,             custom_generate="transformers-community/contrastive-search",     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `d_ff`

Occurrences: 12

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...ze=166,  # t5 forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 33

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_input_ids`

Occurrences: 46

Context: ...s[:, -1] = self.eos_token_id  # Eos Token         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_model`

Occurrences: 2

Context: ...e(full_model, T5ForConditionalGeneration)         decoder_model = (             Seq2SeqLMDecoderExportableModuleW...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_seq_length`

Occurrences: 12

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For common tests         is_training...

[View in documentation](test_modeling_t5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_t5.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...      "google-t5/t5-small", dtype=torch.bfloat16, device_map="auto"         )         self.assertTrue(model.de...

[View in documentation](test_modeling_t5.py_docs.md)

### `do_sample`

Occurrences: 8

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_t5.py_docs.md)

### `dropout_rate`

Occurrences: 12

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_t5.py_docs.md)

### `dynamic_shapes`

Occurrences: 2

Context: ...             encoder_model, (example_input_ids,), dynamic_shapes={"input_ids": {1: seq_len_dim}}, strict=True     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_t5.py_docs.md)

### `early_stopping`

Occurrences: 2

Context: ..._size=3,             do_sample=False,             early_stopping=True,         )          decoded = tok.batch_deco...

[View in documentation](test_modeling_t5.py_docs.md)

### `en_text`

Occurrences: 6

Context: ...ic_params(model, "translation_en_to_de")          en_text = '"Luigi often said to me that he never wanted t...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...  "decoder_input_ids": None,                     "encoder_hidden_states": {1: encoder_sequence_length_dim},              ...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_model`

Occurrences: 3

Context: ...ids=example_input_ids).last_hidden_state          encoder_model = Seq2SeqLMEncoderExportableModule(model)        ...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_seq_length`

Occurrences: 15

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For co...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...  encoder_sequence_length_dim = torch.export.Dim("encoder_sequence_length", max=4096)              exported_program = torch...

[View in documentation](test_modeling_t5.py_docs.md)

### `encoder_sequence_length_dim`

Occurrences: 2

Context: ...e model         with torch.no_grad():             encoder_sequence_length_dim = torch.export.Dim("encoder_sequence_length", max...

[View in documentation](test_modeling_t5.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_t5.py_docs.md)

### `example_cache_position`

Occurrences: 2

Context: ...r([[0]], dtype=torch.long)  # Start token         example_cache_position = torch.tensor([0], dtype=torch.long)          # ...

[View in documentation](test_modeling_t5.py_docs.md)

### `example_decoder_input_ids`

Occurrences: 2

Context: ...         )          # Prepare test inputs         example_decoder_input_ids = torch.tensor([[0]], dtype=torch.long)  # Start ...

[View in documentation](test_modeling_t5.py_docs.md)

### `example_encoder_hidden_states`

Occurrences: 2

Context: ...       # For T5-small, hidden size is 512         example_encoder_hidden_states = torch.zeros((batch_size, 10, 512), dtype=torch....

[View in documentation](test_modeling_t5.py_docs.md)

### `example_input_ids`

Occurrences: 4

Context: ...oogle-t5/t5-small"         device = "cpu"         example_input_ids = torch.ones((1, 10), dtype=torch.long).to(device...

[View in documentation](test_modeling_t5.py_docs.md)

### `expected_summaries`

Occurrences: 2

Context: ...ance is scheduled for May 18."         )          expected_summaries = [             "<pad> "             'prosecutor:...

[View in documentation](test_modeling_t5.py_docs.md)

### `expected_translation`

Occurrences: 4

Context: ...brothers to end up in court", she wrote.'         expected_translation = (             '<pad> "Luigi sagte mir oft, dass...

[View in documentation](test_modeling_t5.py_docs.md)

### `exported_output`

Occurrences: 2

Context: ...d model         with torch.no_grad():             exported_output = exported_program.module()(example_input_ids)   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `exported_program`

Occurrences: 5

Context: ...ort.Dim("sequence_length", max=4096)              exported_program = torch.export.export(                 encoder_mo...

[View in documentation](test_modeling_t5.py_docs.md)

### `extra_ids`

Occurrences: 2

Context: ...PieceVocabulary(path_to_mtf_small_spm_model_path, extra_ids=100)         >>> score = t5_model.score(inputs=["...

[View in documentation](test_modeling_t5.py_docs.md)

### `feature_extractor_name`

Occurrences: 2

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if tokeni...

[View in documentation](test_modeling_t5.py_docs.md)

### `feed_forward_proj`

Occurrences: 2

Context: ...config.tie_word_embeddings = False         config.feed_forward_proj = "gated-gelu"         self.model_tester.create_a...

[View in documentation](test_modeling_t5.py_docs.md)

### `fill_in`

Occurrences: 5

Context: ...          >>> path_to_mtf_small_t5_checkpoint = '<fill_in>'         >>> path_to_mtf_small_spm_model_path = ...

[View in documentation](test_modeling_t5.py_docs.md)

### `from_pretrained`

Occurrences: 31

Context: ...dirname)                 tied_model = model_class.from_pretrained(tmpdirname)                 tied_model.to(torch_d...

[View in documentation](test_modeling_t5.py_docs.md)

### `full_model`

Occurrences: 6

Context: ...x_cache_len = 123         device = "cpu"          full_model = AutoModelForSeq2SeqLM.from_pretrained(model_id)...

[View in documentation](test_modeling_t5.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  import pytest  from trans...

[View in documentation](test_modeling_t5.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...rDown() is removed.         cleanup(torch_device, gc_collect=False)      @cached_property     def model(self):...

[View in documentation](test_modeling_t5.py_docs.md)

### `generated_ids`

Occurrences: 8

Context: ...to(model.device)          # Dynamic Cache         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOK...

[View in documentation](test_modeling_t5.py_docs.md)

### `generated_summary`

Occurrences: 2

Context: ...put_ids, max_new_tokens=max_cache_length)         generated_summary = tokenizer.decode(generated_ids, skip_special_to...

[View in documentation](test_modeling_t5.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...-community/contrastive-search",         )         generated_text = t5_tokenizer.batch_decode(outputs, skip_special...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...ls,     ):         model = T5Model(config=config).get_decoder().to(torch_device).eval()         # first forward...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...rocm", (9, 4)): -19.0846,             }         ).get_expectation()         self.assertTrue(abs(mtf_score - EXPECTE...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...size - 10)          self.parent.assertEqual(model.get_input_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._size - 10)         self.parent.assertEqual(model.get_output_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def get_pipeline_config(self):         return T5Config(             vocab...

[View in documentation](test_modeling_t5.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_t5.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_t5.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...ertEqual(512, dct["input_ids"].shape[1])          hypotheses_batch = model.generate(             **dct,             ...

[View in documentation](test_modeling_t5.py_docs.md)

### `ids_tensor`

Occurrences: 21

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_t5.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_t5.py_docs.md)

### `import_accelerate_mock`

Occurrences: 2

Context: ...          # mock import of accelerate         def import_accelerate_mock(name, *args, **kwargs):             if name == "a...

[View in documentation](test_modeling_t5.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_t5.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...all_generative_model_classes:             config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_t5.py_docs.md)

### `input_ids`

Occurrences: 119

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_t5.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_t5.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...el, {torch.nn.Linear}, dtype=torch.qint8)         input_text = "Answer the following yes/no question by reason...

[View in documentation](test_modeling_t5.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_t5.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...   # T5ForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_t5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 8

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The small T5 model needs higher perc...

[View in documentation](test_modeling_t5.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 2

Context: ...y` (where this test fails for this model)     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_t5.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...import pytest  from transformers import T5Config, is_torch_available from transformers.pytorch_utils import is_torch_g...

[View in documentation](test_modeling_t5.py_docs.md)

### `is_torch_greater_or_equal_than_2_4`

Occurrences: 4

Context: ..._available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_t5.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._seq_length=7,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_t5.py_docs.md)

### `key_cache_`

Occurrences: 1

Context: ...m.named_buffers()             if name.startswith("key_cache_") or name.startswith("value_cache_")         ]   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `last_hidden_state`

Occurrences: 11

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `length_penalty`

Occurrences: 2

Context: ...      **dct,             num_beams=4,             length_penalty=2.0,             max_length=142,             min_...

[View in documentation](test_modeling_t5.py_docs.md)

### `lm_labels`

Occurrences: 27

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_t5.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_t5.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...s but does not tie them             model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)        ...

[View in documentation](test_modeling_t5.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_t5.py_docs.md)

### `logits_compiled`

Occurrences: 2

Context: ..., mode="reduce-overhead", fullgraph=True)         logits_compiled = model(**inputs)         torch.testing.assert_cl...

[View in documentation](test_modeling_t5.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_t5.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_t5.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_t5.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_t5.py_docs.md)

### `max_cache_len`

Occurrences: 3

Context: ...n for static cache         batch_size = 1         max_cache_len = 123         device = "cpu"          full_model ...

[View in documentation](test_modeling_t5.py_docs.md)

### `max_cache_length`

Occurrences: 4

Context: ...ice = torch_device         batch_size = 1         max_cache_length = 1234         max_hidden_seq_length = 5678      ...

[View in documentation](test_modeling_t5.py_docs.md)

### `max_hidden_seq_length`

Occurrences: 3

Context: ..._size = 1         max_cache_length = 1234         max_hidden_seq_length = 5678         model_id = "google-t5/t5-small"   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False)         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...alty=2.0,             max_length=142,             min_length=56,             no_repeat_ngram_size=3,          ...

[View in documentation](test_modeling_t5.py_docs.md)

### `model`

Occurrences: 154

Context: ...attention_mask,         lm_labels,     ):         model = T5Model(config=config)         model.to(torch_d...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_architecture`

Occurrences: 2

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...ntion_mask,         lm_labels,     ):         for model_class in [T5Model, T5ForConditionalGeneration]:        ...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_dir`

Occurrences: 3

Context: ...ll_in>'         >>> t5_model = t5.models.MtfModel(model_dir=path_to_mtf_small_t5_checkpoint, batch_size=1, tp...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_id`

Occurrences: 8

Context: ... import Seq2SeqLMEncoderExportableModule          model_id = "google-t5/t5-small"         device = "cpu"    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...    def test_model_from_pretrained(self):         model_name = "google-t5/t5-small"         model = T5Model.fr...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...tied_config).to(torch_device).eval()              model_result = model(                 input_ids=input_ids,    ...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...del needs higher percentages for CPU/MP tests     model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_t5.py_docs.md)

### `model_tester`

Occurrences: 44

Context: ...0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = T5ModelTester(self)         self.config_tester ...

[View in documentation](test_modeling_t5.py_docs.md)

### `mtf_score`

Occurrences: 6

Context: ...ce), labels=labels.to(torch_device)).loss         mtf_score = -(labels.shape[-1] * loss.item())          EXPE...

[View in documentation](test_modeling_t5.py_docs.md)

### `named_buffers`

Occurrences: 1

Context: ...             for name, buffer in exported_program.named_buffers()             if name.startswith("key_cache_") or...

[View in documentation](test_modeling_t5.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_t5.py_docs.md)

### `new_truncated_translation`

Occurrences: 2

Context: ...      translation = tok.decode(output[0])         new_truncated_translation = (             "<pad> "             "Cette secti...

[View in documentation](test_modeling_t5.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_t5.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_t5.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_t5.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_t5.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      def te...

[View in documentation](test_modeling_t5.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 2

Context: ...ength=142,             min_length=56,             no_repeat_ngram_size=3,             do_sample=False,             early...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...utputs["logits"].size(), (self.batch_size, config.num_labels))         self.parent.assertEqual(outputs["loss"]...

[View in documentation](test_modeling_t5.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_t5.py_docs.md)

### `orig_import`

Occurrences: 2

Context: ...dules` correctly does its job         """         orig_import = __import__         accelerate_mock = unittest.m...

[View in documentation](test_modeling_t5.py_docs.md)

### `original_model`

Occurrences: 2

Context: ... # Also run original model for comparison         original_model = T5ForConditionalGeneration.from_pretrained(mode...

[View in documentation](test_modeling_t5.py_docs.md)

### `original_output`

Occurrences: 2

Context: ...parison         with torch.no_grad():             original_output = model(input_ids=example_input_ids).last_hidden_...

[View in documentation](test_modeling_t5.py_docs.md)

### `original_outputs`

Occurrences: 2

Context: ....eval()         with torch.no_grad():             original_outputs = original_model.generate(input_ids, max_length=5...

[View in documentation](test_modeling_t5.py_docs.md)

### `original_summary`

Occurrences: 2

Context: ...te(input_ids, max_length=50, num_beams=1)         original_summary = tokenizer.decode(original_outputs[0], skip_spec...

[View in documentation](test_modeling_t5.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_t5.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_str`

Occurrences: 2

Context: ...   sequences = model.generate(input_ids)          output_str = tokenizer.batch_decode(sequences, skip_special_...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_t5.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_t5.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_t5.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_t5.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scop...

[View in documentation](test_modeling_t5.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_t5.py_docs.md)

### `path_to_mtf_small_spm_model_path`

Occurrences: 4

Context: ...mtf_small_t5_checkpoint = '<fill_in>'         >>> path_to_mtf_small_spm_model_path = '<fill_in>'         >>> t5_model = t5.models.Mt...

[View in documentation](test_modeling_t5.py_docs.md)

### `path_to_tf_checkpoint`

Occurrences: 1

Context: ...      >>> t5_model = t5.models.MtfModel(model_dir=path_to_tf_checkpoint, batch_size=1, tpu=None)         >>> vocab = t5.d...

[View in documentation](test_modeling_t5.py_docs.md)

### `penalty_alpha`

Occurrences: 1

Context: ...odel.generate(             input_ids,             penalty_alpha=0.5,             top_k=5,             max_length=...

[View in documentation](test_modeling_t5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": T...

[View in documentation](test_modeling_t5.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 4

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_t5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 22

Context: ...    self.decoder_layers = decoder_layers      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_t5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...config.vocab_size, prev_vocab_size - 10)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_t5.py_docs.md)

### `prev_vocab_size`

Occurrences: 5

Context: ...1_1(         self,         config,     ):         prev_vocab_size = config.vocab_size          config.tie_word_embe...

[View in documentation](test_modeling_t5.py_docs.md)

### `processor_name`

Occurrences: 2

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if tokenizer_name is None:       ...

[View in documentation](test_modeling_t5.py_docs.md)

### `prompt_token_ids`

Occurrences: 1

Context: ...ids          generated_ids = exported_t5.generate(prompt_token_ids=input_ids, max_new_tokens=max_cache_length)      ...

[View in documentation](test_modeling_t5.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...est from functools import cached_property  import pytest  from transformers import T5Config, is_torch_avai...

[View in documentation](test_modeling_t5.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...rt T5Config, is_torch_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_t5.py_docs.md)

### `quantize_dynamic`

Occurrences: 2

Context: ...""         Test that a simple `torch.quantization.quantize_dynamic` call works on a T5 model.         """         mo...

[View in documentation](test_modeling_t5.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_t5.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `random_slice_idx`

Occurrences: 15

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_t5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 12

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_t5.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_accelerate,     require_sentencepiece,     require_tokenizer...

[View in documentation](test_modeling_t5.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...tations,     cleanup,     require_accelerate,     require_sentencepiece,     require_tokenizers,     require_torch,     r...

[View in documentation](test_modeling_t5.py_docs.md)

### `require_tokenizers`

Occurrences: 3

Context: ...equire_accelerate,     require_sentencepiece,     require_tokenizers,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_t5.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_t5.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...e,     require_tokenizers,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_t5.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...fig=config).to(torch_device).eval()         model.resize_token_embeddings(prev_vocab_size - 10)          self.parent.assert...

[View in documentation](test_modeling_t5.py_docs.md)

### `return_tensors`

Occurrences: 16

Context: ...tweet?"         input_ids = tokenizer(input_text, return_tensors="pt").input_ids         _ = model.generate(input_...

[View in documentation](test_modeling_t5.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_t5.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ctory() as tmpdirname:                 tied_model.save_pretrained(tmpdirname)                 tied_model = model_cl...

[View in documentation](test_modeling_t5.py_docs.md)

### `sentencepiece_vocabulary`

Occurrences: 2

Context: ... # pip install t5==0.7.1         >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_...

[View in documentation](test_modeling_t5.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...r_model         with torch.no_grad():             seq_len_dim = torch.export.Dim("sequence_length", max=4096)  ...

[View in documentation](test_modeling_t5.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_t5.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...ad():             seq_len_dim = torch.export.Dim("sequence_length", max=4096)              exported_program = torch...

[View in documentation](test_modeling_t5.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = T5ModelTester(...

[View in documentation](test_modeling_t5.py_docs.md)

### `side_effect`

Occurrences: 1

Context: ...  with unittest.mock.patch("builtins.__import__", side_effect=import_accelerate_mock):             accelerate_a...

[View in documentation](test_modeling_t5.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...   output_str = tokenizer.batch_decode(sequences, skip_special_tokens=True)[0]         self.assertTrue(output_str == "H...

[View in documentation](test_modeling_t5.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...      model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)              torch.manual_seed(0...

[View in documentation](test_modeling_t5.py_docs.md)

### `static_compiled_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_t5.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_t5.py_docs.md)

### `suicidal`

Occurrences: 3

Context: ... said medical records reveal Lubitz suffered from suicidal tendencies at"             " some point before hi...

[View in documentation](test_modeling_t5.py_docs.md)

### `t5.data.sentencepiece_vocabulary`

Occurrences: 2

Context: ...port t5  # pip install t5==0.7.1         >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_...

[View in documentation](test_modeling_t5.py_docs.md)

### `task_specific_params`

Occurrences: 1

Context: ...odel, task):     model.config.update(model.config.task_specific_params[task])   @require_torch @require_accelerate @requ...

[View in documentation](test_modeling_t5.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ...ModelIntegrationTests(unittest.TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_t5.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License.   import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         NUM_TOKENS_TO_GENERATE = 40       ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_compile_static_cache_encoder`

Occurrences: 1

Context: ...rator     @pytest.mark.torch_compile_test     def test_compile_static_cache_encoder(self):         prompts = [             "summarize...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-4)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_config_and_model_silu_gated`

Occurrences: 1

Context: ...ad():                 model(**inputs)[0]      def test_config_and_model_silu_gated(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_contrastive_search_t5`

Occurrences: 1

Context: ... manuel: remove this in v4.62.0     @slow     def test_contrastive_search_t5(self):         article = (             " New York...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ..._classification_head(*config_and_inputs)      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_decoder_model_past_with_3d_attn_mask(self):         (             config,             ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_defaulting_to_symmetry`

Occurrences: 1

Context: ...    assert len(model.decoder.block) == 1      def test_defaulting_to_symmetry(self):         # num_hidden_layers is passed to T...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_encoder_decoder_shared_weights`

Occurrences: 1

Context: ...with_past_key_values(*config_and_inputs)      def test_encoder_decoder_shared_weights(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_export_decoder`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_decoder(self):         """Test exporting T5 decoder with ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_export_encoder`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_encoder(self):         """Test exporting T5EncoderModel t...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_export_t5_summarization`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export_t5_summarization(self):         """Test composing exported T5 enco...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_fp16_fp32_conversion`

Occurrences: 1

Context: ...lass T5ModelFp16Tests(unittest.TestCase):     def test_fp16_fp32_conversion(self):         r"""         A test to check wheth...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...abels_via_shift_left(*config_and_inputs)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 2

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ize_embeddings_t5_v1_1(config)      @slow     def test_model_from_pretrained(self):         model_name = "google-t5/t5-small" ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_model_v1_1`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_v1_1(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The sm...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_small_byt5_integration_test`

Occurrences: 1

Context: ...core - EXPECTED_SCORE) < 1e-4)      @slow     def test_small_byt5_integration_test(self):         """         For comparison run:   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_small_decoder`

Occurrences: 1

Context: ...loss"].size() == ()         return model      def test_small_decoder(self):         # num_hidden_layers is passed to T...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_small_generation`

Occurrences: 1

Context: ... _ = model.generate(input_ids)      @slow     def test_small_generation(self):         model = T5ForConditionalGeneration...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_small_integration_test`

Occurrences: 1

Context: ...(output_str == "Hello there!")      @slow     def test_small_integration_test(self):         """         For comparison run:   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_small_v1_1_integration_test`

Occurrences: 1

Context: ...core - EXPECTED_SCORE) < 1e-4)      @slow     def test_small_v1_1_integration_test(self):         """         For comparison run:   ...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_summarization`

Occurrences: 1

Context: ...core - EXPECTED_SCORE) < 1e-4)      @slow     def test_summarization(self):         model = self.model         tok = s...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_torch_quant`

Occurrences: 1

Context: ...retrained("google-t5/t5-base")      @slow     def test_torch_quant(self):         r"""         Test that a simple `t...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_translation_en_to_de`

Occurrences: 1

Context: ...l(expected_summaries, decoded)      @slow     def test_translation_en_to_de(self):         model = self.model         tok = s...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_translation_en_to_fr`

Occurrences: 1

Context: ...slation, expected_translation)      @slow     def test_translation_en_to_fr(self):         model = self.model  # google-t5/t5...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_translation_en_to_ro`

Occurrences: 1

Context: ...on, new_truncated_translation)      @slow     def test_translation_en_to_ro(self):         model = self.model         tok = s...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_v1_1_resize_embeddings`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_v1_1_resize_embeddings(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_with_sequence_classification_head`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_with_sequence_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `test_with_token_classification_head`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_with_token_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_t5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_t5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...g = copy.deepcopy(config)             tied_config.tie_encoder_decoder = True             tied_model = model_class(confi...

[View in documentation](test_modeling_t5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ev_vocab_size = config.vocab_size          config.tie_word_embeddings = False         model = T5ForConditionalGeneratio...

[View in documentation](test_modeling_t5.py_docs.md)

### `tied_config`

Occurrences: 3

Context: ...se)              torch.manual_seed(0)             tied_config = copy.deepcopy(config)             tied_config.t...

[View in documentation](test_modeling_t5.py_docs.md)

### `tied_model`

Occurrences: 7

Context: ...ied_config.tie_encoder_decoder = True             tied_model = model_class(config=tied_config).to(torch_device...

[View in documentation](test_modeling_t5.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...ecoder_attention_mask,             )              tied_model_result = tied_model(                 input_ids=input_ids...

[View in documentation](test_modeling_t5.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_t5.py_docs.md)

### `tokenizer`

Occurrences: 30

Context: ...").to(torch_device)      @cached_property     def tokenizer(self):         return T5Tokenizer.from_pretrained...

[View in documentation](test_modeling_t5.py_docs.md)

### `tokenizer_name`

Occurrences: 6

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_t5.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...t_ids,             penalty_alpha=0.5,             top_k=5,             max_length=64,             trust_r...

[View in documentation](test_modeling_t5.py_docs.md)

### `torch`

Occurrences: 81

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_t5.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Auto...

[View in documentation](test_modeling_t5.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...w     @require_torch_accelerator     @pytest.mark.torch_compile_test     def test_compile_static_cache(self):         ...

[View in documentation](test_modeling_t5.py_docs.md)

### `torch_device`

Occurrences: 48

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_t5.py_docs.md)

### `torch_export_test`

Occurrences: 3

Context: ...-3:, -3], rtol=1e-5, atol=1e-5)      @pytest.mark.torch_export_test     @slow     def test_export_encoder(self):     ...

[View in documentation](test_modeling_t5.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...tools import cached_property  import pytest  from transformers import T5Config, is_torch_available from transfor...

[View in documentation](test_modeling_t5.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 3

Context: ...est requires torch >= 2.4 to run.")          from transformers.integrations.executorch import Seq2SeqLMEncoderExportableModule          ...

[View in documentation](test_modeling_t5.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...sformers import T5Config, is_torch_available from transformers.pytorch_utils import is_torch_greater_or_equal_than_2_4 from tr...

[View in documentation](test_modeling_t5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ls import is_torch_greater_or_equal_than_2_4 from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_t5.py_docs.md)

### `translation_en_to_de`

Occurrences: 1

Context: ...okenizer         use_task_specific_params(model, "translation_en_to_de")          en_text = '"Luigi often said to me tha...

[View in documentation](test_modeling_t5.py_docs.md)

### `translation_en_to_fr`

Occurrences: 1

Context: ...okenizer         use_task_specific_params(model, "translation_en_to_fr")          en_text = (             ' This image s...

[View in documentation](test_modeling_t5.py_docs.md)

### `translation_en_to_ro`

Occurrences: 1

Context: ...okenizer         use_task_specific_params(model, "translation_en_to_ro")         en_text = "Taco Bell said it plans to a...

[View in documentation](test_modeling_t5.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add casaul pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_t5.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...  top_k=5,             max_length=64,             trust_remote_code=True,             custom_generate="transformers-c...

[View in documentation](test_modeling_t5.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...the License.   import copy import tempfile import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_t5.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_t5.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t forward pass         outputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(inpu...

[View in documentation](test_modeling_t5.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_t5.py_docs.md)

### `use_task_specific_params`

Occurrences: 5

Context: ...          return True          return False   def use_task_specific_params(model, task):     model.config.update(model.confi...

[View in documentation](test_modeling_t5.py_docs.md)

### `value_cache_`

Occurrences: 1

Context: ...name.startswith("key_cache_") or name.startswith("value_cache_")         ]          # Verify cache buffers      ...

[View in documentation](test_modeling_t5.py_docs.md)

### `vocab_size`

Occurrences: 29

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_t5.py_docs.md)

### `wrapped_model`

Occurrences: 2

Context: ...e(full_model, T5ForConditionalGeneration)         wrapped_model = Seq2SeqLMExportableModule(             full_mod...

[View in documentation](test_modeling_t5.py_docs.md)

