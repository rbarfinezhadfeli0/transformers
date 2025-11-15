# Keywords: test_modeling_informer.py

**File**: `tests/models/informer/test_modeling_informer.py`
**Keywords extracted**: 173

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_informer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerConfig`

Occurrences: 3

Context: ...):     import torch      from transformers import InformerConfig, InformerForPrediction, InformerModel     from tr...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerDecoder`

Occurrences: 2

Context: ...odels.informer.modeling_informer import (         InformerDecoder,         InformerEncoder,         InformerSinusoi...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerEncoder`

Occurrences: 2

Context: ...nformer import (         InformerDecoder,         InformerEncoder,         InformerSinusoidalPositionalEmbedding,  ...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerForPrediction`

Occurrences: 4

Context: ...rch      from transformers import InformerConfig, InformerForPrediction, InformerModel     from transformers.models.infor...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerModel`

Occurrences: 7

Context: ...ers import InformerConfig, InformerForPrediction, InformerModel     from transformers.models.informer.modeling_in...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerModelIntegrationTests`

Occurrences: 1

Context: ...ue)     return batch   @require_torch @slow class InformerModelIntegrationTests(unittest.TestCase):     def test_inference_no_hea...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerModelTest`

Occurrences: 1

Context: ...abs().max().item() < 1e-3)   @require_torch class InformerModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerModelTester`

Occurrences: 2

Context: ...PositionalEmbedding,     )   @require_torch class InformerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_informer.py_docs.md)

### `InformerSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...InformerDecoder,         InformerEncoder,         InformerSinusoidalPositionalEmbedding,     )   @require_torch class InformerModelTester...

[View in documentation](test_modeling_informer.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_informer.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_informer.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if is_torch_available():     ...

[View in documentation](test_modeling_informer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Informer model."""  import inspect import tempfil...

[View in documentation](test_modeling_informer.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ... outputs.last_hidden_state          with tempfile.TemporaryDirectory() as tmpdirname:             encoder = model.get_...

[View in documentation](test_modeling_informer.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (InformerModel, Informe...

[View in documentation](test_modeling_informer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...@require_torch class InformerModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_informer.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (InformerModel, InformerForPrediction) if is_to...

[View in documentation](test_modeling_informer.py_docs.md)

### `arg_names`

Occurrences: 4

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_informer.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...ice=torch_device,         )         torch.testing.assert_close(output[0, :3, :3], expected_slice, rtol=TOLERANCE...

[View in documentation](test_modeling_informer.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...    dropout=self.hidden_dropout_prob,             attention_dropout=self.attention_probs_dropout_prob,             co...

[View in documentation](test_modeling_informer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         lags_sequence=[1, 2, 3, 4, 5],      ...

[View in documentation](test_modeling_informer.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_informer.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         prediction_length=7,         context_...

[View in documentation](test_modeling_informer.py_docs.md)

### `check_encoder_decoder_model_standalone`

Occurrences: 2

Context: ...uts()         return config, inputs_dict      def check_encoder_decoder_model_standalone(self, config, inputs_dict):         model = Infor...

[View in documentation](test_modeling_informer.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_informer.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_informer.py_docs.md)

### `chunk_length`

Occurrences: 3

Context: ...th                 if hasattr(self.model_tester, "chunk_length") and self.model_tester.chunk_length > 1:        ...

[View in documentation](test_modeling_informer.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...t_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_informer.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=InformerConfig,             has_text_modality=Fal...

[View in documentation](test_modeling_informer.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = InformerModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_informer.py_docs.md)

### `context_length`

Occurrences: 18

Context: ...tch_size=13,         prediction_length=7,         context_length=14,         cardinality=19,         embedding_dim...

[View in documentation](test_modeling_informer.py_docs.md)

### `correct_outlen`

Occurrences: 6

Context: ...)             out_len = len(outputs)              correct_outlen = 7              if "last_hidden_state" in output...

[View in documentation](test_modeling_informer.py_docs.md)

### `create_network_inputs`

Occurrences: 1

Context: ...ice)          transformer_inputs, _, _, _ = model.create_network_inputs(**inputs_dict)         enc_input = transformer_in...

[View in documentation](test_modeling_informer.py_docs.md)

### `create_weight`

Occurrences: 1

Context: ...     embed_positions.weight.copy_(embed_positions.create_weight())         embed_positions = embed_positions.to(t...

[View in documentation](test_modeling_informer.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...    )              # cross attentions             cross_attentions = outputs.cross_attentions             self.asser...

[View in documentation](test_modeling_informer.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...iction_length=self.prediction_length,             d_model=self.hidden_size,             encoder_layers=self...

[View in documentation](test_modeling_informer.py_docs.md)

### `dec_input`

Occurrences: 2

Context: ...r_inputs[:, : config.context_length, ...]         dec_input = transformer_inputs[:, config.context_length :, ...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             decoder_attention_heads=self.num_attention_heads,             encoder_ffn...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_attention_mask`

Occurrences: 2

Context: ...     "future_observed_mask",                     "decoder_attention_mask",                     "encoder_outputs",         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...en)              # decoder attentions             decoder_attentions = outputs.decoder_attentions             self.ass...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...coder_ffn_dim=self.intermediate_size,             decoder_ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ..._decoder:                 hidden_states = outputs.decoder_hidden_states                  self.assertIsInstance(hidden_sta...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...ncoder_layers=self.num_hidden_layers,             decoder_layers=self.num_hidden_layers,             encoder_atten...

[View in documentation](test_modeling_informer.py_docs.md)

### `decoder_seq_length`

Occurrences: 7

Context: ...t").item(), context_length         )         self.decoder_seq_length = min(             sampling_factor * np.ceil(np.l...

[View in documentation](test_modeling_informer.py_docs.md)

### `embed_positions`

Occurrences: 9

Context: ...hidden_state).abs().max().item() < 1e-3)          embed_positions = InformerSinusoidalPositionalEmbedding(         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `embedding_dimension`

Occurrences: 5

Context: ...ontext_length=14,         cardinality=19,         embedding_dimension=5,         num_time_features=4,         is_traini...

[View in documentation](test_modeling_informer.py_docs.md)

### `enc_input`

Occurrences: 2

Context: ...odel.create_network_inputs(**inputs_dict)         enc_input = transformer_inputs[:, : config.context_length, ...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=self.num_hidden_layers,             encoder_attention_heads=self.num_attention_heads,             decoder_att...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...t, model_class))             attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             encoder_ffn_dim=self.intermediate_size,             decoder_ffn_d...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...             inputs_embeds=dec_input,             encoder_hidden_states=encoder_last_hidden_state,         )[0]          ...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...)         outputs = model(**inputs_dict)          encoder_last_hidden_state = outputs.encoder_last_hidden_state         last_...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...            d_model=self.hidden_size,             encoder_layers=self.num_hidden_layers,             decoder_layer...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...   "decoder_attention_mask",                     "encoder_outputs",                     "past_key_values",         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `encoder_seq_length`

Occurrences: 7

Context: ...prob = attention_probs_dropout_prob          self.encoder_seq_length = min(             sampling_factor * np.ceil(np.l...

[View in documentation](test_modeling_informer.py_docs.md)

### `expected_arg_names`

Occurrences: 4

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = [                 "past_values",               ...

[View in documentation](test_modeling_informer.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_informer.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_informer.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...atures"],             ).last_hidden_state         expected_shape = torch.Size((64, model.config.context_length, mo...

[View in documentation](test_modeling_informer.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [[0.4699, 0.7295, 0.8...

[View in documentation](test_modeling_informer.py_docs.md)

### `floats_tensor`

Occurrences: 7

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_informer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...tmpdirname)             encoder = InformerEncoder.from_pretrained(tmpdirname).to(torch_device)          transformer...

[View in documentation](test_modeling_informer.py_docs.md)

### `future_observed_mask`

Occurrences: 2

Context: ...es.extend(                 [                     "future_observed_mask",                     "decoder_attention_mask",  ...

[View in documentation](test_modeling_informer.py_docs.md)

### `future_time_features`

Occurrences: 10

Context: ..._length]) > 0.5          # decoder inputs         future_time_features = floats_tensor([self.batch_size, config.predicti...

[View in documentation](test_modeling_informer.py_docs.md)

### `future_values`

Occurrences: 6

Context: ...iction_length, config.num_time_features])         future_values = floats_tensor([self.batch_size, config.predicti...

[View in documentation](test_modeling_informer.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ling_factor         self.distil = distil      def get_config(self):         return InformerConfig(            ...

[View in documentation](test_modeling_informer.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             decoder = model.get_decoder()             decoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_informer.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...tory() as tmpdirname:             encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)...

[View in documentation](test_modeling_informer.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...         config_class=InformerConfig,             has_text_modality=False,             prediction_length=self.model_t...

[View in documentation](test_modeling_informer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download  from transformers import is_torch_available from...

[View in documentation](test_modeling_informer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_informer.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ime_features=4,         is_training=True,         hidden_size=16,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_informer.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_informer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_informer.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_informer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  # # Input is 'static_categorical_features' not 'input_ids'     def test_model_main_input_name(self):       ...

[View in documentation](test_modeling_informer.py_docs.md)

### `inputs_dict`

Occurrences: 25

Context: ...f.batch_size, config.prediction_length])          inputs_dict = {             "past_values": past_values,      ...

[View in documentation](test_modeling_informer.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ....]          encoder_last_hidden_state_2 = encoder(inputs_embeds=enc_input)[0]          self.parent.assertTrue((en...

[View in documentation](test_modeling_informer.py_docs.md)

### `inspect`

Occurrences: 3

Context: ... suite for the PyTorch Informer model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_informer.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_drop...

[View in documentation](test_modeling_informer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...nformerModel} if is_torch_available() else {}     is_encoder_decoder = True      test_missing_keys = False     test_in...

[View in documentation](test_modeling_informer.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ..._available from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transform...

[View in documentation](test_modeling_informer.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... import hf_hub_download  from transformers import is_torch_available from transformers.testing_utils import is_flaky, ...

[View in documentation](test_modeling_informer.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...dimension=5,         num_time_features=4,         is_training=True,         hidden_size=16,         num_hidden_...

[View in documentation](test_modeling_informer.py_docs.md)

### `lags_sequence`

Occurrences: 6

Context: ...        attention_probs_dropout_prob=0.1,         lags_sequence=[1, 2, 3, 4, 5],         sampling_factor=10,     ...

[View in documentation](test_modeling_informer.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...state = outputs.encoder_last_hidden_state         last_hidden_state = outputs.last_hidden_state          with tempfil...

[View in documentation](test_modeling_informer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...keys())[1]         self.assertEqual(InformerModel.main_input_name, observed_main_input_name)      def test_forward_...

[View in documentation](test_modeling_informer.py_docs.md)

### `manual_seed`

Occurrences: 3

Context: ...e)         batch = prepare_batch()          torch.manual_seed(0)         with torch.no_grad():             outp...

[View in documentation](test_modeling_informer.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...torch_load_is_safe()     batch = torch.load(file, map_location=torch_device, weights_only=True)     return batch...

[View in documentation](test_modeling_informer.py_docs.md)

### `mean_prediction`

Occurrences: 2

Context: ...89.2637, 7101.9209], device=torch_device)         mean_prediction = outputs.sequences.mean(dim=1)         torch.tes...

[View in documentation](test_modeling_informer.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...ing_info=True)             self.assertEqual(info["missing_keys"], set())      def test_encoder_decoder_model_sta...

[View in documentation](test_modeling_informer.py_docs.md)

### `model_class`

Occurrences: 18

Context: ...el_tester.prepare_config_and_inputs()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_informer.py_docs.md)

### `model_signature`

Occurrences: 2

Context: ...    def test_model_main_input_name(self):         model_signature = inspect.signature(getattr(InformerModel, "forwa...

[View in documentation](test_modeling_informer.py_docs.md)

### `model_tester`

Occurrences: 34

Context: ...embeds = False      def setUp(self):         self.model_tester = InformerModelTester(self)         self.config_t...

[View in documentation](test_modeling_informer.py_docs.md)

### `modeling_informer`

Occurrences: 1

Context: ...formerModel     from transformers.models.informer.modeling_informer import (         InformerDecoder,         Informe...

[View in documentation](test_modeling_informer.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...             model.eval()              with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=16,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=4,         hidden_ac...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...is_training=True,         hidden_size=16,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_parallel_samples`

Occurrences: 1

Context: ...    expected_shape = torch.Size((64, model.config.num_parallel_samples, model.config.prediction_length))         self.as...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_static_categorical_features`

Occurrences: 1

Context: ...time_features=self.num_time_features,             num_static_categorical_features=1,             num_static_real_features=1,       ...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_static_real_features`

Occurrences: 1

Context: ...   num_static_categorical_features=1,             num_static_real_features=1,             cardinality=[self.cardinality],   ...

[View in documentation](test_modeling_informer.py_docs.md)

### `num_time_features`

Occurrences: 7

Context: ...nality=19,         embedding_dimension=5,         num_time_features=4,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_informer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_informer.py_docs.md)

### `observed_main_input_name`

Occurrences: 2

Context: ... is the name of the argument after `self`         observed_main_input_name = list(model_signature.parameters.keys())[1]     ...

[View in documentation](test_modeling_informer.py_docs.md)

### `out_len`

Occurrences: 3

Context: ...ength, context_length],             )             out_len = len(outputs)              correct_outlen = 7   ...

[View in documentation](test_modeling_informer.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...     "output_hidden_states",                     "output_attentions",                     "use_cache",               ...

[View in documentation](test_modeling_informer.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_informer.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...2, info = model_class.from_pretrained(tmpdirname, output_loading_info=True)             self.assertEqual(info["missing_...

[View in documentation](test_modeling_informer.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...          "encoder_outputs",                     "past_key_values",                     "output_hidden_states",    ...

[View in documentation](test_modeling_informer.py_docs.md)

### `past_observed_mask`

Occurrences: 10

Context: ...s_tensor([self.batch_size, _past_length])         past_observed_mask = floats_tensor([self.batch_size, _past_length]) ...

[View in documentation](test_modeling_informer.py_docs.md)

### `past_time_features`

Occurrences: 10

Context: ...es = floats_tensor([self.batch_size, 1])          past_time_features = floats_tensor([self.batch_size, _past_length, c...

[View in documentation](test_modeling_informer.py_docs.md)

### `past_values`

Occurrences: 10

Context: ... _past_length, config.num_time_features])         past_values = floats_tensor([self.batch_size, _past_length]) ...

[View in documentation](test_modeling_informer.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...orPrediction) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": InformerModel} if is_tor...

[View in documentation](test_modeling_informer.py_docs.md)

### `prediction_length`

Occurrences: 17

Context: ...f,         parent,         batch_size=13,         prediction_length=7,         context_length=14,         cardinality...

[View in documentation](test_modeling_informer.py_docs.md)

### `prepare_batch`

Occurrences: 4

Context: ...odel_get_set_embeddings(self):         pass   def prepare_batch(filename="train-batch.pt"):     file = hf_hub_dow...

[View in documentation](test_modeling_informer.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...es,         }         return inputs_dict      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_informer.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...nfig)         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_informer.py_docs.md)

### `prepare_informer_inputs_dict`

Occurrences: 2

Context: ...           distil=self.distil,         )      def prepare_informer_inputs_dict(self, config):         _past_length = config.cont...

[View in documentation](test_modeling_informer.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ame="train-batch.pt"):     file = hf_hub_download(repo_id="hf-internal-testing/tourism-monthly-batch", file...

[View in documentation](test_modeling_informer.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...esting/tourism-monthly-batch", filename=filename, repo_type="dataset")     check_torch_load_is_safe()     bat...

[View in documentation](test_modeling_informer.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ... from transformers.testing_utils import is_flaky, require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_informer.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...                "use_cache",                     "return_dict",                 ]                 if "future_ob...

[View in documentation](test_modeling_informer.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_save_load_strict(self):         c...

[View in documentation](test_modeling_informer.py_docs.md)

### `sampling_factor`

Occurrences: 7

Context: ...1,         lags_sequence=[1, 2, 3, 4, 5],         sampling_factor=10,         distil=False,     ):         self.par...

[View in documentation](test_modeling_informer.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...encoder = model.get_encoder()             encoder.save_pretrained(tmpdirname)             encoder = InformerEncoder...

[View in documentation](test_modeling_informer.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...f.assertEqual(out_len + 2, len(outputs))          self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_informer.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...den_states), expected_num_layers)                 seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_informer.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...el_tester, "encoder_seq_length"):                 seq_length = self.model_tester.context_length               ...

[View in documentation](test_modeling_informer.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...s = False     test_inputs_embeds = False      def setUp(self):         self.model_tester = InformerModelT...

[View in documentation](test_modeling_informer.py_docs.md)

### `static_categorical_features`

Occurrences: 11

Context: ...ntext_length + max(config.lags_sequence)          static_categorical_features = ids_tensor([self.batch_size, 1], config.cardina...

[View in documentation](test_modeling_informer.py_docs.md)

### `static_real_features`

Occurrences: 4

Context: ...lf.batch_size, 1], config.cardinality[0])         static_real_features = floats_tensor([self.batch_size, 1])          pa...

[View in documentation](test_modeling_informer.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...PyTorch Informer model."""  import inspect import tempfile import unittest  import numpy as np from huggingf...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...xpected_arg_names)], expected_arg_names)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...cts U keys while calculating attentions")     def test_batching_equivalence(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...odel_tester.prediction_length,         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rs.utils import check_torch_load_is_safe  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...e(self):         pass      @unittest.skip     def test_determinism(self):         pass      @unittest.skip(reason="r...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_encoder_decoder_model_standalone`

Occurrences: 1

Context: ...assertEqual(info["missing_keys"], set())      def test_encoder_decoder_model_standalone(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...in_input_name, observed_main_input_name)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...der_model_standalone(*config_and_inputs)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_inference_head`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_inference_head(self):         model = InformerForPrediction.from...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...ModelIntegrationTests(unittest.TestCase):     def test_inference_no_head(self):         model = InformerModel.from_pretrai...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...decoder = True      test_missing_keys = False     test_inputs_embeds = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...able() else {}     is_encoder_decoder = True      test_missing_keys = False     test_inputs_embeds = False      def s...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...n="Model does not have input embeddings")     def test_model_get_set_embeddings(self):         pass   def prepare_batch(filename=...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_model_main_input_name`

Occurrences: 1

Context: ...tic_categorical_features' not 'input_ids'     def test_model_main_input_name(self):         model_signature = inspect.signatur...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...s(self):         pass      @unittest.skip     def test_model_outputs_equivalence(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   TOLERANCE = 1e-4  if...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...nformer does not have tokens embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...ntext_length],         )      @is_flaky()     def test_retain_grad_hidden_states_attentions(self):         super().test_retain_grad_hidden_st...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_save_load_strict`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_save_load_strict(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_seq_to_seq_generation`

Occurrences: 1

Context: ...d_slice, rtol=TOLERANCE, atol=TOLERANCE)      def test_seq_to_seq_generation(self):         model = InformerForPrediction.from...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_informer.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      # # Input is 'static_cat...

[View in documentation](test_modeling_informer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_informer.py_docs.md)

### `torch`

Occurrences: 23

Context: ...RANCE = 1e-4  if is_torch_available():     import torch      from transformers import InformerConfig, Inf...

[View in documentation](test_modeling_informer.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...sting_utils import is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_i...

[View in documentation](test_modeling_informer.py_docs.md)

### `transformer_inputs`

Occurrences: 3

Context: ..._pretrained(tmpdirname).to(torch_device)          transformer_inputs, _, _, _ = model.create_network_inputs(**inputs_d...

[View in documentation](test_modeling_informer.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...from huggingface_hub import hf_hub_download  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_informer.py_docs.md)

### `transformers.models.informer.modeling_informer`

Occurrences: 1

Context: ...ig, InformerForPrediction, InformerModel     from transformers.models.informer.modeling_informer import (         InformerDecoder,         Informe...

[View in documentation](test_modeling_informer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import is_flaky, require_torch, slow, torch_devic...

[View in documentation](test_modeling_informer.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... is_flaky, require_torch, slow, torch_device from transformers.utils import check_torch_load_is_safe  from ...test_con...

[View in documentation](test_modeling_informer.py_docs.md)

### `unittest`

Occurrences: 11

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_informer.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...        "output_attentions",                     "use_cache",                     "return_dict",             ...

[View in documentation](test_modeling_informer.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...tch = torch.load(file, map_location=torch_device, weights_only=True)     return batch   @require_torch @slow cla...

[View in documentation](test_modeling_informer.py_docs.md)

