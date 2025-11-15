# Keywords: test_modeling_clvp.py

**File**: `tests/models/clvp/test_modeling_clvp.py`
**Keywords extracted**: 171

---

## Keyword Index

### `ClvpConditioningEncoder`

Occurrences: 1

Context: ...model we will only test the dimension because the ClvpConditioningEncoder could increase             # the sequence lengths...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpConfig`

Occurrences: 5

Context: ...sets import numpy as np  from transformers import ClvpConfig, ClvpDecoderConfig, ClvpEncoderConfig from transf...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpDecoderConfig`

Occurrences: 6

Context: ...numpy as np  from transformers import ClvpConfig, ClvpDecoderConfig, ClvpEncoderConfig from transformers.testing_util...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpDecoderTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ClvpDecoderTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpDecoderTester`

Occurrences: 2

Context: ...inting_enable_disable(self):         pass   class ClvpDecoderTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpEncoder`

Occurrences: 7

Context: ...):     import torch      from transformers import ClvpEncoder, ClvpForCausalLM, ClvpModel, ClvpModelForConditio...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpEncoderConfig`

Occurrences: 6

Context: ...ransformers import ClvpConfig, ClvpDecoderConfig, ClvpEncoderConfig from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpEncoderTest`

Occurrences: 1

Context: ...ize, self.projection_dim))   @require_torch class ClvpEncoderTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpEncoderTester`

Occurrences: 3

Context: ...mport ClvpFeatureExtractor, ClvpTokenizer   class ClvpEncoderTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpFeatureExtractor`

Occurrences: 3

Context: ...orConditionalGeneration  from transformers import ClvpFeatureExtractor, ClvpTokenizer   class ClvpEncoderTester:     def...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpIntegrationTest`

Occurrences: 1

Context: ...ify the broken part.   @slow @require_torch class ClvpIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpModel`

Occurrences: 2

Context: ...transformers import ClvpEncoder, ClvpForCausalLM, ClvpModel, ClvpModelForConditionalGeneration  from transfor...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpModelForConditionalGeneration`

Occurrences: 8

Context: ...s import ClvpEncoder, ClvpForCausalLM, ClvpModel, ClvpModelForConditionalGeneration  from transformers import ClvpFeatureExtractor, C...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpModelForConditionalGenerationTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ClvpModelForConditionalGenerationTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpModelForConditionalGenerationTester`

Occurrences: 2

Context: ...ue_from_inputs_embeds(self):         pass   class ClvpModelForConditionalGenerationTester:     def __init__(self, parent, is_training=False...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ClvpTokenizer`

Occurrences: 2

Context: ...n  from transformers import ClvpFeatureExtractor, ClvpTokenizer   class ClvpEncoderTester:     def __init__(     ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_clvp.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ModelTesterMixin`

Occurrences: 4

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_clvp.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...tions under the License. """Testing suite for the PyTorch Clvp model."""  import tempfile import unittest  ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...d ClvpEncoderConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_clvp.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ... class ClvpEncoderTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ClvpEncoder,) if is_to...

[View in documentation](test_modeling_clvp.py_docs.md)

### `__init__`

Occurrences: 3

Context: ... ClvpTokenizer   class ClvpEncoderTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_clvp.py_docs.md)

### `_prepare_for_class`

Occurrences: 3

Context: ...eate_and_check_model(*config_and_inputs)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_clvp.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()      test_resize_embeddings = False     test...

[View in documentation](test_modeling_clvp.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...derTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (ClvpEncoder,) if is_torch_available() else () ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ....6030, -0.1280]]         )          torch.testing.assert_close(conditioning_encoder_outputs[0, :3, :3], EXPECTED...

[View in documentation](test_modeling_clvp.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...ntermediate_size=32,         dropout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_clvp.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...dict = {"input_ids": input_ids.to(torch_device), "attention_mask": input_mask.to(torch_device)}         return spe...

[View in documentation](test_modeling_clvp.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ...        audio = ds.sort("id")[0]["audio"]         audio_sample = audio["array"]         sr = audio["sampling_rat...

[View in documentation](test_modeling_clvp.py_docs.md)

### `autoregressive_model_output`

Occurrences: 2

Context: ...   def test_decoder_model_generate(self):         autoregressive_model_output = self.model.speech_decoder_model.generate(input_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `batch_idx`

Occurrences: 6

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=7,         is_training=Fals...

[View in documentation](test_modeling_clvp.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ...elf.clvp_encoder_tester.batch_size  # need bs for batching_equivalence test      def get_config(self):         decoder_c...

[View in documentation](test_modeling_clvp.py_docs.md)

### `bos_token_id`

Occurrences: 9

Context: ...zer_range         self.scope = scope         self.bos_token_id = vocab_size - 1         self.eos_token_id = voca...

[View in documentation](test_modeling_clvp.py_docs.md)

### `cast_column`

Occurrences: 2

Context: ...my", "clean", split="validation")         ds = ds.cast_column("audio", datasets.Audio(sampling_rate=22050))    ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_clvp.py_docs.md)

### `clvp_config_tester`

Occurrences: 2

Context: ...tion_dim", "logit_scale_init_value"]         self.clvp_config_tester = ConfigTester(             self, config_class=Cl...

[View in documentation](test_modeling_clvp.py_docs.md)

### `clvp_dev`

Occurrences: 4

Context: ...m_pretrained(self):         model_name = "susnato/clvp_dev"         model = ClvpModelForConditionalGeneratio...

[View in documentation](test_modeling_clvp.py_docs.md)

### `clvp_encoder_tester`

Occurrences: 8

Context: ...False):         self.parent = parent         self.clvp_encoder_tester = ClvpEncoderTester(parent)         self.is_train...

[View in documentation](test_modeling_clvp.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...ModelForConditionalGenerationTester(self)         common_properties = ["projection_dim", "logit_scale_init_value"]   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `conditioning_encoder`

Occurrences: 1

Context: ...        conditioning_encoder_outputs = self.model.conditioning_encoder(                 input_features=self.input_featur...

[View in documentation](test_modeling_clvp.py_docs.md)

### `conditioning_encoder_outputs`

Occurrences: 3

Context: ...(self):         with torch.no_grad():             conditioning_encoder_outputs = self.model.conditioning_encoder(               ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         speech...

[View in documentation](test_modeling_clvp.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...  self.encoder_config_tester = ConfigTester(self, config_class=ClvpEncoderConfig, hidden_size=32)      def tearD...

[View in documentation](test_modeling_clvp.py_docs.md)

### `create_and_check_model`

Occurrences: 6

Context: ...       return speech_config, inputs_dict      def create_and_check_model(self, speech_config, input_ids, input_mask):     ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `datasets`

Occurrences: 5

Context: ...odel."""  import tempfile import unittest  import datasets import numpy as np  from transformers import Clvp...

[View in documentation](test_modeling_clvp.py_docs.md)

### `decoder_config`

Occurrences: 13

Context: ...n_max_distance      def get_config(self):         decoder_config = ClvpDecoderConfig(             vocab_size=self....

[View in documentation](test_modeling_clvp.py_docs.md)

### `decoder_config_tester`

Occurrences: 1

Context: ...del_tester = ClvpDecoderTester(self)         self.decoder_config_tester = ConfigTester(self, config_class=ClvpDecoderConf...

[View in documentation](test_modeling_clvp.py_docs.md)

### `decoder_fixing_codes`

Occurrences: 1

Context: ...ase             # the sequence lengths by adding `decoder_fixing_codes` tokens at the end.             self.assertEqual(...

[View in documentation](test_modeling_clvp.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ...nd speech encoder model hidden states             decoder_hidden_states = outputs.decoder_hidden_states             text_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...  input_features=self.input_features,             do_sample=False,             num_beams=4,             num_r...

[View in documentation](test_modeling_clvp.py_docs.md)

### `encoder_config`

Occurrences: 6

Context: ...vocab_size - 1      def get_config(self):         encoder_config = ClvpEncoderConfig(             vocab_size=self....

[View in documentation](test_modeling_clvp.py_docs.md)

### `encoder_config_tester`

Occurrences: 2

Context: ...del_tester = ClvpEncoderTester(self)         self.encoder_config_tester = ConfigTester(self, config_class=ClvpEncoderConf...

[View in documentation](test_modeling_clvp.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...  self.bos_token_id = vocab_size - 1         self.eos_token_id = vocab_size - 1      def get_config(self):      ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `expected_decoder_num_layers`

Occurrences: 2

Context: ...  # check length of the hidden states             expected_decoder_num_layers = config.decoder_config.num_hidden_layers + 1    ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `expected_speech_encoder_num_layers`

Occurrences: 2

Context: ...tates), expected_decoder_num_layers)              expected_speech_encoder_num_layers = config.text_config.num_hidden_layers + 1       ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `expected_text_encoder_num_layers`

Occurrences: 2

Context: ... expected_speech_encoder_num_layers)              expected_text_encoder_num_layers = config.speech_config.num_hidden_layers + 1     ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...ay"]         sr = audio["sampling_rate"]          feature_extractor = ClvpFeatureExtractor()         input_features =...

[View in documentation](test_modeling_clvp.py_docs.md)

### `fix_decoder_outputs`

Occurrences: 1

Context: ...model we will only test the dimension because the fix_decoder_outputs method could increase             # the sequence ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...e)             encoder_config = ClvpEncoderConfig.from_pretrained(tmp_dir_name)             self.assertDictEqual(co...

[View in documentation](test_modeling_clvp.py_docs.md)

### `full_model_output`

Occurrences: 3

Context: ...   def test_full_model_integration(self):         full_model_output = self.model.generate(             input_ids=self...

[View in documentation](test_modeling_clvp.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      def test_conditional_encoder(self):   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...      self.eos_token_id = vocab_size - 1      def get_config(self):         encoder_config = ClvpEncoderConfig...

[View in documentation](test_modeling_clvp.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...="ClvpModelForConditionalGeneration does not have get_input_embeddings")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ester(             self, config_class=ClvpConfig, has_text_modality=False, common_properties=common_properties, hidde...

[View in documentation](test_modeling_clvp.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...  use_labels=True,         vocab_size=50,         hidden_size=128,         projection_dim=16,         num_hidde...

[View in documentation](test_modeling_clvp.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...odeling_common import (     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_clvp.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_clvp.py_docs.md)

### `input_features`

Occurrences: 16

Context: ...eature_extractor = ClvpFeatureExtractor()         input_features = feature_extractor(raw_speech=audio_sample, samp...

[View in documentation](test_modeling_clvp.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `input_mask`

Occurrences: 19

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `inputs_dict`

Occurrences: 19

Context: ...input_ids, input_mask = config_and_inputs         inputs_dict = {"input_ids": input_ids.to(torch_device), "atte...

[View in documentation](test_modeling_clvp.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=32,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_clvp.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_clvp.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...      batch_size=2,         seq_length=7,         is_training=False,         use_input_mask=True,         use_l...

[View in documentation](test_modeling_clvp.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_clvp.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...  ds = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         ds = ds.ca...

[View in documentation](test_modeling_clvp.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...repare_config_and_inputs()          ds = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "cle...

[View in documentation](test_modeling_clvp.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...)         common_properties = ["projection_dim", "logit_scale_init_value"]         self.clvp_config_tester = ConfigTester(...

[View in documentation](test_modeling_clvp.py_docs.md)

### `logits_per_speech`

Occurrences: 1

Context: ...ion_mask)          self.parent.assertEqual(result.logits_per_speech.shape, (2, self.clvp_encoder_tester.batch_size)) ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `logits_per_text`

Occurrences: 2

Context: ...tch_size))         self.parent.assertEqual(result.logits_per_text.shape, (self.clvp_encoder_tester.batch_size, 2)) ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...,             num_return_sequences=4,             max_new_tokens=10,         )          EXPECTED_SPEECH_IDS = torc...

[View in documentation](test_modeling_clvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...s_training=False,         vocab_size=300,         max_position_embeddings=256,         max_text_tokens=256,         use_inp...

[View in documentation](test_modeling_clvp.py_docs.md)

### `max_text_tokens`

Occurrences: 6

Context: ...300,         max_position_embeddings=256,         max_text_tokens=256,         use_input_mask=True,         hidden_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `model_class`

Occurrences: 8

Context: ...s)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         if return_labels a...

[View in documentation](test_modeling_clvp.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "susnato/clvp_dev"         model = ClvpModelFor...

[View in documentation](test_modeling_clvp.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...able() else ()      def setUp(self):         self.model_tester = ClvpEncoderTester(self)         self.encoder_co...

[View in documentation](test_modeling_clvp.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...     text_encoder_model.eval()         with torch.no_grad():             result = text_encoder_model(input_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...tion_dim=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=32,         dropout=...

[View in documentation](test_modeling_clvp.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...eatures,             do_sample=False,             num_beams=4,             num_return_sequences=4,           ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 16

Context: ...dden_size=128,         projection_dim=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_clvp.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ...ample=False,             num_beams=4,             num_return_sequences=4,             max_new_tokens=10,         )      ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... tempfile import unittest  import datasets import numpy as np  from transformers import ClvpConfig, ClvpD...

[View in documentation](test_modeling_clvp.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_clvp.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...pForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": ClvpModelForConditionalG...

[View in documentation](test_modeling_clvp.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ...        )          return encoder_config      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_clvp.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...rn encoder_config, input_ids, input_mask      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_clvp.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...loss.backward()      @unittest.skip(reason="Clvp `prepare_inputs_for_generation` function doesn't have cache position.")     def ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `projection_dim`

Occurrences: 11

Context: ...  vocab_size=50,         hidden_size=128,         projection_dim=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_clvp.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...mport (     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_clvp.py_docs.md)

### `raw_speech`

Occurrences: 2

Context: ...ctor()         input_features = feature_extractor(raw_speech=audio_sample, sampling_rate=sr, return_tensors="p...

[View in documentation](test_modeling_clvp.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 6

Context: ...        relative_attention_num_buckets=4,         relative_attention_max_distance=16,     ):         self.parent = parent         s...

[View in documentation](test_modeling_clvp.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 6

Context: ...bos_token_id=97,         eos_token_id=98,         relative_attention_num_buckets=4,         relative_attention_max_distance=16,   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_clvp.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...are_config_and_inputs_for_common()         config.return_dict = True          model = ClvpForCausalLM(config)  ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `return_labels`

Occurrences: 3

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         if return_labels and model_class ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...s": input_features.to(torch_device),             "return_loss": False,         }         return config, inputs_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ractor(raw_speech=audio_sample, sampling_rate=sr, return_tensors="pt")[             "input_features"         ].to(...

[View in documentation](test_modeling_clvp.py_docs.md)

### `rnd_start_indices`

Occurrences: 4

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_clvp.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ..._config(self):         self.encoder_config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_clvp.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...      ds = ds.cast_column("audio", datasets.Audio(sampling_rate=22050))         audio = ds.sort("id")[0]["audio"]...

[View in documentation](test_modeling_clvp.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             encoder_config = ClvpEn...

[View in documentation](test_modeling_clvp.py_docs.md)

### `seq_length`

Occurrences: 19

Context: ...lf,         parent,         batch_size=2,         seq_length=7,         is_training=False,         use_input_m...

[View in documentation](test_modeling_clvp.py_docs.md)

### `setUp`

Occurrences: 4

Context: ...ncoder,) if is_torch_available() else ()      def setUp(self):         self.model_tester = ClvpEncoderTes...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_config`

Occurrences: 10

Context: ...inputs = self.prepare_config_and_inputs()         speech_config, input_ids, input_mask = config_and_inputs       ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_decoder_model`

Occurrences: 1

Context: ...         autoregressive_model_output = self.model.speech_decoder_model.generate(input_ids=self.text_tokens).cpu()       ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_embeds`

Occurrences: 2

Context: ...=1e-4)          # check for speech embeds         speech_embeds = self.model.speech_encoder_model(input_ids=self....

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_encoder_hidden_states`

Occurrences: 4

Context: ... = outputs.text_encoder_hidden_states             speech_encoder_hidden_states = outputs.speech_encoder_hidden_states           ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_encoder_model`

Occurrences: 6

Context: ...)          # now check with speech config         speech_encoder_model = ClvpEncoder(config=speech_config)         speec...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_ids`

Occurrences: 1

Context: ...     torch.testing.assert_close(full_model_output.speech_ids.cpu()[-3:, -3:], EXPECTED_SPEECH_IDS)         tor...

[View in documentation](test_modeling_clvp.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...   audio = ds.sort("id")["audio"][0]         self.speech_samples, self.sr = audio["array"], audio["sampling_rate"]...

[View in documentation](test_modeling_clvp.py_docs.md)

### `start_index`

Occurrences: 6

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `tearDown`

Occurrences: 8

Context: ...class=ClvpEncoderConfig, hidden_size=32)      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_clvp.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...ting suite for the PyTorch Clvp model."""  import tempfile import unittest  import datasets import numpy as ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...sses = ()      test_resize_embeddings = False     test_attention_outputs = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_conditional_encoder`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_conditional_encoder(self):         with torch.no_grad():             ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...by PyTorch         cleanup(torch_device)      def test_config(self):         self.encoder_config_tester.run_com...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_decoder_model_generate`

Occurrences: 1

Context: ... EXPECTED_OUTPUTS, rtol=1e-4, atol=1e-4)      def test_decoder_model_generate(self):         autoregressive_model_output = self...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_full_model_integration`

Occurrences: 2

Context: ... to test each of them individually along # with a test_full_model_integration. If the model breaks in future, it could be of a ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 1

Context: ...` function doesn't have cache position.")     def test_generate_continue_from_inputs_embeds(self):         pass   class ClvpModelForCondition...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_gradient_checkpointing_enable_disable`

Occurrences: 1

Context: ...eason="ClvpEncoder does not output loss")     def test_gradient_checkpointing_enable_disable(self):         pass   class ClvpDecoderTester:   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...tion does not have get_input_embeddings")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_load_speech_text_decoder_config`

Occurrences: 1

Context: ...l_get_set_embeddings(self):         pass      def test_load_speech_text_decoder_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_model`

Occurrences: 3

Context: ...encoder_config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...t(), decoder_config.to_dict())      @slow     def test_model_from_pretrained(self):         model_name = "susnato/clvp_dev"   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...tion does not have get_input_embeddings")     def test_model_get_set_embeddings(self):         pass      def test_load_speech_tex...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     ids_tensor,   ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...@gante     all_generative_model_classes = ()      test_resize_embeddings = False     test_attention_outputs = False      d...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_text_and_speech_encoder_models`

Occurrences: 1

Context: ...gressive_model_output, EXPECTED_OUTPUTS)      def test_text_and_speech_encoder_models(self):         # check for text embeds         te...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_training`

Occurrences: 2

Context: ...eason="ClvpEncoder does not output loss")     def test_training(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...eason="ClvpEncoder does not output loss")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_clvp.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ils import is_torch_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_clvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ecoderConfig, ClvpEncoderConfig from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_clvp.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...f, speech_config, input_ids, input_mask):         text_config = ClvpEncoderConfig(             vocab_size=self....

[View in documentation](test_modeling_clvp.py_docs.md)

### `text_embeds`

Occurrences: 2

Context: ...ls(self):         # check for text embeds         text_embeds = self.model.text_encoder_model(input_ids=self.te...

[View in documentation](test_modeling_clvp.py_docs.md)

### `text_encoder_hidden_states`

Occurrences: 4

Context: ...tates = outputs.decoder_hidden_states             text_encoder_hidden_states = outputs.text_encoder_hidden_states             ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `text_encoder_model`

Occurrences: 6

Context: ...r_range=self.initializer_range,         )         text_encoder_model = ClvpEncoder(config=text_config)         text_en...

[View in documentation](test_modeling_clvp.py_docs.md)

### `text_tokens`

Occurrences: 6

Context: ...izer(self.text, return_tensors="pt")         self.text_tokens = tokenizer_output["input_ids"].to(torch_device) ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_clvp.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...          self.assertDictEqual(config.text_config.to_dict(), encoder_config.to_dict())          # Save Clvp...

[View in documentation](test_modeling_clvp.py_docs.md)

### `tokenizer_output`

Occurrences: 2

Context: ...ctor.from_pretrained("susnato/clvp_dev")          tokenizer_output = tokenizer(self.text, return_tensors="pt")      ...

[View in documentation](test_modeling_clvp.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import ClvpEncoder, ClvpFo...

[View in documentation](test_modeling_clvp.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_clvp.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...nittest  import datasets import numpy as np  from transformers import ClvpConfig, ClvpDecoderConfig, ClvpEncoder...

[View in documentation](test_modeling_clvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Config, ClvpDecoderConfig, ClvpEncoderConfig from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_clvp.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...require_torch,     slow,     torch_device, ) from transformers.utils import is_torch_available  from ...generation.tes...

[View in documentation](test_modeling_clvp.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...he PyTorch Clvp model."""  import tempfile import unittest  import datasets import numpy as np  from transfo...

[View in documentation](test_modeling_clvp.py_docs.md)

### `use_input_mask`

Occurrences: 8

Context: ... seq_length=7,         is_training=False,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_clvp.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...ining=False,         use_input_mask=True,         use_labels=True,         vocab_size=50,         hidden_size=...

[View in documentation](test_modeling_clvp.py_docs.md)

### `vocab_size`

Occurrences: 19

Context: ...input_mask=True,         use_labels=True,         vocab_size=50,         hidden_size=128,         projection_d...

[View in documentation](test_modeling_clvp.py_docs.md)

