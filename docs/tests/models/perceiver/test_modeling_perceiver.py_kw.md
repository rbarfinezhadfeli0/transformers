# Keywords: test_modeling_perceiver.py

**File**: `tests/models/perceiver/test_modeling_perceiver.py`
**Keywords extracted**: 228

---

## Keyword Index

### `AutoModel`

Occurrences: 1

Context: ...ittest.skip(reason="Perceiver doesn't support the AutoModel API")     def test_load_with_mismatched_shapes(se...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import PerceiverImageProce...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverBasicDecoder`

Occurrences: 2

Context: ...s, namely one in the PerceiverEncoder, and one in PerceiverBasicDecoder                 expected_num_cross_attentions = 1...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverConfig`

Occurrences: 3

Context: ...ets import load_dataset  from transformers import PerceiverConfig from transformers.testing_utils import (     IS_R...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverEncoder`

Occurrences: 2

Context: ...ect to have 2 cross-attentions, namely one in the PerceiverEncoder, and one in PerceiverBasicDecoder                ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationConvProcessing`

Occurrences: 9

Context: ...import nn      from transformers import (         PerceiverForImageClassificationConvProcessing,         PerceiverForImageClassificationFourier, ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationFourier`

Occurrences: 9

Context: ...iverForImageClassificationConvProcessing,         PerceiverForImageClassificationFourier,         PerceiverForImageClassificationLearned, ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForImageClassificationLearned`

Occurrences: 10

Context: ...  PerceiverForImageClassificationFourier,         PerceiverForImageClassificationLearned,         PerceiverForMaskedLM,         PerceiverF...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForMultimodalAutoencoding`

Occurrences: 13

Context: ...ionLearned,         PerceiverForMaskedLM,         PerceiverForMultimodalAutoencoding,         PerceiverForOpticalFlow,         Perceiv...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForOpticalFlow`

Occurrences: 10

Context: ...      PerceiverForMultimodalAutoencoding,         PerceiverForOpticalFlow,         PerceiverForSequenceClassification,     ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverForSequenceClassification`

Occurrences: 7

Context: ...ncoding,         PerceiverForOpticalFlow,         PerceiverForSequenceClassification,         PerceiverModel,         PerceiverTokeniz...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverImageProcessor`

Occurrences: 5

Context: ...om PIL import Image      from transformers import PerceiverImageProcessor   class PerceiverModelTester:     def __init__(  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverModel`

Occurrences: 6

Context: ...      PerceiverForSequenceClassification,         PerceiverModel,         PerceiverTokenizer,     )     from trans...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverModelIntegrationTest`

Occurrences: 1

Context: ...shape[-1])   @require_torch @require_vision class PerceiverModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PerceiverModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverModelTester`

Occurrences: 2

Context: ...ansformers import PerceiverImageProcessor   class PerceiverModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PerceiverTokenizer`

Occurrences: 2

Context: ...ceClassification,         PerceiverModel,         PerceiverTokenizer,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch Perceiver model."""  import copy import inspect i...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...an(out_2)] = 0                      with tempfile.TemporaryDirectory() as tmpdirname:                         model.sa...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e),             }         else:             raise ValueError(f"Model class {model_class} not supported")      ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...geProcessor   class PerceiverModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `_prepare_for_class`

Occurrences: 28

Context: ... "num_cross_attention_heads"],         )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...eck_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no_grad():           ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `after_outputs`

Occurrences: 4

Context: ...with torch.no_grad():                             after_outputs = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `all_model_classes`

Occurrences: 12

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             PerceiverModel,        ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `assert_close`

Occurrences: 6

Context: ...)             else:                 torch.testing.assert_close(hidden_states_no_chunk, hidden_states_with_chunk,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...      model.eval()         result = model(inputs, attention_mask=input_mask, labels=token_labels)         self.par...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...vocab_size=99,         hidden_act="gelu",         attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `audio_chunk_size`

Occurrences: 2

Context: ...e_size, self.image_size)) // self.nchunks         audio_chunk_size = self.num_frames * self.audio_samples_per_frame ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `audio_samples_per_frame`

Occurrences: 7

Context: ...rain_size=[20, 20],         num_frames=5,         audio_samples_per_frame=200,         samples_per_patch=20,         nchunk...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...ory() as temp_dir_name:                     model.base_model.save_pretrained(temp_dir_name)                   ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...          model = model_class(config)             base_model_prefix = model.base_model_prefix              if hasattr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         num_channels=3,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `catch_warnings`

Occurrences: 1

Context: ...rs/issues/11780                     with warnings.catch_warnings(record=True) as warning_list:                    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `check_equivalence`

Occurrences: 8

Context: ...  t[t != t] = 0             return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwar...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 1

Context: ...          torch.manual_seed(0)             config.chunk_size_feed_forward = 1             model = model_class(config)      ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...erConfig,             hidden_size=37,             common_properties=["d_model", "num_self_attention_heads", "num_cros...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `config_and_inputs`

Occurrences: 14

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ter = ConfigTester(             self,             config_class=PerceiverConfig,             hidden_size=37,     ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._tester = PerceiverModelTester(self)         self.config_tester = ConfigTester(             self,             con...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `create_and_check_for_image_classification_conv`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_image_classification_conv(         self, config, inputs, input_mask, sequen...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `create_and_check_for_image_classification_fourier`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_image_classification_fourier(         self, config, inputs, input_mask, sequen...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `create_and_check_for_image_classification_learned`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_image_classification_learned(         self, config, inputs, input_mask, sequen...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...on_embeddings = 40         return config      def create_and_check_for_masked_lm(self, config, inputs, input_mask, sequence_labels...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_sequence_classification(self, config, inputs, input_mask, sequence_labels...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `cross_attention_widening_factor`

Occurrences: 5

Context: ...        self_attention_widening_factor=4,         cross_attention_widening_factor=4,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ... self_attentions = outputs.attentions             cross_attentions = outputs.cross_attentions              # check e...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `d_latents`

Occurrences: 8

Context: ...      nchunks=20,         num_latents=10,         d_latents=20,         d_model=64,         num_blocks=1,    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `d_model`

Occurrences: 7

Context: ...    num_latents=10,         d_latents=20,         d_model=64,         num_blocks=1,         num_self_attend...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...unittest import warnings  import numpy as np from datasets import load_dataset  from transformers import Per...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `dict_inputs`

Occurrences: 16

Context: ...       def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             with torch.no...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `dict_iterable_value`

Occurrences: 4

Context: ...                        for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_object):               ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `dict_object`

Occurrences: 7

Context: ...                def recursive_check(tuple_object, dict_object):                     if isinstance(tuple_object,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `dict_output`

Occurrences: 2

Context: ..._dict=False, **additional_kwargs)                 dict_output = model(**dict_inputs, return_dict=True, **additi...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["inputs"]             self.assertListEqual(arg...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_greedy_predictions`

Occurrences: 2

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)          expected_greedy_predictions = [38, 115, 111, 121, 121, 111, 116, 109, 52]    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_num_cross_attentions`

Occurrences: 4

Context: ... and one in PerceiverBasicDecoder                 expected_num_cross_attentions = 1             else:                 # we expect...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = self.model_tester.num_blocks * self.model_teste...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_num_self_attentions`

Occurrences: 4

Context: ...f attentions depending on model class             expected_num_self_attentions = self.model_tester.num_blocks * self.model_teste...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_shape`

Occurrences: 12

Context: ...= outputs.logits          # verify logits         expected_shape = torch.Size((1, tokenizer.model_max_length, len(...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `expected_slice`

Occurrences: 10

Context: ...ssertEqual(logits.shape, expected_shape)          expected_slice = torch.tensor(             [[-10.8609, -10.7651,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `extract_image_patches`

Occurrences: 2

Context: ...malize(img):     return img / 255.0 * 2 - 1   def extract_image_patches(x, kernel, stride=1, dilation=1):     # Do TF 'SA...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `fixtures_sintel`

Occurrences: 1

Context: ...ges():     ds = load_dataset("hf-internal-testing/fixtures_sintel", split="test")     return list(ds["image"][:2]) ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `floats_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...name)                         model = model_class.from_pretrained(tmpdirname)                         model.to(torc...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...ts(self, model_class=None):         config = self.get_config()          input_mask = None         sequence_lab...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...mbeddings             self.assertIsInstance(model.get_input_embeddings(), (nn.Parameter))      def test_training(self): ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...meter             # and Perceiver doesn't support get_output_embeddings             self.assertIsInstance(model.get_input...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ...bel_trainable_num_channels=16,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=99,         hidden_act="gelu",         attention_probs_dropout_prob=0.1,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...        config_class=PerceiverConfig,             hidden_size=37,             common_properties=["d_model", "nu...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `hidden_states_no_chunk`

Occurrences: 4

Context: ...rch_device)             model.eval()              hidden_states_no_chunk = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `hidden_states_with_chunk`

Occurrences: 3

Context: ...rch_device)             model.eval()              hidden_states_with_chunk = model(**self._prepare_for_class(inputs_dict, mo...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `ids_tensor`

Occurrences: 4

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `image_chunk_size`

Occurrences: 2

Context: ...g for multimodal model (take first chunk)         image_chunk_size = np.prod((self.num_frames, self.image_size, self...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...est_inference_image_classification(self):         image_processor = PerceiverImageProcessor()         model = Perce...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...    seq_length=7,         num_channels=3,         image_size=32,         train_size=[20, 20],         num_fram...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         initializer_range=0.02,         max_position_embeddings=7,         ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...t")          # mask " missing.".         encoding.input_ids[0, 52:61] = tokenizer.mask_token_id         input...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `input_mask`

Occurrences: 30

Context: ...one):         config = self.get_config()          input_mask = None         sequence_labels = None         tok...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `inputs_dict`

Occurrences: 61

Context: ..._labels, token_labels = config_and_inputs         inputs_dict = {"inputs": inputs, "attention_mask": input_mask...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ... @unittest.skip(reason="Perceiver doesn't support inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...e PyTorch Perceiver model."""  import copy import inspect import math import tempfile import unittest impor...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...= model(inputs=inputs, attention_mask=input_mask, interpolate_pos_encoding=True)         logits = outputs.logits          # ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...       cross_attention_widening_factor=4,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...warnings  import numpy as np from datasets import load_dataset  from transformers import PerceiverConfig from tr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `loading_info`

Occurrences: 2

Context: ...trained(temp_dir_name)                     model, loading_info = model_class.from_pretrained(temp_dir_name, outp...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...ts_for_model_class(model_class)             torch.manual_seed(0)             config = copy.deepcopy(original_co...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...         encoding.input_ids[0, 52:61] = tokenizer.mask_token_id         inputs, input_mask = encoding.input_ids.t...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `masked_tokens_predictions`

Occurrences: 2

Context: ...8, 115, 111, 121, 121, 111, 116, 109, 52]         masked_tokens_predictions = logits[0, 52:61].argmax(dim=-1).tolist()       ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `math`

Occurrences: 3

Context: ...iver model."""  import copy import inspect import math import tempfile import unittest import warnings  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `max_diff`

Occurrences: 8

Context: ...t_2 = out_2[~np.isnan(out_2)]                     max_diff = np.amax(np.abs(out_1 - out_2))                 ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ing."         encoding = tokenizer(text, padding="max_length", return_tensors="pt")          # mask " missing....

[View in documentation](test_modeling_perceiver.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...prob=0.1,         initializer_range=0.02,         max_position_embeddings=7,         num_labels=3,         scope=None,     ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...             self.assertGreater(len(loading_info["missing_keys"]), 0)      def test_problem_types(self):        ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `model_class`

Occurrences: 104

Context: ...       }      def prepare_config_and_inputs(self, model_class=None):         config = self.get_config()        ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...        expected_shape = torch.Size((1, tokenizer.model_max_length, len(tokenizer)))         self.assertEqual(logits...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "deepmind/language-perceiver"         model = P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `model_tester`

Occurrences: 38

Context: ...maxDiff = None      def setUp(self):         self.model_tester = PerceiverModelTester(self)         self.config_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...okenizer,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_IMAGE_CLASSIFICATION_M...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...         problem_types = [             {"title": "multi_label_classification", "num_labels": 2, "dtype": torch.float},        ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `no_grad`

Occurrences: 15

Context: ...)             model.eval()             with torch.no_grad():                 inputs_dict = self._prepare_fo...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `normalize`

Occurrences: 3

Context: ...it="test")     return list(ds["image"][:2])   def normalize(img):     return img / 255.0 * 2 - 1   def extrac...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_blocks`

Occurrences: 7

Context: ...        d_latents=20,         d_model=64,         num_blocks=1,         num_self_attends_per_block=2,         ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...     batch_size=13,         seq_length=7,         num_channels=3,         image_size=32,         train_size=[20,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_cross_attention_heads`

Occurrences: 6

Context: ...ck=2,         num_self_attention_heads=1,         num_cross_attention_heads=1,         self_attention_widening_factor=4,     ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_frames`

Occurrences: 9

Context: ...age_size=32,         train_size=[20, 20],         num_frames=5,         audio_samples_per_frame=200,         s...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_labels`

Occurrences: 23

Context: ...=0.02,         max_position_embeddings=7,         num_labels=3,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_latents`

Occurrences: 7

Context: ...samples_per_patch=20,         nchunks=20,         num_latents=10,         d_latents=20,         d_model=64,    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_self_attends_per_block`

Occurrences: 7

Context: ...        d_model=64,         num_blocks=1,         num_self_attends_per_block=2,         num_self_attention_heads=1,         nu...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `num_self_attention_heads`

Occurrences: 8

Context: ...=1,         num_self_attends_per_block=2,         num_self_attention_heads=1,         num_cross_attention_heads=1,         s...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `numpy`

Occurrences: 9

Context: ... tempfile import unittest import warnings  import numpy as np from datasets import load_dataset  from tra...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `original_config`

Occurrences: 2

Context: ...odel_class in self.all_model_classes:             original_config, inputs_dict = self.model_tester.prepare_config_a...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...ads, seq_len, seq_len],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...nfig.return_dict = True              inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ...info = model_class.from_pretrained(temp_dir_name, output_loading_info=True)                     with self.subTest(msg=f...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `output_num_channels`

Occurrences: 1

Context: ...          num_labels=self.num_labels,             output_num_channels=32,             _label_trainable_num_channels=16,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `pad_col`

Occurrences: 4

Context: ...1) * stride + (kernel - 1) * dilation + 1 - h     pad_col = (w2 - 1) * stride + (kernel - 1) * dilation + 1...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `pad_row`

Occurrences: 4

Context: ...il(h / stride)     w2 = math.ceil(w / stride)     pad_row = (h2 - 1) * stride + (kernel - 1) * dilation + 1...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...2], dim=0)          # extract 3x3 patches         patch_size = model.config.train_size          inputs = image...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...uts = image_processor(image, return_tensors="pt").pixel_values.to(torch_device)         input_mask = None       ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...e),             "label": None,         }      def prepare_config_and_inputs(self, model_class=None):         config = self.ge...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `prepare_config_and_inputs_for_model_class`

Occurrences: 11

Context: ...mask}         return config, inputs_dict      def prepare_config_and_inputs_for_model_class(self, model_class):         config_and_inputs = s...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `prepare_optical_flow_images`

Occurrences: 2

Context: ...r functions for optical flow integration test def prepare_optical_flow_images():     ds = load_dataset("hf-internal-testing/fix...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ...s, "attention_mask": input_mask}              for problem_type in problem_types:                 with self.subTe...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `problem_types`

Occurrences: 2

Context: ...]), 0)      def test_problem_types(self):         problem_types = [             {"title": "multi_label_classifica...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `qk_channels`

Occurrences: 1

Context: ...ts,             d_model=self.d_model,             qk_channels=self.d_latents,             v_channels=self.d_lat...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `recursive_check`

Occurrences: 4

Context: ...dditional_kwargs).to_tuple()                  def recursive_check(tuple_object, dict_object):                     i...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...rs.testing_utils import (     IS_ROCM_SYSTEM,     require_torch,     require_torch_multi_gpu,     require_vision,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `require_torch_multi_gpu`

Occurrences: 2

Context: ...port (     IS_ROCM_SYSTEM,     require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...  require_torch,     require_torch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_perceiver.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ... @unittest.skip(reason="Perceiver doesn't support resize_token_embeddings")     def test_resize_tokens_embeddings(self):   ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ...ns = outputs.attentions[0]          hidden_states.retain_grad()         attentions.retain_grad()          outpu...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...s_for_model_class(model_class)             config.return_dict = True              model = model_class(config)  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `return_labels`

Occurrences: 12

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ... encoding = tokenizer(text, padding="max_length", return_tensors="pt")          # mask " missing.".         encodi...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_for_masked_lm(self):         conf...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `samples_per_patch`

Occurrences: 6

Context: ...s=5,         audio_samples_per_frame=200,         samples_per_patch=20,         nchunks=20,         num_latents=10,  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ry() as tmpdirname:                         model.save_pretrained(tmpdirname)                         model = model...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `self_attention_widening_factor`

Occurrences: 5

Context: ...s=1,         num_cross_attention_heads=1,         self_attention_widening_factor=4,         cross_attention_widening_factor=4,    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `self_attentions`

Occurrences: 8

Context: ..._for_class(inputs_dict, model_class))             self_attentions = outputs.attentions             cross_attentions...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...5)      def test_attention_outputs(self):         seq_len = getattr(self.model_tester, "num_latents", None)...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=13,         seq_length=7,         num_channels=3,         image_size=32,...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `sequence_labels`

Occurrences: 15

Context: ...f.get_config()          input_mask = None         sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...       else {}     )      maxDiff = None      def setUp(self):         self.model_tester = PerceiverModel...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `set_nan_tensor_to_zero`

Occurrences: 3

Context: ...test_model_outputs_equivalence(self):         def set_nan_tensor_to_zero(t):             t[t != t] = 0             return ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ... 2, "dtype": torch.float},             {"title": "single_label_classification", "num_labels": 1, "dtype": torch.long},         ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `subsampled_output_points`

Occurrences: 1

Context: ...MultimodalAutoencoding":             inputs_dict["subsampled_output_points"] = self.model_tester.subsampling          if ret...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `temp_dir_name`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as temp_dir_name:                     model.base_model.save_pretra...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...""  import copy import inspect import math import tempfile import unittest import warnings  import numpy as ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def test_attention_outputs(self):         seq_len = getattr(self.model_teste...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...            )         return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_correct_missing_keys`

Occurrences: 1

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def test_correct_missing_keys(self):         if not self.test_missing_keys:    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_determinism(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...   self.assertIsNotNone(attentions.grad)      def test_feed_forward_chunking(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_for_image_classification_conv`

Occurrences: 1

Context: ...assification_fourier(*config_and_inputs)      def test_for_image_classification_conv(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_for_image_classification_fourier`

Occurrences: 1

Context: ...assification_learned(*config_and_inputs)      def test_for_image_classification_fourier(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_for_image_classification_learned`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_image_classification_learned(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_forward_signature(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ..._heads, seq_len, seq_len],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_image_classification`

Occurrences: 1

Context: ...ns, masked_tokens_predictions)      @slow     def test_inference_image_classification(self):         image_processor = PerceiverImagePr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_image_classification_conv`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_image_classification_conv(self):         image_processor = PerceiverImagePr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_image_classification_fourier`

Occurrences: 1

Context: ...d_slice, rtol=atol, atol=atol)      @slow     def test_inference_image_classification_fourier(self):         image_processor = PerceiverImagePr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_interpolate_pos_encoding(self):         image_processor = PerceiverImagePr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_masked_lm(self):         tokenizer = PerceiverTokenizer.fro...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inference_optical_flow`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_optical_flow(self):         model = PerceiverForOpticalFlow.fr...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...Perceiver doesn't support inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_load_with_mismatched_shapes`

Occurrences: 1

Context: ...eiver doesn't support the AutoModel API")     def test_load_with_mismatched_shapes(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_missing_keys`

Occurrences: 2

Context: ...t_correct_missing_keys(self):         if not self.test_missing_keys:             self.skipTest(reason="test_missing_k...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...hed_shapes(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "deepmind/language-pe...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ..._classification_conv(*config_and_inputs)      def test_model_get_set_embeddings(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_model_outputs_equivalence(self):         def set_nan_tensor_to_zero(t):    ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ...rch/pytorch/issues/36035"         )     )     def test_multi_gpu_data_parallel_forward(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_problem_types`

Occurrences: 1

Context: ...er(len(loading_info["missing_keys"]), 0)      def test_problem_types(self):         problem_types = [             {"ti...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...doesn't support resize_token_embeddings")     def test_resize_embeddings_untied(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...doesn't support resize_token_embeddings")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...put_attentions": True}                 )      def test_retain_grad_hidden_states_attentions(self):         # no need to test all models as di...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...states_with_chunk, rtol=1e-3, atol=1e-3)      def test_save_load(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `test_training`

Occurrences: 1

Context: ....get_input_embeddings(), (nn.Parameter))      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...sformers import PerceiverConfig from transformers.testing_utils import (     IS_ROCM_SYSTEM,     require_torch,  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   # Help...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...ct_inputs, return_dict=True, **additional_kwargs).to_tuple()                  def recursive_check(tuple_obje...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ...ask = None         sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `torch`

Occurrences: 60

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `torch_device`

Occurrences: 43

Context: ...orch_multi_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `train_size`

Occurrences: 8

Context: ...   num_channels=3,         image_size=32,         train_size=[20, 20],         num_frames=5,         audio_sam...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...mpy as np from datasets import load_dataset  from transformers import PerceiverConfig from transformers.testing_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...Model,         PerceiverTokenizer,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_IMAGE_CLASSIFICATION_M...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...et  from transformers import PerceiverConfig from transformers.testing_utils import (     IS_ROCM_SYSTEM,     require_torch,  ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tuple_inputs`

Occurrences: 16

Context: ...   return t          def check_equivalence(model, tuple_inputs, dict_inputs, additional_kwargs={}):             ...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tuple_iterable_value`

Occurrences: 4

Context: ...ject, (list, tuple)):                         for tuple_iterable_value, dict_iterable_value in zip(tuple_object, dict_ob...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tuple_object`

Occurrences: 10

Context: ...).to_tuple()                  def recursive_check(tuple_object, dict_object):                     if isinstance(...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `tuple_output`

Occurrences: 2

Context: ...            with torch.no_grad():                 tuple_output = model(**tuple_inputs, return_dict=False, **addi...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...import inspect import math import tempfile import unittest import warnings  import numpy as np from datasets...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ening_factor=4,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_act="...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `v_channels`

Occurrences: 1

Context: ...          qk_channels=self.d_latents,             v_channels=self.d_latents,             num_blocks=self.num_b...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_act="gelu",         attention_...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `warning_list`

Occurrences: 2

Context: ...     with warnings.catch_warnings(record=True) as warning_list:                         loss = model(**inputs).l...

[View in documentation](test_modeling_perceiver.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...mport math import tempfile import unittest import warnings  import numpy as np from datasets import load_dat...

[View in documentation](test_modeling_perceiver.py_docs.md)

