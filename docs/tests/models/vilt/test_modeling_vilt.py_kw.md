# Keywords: test_modeling_vilt.py

**File**: `tests/models/vilt/test_modeling_vilt.py`
**Keywords extracted**: 153

---

## Keyword Index

### `ConfigTester`

Occurrences: 3

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_vilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vilt.py_docs.md)

### `Image`

Occurrences: 2

Context: ...n_available():     import PIL     from PIL import Image      from transformers import ViltProcessor   cla...

[View in documentation](test_modeling_vilt.py_docs.md)

### `MODEL_MAPPING_NAMES`

Occurrences: 3

Context: ...rom transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES  if is_vision_available():     import PIL     fro...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_vilt.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ViLT model."""  import unittest from functools im...

[View in documentation](test_modeling_vilt.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltConfig`

Occurrences: 4

Context: ...ackaging import version  from transformers import ViltConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltForImageAndTextRetrieval`

Occurrences: 6

Context: ...ort torch      from transformers import (         ViltForImageAndTextRetrieval,         ViltForImagesAndTextClassification,     ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltForImagesAndTextClassification`

Occurrences: 14

Context: ...t (         ViltForImageAndTextRetrieval,         ViltForImagesAndTextClassification,         ViltForMaskedLM,         ViltForQuestion...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltForImagesAndTextClassificationModelTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class ViltForImagesAndTextClassificationModelTest(ViltModelTest, unittest.TestCase):     all_model_...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltForQuestionAnswering`

Occurrences: 6

Context: ...tClassification,         ViltForMaskedLM,         ViltForQuestionAnswering,         ViltForTokenClassification,         Vilt...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltForTokenClassification`

Occurrences: 4

Context: ...skedLM,         ViltForQuestionAnswering,         ViltForTokenClassification,         ViltModel,     )     from transformers.m...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltModel`

Occurrences: 5

Context: ...ring,         ViltForTokenClassification,         ViltModel,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltModelIntegrationTest`

Occurrences: 1

Context: ...turn image   @require_torch @require_vision class ViltModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltModelTest`

Occurrences: 2

Context: ...ge_size, self.image_size])   @require_torch class ViltModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltModelTester`

Occurrences: 3

Context: ...   from transformers import ViltProcessor   class ViltModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ViltProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import ViltProcessor   class ViltModelTester:     def __init__(       ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rt ViltProcessor   class ViltModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_vilt.py_docs.md)

### `_prepare_for_class`

Occurrences: 9

Context: ...tClassification require special treatment     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_vilt.py_docs.md)

### `add_multiple_images`

Occurrences: 5

Context: ...None,         modality_type_vocab_size=2,         add_multiple_images=False,         num_images=-1,     ):         self...

[View in documentation](test_modeling_vilt.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             ViltModel,             ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...-12.5174]).to(torch_device)         torch.testing.assert_close(outputs.logits[0, 0, :3], expected_slice, rtol=1e...

[View in documentation](test_modeling_vilt.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids, pixel_...

[View in documentation](test_modeling_vilt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         image_size=30, ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from datasets import load_dataset from packaging...

[View in documentation](test_modeling_vilt.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_vilt.py_docs.md)

### `config_and_inputs`

Occurrences: 6

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=ViltConfig, hidden_size=37)      def test_config(...

[View in documentation](test_modeling_vilt.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...model_tester = ViltModelTester(self)         self.config_tester = ConfigTester(self, config_class=ViltConfig, hid...

[View in documentation](test_modeling_vilt.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ted_seq_len, self.hidden_size)         )      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_vilt.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...   num_images=self.num_images,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_vilt.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ttest from functools import cached_property  from datasets import load_dataset from packaging import version...

[View in documentation](test_modeling_vilt.py_docs.md)

### `default_processor`

Occurrences: 4

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return ViltProcessor.from_pretrain...

[View in documentation](test_modeling_vilt.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_vilt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_vilt.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `expected_num_layers`

Occurrences: 3

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_vilt.py_docs.md)

### `expected_seq_len`

Occurrences: 4

Context: ... image patches + 1 for the CLS token         self.expected_seq_len = self.seq_length + (self.image_size // self.patc...

[View in documentation](test_modeling_vilt.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...el(**inputs)          # verify the logits         expected_shape = torch.Size([1, 11, 30522])         self.assertE...

[View in documentation](test_modeling_vilt.py_docs.md)

### `expected_slice`

Occurrences: 7

Context: ...al(outputs.logits.shape, expected_shape)          expected_slice = torch.tensor([-12.5061, -12.5123, -12.5174]).to...

[View in documentation](test_modeling_vilt.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_vilt.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..."dandelin/vilt-b32-mlm"         model = ViltModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `functools`

Occurrences: 1

Context: ... the PyTorch ViLT model."""  import unittest from functools import cached_property  from datasets import load...

[View in documentation](test_modeling_vilt.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return (config, input_ids, token_type_...

[View in documentation](test_modeling_vilt.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_vilt.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_vilt.py_docs.md)

### `ids_tensor`

Occurrences: 4

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_vilt.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...     batch_size=13,         seq_length=7,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_vilt.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ...nels, self.image_size, self.image_size])          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `inputs_dict`

Occurrences: 31

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_vilt.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_vilt.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions              if model_cla...

[View in documentation](test_modeling_vilt.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...ort version  from transformers import ViltConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_vilt.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_vilt.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers import ViltConfig, is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_vilt.py_docs.md)

### `labels_example`

Occurrences: 2

Context: ...fig.num_labels).to(torch_device)          for i, (labels_example, scores_example) in enumerate(zip(vqa_labels, vqa...

[View in documentation](test_modeling_vilt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, self.expected_seq_len, s...

[View in documentation](test_modeling_vilt.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ools import cached_property  from datasets import load_dataset from packaging import version  from transformers ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_vilt.py_docs.md)

### `modality_type_vocab_size`

Occurrences: 7

Context: ...        num_labels=3,         scope=None,         modality_type_vocab_size=2,         add_multiple_images=False,         num...

[View in documentation](test_modeling_vilt.py_docs.md)

### `model_class`

Occurrences: 40

Context: ...ent     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_vilt.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "dandelin/vilt-b32-mlm"         model = ViltMod...

[View in documentation](test_modeling_vilt.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      model_split_percents = [0.5, 0.8, 0.9]      # ViltForMaskedLM, ViltFor...

[View in documentation](test_modeling_vilt.py_docs.md)

### `model_tester`

Occurrences: 40

Context: ..."labels"] = torch.zeros(                     self.model_tester.batch_size, self.model_tester.num_labels, device=...

[View in documentation](test_modeling_vilt.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...iltModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES  if is_vision_availabl...

[View in documentation](test_modeling_vilt.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_vilt.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_vilt.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_vilt.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_vilt.py_docs.md)

### `num_images`

Occurrences: 15

Context: ...ize=2,         add_multiple_images=False,         num_images=-1,     ):         self.parent = parent         s...

[View in documentation](test_modeling_vilt.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,         modality_type_voca...

[View in documentation](test_modeling_vilt.py_docs.md)

### `out_len`

Occurrences: 2

Context: ... seq_len, seq_len],                 )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_vilt.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `packaging`

Occurrences: 1

Context: ..._property  from datasets import load_dataset from packaging import version  from transformers import ViltConf...

[View in documentation](test_modeling_vilt.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...     seq_length=7,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_vilt.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"image-feature-extraction": ViltMode...

[View in documentation](test_modeling_vilt.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...         if self.add_multiple_images:             pixel_values = floats_tensor([self.batch_size, 2, self.num_cha...

[View in documentation](test_modeling_vilt.py_docs.md)

### `predicted_id`

Occurrences: 2

Context: ...ify masked token prediction equals "cats"         predicted_id = outputs.logits[0, 4, :].argmax(-1).item()      ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ....image_size // self.patch_size) ** 2 + 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_vilt.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...size, self.seq_length, self.num_labels))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_vilt.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_vilt.py_docs.md)

### `prepare_pixel_values`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def prepare_pixel_values(self):         return floats_tensor([self.batch_s...

[View in documentation](test_modeling_vilt.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_vilt.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ..._available from transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test...

[View in documentation](test_modeling_vilt.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_vilt.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ...rticular image index             hidden_states[0].retain_grad()             attentions[0].retain_grad()        ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          if model_class.__name__ == "ViltFo...

[View in documentation](test_modeling_vilt.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...config_and_inputs_for_common()             config.return_dict = True              if model_class.__name__ == "V...

[View in documentation](test_modeling_vilt.py_docs.md)

### `return_labels`

Occurrences: 6

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_vilt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... [MASK]."         inputs = processor(image, text, return_tensors="pt").to(torch_device)          # forward pass   ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_vilt.py_docs.md)

### `scores_example`

Occurrences: 2

Context: ...to(torch_device)          for i, (labels_example, scores_example) in enumerate(zip(vqa_labels, vqa_scores)):      ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `self_attentions`

Occurrences: 6

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_vilt.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ...mmon()         config.return_dict = True          seq_len = getattr(self.model_tester, "expected_seq_len", ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...f,         parent,         batch_size=13,         seq_length=7,         image_size=30,         patch_size=2,  ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = ViltModelTeste...

[View in documentation](test_modeling_vilt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...extRetrieval"]                 or not model_class.supports_gradient_checkpointing             ):                 continue          ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ds_matches_input_ids(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...in not deterministic hidden states"     )     def test_batching_equivalence(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...config_class=ViltConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...orch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...                   hidden states"""     )     def test_determinism(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_for_token_classification`

Occurrences: 2

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ds, seq_len, seq_len],                 )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_masked_lm(self):         model = ViltForMaskedLM.from_pretr...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_inference_natural_language_visual_reasoning`

Occurrences: 1

Context: ...f.assertTrue(outputs.loss > 0)      @slow     def test_inference_natural_language_visual_reasoning(self):         model = ViltForImagesAndTextClassi...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_inference_visual_question_answering`

Occurrences: 1

Context: ...code([predicted_id]) == "cats"      @slow     def test_inference_visual_question_answering(self):         model = ViltForQuestionAnswering.f...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ... test equivalence on logit level"""     )     def test_inputs_embeds_matches_input_ids(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_model`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...sertIsNotNone(attentions.grad)      @slow     def test_model_from_pretrained(self):         model_name = "dandelin/vilt-b32-ml...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...                   hidden states"""     )     def test_model_outputs_equivalence(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...                   hidden states"""     )     def test_save_load(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vilt.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_vilt.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...ab_size)          if self.use_labels:             token_labels = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `token_type_ids`

Occurrences: 16

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         ViltForIm...

[View in documentation](test_modeling_vilt.py_docs.md)

### `torch_device`

Occurrences: 25

Context: ...utils import require_torch, require_vision, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_vilt.py_docs.md)

### `transformers`

Occurrences: 7

Context: ... load_dataset from packaging import version  from transformers import ViltConfig, is_torch_available, is_vision_...

[View in documentation](test_modeling_vilt.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...Classification,         ViltModel,     )     from transformers.models.auto.modeling_auto import MODEL_MAPPING_NAMES  if is_vision_availabl...

[View in documentation](test_modeling_vilt.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vilt.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_vilt.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_vilt.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...ting suite for the PyTorch ViLT model."""  import unittest from functools import cached_property  from datas...

[View in documentation](test_modeling_vilt.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_vilt.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_vilt.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_vilt.py_docs.md)

### `version`

Occurrences: 3

Context: ...atasets import load_dataset from packaging import version  from transformers import ViltConfig, is_torch_av...

[View in documentation](test_modeling_vilt.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_vilt.py_docs.md)

### `vqa_labels`

Occurrences: 2

Context: ...=1e-4, atol=1e-4)          # compute loss         vqa_labels = [[2, 3, 155, 800]]         vqa_scores = [[1.0, ...

[View in documentation](test_modeling_vilt.py_docs.md)

### `vqa_scores`

Occurrences: 2

Context: ...s         vqa_labels = [[2, 3, 155, 800]]         vqa_scores = [[1.0, 0.3, 0.3, 0.3]]         labels = torch.z...

[View in documentation](test_modeling_vilt.py_docs.md)

