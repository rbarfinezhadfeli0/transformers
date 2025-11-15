# Keywords: test_modeling_layoutlmv3.py

**File**: `tests/models/layoutlmv3/test_modeling_layoutlmv3.py`
**Keywords extracted**: 125

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `DocumentQuestionAnsweringPipeline`

Occurrences: 1

Context: ...r_name,         processor_name,     ):         # `DocumentQuestionAnsweringPipeline` is expected to work with this model, but it comb...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `Image`

Occurrences: 2

Context: ... )  if is_vision_available():     from PIL import Image      from transformers import LayoutLMv3ImageProc...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import LayoutLMv3ImageProcessor   class LayoutLMv3ModelTester:     def __init__( ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ModelIntegrationTest`

Occurrences: 1

Context: ...769.png")     return image   @require_torch class LayoutLMv3ModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LayoutLMv3ModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `LayoutLMv3ModelTester`

Occurrences: 2

Context: ...nsformers import LayoutLMv3ImageProcessor   class LayoutLMv3ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LayoutLMv3 model."""  import copy import unittest...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_mod...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...eProcessor   class LayoutLMv3ModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `_prepare_for_class`

Occurrences: 1

Context: ..._class=LayoutLMv3Config, hidden_size=37)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...estCase):     test_mismatched_shapes = False      all_model_classes = (         (             LayoutLMv3Model,       ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `apply_ocr`

Occurrences: 1

Context: ...or(self):         return LayoutLMv3ImageProcessor(apply_ocr=False) if is_vision_available() else None      @s...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ... input_ids, bbox=bbox, pixel_values=pixel_values, attention_mask=input_mask, token_type_ids=token_type_ids        ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=2,         num_channels=3,         image_size=4, ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...import copy import unittest from functools import cached_property  from transformers.models.auto import get_values ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = LayoutLMv3ModelTester(self)         self.config_tester = ConfigTester(self, config_class=LayoutLMv3Confi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `coordinate_size`

Occurrences: 5

Context: ...l_size=2,         initializer_range=0.02,         coordinate_size=6,         shape_size=6,         num_labels=3,   ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ... self.text_seq_length, self.num_labels))      def create_and_check_for_question_answering(         self, config, input_ids, bbox, pixel_val...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ..._seq_length, self.hidden_size)         )      def create_and_check_for_sequence_classification(         self, config, input_ids, bbox, pixel_val...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, bbox, pixel_val...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...nput_mask, sequence_labels, token_labels      def create_and_check_model(         self, config, input_ids, bbox, pixel_val...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `default_image_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return LayoutLMv3ImageProcessor(ap...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...the text embedding only.         # (see the line `embedding_output = torch.cat([embedding_output, visual_embeddings]...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `end_positions`

Occurrences: 2

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...),         )          # verify the logits         expected_shape = torch.Size((1, 199, 768))         self.assertEq...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[-0.0529, 0.3618, 0....

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         # `Docume...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: .../layoutlmv3-base"         model = LayoutLMv3Model.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `functools`

Occurrences: 1

Context: ...tLMv3 model."""  import copy import unittest from functools import cached_property  from transformers.models....

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `get_values`

Occurrences: 6

Context: ...ed_property  from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=36,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...osoft/layoutlmv3-base").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `image_seq_length`

Occurrences: 3

Context: ...lf.text_seq_length = text_seq_length         self.image_seq_length = (image_size // patch_size) ** 2 + 1         sel...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...    batch_size=2,         num_channels=3,         image_size=4,         patch_size=2,         text_seq_length=...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         coordinate_size=6,         shape_si...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.text_seq_leng...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...nels, self.image_size, self.image_size])          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `input_size`

Occurrences: 1

Context: ...          shape_size=self.shape_size,             input_size=self.image_size,             patch_size=self.patc...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `inputs_dict`

Occurrences: 13

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ... patch_size=2,         text_seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...l_values)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...7)      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/layoutlmv3-base"         model = Lay...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `model_tester`

Occurrences: 16

Context: ...   return True      def setUp(self):         self.model_tester = LayoutLMv3ModelTester(self)         self.config...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=36,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...lf,         parent,         batch_size=2,         num_channels=3,         image_size=4,         patch_size=2,   ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...      shape_size=6,         num_labels=3,         num_choices=4,         scope=None,         range_bbox=1000,  ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=36,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ... coordinate_size=6,         shape_size=6,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `p_mask`

Occurrences: 1

Context: ... which causes an error during post-processing as `p_mask` has         # the sequence dimension of the text...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    num_channels=3,         image_size=4,         patch_size=2,         text_seq_length=7,         is_training...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"document-question-answering": Layou...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `pixel_values`

Occurrences: 29

Context: ...0]                     bbox[i, j, 0] = t          pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ....text_seq_length + self.image_seq_length      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         # `DocumentQuestionAnsweringPipel...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `range_bbox`

Occurrences: 4

Context: ...       num_choices=4,         scope=None,         range_bbox=1000,     ):         self.parent = parent        ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     pixel_values = image_processor(images=image, return_tensors="pt").pixel_values.to(torch_device)          inpu...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ... (image_size // patch_size) ** 2 + 1         self.seq_length = self.text_seq_length + self.image_seq_length   ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ....text_seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...mbeddings], dim=1)`)         return True      def setUp(self):         self.model_tester = LayoutLMv3Mode...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `shape_size`

Occurrences: 5

Context: ...er_range=0.02,         coordinate_size=6,         shape_size=6,         num_labels=3,         num_choices=4,  ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `start_positions`

Occurrences: 2

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           )          return inputs_dict      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...s_vision_available() else None      @slow     def test_inference_no_head(self):         model = LayoutLMv3Model.from_pretr...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._answering(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/layoutlmv3...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `text_seq_length`

Occurrences: 14

Context: ...      image_size=4,         patch_size=2,         text_seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...cab_size)          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ...[self.batch_size, self.text_seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `torch`

Occurrences: 18

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...formers.testing_utils import require_torch, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers.models.auto import get_values from transformers.t...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...ttest from functools import cached_property  from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ils import require_torch, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         coordi...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... PyTorch LayoutLMv3 model."""  import copy import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...t_seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `visual_embeddings`

Occurrences: 1

Context: ... `embedding_output = torch.cat([embedding_output, visual_embeddings], dim=1)`)         return True      def setUp(sel...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=36,         num_hidden_la...

[View in documentation](test_modeling_layoutlmv3.py_docs.md)

