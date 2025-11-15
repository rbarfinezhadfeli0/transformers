# Keywords: test_modeling_markuplm.py

**File**: `tests/models/markuplm/test_modeling_markuplm.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `MarkupLMConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import MarkupLMConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `MarkupLMFeatureExtractor`

Occurrences: 2

Context: ... TODO check dependencies from transformers import MarkupLMFeatureExtractor, MarkupLMProcessor, MarkupLMTokenizer   class Mar...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `MarkupLMModelIntegrationTest`

Occurrences: 1

Context: ...""      return html_string   @require_torch class MarkupLMModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `MarkupLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class MarkupLMModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `MarkupLMModelTester`

Occurrences: 3

Context: ...tor, MarkupLMProcessor, MarkupLMTokenizer   class MarkupLMModelTester:     """You can also import this e.g from .test_m...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...or_name,         processor_name,     ):         # ValueError: Nodes must be of type `list[str]` (single pretok...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...g_markuplm import MarkupLMModelTester"""      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             MarkupLMModel,         ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...        ).to(torch_device)          torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...ig.subs_pad_id)         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... License.   import unittest from functools import cached_property  from transformers import MarkupLMConfig, is_torc...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = MarkupLMModelTester(self)         self.config_tester = ConfigTester(self, config_class=MarkupLMConfig,...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `create_and_check_for_question_answering`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_sequence_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self,         config,         input_ids,...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...     max_depth=self.max_depth,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `default_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         # TODO use from_pretrained here   ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))      d...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...     start_positions=sequence_labels,             end_positions=sequence_labels,         )         self.parent.as...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...          # verify the last hidden states         expected_shape = torch.Size([1, 14, 768])         self.assertEqu...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[0.0675, -0.0052, 0....

[View in documentation](test_modeling_markuplm.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...:         # TODO use from_pretrained here         feature_extractor = MarkupLMFeatureExtractor()         tokenizer = ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         # ValueEr...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...  def default_processor(self):         # TODO use from_pretrained here         feature_extractor = MarkupLMFeatureE...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `functools`

Occurrences: 1

Context: ...tations under the License.   import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..._length], self.num_labels)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `html_string`

Occurrences: 2

Context: ...nfig_and_inputs)   def prepare_html_string():     html_string = """     <!DOCTYPE html>     <html>     <head>  ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,  ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...max_xpath_subs_unit_embeddings         )          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ken_labels,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...}     )      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...roperty  from transformers import MarkupLMConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `max_depth`

Occurrences: 7

Context: ...     tag_pad_id=2,         subs_pad_id=2,         max_depth=10,     ):         self.parent = parent         s...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `max_xpath_subs_unit_embeddings`

Occurrences: 6

Context: ...        max_xpath_tag_unit_embeddings=20,         max_xpath_subs_unit_embeddings=30,         tag_pad_id=2,         subs_pad_id=2, ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `max_xpath_tag_unit_embeddings`

Occurrences: 6

Context: ...        num_labels=3,         scope=None,         max_xpath_tag_unit_embeddings=20,         max_xpath_subs_unit_embeddings=30,   ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `model_tester`

Occurrences: 9

Context: ...   return True      def setUp(self):         self.model_tester = MarkupLMModelTester(self)         self.config_t...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...evice)          # forward pass         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         scope=None,         max_xpath_tag_unit...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... is_torch_available()         else None     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...ad_id         self.max_depth = max_depth      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ape, (self.batch_size, self.seq_length))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `prepare_html_string`

Occurrences: 2

Context: ..._for_question_answering(*config_and_inputs)   def prepare_html_string():     html_string = """     <!DOCTYPE html>     ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         # ValueError: Nodes must be of ty...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        inputs = processor(prepare_html_string(), return_tensors="pt")         inputs = inputs.to(torch_device)   ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...tokenized examples).         return True      def setUp(self):         self.model_tester = MarkupLMModelT...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...       token_type_ids=token_type_ids,             start_positions=sequence_labels,             end_positions=sequen...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `subs_pad_id`

Occurrences: 6

Context: ...unit_embeddings=30,         tag_pad_id=2,         subs_pad_id=2,         max_depth=10,     ):         self.pare...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `tag_pad_id`

Occurrences: 6

Context: ...       max_xpath_subs_unit_embeddings=30,         tag_pad_id=2,         subs_pad_id=2,         max_depth=10,  ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=MarkupLMConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_for_question_answering`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_forward_pass_no_head`

Occurrences: 1

Context: ...(feature_extractor, tokenizer)      @slow     def test_forward_pass_no_head(self):         model = MarkupLMModel.from_pretrai...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_modeling_markuplm`

Occurrences: 1

Context: ...Tester:     """You can also import this e.g from .test_modeling_markuplm import MarkupLMModelTester"""      def __init__( ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...kupLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_markuplm.py_docs.md)

### `this`

Occurrences: 2

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `token_labels`

Occurrences: 9

Context: ...cab_size)          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 20

Context: ...ch_size, self.seq_length], vocab_size=2)          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `torch`

Occurrences: 5

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MarkupLMF...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ttest from functools import cached_property  from transformers import MarkupLMConfig, is_torch_available from tr...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rs import MarkupLMConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_markuplm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ons and # limitations under the License.   import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 15

Context: ....max_xpath_tag_unit_embeddings         )          xpath_subs_seq = ids_tensor(             [self.batch_size, self....

[View in documentation](test_modeling_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 15

Context: ...size, self.seq_length], self.vocab_size)          xpath_tags_seq = ids_tensor(             [self.batch_size, self....

[View in documentation](test_modeling_markuplm.py_docs.md)

