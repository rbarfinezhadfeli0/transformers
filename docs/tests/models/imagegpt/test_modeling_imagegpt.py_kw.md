# Keywords: test_modeling_imagegpt.py

**File**: `tests/models/imagegpt/test_modeling_imagegpt.py`
**Keywords extracted**: 131

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...n_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `Image`

Occurrences: 2

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import ImageGPTImageProces...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ImageGPTConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import ImageGPTConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ImageGPTImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ImageGPTImageProcessor   class ImageGPTModelTester:     def __init__(   ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ImageGPTModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class ImageGPTModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ImageGPTModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ImageGPTModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ImageGPTModelTester`

Occurrences: 2

Context: ...ransformers import ImageGPTImageProcessor   class ImageGPTModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (ImageGPTForC...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ageProcessor   class ImageGPTModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `_check_scores`

Occurrences: 2

Context: ...       return inputs_dict      # we overwrite the _check_scores method of GenerationTesterMixin, as ImageGPTForCa...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...d in any auto mapping, we add labels here     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...      n_inner=self.intermediate_size,             activation_function=self.hidden_act,             resid_pdrop=self.hid...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (ImageGPTForCausalImageModeling, Imag...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.logits[0, :3, :3], expected_slice, rtol=1...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids, labels...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=self.attention_probs_dropout_prob,             n_...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...f __init__(         self,         parent,         batch_size=14,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...ort inspect import unittest from functools import cached_property  from transformers import ImageGPTConfig from tra...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `choice_labels`

Occurrences: 4

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()          (    ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ImageGPTConfig, n_embd=37)      def test_config(s...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = ImageGPTModelTester(self)         self.config_tester = ConfigTester(self, config_class=ImageGPTConfig,...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `create_and_check_imagegpt_for_image_classification`

Occurrences: 2

Context: ..., self.seq_length, self.vocab_size - 1))      def create_and_check_imagegpt_for_image_classification(         self, config, input_ids, input_mask, tok...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `create_and_check_imagegpt_model`

Occurrences: 2

Context: ..._embeddings = 1024         return config      def create_and_check_imagegpt_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ...result.past_key_values), config.n_layer)      def create_and_check_lm_head_model(self, config, input_ids, input_mask, token_type_i...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return ImageGPTImageProcessor.from...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_ids"]             self.assertListEqual(...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ..._size, scores, generated_length, config):         expected_shape = (batch_size, config.vocab_size - 1)         sel...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor(             [[2.3445, 2.6889, 2.7...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...nai/imagegpt-small"         model = ImageGPTModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `functools`

Occurrences: 1

Context: ...he License.   import inspect import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `generated_length`

Occurrences: 2

Context: ...s     def _check_scores(self, batch_size, scores, generated_length, config):         expected_shape = (batch_size, c...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...h_size], self.num_choices)          config = self.get_config(             gradient_checkpointing=gradient_chec...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `get_pipeline_config`

Occurrences: 1

Context: ..._attn=reorder_and_upcast_attn,         )      def get_pipeline_config(self):         config = self.get_config()        ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reo...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...openai/imagegpt-small").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...lse, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `input_mask`

Occurrences: 8

Context: ..., self.seq_length], self.vocab_size - 1)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ...ce_labels,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...ons and # limitations under the License.   import inspect import unittest from functools import cached_prop...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...generation.test_uti...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=14,         seq_length=7,         is_training=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `iter_scores`

Occurrences: 2

Context: ..., generated_length)         self.assertListEqual([iter_scores.shape for iter_scores in scores], [expected_shape...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `mc_token_ids`

Occurrences: 5

Context: ... self.seq_length], self.type_vocab_size)          mc_token_ids = None         if self.use_mc_token_ids:         ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `model_class`

Occurrences: 5

Context: ...ere     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "openai/imagegpt-small"         model = ImageGP...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ..."labels"] = torch.zeros(                     self.model_tester.batch_size, dtype=torch.long, device=torch_device...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...          vocab_size=self.vocab_size,             n_embd=self.hidden_size,             n_layer=self.num_hi...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...      n_layer=self.num_hidden_layers,             n_head=self.num_attention_heads,             n_inner=sel...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `n_inner`

Occurrences: 1

Context: ...     n_head=self.num_attention_heads,             n_inner=self.intermediate_size,             activation_fu...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...             n_embd=self.hidden_size,             n_layer=self.num_hidden_layers,             n_head=self.n...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...op=self.attention_probs_dropout_prob,             n_positions=self.max_position_embeddings,             type_vo...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...size))         self.parent.assertEqual(len(result.past_key_values), config.n_layer)      def create_and_check_lm_he...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...TModel) if is_torch_available() else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": ImageGPT...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 5

Context: ... = num_choices         self.scope = None      def prepare_config_and_inputs(         self, gradient_checkpointing=False, scal...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 6

Context: ...ing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):         input_ids = ids_tensor([self...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eGPTConfig from transformers.testing_utils import require_torch, require_vision, run_test_using_subprocess, slow,...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, run_test_using_subprocess, slow, torch_device fr...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ... activation_function=self.hidden_act,             resid_pdrop=self.hidden_dropout_prob,             attn_pdrop=...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...()         inputs = image_processor(images=image, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_imagegpt_model(self):         con...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...sting_utils import require_torch, require_vision, run_test_using_subprocess, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 6

Context: ...puts(         self, gradient_checkpointing=False, scale_attn_by_inverse_layer_idx=False, reorder_and_upcast_attn=False     ):      ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...f,         parent,         batch_size=14,         seq_length=7,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ...ize, self.num_choices], self.seq_length)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...search_generate_dict_outputs_use_cache()      def setUp(self):         self.model_tester = ImageGPTModelT...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_beam_search_generate_dict_outputs_use_cache`

Occurrences: 2

Context: ...(scores))      @run_test_using_subprocess     def test_beam_search_generate_dict_outputs_use_cache(self):         super().test_beam_search_generate_...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ... config_class=ImageGPTConfig, n_embd=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_imagegpt_causal_lm`

Occurrences: 1

Context: ...check_imagegpt_model(*config_and_inputs)      def test_imagegpt_causal_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_imagegpt_image_classification`

Occurrences: 1

Context: ..._check_lm_head_model(*config_and_inputs)      def test_imagegpt_image_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_imagegpt_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_imagegpt_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_inference_causal_lm_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_causal_lm_head(self):         model = ImageGPTForCausalImageMode...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_missing_keys = False     test_torch_exportable = True      # a...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "openai/imagegpt-smal...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_past_key_values_format`

Occurrences: 1

Context: ...t's not used enough to be worth fixing :)     def test_past_key_values_format(self):         pass   # We will verify our result...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_torch_exportable`

Occurrences: 1

Context: ...  else {}     )     test_missing_keys = False     test_torch_exportable = True      # as ImageGPTForImageClassification i...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...vailable, is_vision_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import ImageGPTConfig from transformers.testing_utils import require_torch, require_vision, run_test_us...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ...q_length)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `torch`

Occurrences: 7

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         ImageGPTF...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ... require_vision, run_test_using_subprocess, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ttest from functools import cached_property  from transformers import ImageGPTConfig from transformers.testing_u...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rty  from transformers import ImageGPTConfig from transformers.testing_utils import require_torch, require_vision, run_test_us...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...un_test_using_subprocess, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ations under the License.   import inspect import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             use_cache=True,             gradient_checkpointing=gradient...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...ng=True,         use_token_type_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_tok...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...pe_ids=True,         use_input_mask=True,         use_labels=True,         use_mc_token_ids=True,         voca...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `use_mc_token_ids`

Occurrences: 4

Context: ...input_mask=True,         use_labels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_token_type_ids=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_imagegpt.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...bels=True,         use_mc_token_ids=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_imagegpt.py_docs.md)

