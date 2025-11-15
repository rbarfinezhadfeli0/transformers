# Keywords: test_modeling_longt5.py

**File**: `tests/models/longt5/test_modeling_longt5.py`
**Keywords extracted**: 218

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...    MODEL_FOR_QUESTION_ANSWERING_MAPPING,         AutoTokenizer,         LongT5EncoderModel,         LongT5ForCon...

[View in documentation](test_modeling_longt5.py_docs.md)

### `ConfigTester`

Occurrences: 5

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_longt5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_longt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 Google LongT5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5Config`

Occurrences: 8

Context: ... import cached_property  from transformers import LongT5Config, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5EncoderOnlyModelTest`

Occurrences: 2

Context: ...     }         return config, inputs_dict   class LongT5EncoderOnlyModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5EncoderOnlyModelTester`

Occurrences: 3

Context: ...ected_shape] * len(attentions),         )   class LongT5EncoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5EncoderOnlyTGlobalModelTest`

Occurrences: 1

Context: ..._without_tied_weights(self):         pass   class LongT5EncoderOnlyTGlobalModelTest(LongT5EncoderOnlyModelTest):     def setUp(self):...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5ModelIntegrationTests`

Occurrences: 1

Context: ... @require_sentencepiece @require_tokenizers class LongT5ModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5ModelTest`

Occurrences: 2

Context: ...return config, inputs_dict   @require_torch class LongT5ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5ModelTester`

Occurrences: 3

Context: ...nalGeneration,         LongT5Model,     )   class LongT5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `LongT5TGlobalModelTest`

Occurrences: 1

Context: ...eights(self):         pass   @require_torch class LongT5TGlobalModelTest(LongT5ModelTest):     def setUp(self):         se...

[View in documentation](test_modeling_longt5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_longt5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     i...

[View in documentation](test_modeling_longt5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...g and loading are equal             with tempfile.TemporaryDirectory() as tmpdirname:                 tied_model.save_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (LongT5Model, LongT5For...

[View in documentation](test_modeling_longt5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...T5Model,     )   class LongT5ModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_longt5.py_docs.md)

### `_check_encoder_attention_for_generate`

Occurrences: 2

Context: ...k_len, 3 * block_len],                 )      def _check_encoder_attention_for_generate(self, attentions, batch_size, config, prompt_leng...

[View in documentation](test_modeling_longt5.py_docs.md)

### `added_hidden_states`

Occurrences: 16

Context: ..., "num_hidden_states_types"):                     added_hidden_states = self.model_tester.num_hidden_states_types      ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...ntion_mask(self):         for model_class in self.all_generative_model_classes:             config, input_dict = self.model_test...

[View in documentation](test_modeling_longt5.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (LongT5Model, LongT5ForConditionalGeneration) i...

[View in documentation](test_modeling_longt5.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...red_prefix_last_tokens)             torch.testing.assert_close(normalized_0, normalized_1, rtol=1e-3, atol=1e-4)...

[View in documentation](test_modeling_longt5.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_longt5.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...y_stopping=True,         )          decoded = tok.batch_decode(hypotheses_batch, skip_special_tokens=True, clean...

[View in documentation](test_modeling_longt5.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_longt5.py_docs.md)

### `block_len`

Occurrences: 34

Context: ...    self.local_radius = local_radius         self.block_len = local_radius + 1         self.encoder_attention...

[View in documentation](test_modeling_longt5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_longt5.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...rt tempfile import unittest from functools import cached_property  from transformers import LongT5Config, is_torch_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...k_size=self.global_block_size,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `chunk_length`

Occurrences: 6

Context: ...er, "key_length", encoder_seq_length)             chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_longt5.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ecode(hypotheses_batch, skip_special_tokens=True, clean_up_tokenization_spaces=False)         self.assertListEqual(             ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `config_and_inputs`

Occurrences: 22

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...)         self.config_tester = ConfigTester(self, config_class=LongT5Config, d_model=37)      def test_config(se...

[View in documentation](test_modeling_longt5.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...del_tester = LongT5ModelTester(self)         self.config_tester = ConfigTester(self, config_class=LongT5Config, d...

[View in documentation](test_modeling_longt5.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_longt5.py_docs.md)

### `correct_outlen`

Occurrences: 10

Context: ...  if self.is_encoder_decoder:                     correct_outlen = 5                      # loss is at first posit...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...ast_cache == output_without_past_cache))      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_generate_with_past_key_values`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_generate_with_past_key_values(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `cross_attentions`

Occurrences: 10

Context: ...           # cross attentions                     cross_attentions = outputs.cross_attentions                     se...

[View in documentation](test_modeling_longt5.py_docs.md)

### `d_ff`

Occurrences: 12

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `d_kv`

Occurrences: 3

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...66,  # longt5 forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 28

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_attentions`

Occurrences: 10

Context: ...         # decoder attentions                     decoder_attentions = outputs.decoder_attentions                     ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 37

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_key_length`

Occurrences: 6

Context: ...ester, "encoder_seq_length", seq_len)             decoder_key_length = getattr(self.model_tester, "decoder_key_length"...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,         large_model_config_path="google/lon...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_output`

Occurrences: 2

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past =...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...decoder_output = result.last_hidden_state         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_seq_length`

Occurrences: 21

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         local_radius=5,         encoder_attent...

[View in documentation](test_modeling_longt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_longt5.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...        input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )         torch.man...

[View in documentation](test_modeling_longt5.py_docs.md)

### `dropout_rate`

Occurrences: 12

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_longt5.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ..._size=3,             do_sample=False,             early_stopping=True,         )          decoded = tok.batch_deco...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_attention_type`

Occurrences: 14

Context: ...der_seq_length=9,         local_radius=5,         encoder_attention_type="local",         global_block_size=3,         # F...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_attentions`

Occurrences: 12

Context: ...odel_class))                 attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_expected_shape`

Occurrences: 4

Context: ...ttr(self.model_tester, "block_len", None)         encoder_expected_shape = (batch_size, 2, config.num_attention_heads, blo...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...   torch.testing.assert_close(             output.encoder_hidden_states[-1][0, 0, :5], expected_output_slice, rtol=1e-4, ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_key_length`

Occurrences: 4

Context: ...oder_key_length", decoder_seq_length)             encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_output`

Occurrences: 4

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ..._hidden_states=True         )          # check if encoder_outputs match         expected_output_slice = torch.tenso...

[View in documentation](test_modeling_longt5.py_docs.md)

### `encoder_seq_length`

Occurrences: 26

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         local_ra...

[View in documentation](test_modeling_longt5.py_docs.md)

### `end_logits`

Occurrences: 4

Context: ...Question Answering model returns start_logits and end_logits                     if model_class in get_values(...

[View in documentation](test_modeling_longt5.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `expected_output_slice`

Occurrences: 4

Context: ...         # check if encoder_outputs match         expected_output_slice = torch.tensor([0.0629, -0.1294, -0.0089, 0.0772,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `expected_summary`

Occurrences: 2

Context: ...t5-tglobal-large-16384-pubmed-3k_steps")      def expected_summary(self):         return [             "background :...

[View in documentation](test_modeling_longt5.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...dirname)                 tied_model = model_class.from_pretrained(tmpdirname)                 tied_model.to(torch_d...

[View in documentation](test_modeling_longt5.py_docs.md)

### `functools`

Occurrences: 1

Context: ... import copy import tempfile import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.vocab_size)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...    ):         model = LongT5Model(config=config).get_decoder().to(torch_device).eval()         # first forward...

[View in documentation](test_modeling_longt5.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def get_pipeline_config(self):         return LongT5Config(             v...

[View in documentation](test_modeling_longt5.py_docs.md)

### `get_values`

Occurrences: 3

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_se...

[View in documentation](test_modeling_longt5.py_docs.md)

### `global_block_size`

Occurrences: 21

Context: ...,         encoder_attention_type="local",         global_block_size=3,         # For common tests         is_training...

[View in documentation](test_modeling_longt5.py_docs.md)

### `global_seq_len`

Occurrences: 6

Context: ...el_tester, "global_block_size", None)             global_seq_len = encoder_seq_length // global_block_size        ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `global_seq_length`

Occurrences: 2

Context: ....model_tester, "global_block_size", None)         global_seq_length = prompt_length // global_block_size         enco...

[View in documentation](test_modeling_longt5.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_longt5.py_docs.md)

### `has_attentions`

Occurrences: 8

Context: ...test_attention_outputs(self):         if not self.has_attentions:             self.skipTest(reason="has_attentions...

[View in documentation](test_modeling_longt5.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_longt5.py_docs.md)

### `hypotheses_batch`

Occurrences: 2

Context: ...tensors="pt",         ).to(torch_device)          hypotheses_batch = model.generate(             **dct,             ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `ids_tensor`

Occurrences: 21

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_longt5.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...all_generative_model_classes:             config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_longt5.py_docs.md)

### `input_ids`

Occurrences: 62

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_longt5.py_docs.md)

### `input_ids_shared_prefix`

Occurrences: 2

Context: ...    input_ids,                 _,                 input_ids_shared_prefix,                 mask_shared_prefix,             ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `inputs_dict`

Occurrences: 42

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 24

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_longt5.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ..._property  from transformers import LongT5Config, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_longt5.py_docs.md)

### `is_training`

Occurrences: 6

Context: ..._block_size=3,         # For common tests         is_training=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_longt5.py_docs.md)

### `key_length`

Occurrences: 2

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)             chunk_length = ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `large_model_config_path`

Occurrences: 8

Context: ... scope=None,         decoder_layers=None,         large_model_config_path="google/long-t5-local-large",     ):         self...

[View in documentation](test_modeling_longt5.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...ecoder_input_ids)         decoder_output = result.last_hidden_state         decoder_past = result.past_key_values    ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `layer_attentions`

Occurrences: 4

Context: ...tuple)         self.assertListEqual(             [layer_attentions.shape for layer_attentions in attentions],       ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...      **dct,             num_beams=4,             length_penalty=2.0,             max_length=142,             min_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `lm_labels`

Occurrences: 23

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_longt5.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_longt5.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...s but does not tie them             model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)        ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `local_radius`

Occurrences: 14

Context: ...q_length=7,         decoder_seq_length=9,         local_radius=5,         encoder_attention_type="local",       ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `logits_shared_prefix`

Occurrences: 3

Context: ...its.shape == torch.Size([3, 4, ...])              logits_shared_prefix = model(                 input_ids=input_dict["in...

[View in documentation](test_modeling_longt5.py_docs.md)

### `manual_seed`

Occurrences: 4

Context: ...fig=config).to(torch_device).eval()         torch.manual_seed(0)         output_without_past_cache = model.gene...

[View in documentation](test_modeling_longt5.py_docs.md)

### `mask_shared_prefix`

Occurrences: 2

Context: ...         input_ids_shared_prefix,                 mask_shared_prefix,                 _,             ) = self._get_cus...

[View in documentation](test_modeling_longt5.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_longt5.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False         )     ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...alty=2.0,             max_length=142,             min_length=56,             no_repeat_ngram_size=3,          ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `model`

Occurrences: 105

Context: ...attention_mask,         lm_labels,     ):         model = LongT5Model(config=config)         model.to(tor...

[View in documentation](test_modeling_longt5.py_docs.md)

### `model_class`

Occurrences: 36

Context: ...ntion_mask,         lm_labels,     ):         for model_class in [LongT5Model, LongT5ForConditionalGeneration]:...

[View in documentation](test_modeling_longt5.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google/long-t5-local-base"         model = Lon...

[View in documentation](test_modeling_longt5.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...tied_config).to(torch_device).eval()              model_result = model(                 input_ids=input_ids,    ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `model_tester`

Occurrences: 97

Context: ...decoder = True      def setUp(self):         self.model_tester = LongT5ModelTester(self)         self.config_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `multiple`

Occurrences: 2

Context: ...outputs.to_tuple()          # create hypothetical multiple next token and extent to next_input_ids         n...

[View in documentation](test_modeling_longt5.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_longt5.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_longt5.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_longt5.py_docs.md)

### `no_grad`

Occurrences: 12

Context: ...          model.eval()                 with torch.no_grad():                     outputs = model(**self._pr...

[View in documentation](test_modeling_longt5.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...ength=142,             min_length=56,             no_repeat_ngram_size=3,             do_sample=False,             early...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_attention_heads`

Occurrences: 26

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...ache = model.generate(             input_ids[:1], num_beams=2, max_length=5, do_sample=True, use_cache=False ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_hashes`

Occurrences: 4

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):                 encoder_seq_length = encoder_s...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_hidden_layers`

Occurrences: 25

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_hidden_states_types`

Occurrences: 8

Context: ...)                  if hasattr(self.model_tester, "num_hidden_states_types"):                     added_hidden_states = self...

[View in documentation](test_modeling_longt5.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_longt5.py_docs.md)

### `out_last_tokens`

Occurrences: 2

Context: ...fix.shape == torch.Size([1, 6, ...])              out_last_tokens = logits[:, -1, :]  # last tokens in each batch l...

[View in documentation](test_modeling_longt5.py_docs.md)

### `out_len`

Occurrences: 10

Context: ...3 * block_len],                 )                 out_len = len(outputs)                  if self.is_encode...

[View in documentation](test_modeling_longt5.py_docs.md)

### `out_shared_prefix_last_tokens`

Occurrences: 2

Context: ... :]  # last tokens in each batch line             out_shared_prefix_last_tokens = logits_shared_prefix[0, -3:, :]  # last three t...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ...f.all_model_classes:                 inputs_dict["output_attentions"] = True                 inputs_dict["output_hidd...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ..._attentions"] = True                 inputs_dict["output_hidden_states"] = False                 config.return_dict = Tr...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_with_past_cache`

Occurrences: 2

Context: ...se         )         torch.manual_seed(0)         output_with_past_cache = model.generate(input_ids[:1], num_beams=2, max_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `output_without_past_cache`

Occurrences: 2

Context: ...vice).eval()         torch.manual_seed(0)         output_without_past_cache = model.generate(             input_ids[:1], num_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_longt5.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_longt5.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scop...

[View in documentation](test_modeling_longt5.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...t.last_hidden_state         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_longt5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_longt5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 14

Context: ...el_config_path = large_model_config_path      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_longt5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...                     )                 )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_longt5.py_docs.md)

### `prompt_length`

Occurrences: 3

Context: ...or_generate(self, attentions, batch_size, config, prompt_length):         block_len = getattr(self.model_tester, ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `pseudoaneurysm`

Occurrences: 2

Context: ... index > 30 kg / m . \n the patient suffered from pseudoaneurysm , had hospitalized for 9 days , which leads to in...

[View in documentation](test_modeling_longt5.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_longt5.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `random_slice_idx`

Occurrences: 15

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_longt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 12

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_d...

[View in documentation](test_modeling_longt5.py_docs.md)

### `require_tokenizers`

Occurrences: 2

Context: ...rmers.testing_utils import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_longt5.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...import require_sentencepiece, require_tokenizers, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_longt5.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...config_and_inputs_for_common()             config.return_dict = True              seq_len = getattr(self.model_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...length",             truncation=True,             return_tensors="pt",         ).to(torch_device)          hypothe...

[View in documentation](test_modeling_longt5.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_longt5.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ctory() as tmpdirname:                 tied_model.save_pretrained(tmpdirname)                 tied_model = model_cl...

[View in documentation](test_modeling_longt5.py_docs.md)

### `self_attentions`

Occurrences: 12

Context: ...ded_hidden_states, len(outputs))                  self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_longt5.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...           config.return_dict = True              seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...lock_size         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_longt5.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...ngs = True     is_encoder_decoder = True      def setUp(self):         self.model_tester = LongT5ModelTes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     decoded = tok.batch_decode(hypotheses_batch, skip_special_tokens=True, clean_up_tokenization_spaces=False)        ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...               # Question Answering model returns start_logits and end_logits                     if model_class...

[View in documentation](test_modeling_longt5.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...      model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)              torch.manual_seed(0...

[View in documentation](test_modeling_longt5.py_docs.md)

### `task_specific_params`

Occurrences: 1

Context: ...odel, task):     model.config.update(model.config.task_specific_params[task])   @require_torch @require_sentencepiece @r...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...mitations under the License.   import copy import tempfile import unittest from functools import cached_prop...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_attention_outputs`

Occurrences: 4

Context: ...ame)         self.assertIsNotNone(model)      def test_attention_outputs(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_config`

Occurrences: 2

Context: ..., config_class=LongT5Config, d_model=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ... as input and expects `decoder_input_ids`     def test_custom_4d_attention_mask(self):         for model_class in self.all_genera...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_decoder_model_past_with_3d_attn_mask(self):         (             config,             ...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...d_0, normalized_1, rtol=1e-3, atol=1e-4)      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_encoder_decoder_shared_weights`

Occurrences: 1

Context: ...with_past_key_values(*config_and_inputs)      def test_encoder_decoder_shared_weights(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_generate_with_past_key_values`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_generate_with_past_key_values(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_inference_hidden_states`

Occurrences: 1

Context: ...            decoded,         )      @slow     def test_inference_hidden_states(self):         model = self.model          input_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 2

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass   @require_torch class LongT5...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...abels_via_shift_left(*config_and_inputs)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ed_weights(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "google/long-t5-local...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = True     is_encoder_decoder = True      def set...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_summarization`

Occurrences: 1

Context: ...ac surgery referred"         ]      @slow     def test_summarization(self):         model = self.model         tok = s...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_longt5.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_longt5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...g = copy.deepcopy(config)             tied_config.tie_encoder_decoder = True             tied_model = model_class(confi...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tied_config`

Occurrences: 3

Context: ...se)              torch.manual_seed(0)             tied_config = copy.deepcopy(config)             tied_config.t...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tied_model`

Occurrences: 7

Context: ...ied_config.tie_encoder_decoder = True             tied_model = model_class(config=tied_config).to(torch_device...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...ecoder_attention_mask,             )              tied_model_result = tied_model(                 input_ids=input_ids...

[View in documentation](test_modeling_longt5.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_longt5.py_docs.md)

### `tokenizer`

Occurrences: 2

Context: ...ch_device         )      @cached_property     def tokenizer(self):         return AutoTokenizer.from_pretrain...

[View in documentation](test_modeling_longt5.py_docs.md)

### `torch`

Occurrences: 48

Context: ...TesterMixin   if is_torch_available():     import torch     import torch.nn.functional as F      from tra...

[View in documentation](test_modeling_longt5.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn.functional as F      from transformers import (         MODE...

[View in documentation](test_modeling_longt5.py_docs.md)

### `torch_device`

Occurrences: 34

Context: ...cepiece, require_tokenizers, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_longt5.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ttest from functools import cached_property  from transformers import LongT5Config, is_torch_available from tran...

[View in documentation](test_modeling_longt5.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...mers import LongT5Config, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_longt5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_sentencepiece, require_tokenizers,...

[View in documentation](test_modeling_longt5.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add casaul pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_longt5.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...the License.   import copy import tempfile import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_longt5.py_docs.md)

### `use_attention_mask`

Occurrences: 8

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_longt5.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...t forward pass         outputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(inpu...

[View in documentation](test_modeling_longt5.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ng=True,         use_attention_mask=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_longt5.py_docs.md)

### `use_task_specific_params`

Occurrences: 1

Context: ...ck_len + global_seq_len],                 )   def use_task_specific_params(model, task):     model.config.update(model.confi...

[View in documentation](test_modeling_longt5.py_docs.md)

### `vocab_size`

Occurrences: 26

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_longt5.py_docs.md)

