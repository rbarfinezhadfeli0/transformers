# Keywords: test_modeling_audio_spectrogram_transformer.py

**File**: `tests/models/audio_spectrogram_transformer/test_modeling_audio_spectrogram_transformer.py`
**Keywords extracted**: 117

---

## Keyword Index

### `ASTConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import ASTConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTFeatureExtractor`

Occurrences: 2

Context: ...  import torchaudio      from transformers import ASTFeatureExtractor   class ASTModelTester:     def __init__(        ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTForAudioClassification`

Occurrences: 4

Context: ...rom torch import nn      from transformers import ASTForAudioClassification, ASTModel   if is_torchaudio_available():     imp...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTModelIntegrationTest`

Occurrences: 1

Context: ...g_rate   @require_torch @require_torchaudio class ASTModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ASTModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTModelTester`

Occurrences: 2

Context: ...m transformers import ASTFeatureExtractor   class ASTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `AudioClassificationPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "AudioClassificationPipelineTests":             return True          return False  ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `AudioSet`

Occurrences: 1

Context: ...  # We will verify our results on some audio from AudioSet def prepare_audio():     filepath = hf_hub_downlo...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Audio Spectrogram Transformer (AST) model."""  im...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...TFeatureExtractor   class ASTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `all_model_classes`

Occurrences: 3

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (         (             ASTModel,             A...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...-8.6602]).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3], expected_slice, rtol=1e-4,...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...as AST does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,        ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...requency_stride=2,         time_stride=2,         attn_implementation="eager",     ):         self.parent = parent     ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         patch_size=2,         max_length=24, ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from huggingface_hub import hf_hub_download  fro...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = ASTModelTester(self)         self.config_tester = ConfigTester(self, config_class=ASTConfig, has_...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...tion=self.attn_implementation,         )      def create_and_check_model(self, config, input_values, labels):         mode...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `default_feature_extractor`

Occurrences: 3

Context: ...(unittest.TestCase):     @cached_property     def default_feature_extractor(self):         return (             ASTFeatureExt...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_values"]             self.assertListEqu...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size((1, 527))         self.assertEqual(o...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([-0.8760, -7.0042, -8.6602]).to(to...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...est_inference_audio_classification(self):         feature_extractor = self.default_feature_extractor         model = ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `frequency_out_dimension`

Occurrences: 2

Context: ... 2 for the [CLS] and distillation tokens)         frequency_out_dimension = (self.num_mel_bins - self.patch_size) // self.f...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `frequency_stride`

Occurrences: 6

Context: ...itializer_range=0.02,         scope=None,         frequency_stride=2,         time_stride=2,         attn_implementa...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...d-audioset-10-10-0.4593"         model = ASTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...T) model."""  import inspect import unittest from functools import cached_property  from huggingface_hub impo...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....type_sequence_label_size)          config = self.get_config()          return config, input_values, labels   ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ster = ConfigTester(self, config_class=ASTConfig, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...port cached_property  from huggingface_hub import hf_hub_download  from transformers import ASTConfig from transfor...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...s_training=True,         use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ttest from functools import cached_property  from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope=None,         frequency_strid...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...s of test_modeling_common.py, as AST does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `input_values`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(self):         input_values = floats_tensor([self.batch_size, self.max_length...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...    labels,         ) = config_and_inputs         inputs_dict = {"input_values": input_values}         return c...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...odeling_common.py, as AST does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...o Spectrogram Transformer (AST) model."""  import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ob=self.attention_probs_dropout_prob,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...led tests when this model gets more usage     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_torchaudio_available  from ...test_configurat...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `is_torchaudio_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_torchaudio_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...  max_length=24,         num_mel_bins=16,         is_training=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...ut_values)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...     batch_size=13,         patch_size=2,         max_length=24,         num_mel_bins=16,         is_training=...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "MIT/ast-finetuned-audioset-10-10-0.4593"      ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...  return False      def setUp(self):         self.model_tester = ASTModelTester(self)         self.config_tester...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... use_labels=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `num_mel_bins`

Occurrences: 7

Context: ...     patch_size=2,         max_length=24,         num_mel_bins=16,         is_training=True,         use_labels=...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ... self.patch_size) // self.time_stride + 1         num_patches = frequency_out_dimension * time_out_dimension   ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         patch_size=2,         max_length=24,         num_mel_bins=16...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"audio-classification": ASTForAudioC...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `prepare_audio`

Occurrences: 2

Context: ...erify our results on some audio from AudioSet def prepare_audio():     filepath = hf_hub_download(         repo_i...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...       self.seq_length = num_patches + 2      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Au...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ..._audio():     filepath = hf_hub_download(         repo_id="nielsr/audio-spectogram-transformer-checkpoint",...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...former-checkpoint", filename="sample_audio.flac", repo_type="dataset"     )      audio, sampling_rate = torch...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... ASTConfig from transformers.testing_utils import require_torch, require_torchaudio, slow, torch_device from tran...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchaudio, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ure_extractor(audio, sampling_rate=sampling_rate, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="AST does not use in...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `sample_audio`

Occurrences: 1

Context: ...dio-spectogram-transformer-checkpoint", filename="sample_audio.flac", repo_type="dataset"     )      audio, samp...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...udio.flac", repo_type="dataset"     )      audio, sampling_rate = torchaudio.load(filepath)      return audio, sa...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...y_out_dimension * time_out_dimension         self.seq_length = num_patches + 2      def prepare_config_and_inp...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       return True          return False      def setUp(self):         self.model_tester = ASTModelTester...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...has_text_modality=False, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...torch_available, is_torchaudio_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_inference_audio_classification`

Occurrences: 1

Context: ...           else None         )      @slow     def test_inference_audio_classification(self):         feature_extractor = self.default_f...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="AST does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...heck_model(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "MIT/ast-finetuned-au...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False      # TODO: Fix the failed tests when th...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...m transformers import ASTConfig from transformers.testing_utils import require_torch, require_torchaudio, slow, t...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `time_out_dimension`

Occurrences: 2

Context: ....patch_size) // self.frequency_stride + 1         time_out_dimension = (self.max_length - self.patch_size) // self.tim...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `time_stride`

Occurrences: 6

Context: ...  scope=None,         frequency_stride=2,         time_stride=2,         attn_implementation="eager",     ):   ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...s import require_torch, require_torchaudio, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `torchaudio`

Occurrences: 2

Context: ...TModel   if is_torchaudio_available():     import torchaudio      from transformers import ASTFeatureExtractor...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...from huggingface_hub import hf_hub_download  from transformers import ASTConfig from transformers.testing_utils ...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...download  from transformers import ASTConfig from transformers.testing_utils import require_torch, require_torchaudio, slow, t...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...orch, require_torchaudio, slow, torch_device from transformers.utils import is_torch_available, is_torchaudio_availabl...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...        attention_probs_dropout_prob=0.1,         type_sequence_label_size=10,         initializer_range=0.02,         scope...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...ransformer (AST) model."""  import inspect import unittest from functools import cached_property  from huggi...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...um_mel_bins=16,         is_training=True,         use_labels=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_audio_spectrogram_transformer.py_docs.md)

