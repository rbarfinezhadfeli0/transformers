# Keywords: test_modeling_pop2piano.py

**File**: `tests/models/pop2piano/test_modeling_pop2piano.py`
**Keywords extracted**: 190

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...from transformers.feature_extraction_utils import BatchFeature from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoConfig`

Occurrences: 4

Context: ...ets import load_dataset  from transformers import Pop2PianoConfig from transformers.feature_extraction_utils import...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoFeatureExtractor`

Occurrences: 2

Context: ...available():             from transformers import Pop2PianoFeatureExtractor, Pop2PianoTokenizer              model = Pop2Pian...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoForConditionalGeneration`

Occurrences: 18

Context: ...):     import torch      from transformers import Pop2PianoForConditionalGeneration   @require_torch class Pop2PianoModelTester:     ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoModelIntegrationTests`

Occurrences: 1

Context: ...el_opts.sequences.ndim, 2)   @require_torch class Pop2PianoModelIntegrationTests(unittest.TestCase):     @slow     def test_mel_co...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Pop2PianoModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoModelTester`

Occurrences: 2

Context: ...noForConditionalGeneration   @require_torch class Pop2PianoModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `Pop2PianoProcessor`

Occurrences: 2

Context: ...available():             from transformers import Pop2PianoProcessor              speech_input1 = np.zeros([1_000_000]...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Pop2Piano model."""  import copy import tempfile ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...g and loading are equal             with tempfile.TemporaryDirectory() as tmpdirname:                 tied_model.save_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Pop2PianoForConditiona...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...require_torch class Pop2PianoModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ... generation method with a different interface     all_generative_model_classes = ()     pipeline_model_mapping = (         {"aut...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Pop2PianoForConditionalGeneration,) if is_torc...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...[1.0, 1.0, 1.0]]         )          torch.testing.assert_close(outputs[0, :3, :3], EXPECTED_OUTPUTS, rtol=1e-4, ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         decoder_attention_mask = None     ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `attention_mask_beatsteps`

Occurrences: 1

Context: ...      axis=0,                 ),                 "attention_mask_beatsteps": torch.ones((5, 955)).type(torch.int32),        ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `attention_mask_extrapolated_beatstep`

Occurrences: 1

Context: ...nes((5, 955)).type(torch.int32),                 "attention_mask_extrapolated_beatstep": torch.ones((5, 900)).type(torch.int32),        ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...l.eval()          # create attention mask         attn_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...poser1")             output_tokenizer = tokenizer.batch_decode(token_ids=output_model, feature_extractor_output=...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...      eos_token_id=self.eos_token_id,             bos_token_id=self.pad_token_id,             pad_token_id=self....

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `check_prepare_lm_labels_via_shift_left`

Occurrences: 2

Context: ...d=self.decoder_start_token_id,         )      def check_prepare_lm_labels_via_shift_left(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `check_resize_embeddings_pop2piano_v1_1`

Occurrences: 2

Context: ...                     )                 )      def check_resize_embeddings_pop2piano_v1_1(         self,         config,     ):         pre...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `composer_to_feature_token`

Occurrences: 2

Context: ...         composer_value = model.generation_config.composer_to_feature_token[composer]         composer_value = torch.tensor(c...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `composer_value`

Occurrences: 6

Context: ...nput_embeds = torch.ones([10, 100, 512])          composer_value = model.generation_config.composer_to_feature_tok...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `config_and_inputs`

Occurrences: 24

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Pop2PianoConfig, d_model=37)      def test_config...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = Pop2PianoModelTester(self)         self.config_tester = ConfigTester(self, config_class=Pop2PianoConfig...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_decoder_model_attention_mask_past`

Occurrences: 3

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_attention_mask_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ....assertEqual(outputs["loss"].size(), ())      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_decoder_model_past_large_inputs`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_decoder_model_past_large_inputs(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_encoder_decoder_shared_weights`

Occurrences: 2

Context: ...tFalse(torch.isnan(output).any().item())      def create_and_check_encoder_decoder_shared_weights(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ...tolist(), lm_labels_slice[:-1].tolist())      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 2

Context: ..., output_from_no_past_slice, atol=1e-3))      def create_and_check_model_fp16_forward(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `create_and_check_with_lm_head`

Occurrences: 2

Context: ...al(len(decoder_past), config.num_layers)      def create_and_check_with_lm_head(         self,         config,         input_ids,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...  # Pop2Piano forces 100 extra tokens             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from datasets import load_dataset  from transformers import Pop...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_attention_mask`

Occurrences: 27

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_input_ids`

Occurrences: 32

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_input_ids_slice`

Occurrences: 6

Context: ... = model._shift_right(lm_labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_past`

Occurrences: 3

Context: ...ids, decoder_input_ids=decoder_input_ids)         decoder_past = result.past_key_values         encoder_output =...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_seq_length`

Occurrences: 10

Context: ...ch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For common tests         is_training...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `decoder_start_token_id`

Occurrences: 9

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...t.past_key_values         encoder_output = result.encoder_last_hidden_state          self.parent.assertEqual(encoder_output.s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...    decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidden_state          self....

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `encoder_seq_length`

Occurrences: 8

Context: ...    vocab_size=99,         batch_size=13,         encoder_seq_length=7,         decoder_seq_length=9,         # For co...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `eos_token_id`

Occurrences: 8

Context: ...te=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 2

Context: ..., high=100).type(torch.float32),                 "extrapolated_beatstep": torch.randint(size=(1, 900), low=0, high=100).t...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...sformers import Pop2PianoConfig from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...op2piano")             input_features = processor.feature_extractor(                 speech_input1, sampling_rate=sam...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `feature_extractor_output`

Occurrences: 1

Context: ... = tokenizer.batch_decode(token_ids=output_model, feature_extractor_output=output_fe)             pretty_midi_object = outpu...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `feed_forward_proj`

Occurrences: 2

Context: ...config.tie_word_embeddings = False         config.feed_forward_proj = "gated-gelu"         self.model_tester.create_a...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...dirname)                 tied_model = model_class.from_pretrained(tmpdirname)                 tied_model.to(torch_d...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...s([10, 100, 512])          composer_value = model.generation_config.composer_to_feature_token[composer]         compo...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...e_labels else None         )          return self.get_config(), input_ids, decoder_input_ids, attention_mask, ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ... Pop2PianoForConditionalGeneration(config=config).get_decoder().to(torch_device).eval()         # first forward...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...size - 10)          self.parent.assertEqual(model.get_input_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._size - 10)         self.parent.assertEqual(model.get_output_embeddings().weight.shape[0], prev_vocab_size - 10)         ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._mask, decoder_attention_mask, lm_labels      def get_pipeline_config(self):         return Pop2PianoConfig(           ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `half_seq_length`

Occurrences: 3

Context: ..., dtype=torch.long, device=torch_device)          half_seq_length = input_ids.shape[-1] // 2         attn_mask[:, h...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...ntion_mask=True,         use_labels=True,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `ids_tensor`

Occurrences: 19

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `initializer_factor`

Occurrences: 7

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...n.from_pretrained("sweetcocoa/pop2piano")         input_embeds = torch.ones([10, 100, 512])          composer_va...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `input_features`

Occurrences: 17

Context: ... def test_pass_with_input_features(self):         input_features = BatchFeature(             {                 "in...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `input_ids`

Occurrences: 44

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...lm_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...e {}     )      test_resize_embeddings = True     is_encoder_decoder = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_essentia_available`

Occurrences: 3

Context: ...   torch_device, ) from transformers.utils import is_essentia_available, is_librosa_available, is_scipy_available, is_tor...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_librosa_available`

Occurrences: 3

Context: ... transformers.utils import is_essentia_available, is_librosa_available, is_scipy_available, is_torch_available  from ......

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_scipy_available`

Occurrences: 3

Context: ...port is_essentia_available, is_librosa_available, is_scipy_available, is_torch_available  from ...test_configuration_c...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...ilable, is_librosa_available, is_scipy_available, is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `is_training`

Occurrences: 3

Context: ..._seq_length=9,         # For common tests         is_training=False,         use_attention_mask=True,         u...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...     output_from_no_past = model(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, p...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `lm_labels`

Occurrences: 22

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = (             ids_tensor([self.batch_size, self...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `lm_labels_slice`

Occurrences: 4

Context: ...labels)          for i, (decoder_input_ids_slice, lm_labels_slice) in enumerate(zip(decoder_input_ids, lm_labels)):...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...unittest  import numpy as np from datasets import load_dataset  from transformers import Pop2PianoConfig from tr...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...s but does not tie them             model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)        ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...= torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels.masked_fill_(triangular_mask,...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...PianoForConditionalGeneration]:             torch.manual_seed(0)             model = model_class(config=config)...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...correctly padded from the right         lm_labels.masked_fill_((lm_labels == self.decoder_start_token_id), self....

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `mel_conditioner`

Occurrences: 1

Context: ...eat(input_embeds.size(0))         outputs = model.mel_conditioner(             input_embeds, composer_value, min(mo...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...ntion_mask,         lm_labels,     ):         for model_class in [Pop2PianoForConditionalGeneration]:          ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "sweetcocoa/pop2piano"         model = Pop2Pian...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `model_opts`

Occurrences: 4

Context: ...n.from_pretrained("sweetcocoa/pop2piano")         model_opts = model.generate(input_features=input_features["i...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `model_result`

Occurrences: 5

Context: ...tied_config).to(torch_device).eval()              model_result = model(                 input_ids=input_ids,    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `model_tester`

Occurrences: 31

Context: ...decoder = True      def setUp(self):         self.model_tester = Pop2PianoModelTester(self)         self.config_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...sk         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape)).logical_not()         lm_labels...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `next_attention_mask`

Occurrences: 3

Context: ...rch.cat([input_ids, next_tokens], dim=-1)         next_attention_mask = torch.cat([attention_mask, next_mask], dim=-1) ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `next_input_ids`

Occurrences: 9

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `next_mask`

Occurrences: 2

Context: ...((self.batch_size, 3), config.vocab_size)         next_mask = ids_tensor((self.batch_size, 3), vocab_size=2) ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `next_tokens`

Occurrences: 10

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_nu...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         d_ff=37...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...port copy import tempfile import unittest  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_fe`

Occurrences: 3

Context: ...etcocoa/pop2piano_ci", split="test")              output_fe = feature_extractor(                 ds["audio"][...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_from_no_past`

Occurrences: 6

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 6

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, -1, random_slice_idx].de...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_from_past`

Occurrences: 9

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_from_past_slice`

Occurrences: 7

Context: ...no_past[:, -1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_model`

Occurrences: 2

Context: ..."], return_tensors="pt"             )             output_model = model.generate(input_features=output_fe["input_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `output_tokenizer`

Occurrences: 2

Context: ...put_features"], composer="composer1")             output_tokenizer = tokenizer.batch_decode(token_ids=output_model, ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ...zer_factor=0.002,         eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scop...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...=decoder_input_ids)         decoder_past = result.past_key_values         encoder_output = result.encoder_last_hidd...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...terface     all_generative_model_classes = ()     pipeline_model_mapping = (         {"automatic-speech-recognition": Pop2...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `predicted_timings`

Occurrences: 4

Context: ...idi_object.instruments[0].notes), 59)             predicted_timings = []             for i in pretty_midi_object.inst...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 14

Context: ...    self.decoder_layers = decoder_layers      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...config.vocab_size, prev_vocab_size - 10)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `pretty_midi_object`

Occurrences: 3

Context: ..., feature_extractor_output=output_fe)             pretty_midi_object = output_tokenizer["pretty_midi_objects"][0]     ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `pretty_midi_objects`

Occurrences: 1

Context: ...           pretty_midi_object = output_tokenizer["pretty_midi_objects"][0]              # Checking if no of notes are s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `prev_vocab_size`

Occurrences: 5

Context: ...1_1(         self,         config,     ):         prev_vocab_size = config.vocab_size          config.tie_word_embe...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `random_other_next_tokens`

Occurrences: 2

Context: ..._tensor((1,), half_seq_length).item() + 1         random_other_next_tokens = ids_tensor((self.batch_size, 1), config.vocab_s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `random_seq_idx_to_change`

Occurrences: 2

Context: ...ange a random masked slice from input_ids         random_seq_idx_to_change = ids_tensor((1,), half_seq_length).item() + 1   ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `random_slice_idx`

Occurrences: 15

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 7

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `require_essentia`

Occurrences: 3

Context: ...ture from transformers.testing_utils import (     require_essentia,     require_librosa,     require_scipy,     requ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `require_librosa`

Occurrences: 3

Context: ....testing_utils import (     require_essentia,     require_librosa,     require_scipy,     require_torch,     slow, ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `require_scipy`

Occurrences: 3

Context: ... (     require_essentia,     require_librosa,     require_scipy,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...ntia,     require_librosa,     require_scipy,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...fig=config).to(torch_device).eval()         model.resize_token_embeddings(prev_vocab_size - 10)          self.parent.assert...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `return_dict_in_generate`

Occurrences: 3

Context: ...(input_features=input_features["input_features"], return_dict_in_generate=True)          self.assertEqual(model_opts.sequen...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...      speech_input1, sampling_rate=sampling_rate, return_tensors="pt"             )              model = Pop2Piano...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_shift_right(self):         config...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ....zeros([1_000_000], dtype=np.float32)             sampling_rate = 44_100              processor = Pop2PianoProces...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ctory() as tmpdirname:                 tied_model.save_pretrained(tmpdirname)                 tied_model = model_cl...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ngs = True     is_encoder_decoder = True      def setUp(self):         self.model_tester = Pop2PianoModel...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...      model.encoder.load_state_dict(model.decoder.state_dict(), strict=False)              torch.manual_seed(0...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...e PyTorch Pop2Piano model."""  import copy import tempfile import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...onfig_class=Pop2PianoConfig, d_model=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_config_and_model_silu_gated`

Occurrences: 1

Context: ...ck_model(config, *config_and_inputs[1:])      def test_config_and_model_silu_gated(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ..., is_scipy_available, is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...d_check_with_lm_head(*config_and_inputs)      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_decoder_model_past_with_3d_attn_mask`

Occurrences: 1

Context: ..._attention_mask_past(*config_and_inputs)      def test_decoder_model_past_with_3d_attn_mask(self):         (             config,             ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_decoder_model_past_with_attn_mask`

Occurrences: 1

Context: ...k_decoder_model_past(*config_and_inputs)      def test_decoder_model_past_with_attn_mask(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_decoder_model_past_with_large_inputs`

Occurrences: 1

Context: ...n_mask,             lm_labels,         )      def test_decoder_model_past_with_large_inputs(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_encoder_decoder_shared_weights`

Occurrences: 1

Context: ...el_past_large_inputs(*config_and_inputs)      def test_encoder_decoder_shared_weights(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_full_model_integration`

Occurrences: 1

Context: ...a     @require_librosa     @require_scipy     def test_full_model_integration(self):         if is_librosa_available() and is_s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_mel_conditioner_integration`

Occurrences: 1

Context: ...rationTests(unittest.TestCase):     @slow     def test_mel_conditioner_integration(self):         composer = "composer1"         mod...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...abels_via_shift_left(*config_and_inputs)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_model_fp16_forward`

Occurrences: 1

Context: ...vice == "cpu", "Can't do half precision")     def test_model_fp16_forward(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...eddings_pop2piano_v1_1(config)      @slow     def test_model_from_pretrained(self):         model_name = "sweetcocoa/pop2piano...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_model_v1_1`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_v1_1(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_pass_with_batched_input_features`

Occurrences: 1

Context: ...ssertEqual(model_opts.sequences.ndim, 2)      def test_pass_with_batched_input_features(self):         input_features = BatchFeature(    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_pass_with_input_features`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_pass_with_input_features(self):         input_features = BatchFeature(    ...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_real_music`

Occurrences: 1

Context: ...a     @require_librosa     @require_scipy     def test_real_music(self):         if is_librosa_available() and is_s...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ation} if is_torch_available() else {}     )      test_resize_embeddings = True     is_encoder_decoder = True      def set...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_shift_right`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_shift_right(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_v1_1_resize_embeddings`

Occurrences: 1

Context: ...k_model_fp16_forward(*config_and_inputs)      def test_v1_1_resize_embeddings(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `test_with_lm_head`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_with_lm_head(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ction_utils import BatchFeature from transformers.testing_utils import (     require_essentia,     require_libros...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...g = copy.deepcopy(config)             tied_config.tie_encoder_decoder = True             tied_model = model_class(confi...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...ev_vocab_size = config.vocab_size          config.tie_word_embeddings = False         model = Pop2PianoForConditionalGe...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tied_config`

Occurrences: 3

Context: ...se)              torch.manual_seed(0)             tied_config = copy.deepcopy(config)             tied_config.t...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tied_model`

Occurrences: 7

Context: ...ied_config.tie_encoder_decoder = True             tied_model = model_class(config=tied_config).to(torch_device...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `tied_model_result`

Occurrences: 4

Context: ...ecoder_attention_mask,             )              tied_model_result = tied_model(                 input_ids=input_ids...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `to_tuple`

Occurrences: 3

Context: ...) + 1)          output, past_key_values = outputs.to_tuple()          # create hypothetical next token and e...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `token_ids`

Occurrences: 1

Context: ...        output_tokenizer = tokenizer.batch_decode(token_ids=output_model, feature_extractor_output=output_fe)...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `torch`

Occurrences: 53

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import Pop2PianoForConditi...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...  require_scipy,     require_torch,     slow,     torch_device, ) from transformers.utils import is_essentia_ava...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...mpy as np from datasets import load_dataset  from transformers import Pop2PianoConfig from transformers.feature_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `transformers.feature_extraction_utils`

Occurrences: 1

Context: ...et  from transformers import Pop2PianoConfig from transformers.feature_extraction_utils import BatchFeature from transformers.testing_uti...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...feature_extraction_utils import BatchFeature from transformers.testing_utils import (     require_essentia,     require_libros...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import is_essentia_available, is_librosa_availabl...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `triangular_mask`

Occurrences: 2

Context: ..._id)          # add causal pad token mask         triangular_mask = torch.tril(lm_labels.new_ones(lm_labels.shape))...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ano model."""  import copy import tempfile import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...r common tests         is_training=False,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t forward pass         outputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(inpu...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...g=False,         use_attention_mask=True,         use_labels=True,         hidden_size=64,         num_hidden_...

[View in documentation](test_modeling_pop2piano.py_docs.md)

### `vocab_size`

Occurrences: 21

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         encoder_seq_le...

[View in documentation](test_modeling_pop2piano.py_docs.md)

