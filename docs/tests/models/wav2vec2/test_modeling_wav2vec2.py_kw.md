# Keywords: test_modeling_wav2vec2.py

**File**: `tests/models/wav2vec2/test_modeling_wav2vec2.py`
**Keywords extracted**: 316

---

## Keyword Index

### `CaptureLogger`

Occurrences: 4

Context: ...able from transformers.testing_utils import (     CaptureLogger,     cleanup,     is_flaky,     is_pyctcdecode_av...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `CosineSimilarity`

Occurrences: 1

Context: ...ngs, dim=-1).cpu()          cosine_sim = torch.nn.CosineSimilarity(dim=-1)         # id10002 vs id10002         self...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch Wav2Vec2 model."""  import math import multiproce...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...ec2", adapter_attn_dim=16)          with tempfile.TemporaryDirectory() as tempdir:             model.save_pretrained(t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `TestCase`

Occurrences: 8

Context: ...equipos se mantienen en su sede"         unittest.TestCase().assertIn("Falling back to sequential decoding."...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ize + 100)          with self.parent.assertRaises(ValueError):             model(input_values, labels=labels) ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2Config`

Occurrences: 5

Context: ...from pytest import mark  from transformers import Wav2Vec2Config, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ModelIntegrationTest`

Occurrences: 1

Context: ...   @require_torch @require_torchcodec @slow class Wav2Vec2ModelIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Wav2Vec2ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ModelTester`

Occurrences: 3

Context: ...ts, timeout=timeout)     out_queue.join()   class Wav2Vec2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2ProcessorWithLM`

Occurrences: 4

Context: ...pyctcdecode.decoder      from transformers import Wav2Vec2ProcessorWithLM     from transformers.models.wav2vec2_with_lm imp...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2RobustModelTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class Wav2Vec2RobustModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `Wav2Vec2UtilsTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class Wav2Vec2UtilsTest(unittest.TestCase):     def test_compute_mask_ind...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...queue.join()   class Wav2Vec2ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `_load_datasamples`

Occurrences: 10

Context: ...  cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `_load_superb`

Occurrences: 7

Context: ...urn [x["array"] for x in speech_samples]      def _load_superb(self, task, num_samples):         ds = load_datas...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `_mock_init_weights`

Occurrences: 2

Context: ...    # overwrite from test_modeling_common     def _mock_init_weights(self, module):         if hasattr(module, "weight...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `_test_wav2vec2_with_lm_invalid_pool`

Occurrences: 2

Context: ..._with_lm import processing_wav2vec2_with_lm   def _test_wav2vec2_with_lm_invalid_pool(in_queue, out_queue, timeout):     error = None  ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `adapter_attn_dim`

Occurrences: 2

Context: ...ig, input_values, attention_mask):         config.adapter_attn_dim = 16         model = Wav2Vec2ForCTC(config=config...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `adapter_output_seq_length`

Occurrences: 4

Context: ...seq_length = self.output_seq_length          self.adapter_output_seq_length = (self.output_seq_length - 1) // adapter_stride ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `adapter_stride`

Occurrences: 6

Context: ...norm=False,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `adapter_weights`

Occurrences: 4

Context: ...s = get_logits(model, input_features)             adapter_weights = model._get_adapters()              # save safe ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `add_adapter`

Occurrences: 3

Context: ...ig, input_values, attention_mask):         config.add_adapter = True         model = Wav2Vec2Model(config=confi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (Wav2Vec2ForCTC, Wav2Vec2Model, Wav2V...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `assert_close`

Occurrences: 13

Context: ...s(model_2, input_features)          torch.testing.assert_close(logits, logits_2, rtol=1e-3, atol=1e-3)      # te...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...            "facebook/wav2vec2-base",             attention_dropout=0.0,             feat_proj_dropout=0.0,          ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `attention_mask`

Occurrences: 108

Context: ....batch_size, self.seq_length], scale=1.0)         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...ained(             "facebook/wav2vec2-base-960h", attn_implementation="flash_attention_2", dtype=torch.bfloat16        ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_decode`

Occurrences: 12

Context: ...1) as pool:             transcription = processor.batch_decode(logits.cpu().numpy(), pool).text          expecte...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_duration_in_seconds`

Occurrences: 10

Context: ...2", return_attention_mask=True         )          batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.rando...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_output`

Occurrences: 2

Context: ...model(input_slice).last_hidden_state              batch_output = batch_outputs[i : i + 1, : output.shape[1]]    ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_outputs`

Occurrences: 2

Context: ...ention_mask[i, input_lengths[i] :] = 0.0          batch_outputs = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=1024,  # speech is longer ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `batch_sum`

Occurrences: 4

Context: ...gth`, but have to be smaller or equal         for batch_sum in mask.sum(axis=-1):             self.assertTrue...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_ctc_loss`

Occurrences: 3

Context: ...lclose(output, batch_output, atol=1e-3))      def check_ctc_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_ctc_training`

Occurrences: 3

Context: ...assertTrue(masked_loss != unmasked_loss)      def check_ctc_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_labels_out_of_vocab`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_labels_out_of_vocab(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_seq_classifier_loss`

Occurrences: 3

Context: ...assertTrue(isinstance(mean_loss, float))      def check_seq_classifier_loss(self, config, input_values, *args):         model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_seq_classifier_training`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_seq_classifier_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `check_xvector_training`

Occurrences: 3

Context: ...f(loss).item())          loss.backward()      def check_xvector_training(self, config, input_values, *args):         confi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `codevector_idx`

Occurrences: 1

Context: ...inputs)      @is_flaky(         description="The `codevector_idx` computed with `argmax()` in `Wav2Vec2GumbelVecto...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `codevector_perplexity`

Occurrences: 1

Context: ...      diversity_loss = (num_codevectors - outputs.codevector_perplexity) / num_codevectors         self.assertTrue(abs(di...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `config_and_inputs`

Occurrences: 42

Context: ...common_tests()      def test_model(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=Wav2Vec2Config, hidden_size=37)      def test_con...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...l_tester = Wav2Vec2ModelTester(self)         self.config_tester = ConfigTester(self, config_class=Wav2Vec2Config,...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `conv_bias`

Occurrences: 5

Context: ...(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `conv_dim`

Occurrences: 5

Context: ...,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `conv_kernel`

Occurrences: 6

Context: ..., 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),         conv_bias=False,         num_c...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `conv_stride`

Occurrences: 7

Context: ...on="gelu",         conv_dim=(32, 32, 32),         conv_stride=(4, 4, 4),         conv_kernel=(8, 8, 8),        ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `cosine_sim`

Occurrences: 8

Context: ...   )          # compute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_state...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `cosine_sim_masked`

Occurrences: 4

Context: ... # retrieve cosine sim of masked features         cosine_sim_masked = cosine_sim[mask_time_indices]          # cosine...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `cosine_sim_masked_rand`

Occurrences: 2

Context: ... # retrieve cosine sim of masked features         cosine_sim_masked_rand = cosine_sim_rand[mask_time_indices]          # a...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `cosine_sim_rand`

Occurrences: 2

Context: ...   )          # compute cosine similarity         cosine_sim_rand = torch.cosine_similarity(             outputs_ra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `cosine_similarity`

Occurrences: 3

Context: ...pute cosine similarity         cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quant...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `count_dimensions_masked`

Occurrences: 3

Context: ...ask_prob = 0.05         mask_length = 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0      ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `count_dimensions_not_masked`

Occurrences: 3

Context: ...= 10          count_dimensions_masked = 0         count_dimensions_not_masked = 0          for _ in range(n_trials):           ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_batch_inference`

Occurrences: 2

Context: ...elf.output_seq_length, self.vocab_size))      def create_and_check_batch_inference(self, config, input_values, *args):         # tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...t_dim=self.xvector_output_dim,         )      def create_and_check_model(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_model_with_adapter`

Occurrences: 3

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_model_with_adapter_for_ctc`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_model_with_adapter_for_ctc(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_model_with_adapter_proj_dim`

Occurrences: 3

Context: ...t_seq_length, self.vocab_size)         )      def create_and_check_model_with_adapter_proj_dim(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `create_and_check_model_with_attn_adapter`

Occurrences: 2

Context: ...h, config.output_hidden_size),         )      def create_and_check_model_with_attn_adapter(self, config, input_values, attention_mask):     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 2

Context: ...[i, input_lengths[i] :] = 0          model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, at...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 3

Context: ...elf, config, input_values, *args):         config.ctc_zero_infinity = True         model = Wav2Vec2ForCTC(config=conf...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...raceback import unittest  import numpy as np from datasets import load_dataset from pytest import mark  from...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `diversity_loss`

Occurrences: 2

Context: ...roup * model.config.num_codevector_groups         diversity_loss = (num_codevectors - outputs.codevector_perplexit...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `do_lower_case`

Occurrences: 5

Context: ...or.from_pretrained("facebook/wav2vec2-base-960h", do_lower_case=True)         input_speech = self._load_datasampl...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 6

Context: ...ask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         num_adapter_layers=1,         adap...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ... = int(math.ceil(output_seq_length))         self.encoder_seq_length = self.output_seq_length          self.adapter_ou...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_cosine_sim_masked`

Occurrences: 2

Context: ...ed on contrastive loss         # fmt: off         expected_cosine_sim_masked = torch.tensor([             0.8523, 0.5860, 0.69...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_labels`

Occurrences: 6

Context: ..._ids = torch.max(outputs.logits, dim=-1)          expected_labels = [7, 6, 10, 9]         # s3prl logits for the sa...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_labels_action`

Occurrences: 2

Context: ...ch.max(outputs.logits[:, 20:24], dim=-1)          expected_labels_action = [0, 0, 2, 3]         expected_logits_action = t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_labels_location`

Occurrences: 2

Context: ...4, 5.2469, 22.1318], device=torch_device)         expected_labels_location = [0, 0, 0, 1]         expected_logits_location =...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_labels_object`

Occurrences: 2

Context: ...48, 1.6621, 9.3841], device=torch_device)         expected_labels_object = [3, 10, 3, 4]         expected_logits_object = ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_logits`

Occurrences: 8

Context: ...        # s3prl logits for the same batch         expected_logits = torch.tensor([6.1186, 11.8961, 10.2931, 6.0898]...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_logits_action`

Occurrences: 2

Context: ...    expected_labels_action = [0, 0, 2, 3]         expected_logits_action = torch.tensor([0.4568, 11.0848, 1.6621, 9.3841],...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_logits_location`

Occurrences: 2

Context: ...  expected_labels_location = [0, 0, 0, 1]         expected_logits_location = torch.tensor([1.5335, 6.5096, 10.5704, 11.0569]...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_logits_object`

Occurrences: 2

Context: ...   expected_labels_object = [3, 10, 3, 4]         expected_logits_object = torch.tensor([1.5322, 10.7094, 5.2469, 22.1318]...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ... loss (contrastive loss + diversity loss)         expected_loss = 116.7094          self.assertTrue(abs(outputs.l...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `expected_transcription`

Occurrences: 8

Context: ..._decode(logits.cpu().numpy(), pool).text          expected_transcription = "el resto de los equipos se mantienen en su sed...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feat_extract_activation`

Occurrences: 5

Context: ...group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",         conv_dim=(32, 32, 32),         co...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feat_extract_dropout`

Occurrences: 5

Context: ...ze=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,         feat_extract_activation="gelu",     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feat_extract_norm`

Occurrences: 6

Context: ...s_training=False,         hidden_size=16,         feat_extract_norm="group",         feat_extract_dropout=0.0,       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...",             attention_dropout=0.0,             feat_proj_dropout=0.0,             hidden_dropout=0.0,             ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 14

Context: ...t_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return_tensors="pt"         )     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `feature_seq_length`

Occurrences: 8

Context: ...ze = inputs_dict["input_values"].shape[0]         feature_seq_length = int(model._get_feat_extract_output_lengths(inpu...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `features_shape`

Occurrences: 10

Context: ...s(inputs_dict["input_values"].shape[1]))          features_shape = (batch_size, feature_seq_length)          mask_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     def test_inference_ctc_fa2(self):         mod...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `format_exc`

Occurrences: 1

Context: ...   except Exception:         error = f"{traceback.format_exc()}"      results = {"error": error}     out_queue...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `freeze_base_model`

Occurrences: 2

Context: ...rything but the classification head         model.freeze_base_model()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 1

Context: ...)          # freeze feature encoder         model.freeze_feature_encoder()          input_values = input_values[:3]       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `from_numpy`

Occurrences: 13

Context: ..._time_indices)          mask_time_indices = torch.from_numpy(mask_time_indices).to(torch_device)         sampl...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `from_pretrained`

Occurrences: 62

Context: ...        ).numpy()          model = Wav2Vec2ForCTC.from_pretrained("patrickvonplaten/wav2vec2-large-xlsr-53-spanish-...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...occupied by PyTorch         cleanup(torch_device, gc_collect=True)      def _load_datasamples(self, num_sample...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size, self.seq_length])          config = self.get_config()          return config, input_values, attention...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `get_context`

Occurrences: 3

Context: ...yctcdecode.decoder.logger) as cl, multiprocessing.get_context("spawn").Pool(1) as pool:             transcripti...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `get_logits`

Occurrences: 13

Context: ...return_attention_mask=True         )          def get_logits(model, input_features):             model = model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `group_norm`

Occurrences: 1

Context: ...   # test does not pass for models making use of `group_norm`         # check: https://github.com/pytorch/fair...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...ate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         m...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...0,             feat_proj_dropout=0.0,             hidden_dropout=0.0,             layerdrop=0.0,         )        ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is most likely not correctly set yet...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...eech is longer         is_training=False,         hidden_size=16,         feat_extract_norm="group",         fe...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...]          # Encoder-/Decoder-only models         hidden_states = outputs.hidden_states[0]         attentions = o...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ids_tensor`

Occurrences: 9

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: .../tiny-random-wav2vec2-adapter", target_lang="fr", ignore_mismatched_sizes=True         )          logits = get_logits(model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `in_queue`

Occurrences: 2

Context: ...with_lm   def _test_wav2vec2_with_lm_invalid_pool(in_queue, out_queue, timeout):     error = None     try:  ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...norm_eps=1e-5,         hidden_act="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_ti...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_data`

Occurrences: 12

Context: ...trained("superb/wav2vec2-base-superb-ks")         input_data = self._load_superb("ks", 4)         inputs = pro...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ..._inputs)      @unittest.skip(reason="Model has no input_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_features`

Occurrences: 29

Context: ... batch_duration_in_seconds = [1, 3, 2, 6]         input_features = [np.random.random(16_000 * s) for s in batch_du...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...st.skip(reason="Model has input_values instead of input_ids")     def test_forward_signature(self):         p...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_lengths`

Occurrences: 30

Context: ..., device=torch_device, dtype=torch.bool)          input_lengths = [input_values.shape[-1] // i for i in [4, 2, 1]...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_slice`

Occurrences: 2

Context: ...or i in range(input_values.shape[0]):             input_slice = input_values[i : i + 1, : input_lengths[i]]    ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_speech`

Occurrences: 18

Context: .../wav2vec2-base-960h", do_lower_case=True)         input_speech = self._load_datasamples(1)          input_values...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `input_values`

Occurrences: 155

Context: ...wav2vec2-large-xlsr-53-spanish-with-lm")          input_values = processor(resampled_audio, return_tensors="pt")...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `inputs_dict`

Occurrences: 37

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_values": input_values, "attention_mask"...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ..._inputs)      @unittest.skip(reason="Model has no inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...this is most likely not correctly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_a...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...tils import (     CaptureLogger,     cleanup,     is_flaky,     is_pyctcdecode_available,     is_torchaudio_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `is_pyctcdecode_available`

Occurrences: 2

Context: ...    CaptureLogger,     cleanup,     is_flaky,     is_pyctcdecode_available,     is_torchaudio_available,     require_flash_a...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...rt mark  from transformers import Wav2Vec2Config, is_torch_available from transformers.testing_utils import (     Capt...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...,     is_flaky,     is_pyctcdecode_available,     is_torchaudio_available,     require_flash_attn,     require_pyctcdecode,...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=1024,  # speech is longer         is_training=False,         hidden_size=16,         feat_extra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.output_seq_length, ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...tly set yet         intermediate_size=20,         layer_norm_eps=1e-5,         hidden_act="gelu",         initiali...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...):         ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         # automati...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `load_adapter`

Occurrences: 13

Context: ...ng/tiny-random-wav2vec2-adapter")         model_2.load_adapter("it")          logits_2 = get_logits(model_2, inp...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `load_dataset`

Occurrences: 7

Context: ...unittest  import numpy as np from datasets import load_dataset from pytest import mark  from transformers import...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `loss_more_masked`

Occurrences: 3

Context: ...ampled_negative_indices).to(torch_device)         loss_more_masked = model(             inputs_dict["input_values"],...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...= (batch_size, feature_seq_length)          torch.manual_seed(0)         mask_time_indices = _compute_mask_indi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mark`

Occurrences: 3

Context: ...m datasets import load_dataset from pytest import mark  from transformers import Wav2Vec2Config, is_torc...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_feature_length`

Occurrences: 3

Context: ...ing/tiny-random-wav2vec2", mask_feature_prob=0.2, mask_feature_length=2         )         model.to(torch_device).train(...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...      "hf-internal-testing/tiny-random-wav2vec2", mask_feature_prob=0.2, mask_feature_length=2         )         mode...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_length`

Occurrences: 10

Context: ...uence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _compute_mask_indices((batch_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_prob`

Occurrences: 14

Context: ...tch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length = 1          mask = _co...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_time_indices`

Occurrences: 33

Context: ...shape = (batch_size, feature_seq_length)          mask_time_indices = _compute_mask_indices(             features_sha...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_time_length`

Occurrences: 12

Context: ...r_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mask_time_prob`

Occurrences: 12

Context: ...t="gelu",         initializer_range=0.02,         mask_time_prob=0.5,         mask_time_length=2,         vocab_si...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `masked_loss`

Occurrences: 3

Context: ...ttention_mask[i, input_lengths[i] :] = 0          masked_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `masked_spec_embed`

Occurrences: 6

Context: ...vectors.data.fill_(3)         if hasattr(module, "masked_spec_embed") and module.masked_spec_embed is not None:      ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `math`

Occurrences: 2

Context: ... suite for the PyTorch Wav2Vec2 model."""  import math import multiprocessing import os import tempfile ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `max_length_labels`

Occurrences: 8

Context: ...values.shape[-1] // i for i in [4, 2, 1]]         max_length_labels = model._get_feat_extract_output_lengths(torch.te...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `mean_loss`

Occurrences: 2

Context: ... model.config.ctc_loss_reduction = "mean"         mean_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...       model.config.mask_time_length,             min_masks=2,         )         sampled_negative_indices = _...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...ferent heads yield the same functionality         model_class = self.all_model_classes[0]         model = model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `model_fa`

Occurrences: 6

Context: ...est     def test_inference_ctc_fa2(self):         model_fa = Wav2Vec2ForCTC.from_pretrained(             "fa...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `model_rand`

Occurrences: 2

Context: ...from_pretrained("facebook/wav2vec2-base")         model_rand = Wav2Vec2ForPreTraining(config).to(torch_device)...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `model_tester`

Occurrences: 49

Context: ... else {}     )      def setUp(self):         self.model_tester = Wav2Vec2ModelTester(self)         self.config_t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `multiprocessing`

Occurrences: 5

Context: ...he PyTorch Wav2Vec2 model."""  import math import multiprocessing import os import tempfile import traceback import...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `n_trials`

Occurrences: 4

Context: ...her 5 out of 10, cases num_masked_spans=1         n_trials = 100         batch_size = 4         sequence_len...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `no_grad`

Occurrences: 23

Context: ...rn_tensors="pt").input_values          with torch.no_grad():             logits = model(input_values.to(tor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_adapter_layers`

Occurrences: 5

Context: ...e=32,         do_stable_layer_norm=False,         num_adapter_layers=1,         adapter_stride=2,         tdnn_dim=(32...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ng_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_dropout_prob=0.1,  # this is mo...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_codevector_groups`

Occurrences: 1

Context: ...l.config.num_codevectors_per_group * model.config.num_codevector_groups         diversity_loss = (num_codevectors - outpu...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_codevectors`

Occurrences: 3

Context: ...        )          # check diversity loss         num_codevectors = model.config.num_codevectors_per_group * model....

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 1

Context: ...rsity loss         num_codevectors = model.config.num_codevectors_per_group * model.config.num_codevector_groups         dive...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 5

Context: ...alse,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_atten...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...ernel=(8, 8, 8),         conv_bias=False,         num_conv_pos_embeddings=16,         num_conv_pos_embedding_groups=2,     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...sk)         # labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits >...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...         num_conv_pos_embedding_groups=2,         num_hidden_layers=2,         num_attention_heads=2,         hidden_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_masked_spans`

Occurrences: 3

Context: ...ces_low_prob(self):         # with these settings num_masked_spans=0.5, which means probabilistic rounding         #...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...ch.from_numpy(mask).to(torch_device)              num_masks = torch.sum(mask).item()              if num_mask...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_negatives`

Occurrences: 9

Context: ...uence_length = 10         hidden_size = 4         num_negatives = 3         sequence = torch.div(             tor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_process`

Occurrences: 1

Context: ...ol, num_processes=2).text          self.assertIn("num_process", cl.out)         self.assertIn("it will be ignor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_processes`

Occurrences: 2

Context: ...ted_transcription)          # user-managed pool + num_processes should trigger a warning         with (          ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...gc_collect=True)      def _load_datasamples(self, num_samples):         ds = load_dataset("hf-internal-testing/...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `num_speakers`

Occurrences: 1

Context: ...# labels is a one-hot array of shape (num_frames, num_speakers)         labels = (outputs.logits > 0).long()    ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `numpy`

Occurrences: 15

Context: ...tempfile import traceback import unittest  import numpy as np from datasets import load_dataset from pyte...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...ze)         inputs_dict["attention_mask"] = torch.ones_like(inputs_dict["attention_mask"])         inputs_dic...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `out_queue`

Occurrences: 3

Context: ...def _test_wav2vec2_with_lm_invalid_pool(in_queue, out_queue, timeout):     error = None     try:         _ = ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...config.output_hidden_states = True         config.output_attentions = True          # force eager attention to suppor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_hidden_size`

Occurrences: 3

Context: ...         config.add_adapter = True         config.output_hidden_size = 2 * config.hidden_size         model = Wav2Vec2...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.output_hidden_states = True         config.output_attentions = True   ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...torch.long, device=torch_device         )         output_lengths = model._get_feat_extract_output_lengths(input_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_logits`

Occurrences: 5

Context: ... input_data = self._load_superb("si", 4)          output_logits = []         with torch.no_grad():             fo...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `output_seq_length`

Occurrences: 9

Context: ....xvector_output_dim = xvector_output_dim          output_seq_length = self.seq_length         for kernel, stride in z...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `outputs_rand`

Occurrences: 3

Context: ...eval()          with torch.no_grad():             outputs_rand = model_rand(                 inputs_dict.input_v...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "audio-classification":...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_ids`

Occurrences: 18

Context: ...     logits = model(input_values).logits          predicted_ids = torch.argmax(logits, dim=-1)         predicted_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_ids_action`

Occurrences: 2

Context: ...attention_mask)          predicted_logits_action, predicted_ids_action = torch.max(outputs.logits[:, :6], dim=-1)       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_ids_location`

Occurrences: 2

Context: ...6:20], dim=-1)         predicted_logits_location, predicted_ids_location = torch.max(outputs.logits[:, 20:24], dim=-1)    ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_ids_object`

Occurrences: 2

Context: ...[:, :6], dim=-1)         predicted_logits_object, predicted_ids_object = torch.max(outputs.logits[:, 6:20], dim=-1)     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_logits`

Occurrences: 6

Context: ...ut_values, attention_mask=attention_mask)         predicted_logits, predicted_ids = torch.max(outputs.logits, dim=-1...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_logits_action`

Occurrences: 2

Context: ...t_values, attention_mask=attention_mask)          predicted_logits_action, predicted_ids_action = torch.max(outputs.logits[...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_logits_location`

Occurrences: 2

Context: ...orch.max(outputs.logits[:, 6:20], dim=-1)         predicted_logits_location, predicted_ids_location = torch.max(outputs.logit...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_logits_object`

Occurrences: 2

Context: ... torch.max(outputs.logits[:, :6], dim=-1)         predicted_logits_object, predicted_ids_object = torch.max(outputs.logits[...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `predicted_trans`

Occurrences: 12

Context: ...dicted_ids = torch.argmax(logits, dim=-1)         predicted_trans = processor.batch_decode(predicted_ids)          ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 23

Context: ...ut_seq_length - 1) // adapter_stride + 1      def prepare_config_and_inputs(self):         input_values = floats_tensor([self...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...      model(input_values, labels=labels)      def prepare_config_and_inputs_for_common(self):         config, input_values, attention_ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `processing_wav2vec2_with_lm`

Occurrences: 3

Context: ... from transformers.models.wav2vec2_with_lm import processing_wav2vec2_with_lm   def _test_wav2vec2_with_lm_invalid_pool(in_queu...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `projected_quantized_states`

Occurrences: 3

Context: ...sine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)          # retrieve cosine sim of masked...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `projected_states`

Occurrences: 3

Context: ...     cosine_sim = torch.cosine_similarity(outputs.projected_states, outputs.projected_quantized_states, dim=-1)     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `pt_filepath`

Occurrences: 2

Context: ...ters()              # save pt weights             pt_filepath = os.path.join(tempdir, WAV2VEC2_ADAPTER_PT_FILE....

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `pyctcdecode.decoder`

Occurrences: 2

Context: ...audio   if is_pyctcdecode_available():     import pyctcdecode.decoder      from transformers import Wav2Vec2ProcessorWi...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `pytest`

Occurrences: 1

Context: ...umpy as np from datasets import load_dataset from pytest import mark  from transformers import Wav2Vec2Con...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...ecode_available,     is_torchaudio_available,     require_flash_attn,     require_pyctcdecode,     require_torch,     ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_pyctcdecode`

Occurrences: 4

Context: ...torchaudio_available,     require_flash_attn,     require_pyctcdecode,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ... require_flash_attn,     require_pyctcdecode,     require_torch,     require_torch_gpu,     require_torchaudio,  ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...,     require_pyctcdecode,     require_torch,     require_torch_gpu,     require_torchaudio,     require_torchcodec, ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_torchaudio`

Occurrences: 5

Context: ...de,     require_torch,     require_torch_gpu,     require_torchaudio,     require_torchcodec,     run_test_in_subproce...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `require_torchcodec`

Occurrences: 2

Context: ...   require_torch_gpu,     require_torchaudio,     require_torchcodec,     run_test_in_subprocess,     slow,     torch_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `resampled_audio`

Occurrences: 8

Context: ...ng=True)         sample = next(iter(ds))          resampled_audio = torchaudio.functional.resample(             tor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `return_attention_mask`

Occurrences: 11

Context: ...      "hf-internal-testing/tiny-random-wav2vec2", return_attention_mask=True         )          batch_duration_in_seconds...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `return_tensors`

Occurrences: 27

Context: ...        input_values = processor(resampled_audio, return_tensors="pt").input_values          with torch.no_grad():...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ...* hidden_size, device=torch_device), hidden_size, rounding_mode="floor"         )         features = sequence.vie...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `run_model`

Occurrences: 2

Context: ...s": "spa", "fr": "fra", "en": "eng"}          def run_model(lang):             ds = load_dataset("fixie-ai/co...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `run_test_in_subprocess`

Occurrences: 2

Context: ...  require_torchaudio,     require_torchcodec,     run_test_in_subprocess,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `safe_filepath`

Occurrences: 2

Context: ...rs()              # save safe weights             safe_filepath = os.path.join(tempdir, WAV2VEC2_ADAPTER_SAFE_FIL...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `safe_save_file`

Occurrences: 2

Context: ...ch     from safetensors.torch import save_file as safe_save_file      from transformers import (         Wav2Vec2F...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from safetensors.torch import save_file as safe_save_file      from tran...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `sampled_negative_indices`

Occurrences: 23

Context: ...ength,             min_masks=2,         )         sampled_negative_indices = _sample_negative_indices(features_shape, 10, ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `sampling_rate`

Occurrences: 19

Context: ...cessor(             input_features, padding=True, sampling_rate=processor.feature_extractor.sampling_rate, return...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...   import torch     from safetensors.torch import save_file as safe_save_file      from transformers import (...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...emporaryDirectory() as tempdir:             model.save_pretrained(tempdir)             model = Wav2Vec2ForCTC.from_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=1024,  # speech is longer         is_training=Fal...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `sequence_length`

Occurrences: 36

Context: ...ask_indices(self):         batch_size = 4         sequence_length = 60         mask_prob = 0.5         mask_length ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = Wav2Vec2ModelT...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `set_start_method`

Occurrences: 1

Context: ...ng if different than fork         multiprocessing.set_start_method("spawn", force=True)         with CaptureLogger(p...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `set_target_lang`

Occurrences: 1

Context: ...er(wav2vec2_lang)             processor.tokenizer.set_target_lang(wav2vec2_lang)              resampled_audio = tor...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `speech_samples`

Occurrences: 2

Context: ...    # automatic decoding with librispeech         speech_samples = ds.sort("id").filter(             lambda x: x["...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `sum_loss`

Occurrences: 2

Context: ...  model.config.ctc_loss_reduction = "sum"         sum_loss = model(input_values, attention_mask=attention_ma...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `superb_dummy`

Occurrences: 1

Context: ... num_samples):         ds = load_dataset("anton-l/superb_dummy", task, split="test")          return ds[:num_sam...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `target_func`

Occurrences: 1

Context: ...):         run_test_in_subprocess(test_case=self, target_func=_test_wav2vec2_with_lm_invalid_pool, inputs=None)...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...f-internal-testing/tiny-random-wav2vec2-adapter", target_lang="it")          logits = get_logits(model, input_f...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         sc...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `tdnn_dim`

Occurrences: 5

Context: ...apter_layers=1,         adapter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdn...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...pter_stride=2,         tdnn_dim=(32, 32),         tdnn_kernel=(5, 3),         tdnn_dilation=(1, 2),         xve...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...2ModelIntegrationTest(unittest.TestCase):     def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...port math import multiprocessing import os import tempfile import traceback import unittest  import numpy as...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_batched_inference`

Occurrences: 1

Context: ...el_with_attn_adapter(*config_and_inputs)      def test_batched_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...rQuantizer.forward` is not stable."     )     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_case`

Occurrences: 1

Context: ...nvalid_pool(self):         run_test_in_subprocess(test_case=self, target_func=_test_wav2vec2_with_lm_invalid_...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_mask_indices`

Occurrences: 1

Context: ...ass Wav2Vec2UtilsTest(unittest.TestCase):     def test_compute_mask_indices(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_mask_indices_attn_mask_overlap`

Occurrences: 1

Context: ...tch_sum) <= mask_prob * sequence_length)      def test_compute_mask_indices_attn_mask_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_mask_indices_low_prob`

Occurrences: 1

Context: ...ence_length for _ in range(batch_size)])      def test_compute_mask_indices_low_prob(self):         # with these settings num_masked_s...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_mask_indices_overlap`

Occurrences: 1

Context: ...ensions_not_masked, int(n_trials * 0.1))      def test_compute_mask_indices_overlap(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_mask_indices_short_audio`

Occurrences: 1

Context: ...[:2, sequence_length // 2 :].sum() == 0)      def test_compute_mask_indices_short_audio(self):         batch_size = 4         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_compute_perplexity`

Occurrences: 1

Context: ...ion_mask[0].to(torch.bool).cpu()].any())      def test_compute_perplexity(self):         probs = torch.arange(100, device=t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ig_class=Wav2Vec2Config, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ubprocess,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_ctc_loss_inference`

Occurrences: 2

Context: ...ith_adapter_proj_dim(*config_and_inputs)      def test_ctc_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_ctc_train`

Occurrences: 2

Context: ..._seq_classifier_loss(*config_and_inputs)      def test_ctc_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 2

Context: ...eed forward chunking is not implemented")     def test_feed_forward_chunking(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...l has input_values instead of input_ids")     def test_forward_signature(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_ctc_fa2`

Occurrences: 1

Context: ...quire_torch_gpu     @mark.flash_attn_test     def test_inference_ctc_fa2(self):         model_fa = Wav2Vec2ForCTC.from_pre...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_ctc_fa2_batched`

Occurrences: 1

Context: ...quire_torch_gpu     @mark.flash_attn_test     def test_inference_ctc_fa2_batched(self):         model_fa = Wav2Vec2ForCTC.from_pre...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_ctc_normal`

Occurrences: 1

Context: ..."test")          return ds[:num_samples]      def test_inference_ctc_normal(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_ctc_normal_batched`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_ctc_normal_batched(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_ctc_robust_batched`

Occurrences: 1

Context: ...redicted_trans, EXPECTED_TRANSCRIPTIONS)      def test_inference_ctc_robust_batched(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_diarization`

Occurrences: 1

Context: ...2vec2_with_lm_invalid_pool, inputs=None)      def test_inference_diarization(self):         model = Wav2Vec2ForAudioFrameClass...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_emotion_recognition`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_inference_emotion_recognition(self):         model = Wav2Vec2ForSequenceClassif...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_integration`

Occurrences: 1

Context: ...cpu", "cannot make deterministic on GPU")     def test_inference_integration(self):         model = Wav2Vec2ForPreTraining.fro...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_intent_classification`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_inference_intent_classification(self):         model = Wav2Vec2ForSequenceClassif...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_keyword_spotting`

Occurrences: 1

Context: ...uts.loss.item() - expected_loss) < 1e-3)      def test_inference_keyword_spotting(self):         model = Wav2Vec2ForSequenceClassif...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_mms_1b_all`

Occurrences: 1

Context: ...m(), 17.7963, 2)      @require_torchaudio     def test_inference_mms_1b_all(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_pretrained`

Occurrences: 1

Context: ...cosine_sim_masked, rtol=1e-3, atol=1e-3)      def test_inference_pretrained(self):         model = Wav2Vec2ForPreTraining.fro...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_speaker_identification`

Occurrences: 1

Context: ...d_logits_location, rtol=1e-2, atol=1e-2)      def test_inference_speaker_identification(self):         model = Wav2Vec2ForSequenceClassif...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inference_speaker_verification`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_inference_speaker_verification(self):         model = Wav2Vec2ForXVector.from_pr...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...skip(reason="Model has no inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_labels_out_of_vocab`

Occurrences: 2

Context: ...eck_xvector_training(*config_and_inputs)      def test_labels_out_of_vocab(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_load_and_set_attn_adapter`

Occurrences: 1

Context: ...eed_forward_chunking(self):         pass      def test_load_and_set_attn_adapter(self):         processor = Wav2Vec2Processor.from...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_load_attn_adapter`

Occurrences: 1

Context: ...(logits, logits_2, rtol=1e-3, atol=1e-3)      def test_load_attn_adapter(self):         processor = Wav2Vec2Processor.from...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_load_target_lang_with_mismatched_size`

Occurrences: 1

Context: ...with mismatched vocab sizes can be loaded     def test_load_target_lang_with_mismatched_size(self):         processor = Wav2Vec2Processor.from...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_loss_pretraining`

Occurrences: 1

Context: ...cpu", "cannot make deterministic on GPU")     def test_loss_pretraining(self):         model = Wav2Vec2ForPreTraining.fro...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_mask_feature_prob_ctc`

Occurrences: 2

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_mask_feature_prob_ctc(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_mask_time_feature_prob_ctc_single_batch`

Occurrences: 1

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_feature_prob_ctc_single_batch(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_mask_time_prob_ctc`

Occurrences: 2

Context: ...assertEqual(logits.shape, (4, 1498, 32))      def test_mask_time_prob_ctc(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_for_pretraining`

Occurrences: 1

Context: ...  module.masked_spec_embed.data.fill_(3)      def test_model_for_pretraining(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...d_chunking(self):         pass      @slow     def test_model_from_pretrained(self):         model = Wav2Vec2Model.from_pretrai...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 2

Context: ...skip(reason="Model has no inputs_embeds")     def test_model_get_set_embeddings(self):         pass      def test_retain_grad_hid...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_with_adapter`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_adapter(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_with_adapter_for_ctc`

Occurrences: 1

Context: ...k_model_with_adapter(*config_and_inputs)      def test_model_with_adapter_for_ctc(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_with_adapter_proj_dim`

Occurrences: 2

Context: ...with_adapter_for_ctc(*config_and_inputs)      def test_model_with_adapter_proj_dim(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_model_with_attn_adapter`

Occurrences: 1

Context: ...ith_adapter_proj_dim(*config_and_inputs)      def test_model_with_attn_adapter(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_modeling_common`

Occurrences: 3

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_phoneme_recognition`

Occurrences: 1

Context: ..., expected_logits, rtol=1e-2, atol=1e-2)      def test_phoneme_recognition(self):         model = Wav2Vec2ForCTC.from_pretra...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...skip(reason="Model has no tokens embeds")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...l_get_set_embeddings(self):         pass      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_sample_negatives`

Occurrences: 1

Context: ...rtTrue(abs(ppl.item() - 58.6757) < 1e-3)      def test_sample_negatives(self):         batch_size = 2         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_sample_negatives_with_mask`

Occurrences: 1

Context: ...atives, batch_size, sequence_length, 1))      def test_sample_negatives_with_mask(self):         batch_size = 2         sequence_le...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_seq_classifier_loss_inference`

Occurrences: 2

Context: ...ester.check_ctc_loss(*config_and_inputs)      def test_seq_classifier_loss_inference(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_seq_classifier_train`

Occurrences: 2

Context: ...r.check_ctc_training(*config_and_inputs)      def test_seq_classifier_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_wav2vec2_with_lm`

Occurrences: 1

Context: ...quire_pyctcdecode     @require_torchaudio     def test_wav2vec2_with_lm(self):         ds = load_dataset("fixie-ai/common...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_wav2vec2_with_lm_invalid_pool`

Occurrences: 1

Context: ...quire_pyctcdecode     @require_torchaudio     def test_wav2vec2_with_lm_invalid_pool(self):         run_test_in_subprocess(test_case=s...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_wav2vec2_with_lm_pool`

Occurrences: 1

Context: ...quire_pyctcdecode     @require_torchaudio     def test_wav2vec2_with_lm_pool(self):         ds = load_dataset("fixie-ai/common...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `test_xvector_train`

Occurrences: 2

Context: ..._classifier_training(*config_and_inputs)      def test_xvector_train(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...2Vec2Config, is_torch_available from transformers.testing_utils import (     CaptureLogger,     cleanup,     is_f...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `torch`

Occurrences: 125

Context: ...TesterMixin   if is_torch_available():     import torch     from safetensors.torch import save_file as sa...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `torch_device`

Occurrences: 128

Context: ...hcodec,     run_test_in_subprocess,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `torchaudio`

Occurrences: 5

Context: ...     )   if is_torchaudio_available():     import torchaudio   if is_pyctcdecode_available():     import pyctc...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `traceback`

Occurrences: 2

Context: ... multiprocessing import os import tempfile import traceback import unittest  import numpy as np from datasets...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...import load_dataset from pytest import mark  from transformers import Wav2Vec2Config, is_torch_available from tr...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2`

Occurrences: 1

Context: ...2Model,         Wav2Vec2Processor,     )     from transformers.models.wav2vec2.modeling_wav2vec2 import (         WAV2VEC2_ADAPTER_PT_FILE,       ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `transformers.models.wav2vec2_with_lm`

Occurrences: 1

Context: ...nsformers import Wav2Vec2ProcessorWithLM     from transformers.models.wav2vec2_with_lm import processing_wav2vec2_with_lm   def _test_wa...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import Wav2Vec2Config, is_torch_available from transformers.testing_utils import (     CaptureLogger,     cleanup,     is_f...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `unittest`

Occurrences: 21

Context: ...import os import tempfile import traceback import unittest  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `unmasked_loss`

Occurrences: 3

Context: ...ttention_mask, labels=labels).loss.item()         unmasked_loss = model(input_values, labels=labels).loss.item() ...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `use_safetensors`

Occurrences: 7

Context: ...pter("eng")             model.load_adapter("eng", use_safetensors=True)              with self.assertRaises(OSError...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...ime_prob=0.5,         mask_time_length=2,         vocab_size=32,         do_stable_layer_norm=False,         n...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `weight_g`

Occurrences: 6

Context: ...odule.weight.fill_(3)         if hasattr(module, "weight_g") and module.weight_g is not None:             mo...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `weight_v`

Occurrences: 6

Context: ...eight_g.data.fill_(3)         if hasattr(module, "weight_v") and module.weight_v is not None:             mo...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

### `xvector_output_dim`

Occurrences: 5

Context: ...nel=(5, 3),         tdnn_dilation=(1, 2),         xvector_output_dim=32,         scope=None,     ):         self.paren...

[View in documentation](test_modeling_wav2vec2.py_docs.md)

