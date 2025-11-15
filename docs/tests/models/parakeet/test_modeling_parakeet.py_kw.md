# Keywords: test_modeling_parakeet.py

**File**: `tests/models/parakeet/test_modeling_parakeet.py`
**Keywords extracted**: 140

---

## Keyword Index

### `Audio`

Occurrences: 2

Context: ...is_datasets_available():     from datasets import Audio, load_dataset  if is_torch_available():     impor...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoProcessor,         ParakeetCTCConfig,         ParakeetEncod...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetEncoder`

Occurrences: 6

Context: ...AutoProcessor,         ParakeetCTCConfig,         ParakeetEncoder,         ParakeetEncoderConfig,         ParakeetF...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetEncoderConfig`

Occurrences: 3

Context: ...rakeetCTCConfig,         ParakeetEncoder,         ParakeetEncoderConfig,         ParakeetForCTC,     )   class ParakeetEn...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetEncoderModelTest`

Occurrences: 1

Context: ...nstance(mean_loss, float))   @require_torch class ParakeetEncoderModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetEncoderModelTester`

Occurrences: 3

Context: ...oderConfig,         ParakeetForCTC,     )   class ParakeetEncoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetForCTCIntegrationTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class ParakeetForCTCIntegrationTest(unittest.TestCase):     _dataset = None      @cla...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetForCTCModelTest`

Occurrences: 1

Context: ...c_loss(*config_and_inputs)   @require_torch class ParakeetForCTCModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ParakeetForCTCModelTester`

Occurrences: 2

Context: ...el_get_set_embeddings(self):         pass   class ParakeetForCTCModelTester:     def __init__(self, parent, encoder_kwargs=No...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `Path`

Occurrences: 3

Context: ...port tempfile import unittest from pathlib import Path  from transformers import is_datasets_available, ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Parakeet model."""  import json import tempfile i...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...rakeetEncoderModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ParakeetEncoder,) if i...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ion" in class_name:                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    )   class ParakeetEncoderModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `_load_datasamples`

Occurrences: 3

Context: ...e_extractor.sampling_rate)             )      def _load_datasamples(self, num_samples):         self._load_dataset() ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `_load_dataset`

Occurrences: 2

Context: ...evice, gc_collect=True)      @classmethod     def _load_dataset(cls):         # Lazy loading of the dataset. Beca...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...,             layerdrop=self.dropout,             activation_dropout=self.dropout,             attention_dropout=self....

[View in documentation](test_modeling_parakeet.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ParakeetEncoder,) if is_torch_available() else...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ... = model.generate(**inputs)         torch.testing.assert_close(predicted_ids.cpu(), EXPECTED_TOKEN_IDS)         ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...     activation_dropout=self.dropout,             attention_dropout=self.dropout,             conv_kernel_size=self.c...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...ize, self.seq_length, self.num_mel_bins])         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...S)         predicted_transcripts = self.processor.batch_decode(predicted_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,         is_training=...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...idation")             cls._dataset = cls._dataset.cast_column(                 "audio", Audio(sampling_rate=cls...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `check_ctc_loss`

Occurrences: 2

Context: ...    }         return config, inputs_dict      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `checkpoint_name`

Occurrences: 3

Context: ...     @classmethod     def setUp(cls):         cls.checkpoint_name = "nvidia/parakeet-ctc-1.1b"         cls.dtype = ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `cleanup`

Occurrences: 2

Context: ..._available from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=ParakeetEncoderConfig, has_text_modality=False)  ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...r = ParakeetEncoderModelTester(self)         self.config_tester = ConfigTester(self, config_class=ParakeetEncoder...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `conv_kernel_size`

Occurrences: 5

Context: ... # so gradient checkpointing doesn't fail         conv_kernel_size=9,         subsampling_factor=8,         subsampl...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `create_and_check_model`

Occurrences: 4

Context: ... scale_input=self.scale_input,         )      def create_and_check_model(self, config, input_features, attention_mask):   ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ntion_mask   if is_datasets_available():     from datasets import Audio, load_dataset  if is_torch_available...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...ned(self.checkpoint_name, torch_dtype=self.dtype, device_map=torch_device)         model.eval()         model....

[View in documentation](test_modeling_parakeet.py_docs.md)

### `dropout_positions`

Occurrences: 1

Context: ...ct,             dropout=self.dropout,             dropout_positions=self.dropout,             layerdrop=self.dropout,...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...arakeetCTCConfig.from_encoder_config(             encoder_config=self.encoder_model_tester.get_config(),          ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `encoder_kwargs`

Occurrences: 4

Context: ...ForCTCModelTester:     def __init__(self, parent, encoder_kwargs=None, is_training=True, vocab_size=128, pad_token...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `encoder_model_tester`

Occurrences: 8

Context: ...s = {}          self.parent = parent         self.encoder_model_tester = ParakeetEncoderModelTester(parent, **encoder_kw...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...h = seq_length // subsampling_factor         self.encoder_seq_length = self.output_seq_length         self.key_length ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `expected_results_batch`

Occurrences: 1

Context: ...file__).parent.parent.parent / "fixtures/parakeet/expected_results_batch.json"         with open(RESULTS_PATH, "r") as f: ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `expected_results_single`

Occurrences: 1

Context: ...file__).parent.parent.parent / "fixtures/parakeet/expected_results_single.json"         with open(RESULTS_PATH, "r") as f: ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...       "audio", Audio(sampling_rate=cls.processor.feature_extractor.sampling_rate)             )      def _load_datas...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_datase...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `from_encoder_config`

Occurrences: 1

Context: ...et_config(self):         return ParakeetCTCConfig.from_encoder_config(             encoder_config=self.encoder_model_te...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @classmethod     def _load_dataset(cls...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `get_config`

Occurrences: 5

Context: ...tch_size, self.seq_length])         config = self.get_config()          return config, input_features, attenti...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `granite_speech`

Occurrences: 1

Context: ...o+text     # Below is modified from `tests/models/granite_speech/test_modeling_granite_speech.py`     def test_sdp...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...patch_composite_models(self):         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...gTester(self, config_class=ParakeetEncoderConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...n_heads=4,         intermediate_size=256,         hidden_act="silu",         dropout=0,  # so gradient checkpo...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...eq_length=1024,         is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_datasets_available...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `input_features`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         input_features = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `input_lengths`

Occurrences: 5

Context: ..., device=torch_device, dtype=torch.long)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `input_values`

Occurrences: 9

Context: ...inputs_dict      def check_ctc_loss(self, config, input_values, *args):         model = ParakeetForCTC(config=co...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `inputs_dict`

Occurrences: 5

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {             "input_features": input_features,...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...nittest.skip(reason="ParakeetEncoder does not use inputs_embeds")     def test_model_get_set_embeddings(self):   ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=256,         hidden_act="silu",         dropout=0...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...rom pathlib import Path  from transformers import is_datasets_available, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...  from transformers import is_datasets_available, is_torch_available from transformers.testing_utils import cleanup, r...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...  batch_size=13,         seq_length=1024,         is_training=True,         hidden_size=64,         num_hidden_...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `json`

Occurrences: 5

Context: ... suite for the PyTorch Parakeet model."""  import json import tempfile import unittest from pathlib impo...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `key_length`

Occurrences: 1

Context: ..._seq_length = self.output_seq_length         self.key_length = self.output_seq_length      def prepare_config_...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ... cls._dataset = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")             cls._d...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...sets_available():     from datasets import Audio, load_dataset  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `max_length_labels`

Occurrences: 2

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `method`

Occurrences: 1

Context: ...azy loading of the dataset. Because it is a class method, it will only be loaded once per pytest process. ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...0].__name__} does not support SDPA")          for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `model_eager`

Occurrences: 5

Context: ...del_sdpa.eval().to(torch_device)                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `model_sdpa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...ortable = True      def setUp(self):         self.model_tester = ParakeetEncoderModelTester(self)         self.c...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(input_features, att...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=256,         hidden_...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `num_mel_bins`

Occurrences: 8

Context: ..._conv_channels=32,         use_bias=True,         num_mel_bins=80,         scale_input=True,     ):         # te...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `num_samples`

Occurrences: 2

Context: ...e)             )      def _load_datasamples(self, num_samples):         self._load_dataset()         ds = self....

[View in documentation](test_modeling_parakeet.py_docs.md)

### `output_seq_length`

Occurrences: 7

Context: ...ut sequence length after subsampling         self.output_seq_length = seq_length // subsampling_factor         self.e...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...er_kwargs=None, is_training=True, vocab_size=128, pad_token_id=0):         if encoder_kwargs is None:           ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... import json import tempfile import unittest from pathlib import Path  from transformers import is_datasets...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...akeetForCTC,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `predicted_ids`

Occurrences: 6

Context: ...inputs.to(torch_device, dtype=self.dtype)         predicted_ids = model.generate(**inputs)         torch.testing....

[View in documentation](test_modeling_parakeet.py_docs.md)

### `predicted_transcripts`

Occurrences: 4

Context: ...(predicted_ids.cpu(), EXPECTED_TOKEN_IDS)         predicted_transcripts = self.processor.batch_decode(predicted_ids, skip...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...self.key_length = self.output_seq_length      def prepare_config_and_inputs(self):         input_features = floats_tensor([se...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...eq_length, config.hidden_size)         )      def prepare_config_and_inputs_for_common(self):         config, input_features, attention_...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_datasets_available():     from datasets i...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `raw_data`

Occurrences: 6

Context: ...   with open(RESULTS_PATH, "r") as f:             raw_data = json.load(f)         EXPECTED_TOKEN_IDS = torch...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `reproducer_batched`

Occurrences: 1

Context: ...com/ebezzam/6382bdabfc64bb2541ca9f77deb7678d#file-reproducer_batched-py         eustlb reproducer: https://gist.github...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `reproducer_single`

Occurrences: 1

Context: ...com/ebezzam/6382bdabfc64bb2541ca9f77deb7678d#file-reproducer_single-py         eustlb reproducer: https://gist.github...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...e from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...taset.cast_column(                 "audio", Audio(sampling_rate=cls.processor.feature_extractor.sampling_rate)   ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `scale_input`

Occurrences: 5

Context: ...  use_bias=True,         num_mel_bins=80,         scale_input=True,     ):         # testing suite parameters  ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=1024,         is_training=True,         hidden_si...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...= False     test_torch_exportable = True      def setUp(self):         self.model_tester = ParakeetEncode...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...ipts = self.processor.batch_decode(predicted_ids, skip_special_tokens=True)         self.assertListEqual(predicted_tran...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...load_dataset()         ds = self._dataset         speech_samples = ds.sort("id")[:num_samples]["audio"]         re...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `subsampling_conv_channels`

Occurrences: 5

Context: ...nel_size=9,         subsampling_factor=8,         subsampling_conv_channels=32,         use_bias=True,         num_mel_bins=8...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `subsampling_factor`

Occurrences: 6

Context: ... doesn't fail         conv_kernel_size=9,         subsampling_factor=8,         subsampling_conv_channels=32,         ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...m_pretrained("nvidia/parakeet-ctc-1.1b")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...he PyTorch Parakeet model."""  import json import tempfile import unittest from pathlib import Path  from tr...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_1b_model_integration`

Occurrences: 1

Context: ...ray"] for x in speech_samples]      @slow     def test_1b_model_integration(self):         """         bezzam reproducer (cre...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_1b_model_integration_batched`

Occurrences: 1

Context: ...ipts, EXPECTED_TRANSCRIPTIONS)      @slow     def test_1b_model_integration_batched(self):         """         bezzam reproducer (cre...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_attention_outputs = False      test_resize_embeddings = False     t...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...tEncoderConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...eanup, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...akeetEncoder does not use inputs_embeds")     def test_model_get_set_embeddings(self):         pass   class ParakeetForCTCModelTe...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_modeling_granite_speech`

Occurrences: 1

Context: ...low is modified from `tests/models/granite_speech/test_modeling_granite_speech.py`     def test_sdpa_can_dispatch_composite_mode...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...eetEncoder,) if is_torch_available() else ()      test_resize_embeddings = False     test_torch_exportable = True      def...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...e_speech/test_modeling_granite_speech.py`     def test_sdpa_can_dispatch_composite_models(self):         if not self.has_attentions:       ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `test_torch_exportable`

Occurrences: 2

Context: ...) else ()      test_resize_embeddings = False     test_torch_exportable = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s_available, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `token_ids`

Occurrences: 2

Context: ...      EXPECTED_TOKEN_IDS = torch.tensor(raw_data["token_ids"])         EXPECTED_TRANSCRIPTIONS = raw_data["tr...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `torch`

Occurrences: 11

Context: ...load_dataset  if is_torch_available():     import torch      from transformers import (         AutoProce...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `torch_device`

Occurrences: 14

Context: ...esting_utils import cleanup, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `torch_dtype`

Occurrences: 2

Context: ...akeetForCTC.from_pretrained(self.checkpoint_name, torch_dtype=self.dtype, device_map=torch_device)         mode...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...le import unittest from pathlib import Path  from transformers import is_datasets_available, is_torch_available ...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt is_datasets_available, is_torch_available from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...eet model."""  import json import tempfile import unittest from pathlib import Path  from transformers impor...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...=8,         subsampling_conv_channels=32,         use_bias=True,         num_mel_bins=80,         scale_inpu...

[View in documentation](test_modeling_parakeet.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...ape[0], min(max_length_labels) - 1), model.config.vocab_size)          # pad input         for i in range(len(...

[View in documentation](test_modeling_parakeet.py_docs.md)

