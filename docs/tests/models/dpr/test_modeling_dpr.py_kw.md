# Keywords: test_modeling_dpr.py

**File**: `tests/models/dpr/test_modeling_dpr.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_dpr.py_docs.md)

### `DPRConfig`

Occurrences: 3

Context: ...empfile import unittest  from transformers import DPRConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_dpr.py_docs.md)

### `DPRContextEncoder`

Occurrences: 5

Context: ...):     import torch      from transformers import DPRContextEncoder, DPRQuestionEncoder, DPRReader, DPRReaderTokenize...

[View in documentation](test_modeling_dpr.py_docs.md)

### `DPRModelIntegrationTest`

Occurrences: 1

Context: ...elf.assertIsNotNone(model)   @require_torch class DPRModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_dpr.py_docs.md)

### `DPRModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DPRModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_dpr.py_docs.md)

### `DPRModelTester`

Occurrences: 2

Context: ...ionEncoder, DPRReader, DPRReaderTokenizer   class DPRModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_dpr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...vice)         model.eval()          with tempfile.TemporaryDirectory() as tmp_dirname:             model.save_pretrain...

[View in documentation](test_modeling_dpr.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...PRReaderTokenizer   class DPRModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_dpr.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             DPRContextEncoder,     ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...ice=torch_device,         )         torch.testing.assert_close(output[:, :10], expected_slice, rtol=1e-4, atol=1...

[View in documentation](test_modeling_dpr.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask, token_type_ids=token_type_ids)       ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_dpr.py_docs.md)

### `choice_labels`

Occurrences: 7

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_dpr.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DPRConfig, hidden_size=37)      def test_config(s...

[View in documentation](test_modeling_dpr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = DPRModelTester(self)         self.config_tester = ConfigTester(self, config_class=DPRConfig, hidd...

[View in documentation](test_modeling_dpr.py_docs.md)

### `create_and_check_context_encoder`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_context_encoder(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `create_and_check_question_encoder`

Occurrences: 2

Context: ...elf.projection_dim or self.hidden_size))      def create_and_check_question_encoder(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `create_and_check_reader`

Occurrences: 2

Context: ...elf.projection_dim or self.hidden_size))      def create_and_check_reader(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `ctx_encoder`

Occurrences: 4

Context: ...trained(self):         model_name = "facebook/dpr-ctx_encoder-single-nq-base"         model = DPRContextEncoder...

[View in documentation](test_modeling_dpr.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...nq-base")         model.to(torch_device)          encoded_inputs = tokenizer(             questions="What is love ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `end_logits`

Occurrences: 2

Context: ...q_length))         self.parent.assertEqual(result.end_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `expected_end_logits`

Occurrences: 2

Context: ...          device=torch_device,         )          expected_end_logits = torch.tensor(             [[-11.0684, -11.7041,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ... # compare the actual values for a slice.         expected_slice = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `expected_start_logits`

Occurrences: 2

Context: ... # compare the actual values for a slice.         expected_start_logits = torch.tensor(             [[-10.3005, -10.7765,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...p_dirname)             model = DPRQuestionEncoder.from_pretrained(tmp_dirname, projection_dim=512)          self.as...

[View in documentation](test_modeling_dpr.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_dpr.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_dpr.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_dpr.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_dpr.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `input_mask`

Occurrences: 10

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids}         return config,...

[View in documentation](test_modeling_dpr.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_dpr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort unittest  from transformers import DPRConfig, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_dpr.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         use_input_mask=True,         use_t...

[View in documentation](test_modeling_dpr.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_dpr.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/dpr-ctx_encoder-single-nq-base"      ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ... False  # why?      def setUp(self):         self.model_tester = DPRModelTester(self)         self.config_tester...

[View in documentation](test_modeling_dpr.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_dpr.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         projection_dim=0, ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_dpr.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"feature-extraction": DPRQuestionEncoder} if i...

[View in documentation](test_modeling_dpr.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...input_ids)         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.projection_dim or s...

[View in documentation](test_modeling_dpr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...    self.projection_dim = projection_dim      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_dpr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...evance_logits.shape, (self.batch_size,))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_dpr.py_docs.md)

### `projection_dim`

Occurrences: 8

Context: ...       num_choices=4,         scope=None,         projection_dim=0,     ):         self.parent = parent         se...

[View in documentation](test_modeling_dpr.py_docs.md)

### `question_encoder`

Occurrences: 1

Context: ... DPRQuestionEncoder.from_pretrained("facebook/dpr-question_encoder-single-nq-base", return_dict=False)         model...

[View in documentation](test_modeling_dpr.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_dpr.py_docs.md)

### `relevance_logits`

Occurrences: 1

Context: ...q_length))         self.parent.assertEqual(result.relevance_logits.shape, (self.batch_size,))      def prepare_confi...

[View in documentation](test_modeling_dpr.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_dpr.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...d("facebook/dpr-question_encoder-single-nq-base", return_dict=False)         model.to(torch_device)          in...

[View in documentation](test_modeling_dpr.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... Haddaway",             padding=True,             return_tensors="pt",         )         encoded_inputs.to(torch_d...

[View in documentation](test_modeling_dpr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_context_encoder_model(self):     ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...raryDirectory() as tmp_dirname:             model.save_pretrained(tmp_dirname)             model = DPRQuestionEncod...

[View in documentation](test_modeling_dpr.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=False,         use_input_m...

[View in documentation](test_modeling_dpr.py_docs.md)

### `sequence_labels`

Occurrences: 7

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_dpr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...se     test_missing_keys = False  # why?      def setUp(self):         self.model_tester = DPRModelTester...

[View in documentation](test_modeling_dpr.py_docs.md)

### `start_logits`

Occurrences: 2

Context: ...        )          self.parent.assertEqual(result.start_logits.shape, (self.batch_size, self.seq_length))       ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ons and # limitations under the License.   import tempfile import unittest  from transformers import DPRConf...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ... config_class=DPRConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_context_encoder_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_context_encoder_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head(self):         model = DPRQuestionEncoder.from_pr...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_init_changed_config`

Occurrences: 1

Context: ...ate_and_check_reader(*config_and_inputs)      def test_init_changed_config(self):         config = self.model_tester.prepare...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...) else {}      test_resize_embeddings = False     test_missing_keys = False  # why?      def setUp(self):         sel...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...   self.assertIsNotNone(model)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/dpr-ctx_enc...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_question_encoder_model`

Occurrences: 1

Context: ...heck_context_encoder(*config_and_inputs)      def test_question_encoder_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_reader_inference`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_reader_inference(self):         tokenizer = DPRReaderTokenizer.fro...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_reader_model`

Occurrences: 1

Context: ...eck_question_encoder(*config_and_inputs)      def test_reader_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_dpr.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...tionEncoder} if is_torch_available() else {}      test_resize_embeddings = False     test_missing_keys = False  # why?    ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t DPRConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_dpr.py_docs.md)

### `tmp_dirname`

Occurrences: 3

Context: ...()          with tempfile.TemporaryDirectory() as tmp_dirname:             model.save_pretrained(tmp_dirname)  ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `token_labels`

Occurrences: 7

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_dpr.py_docs.md)

### `token_type_ids`

Occurrences: 15

Context: ...mask([self.batch_size, self.seq_length])          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `torch`

Occurrences: 12

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import DPRContextEncoder, ...

[View in documentation](test_modeling_dpr.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_dpr.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... License.   import tempfile import unittest  from transformers import DPRConfig, is_torch_available from transfo...

[View in documentation](test_modeling_dpr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import DPRConfig, is_torch_available from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_dpr.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_dpr.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_dpr.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...tions under the License.   import tempfile import unittest  from transformers import DPRConfig, is_torch_ava...

[View in documentation](test_modeling_dpr.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=7,         is_training=False,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_dpr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_dpr.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...ining=False,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_dpr.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_dpr.py_docs.md)

