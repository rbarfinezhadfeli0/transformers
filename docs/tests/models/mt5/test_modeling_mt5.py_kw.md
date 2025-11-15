# Keywords: test_modeling_mt5.py

**File**: `tests/models/mt5/test_modeling_mt5.py`
**Keywords extracted**: 202

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...s import (         AutoModelForSeq2SeqLM,         AutoTokenizer,         MT5EncoderModel,         MT5ForCondition...

[View in documentation](test_modeling_mt5.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mt5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5Config`

Occurrences: 6

Context: ...empfile import unittest  from transformers import MT5Config, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5EncoderOnlyModelTest`

Occurrences: 2

Context: ...ling_t5.T5EncoderOnlyModelTest with T5->MT5 class MT5EncoderOnlyModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5EncoderOnlyModelTester`

Occurrences: 2

Context: ...ng_t5.T5EncoderOnlyModelTester with T5->MT5 class MT5EncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5IntegrationTest`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class MT5IntegrationTest(unittest.TestCase):     @slow     def test_small_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5ModelTest`

Occurrences: 1

Context: ...->MT5, google-t5/t5-small->google/mt5-small class MT5ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MT5ModelTester`

Occurrences: 2

Context: ...test_modeling_t5.T5ModelTester with T5->MT5 class MT5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mt5.py_docs.md)

### `MtfModel`

Occurrences: 1

Context: ...th = '<fill_in>'         >>> t5_model = t5.models.MtfModel(model_dir=path_to_mtf_small_mt5_checkpoint, batch...

[View in documentation](test_modeling_mt5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_mt5.py_docs.md)

### `SentencePieceVocabulary`

Occurrences: 2

Context: ... >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_to_mtf_small_mt5_checkpoint = '...

[View in documentation](test_modeling_mt5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...g and loading are equal             with tempfile.TemporaryDirectory() as tmpdirname:                 tied_model.save_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (MT5Model, MT...

[View in documentation](test_modeling_mt5.py_docs.md)

### `TokenClassificationPipelineTests`

Occurrences: 1

Context: ...his model)         if pipeline_test_case_name == "TokenClassificationPipelineTests" and not tokenizer_name.endswith("Fast"):        ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...Tester with T5->MT5 class MT5ModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_mt5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ntion_mask(self):         for model_class in self.all_generative_model_classes:             config, input_dict = self.model_test...

[View in documentation](test_modeling_mt5.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (MT5Model, MT5ForConditionalGeneratio...

[View in documentation](test_modeling_mt5.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_mt5.py_docs.md)

### `attention_mask`

Occurrences: 52

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_mt5.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_mt5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_mt5.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...d=self.decoder_start_token_id,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `check_resize_embeddings_t5_v1_1`

Occurrences: 2

Context: ...                     )                 )      def check_resize_embeddings_t5_v1_1(         self,         config,     ):         pre...

[View in documentation](test_modeling_mt5.py_docs.md)

### `config_and_inputs`

Occurrences: 36

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...)         self.config_tester = ConfigTester(self, config_class=MT5Config, d_model=37)      # `QAPipelineTests` i...

[View in documentation](test_modeling_mt5.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ....model_tester = MT5ModelTester(self)         self.config_tester = ConfigTester(self, config_class=MT5Config, d_mo...

[View in documentation](test_modeling_mt5.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 4

Context: ...ast_cache == output_without_past_cache))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_with_sequence_classification_head`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_with_sequence_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `create_and_check_with_token_classification_head`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_with_token_classification_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `d_ff`

Occurrences: 12

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...ze=166,  # t5 forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 30

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 42

Context: ...s[:, -1] = self.eos_token_id  # Eos Token         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 1

Context: ... = wte(encoder_input_ids)                 inputs["decoder_inputs_embeds"] = wte(decoder_input_ids)              with torc...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_seq_length`

Occurrences: 11

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For common tests         is_training...

[View in documentation](test_modeling_mt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_mt5.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_mt5.py_docs.md)

### `dropout_rate`

Occurrences: 12

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_mt5.py_docs.md)

### `encoder_input_ids`

Occurrences: 3

Context: ...ts["input_ids"]             else:                 encoder_input_ids = inputs["input_ids"]                 decoder_inp...

[View in documentation](test_modeling_mt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_mt5.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_mt5.py_docs.md)

### `encoder_seq_length`

Occurrences: 15

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=7,         # For co...

[View in documentation](test_modeling_mt5.py_docs.md)

### `eos_token_id`

Occurrences: 14

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `feature_extractor_name`

Occurrences: 2

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if tokeni...

[View in documentation](test_modeling_mt5.py_docs.md)

### `feed_forward_proj`

Occurrences: 2

Context: ...config.tie_word_embeddings = False         config.feed_forward_proj = "gated-gelu"         self.model_tester.create_a...

[View in documentation](test_modeling_mt5.py_docs.md)

### `fill_in`

Occurrences: 2

Context: ...         >>> path_to_mtf_small_mt5_checkpoint = '<fill_in>'         >>> path_to_mtf_small_mt5_spm_model_pat...

[View in documentation](test_modeling_mt5.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...dirname)                 tied_model = model_class.from_pretrained(tmpdirname)                 tied_model.to(torch_d...

[View in documentation](test_modeling_mt5.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...s,     ):         model = MT5Model(config=config).get_decoder().to(torch_device).eval()         # first forward...

[View in documentation](test_modeling_mt5.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...size - 10)          self.parent.assertEqual(model.get_input_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._size - 10)         self.parent.assertEqual(model.get_output_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def get_pipeline_config(self):         return MT5Config(             voca...

[View in documentation](test_modeling_mt5.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_mt5.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_mt5.py_docs.md)

### `ids_tensor`

Occurrences: 21

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mt5.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_mt5.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...all_generative_model_classes:             config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_mt5.py_docs.md)

### `input_ids`

Occurrences: 83

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_mt5.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...  # MT5ForSequenceClassification does not support inputs_embeds     def test_inputs_embeds(self):         config,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 8

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The small MT5 model needs higher per...

[View in documentation](test_modeling_mt5.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 2

Context: ...y` (where this test fails for this model)     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...ort unittest  from transformers import MT5Config, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._seq_length=7,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_mt5.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `lm_labels`

Occurrences: 25

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_mt5.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_mt5.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...s but does not tie them             model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)        ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_mt5.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_mt5.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_mt5.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_mt5.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_mt5.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_architecture`

Occurrences: 2

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...ntion_mask,         lm_labels,     ):         for model_class in [MT5Model, MT5ForConditionalGeneration]:      ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_dir`

Occurrences: 1

Context: ...ll_in>'         >>> t5_model = t5.models.MtfModel(model_dir=path_to_mtf_small_mt5_checkpoint, batch_size=1, t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/mt5-small"         model = MT5Model.fro...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...tied_config).to(torch_device).eval()              model_result = model(                 input_ids=input_ids,    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...del needs higher percentages for CPU/MP tests     model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_mt5.py_docs.md)

### `model_tester`

Occurrences: 44

Context: ...0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = MT5ModelTester(self)         self.config_tester...

[View in documentation](test_modeling_mt5.py_docs.md)

### `mtf_score`

Occurrences: 2

Context: ...ce), labels=labels.to(torch_device)).loss         mtf_score = -(labels.shape[-1] * loss.item())          EXPE...

[View in documentation](test_modeling_mt5.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_mt5.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_mt5.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mt5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = wte(decoder_input_ids)              with torch.no_grad():                 model(**inputs)[0]      def te...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_hidden_layers`

Occurrences: 9

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...utputs["logits"].size(), (self.batch_size, config.num_labels))         self.parent.assertEqual(outputs["loss"]...

[View in documentation](test_modeling_mt5.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_mt5.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_mt5.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_mt5.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_mt5.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scop...

[View in documentation](test_modeling_mt5.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_mt5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_mt5.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 4

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_mt5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 21

Context: ...    self.decoder_layers = decoder_layers      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_mt5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...config.vocab_size, prev_vocab_size - 10)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mt5.py_docs.md)

### `prev_vocab_size`

Occurrences: 5

Context: ...1_1(         self,         config,     ):         prev_vocab_size = config.vocab_size          config.tie_word_embe...

[View in documentation](test_modeling_mt5.py_docs.md)

### `processor_name`

Occurrences: 2

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if tokenizer_name is None:       ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_mt5.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `random_slice_idx`

Occurrences: 15

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_mt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 12

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     s...

[View in documentation](test_modeling_mt5.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...ing_utils import (     require_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_mt5.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...equire_sentencepiece,     require_tokenizers,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_mt5.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...fig=config).to(torch_device).eval()         model.resize_token_embeddings(prev_vocab_size - 10)          self.parent.assert...

[View in documentation](test_modeling_mt5.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...lForSeq2SeqLM.from_pretrained("google/mt5-small", return_dict=True).to(torch_device)         tokenizer = AutoTo...

[View in documentation](test_modeling_mt5.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...l")          input_ids = tokenizer("Hello there", return_tensors="pt").input_ids         labels = tokenizer("Hi I ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_mt5.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ctory() as tmpdirname:                 tied_model.save_pretrained(tmpdirname)                 tied_model = model_cl...

[View in documentation](test_modeling_mt5.py_docs.md)

### `sentencepiece_vocabulary`

Occurrences: 1

Context: ... # pip install t5==0.7.1         >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_mt5.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = MT5ModelTester...

[View in documentation](test_modeling_mt5.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...      model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)              torch.manual_seed(0...

[View in documentation](test_modeling_mt5.py_docs.md)

### `t5.data.sentencepiece_vocabulary`

Occurrences: 1

Context: ...port t5  # pip install t5==0.7.1         >>> from t5.data.sentencepiece_vocabulary import SentencePieceVocabulary          >>> path_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...imitations under the License.  import copy import tempfile import unittest  from transformers import MT5Conf...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-4)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_config_and_model_silu_gated`

Occurrences: 1

Context: ...ad():                 model(**inputs)[0]      def test_config_and_model_silu_gated(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ..._classification_head(*config_and_inputs)      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_decoder_model_past_with_3d_attn_mask(self):         (             config,             ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_encoder_decoder_shared_weights`

Occurrences: 1

Context: ...with_past_key_values(*config_and_inputs)      def test_encoder_decoder_shared_weights(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...sification does not support inputs_embeds     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...abels_via_shift_left(*config_and_inputs)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 2

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ize_embeddings_t5_v1_1(config)      @slow     def test_model_from_pretrained(self):         model_name = "google/mt5-small"   ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_model_v1_1`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_v1_1(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True     is_encoder_decoder = True     # The sm...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_small_integration_test`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_small_integration_test(self):         """         For comparison run:   ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_v1_1_resize_embeddings`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_v1_1_resize_embeddings(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_with_sequence_classification_head`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_with_sequence_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `test_with_token_classification_head`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_with_token_classification_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_mt5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t MT5Config, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTest`

Occurrences: 1

Context: ...       return config, inputs_dict   # Copied from tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTest with T5->MT5 class MT5EncoderOnlyModelTest(ModelT...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTester`

Occurrences: 1

Context: ...      self.assertIsNotNone(model)   # Copied from tests.models.t5.test_modeling_t5.T5EncoderOnlyModelTester with T5->MT5 class MT5EncoderOnlyModelTester:    ...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5ModelTest`

Occurrences: 1

Context: ...onfig, inputs_dict   @require_torch # Copied from tests.models.t5.test_modeling_t5.T5ModelTest with T5->MT5, google-t5/t5-small->google/mt5-smal...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tests.models.t5.test_modeling_t5.T5ModelTester`

Occurrences: 1

Context: ...fication,         MT5Model,     )   # Copied from tests.models.t5.test_modeling_t5.T5ModelTester with T5->MT5 class MT5ModelTester:     def __init...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...g = copy.deepcopy(config)             tied_config.tie_encoder_decoder = True             tied_model = model_class(confi...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ev_vocab_size = config.vocab_size          config.tie_word_embeddings = False         model = MT5ForConditionalGenerati...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tied_config`

Occurrences: 3

Context: ...se)              torch.manual_seed(0)             tied_config = copy.deepcopy(config)             tied_config.t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tied_model`

Occurrences: 7

Context: ...ied_config.tie_encoder_decoder = True             tied_model = model_class(config=tied_config).to(torch_device...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...ecoder_attention_mask,             )              tied_model_result = tied_model(                 input_ids=input_ids...

[View in documentation](test_modeling_mt5.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_mt5.py_docs.md)

### `tokenizer_name`

Occurrences: 6

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_mt5.py_docs.md)

### `torch`

Occurrences: 33

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_mt5.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         Auto...

[View in documentation](test_modeling_mt5.py_docs.md)

### `torch_device`

Occurrences: 28

Context: ...uire_tokenizers,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mt5.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import copy import tempfile import unittest  from transformers import MT5Config, is_torch_available from transfo...

[View in documentation](test_modeling_mt5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import MT5Config, is_torch_available from transformers.testing_utils import (     require_sentencepiece,     require_t...

[View in documentation](test_modeling_mt5.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add casaul pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_mt5.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... the License.  import copy import tempfile import unittest  from transformers import MT5Config, is_torch_ava...

[View in documentation](test_modeling_mt5.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_mt5.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t forward pass         outputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(inpu...

[View in documentation](test_modeling_mt5.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_mt5.py_docs.md)

### `vocab_size`

Occurrences: 28

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_mt5.py_docs.md)

