# Keywords: test_modeling_esmfold.py

**File**: `tests/models/esm/test_modeling_esmfold.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import EsmConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmFoldAngleResnet`

Occurrences: 1

Context: ...escription="The computed `s = s / norm_denom` in `EsmFoldAngleResnet` is numerically instable if `norm_denom` is very ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmFoldModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EsmFoldModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmFoldModelTester`

Occurrences: 2

Context: ...eling_esmfold import EsmForProteinFolding   class EsmFoldModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmForProteinFolding`

Occurrences: 4

Context: ...m transformers.models.esm.modeling_esmfold import EsmForProteinFolding   class EsmFoldModelTester:     def __init__(    ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `EsmModelIntegrationTest`

Occurrences: 1

Context: ...orward(self):         pass   @require_torch class EsmModelIntegrationTest(TestCasePlus):     @slow     def test_inference_p...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ESM model."""  import unittest  from transformers...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_mod...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ..._available from transformers.testing_utils import TestCasePlus, is_flaky, require_torch, slow, torch_device  fro...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...roteinFolding   class EsmFoldModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...estCase):     test_mismatched_shapes = False      all_model_classes = (EsmForProteinFolding,) if is_torch_available()...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...9334], dtype=torch.float32)         torch.testing.assert_close(position_outputs[0, 0, 0, 0], expected_slice, rto...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ...             "position_bins": 4,                 "chunk_size": 16,                 "structure_module": {      ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=EsmConfig, hidden_size=37)      def test_config(s...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = EsmFoldModelTester(self)         self.config_tester = ConfigTester(self, config_class=EsmConfig, hidd...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._config,         )         return config      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `esmfold_config`

Occurrences: 3

Context: ... choice_labels      def get_config(self):         esmfold_config = {             "trunk": {                 "num_b...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...n_outputs = model(input_ids)["positions"]         expected_slice = torch.tensor([2.5828, 0.7993, -10.9334], dtype=...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...lding(self):         model = EsmForProteinFolding.from_pretrained("facebook/esmfold_v1").float()         model.eval...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... use_labels=False,         vocab_size=19,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `ipa_dim`

Occurrences: 1

Context: ...       "structure_module": {                     "ipa_dim": 16,                     "num_angles": 7,       ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...m transformers.testing_utils import TestCasePlus, is_flaky, require_torch, slow, torch_device  from ...test_...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `is_folding_model`

Occurrences: 1

Context: ...ializer_range=self.initializer_range,             is_folding_model=True,             esmfold_config=esmfold_config, ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort unittest  from transformers import EsmConfig, is_torch_available from transformers.testing_utils import TestCasePl...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         use_input_mask=True,         use_t...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `lddt_head_hid_dim`

Occurrences: 1

Context: ...   },             "fp16_esm": False,             "lddt_head_hid_dim": 16,         }         config = EsmConfig(      ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ..._types = False      def setUp(self):         self.model_tester = EsmFoldModelTester(self)         self.config_te...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `modeling_esmfold`

Occurrences: 1

Context: ...   import torch      from transformers.models.esm.modeling_esmfold import EsmForProteinFolding   class EsmFoldModelT...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `norm_denom`

Occurrences: 2

Context: ...flaky(         description="The computed `s = s / norm_denom` in `EsmFoldAngleResnet` is numerically instable ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_angles`

Occurrences: 1

Context: ...              "ipa_dim": 16,                     "num_angles": 7,                     "num_blocks": 2,        ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...onfig = {             "trunk": {                 "num_blocks": 2,                 "sequence_state_dim": 64,   ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_heads_ipa`

Occurrences: 1

Context: ...            "num_blocks": 2,                     "num_heads_ipa": 4,                     "pairwise_dim": 16,     ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=19,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             pad_token_id=1,             num_hidden_layers=self.num_hidden_...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `pairwise_dim`

Occurrences: 1

Context: ...         "num_heads_ipa": 4,                     "pairwise_dim": 16,                     "resnet_dim": 16,      ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `pairwise_head_width`

Occurrences: 1

Context: ...       "sequence_head_width": 4,                 "pairwise_head_width": 4,                 "position_bins": 4,         ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `pairwise_state_dim`

Occurrences: 1

Context: ...       "sequence_state_dim": 64,                 "pairwise_state_dim": 16,                 "sequence_head_width": 4,  ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...teinFolding,) if is_torch_available() else ()     pipeline_model_mapping = {} if is_torch_available() else {}     test_seq...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `position_bins`

Occurrences: 1

Context: ...       "pairwise_head_width": 4,                 "position_bins": 4,                 "chunk_size": 16,           ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `position_outputs`

Occurrences: 2

Context: ...([[0, 6, 4, 13, 5, 4, 16, 12, 11, 7, 2]])         position_outputs = model(input_ids)["positions"]         expected_...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...self.batch_size, self.seq_length, 7, 2))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import TestCasePlus, is_flaky, require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `resnet_dim`

Occurrences: 1

Context: ...         "pairwise_dim": 16,                     "resnet_dim": 16,                     "sequence_dim": 48,    ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=False,         use_input_m...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `sequence_dim`

Occurrences: 1

Context: ...           "resnet_dim": 16,                     "sequence_dim": 48,                 },             },          ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `sequence_head_width`

Occurrences: 1

Context: ...       "pairwise_state_dim": 16,                 "sequence_head_width": 4,                 "pairwise_head_width": 4,   ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `sequence_state_dim`

Occurrences: 1

Context: ...                "num_blocks": 2,                 "sequence_state_dim": 64,                 "pairwise_state_dim": 16,  ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...nce_classification_problem_types = False      def setUp(self):         self.model_tester = EsmFoldModelTe...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `structure_module`

Occurrences: 1

Context: ...               "chunk_size": 16,                 "structure_module": {                     "ipa_dim": 16,           ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...son="Does not support attention outputs")     def test_attention_outputs(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_batching_equivalence`

Occurrences: 2

Context: ...ble if `norm_denom` is very small."     )     def test_batching_equivalence(self):         super().test_batching_equivalence(...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_config`

Occurrences: 1

Context: ... config_class=EsmConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...flaky, require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_correct_missing_keys`

Occurrences: 1

Context: ...s(self):         pass      @unittest.skip     def test_correct_missing_keys(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...SMFold does not support input chunking.")     def test_feed_forward_chunking(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...output hidden states in the normal way.")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_inference_protein_folding`

Occurrences: 1

Context: ...lIntegrationTest(TestCasePlus):     @slow     def test_inference_protein_folding(self):         model = EsmForProteinFolding.from_...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ... does not support passing input embeds!")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_model_classes = (EsmForProteinFo...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...on="ESMFold only has one output format.")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_multi_gpu_data_parallel_forward`

Occurrences: 1

Context: ..."ESMFold doesn't support data parallel.")     def test_multi_gpu_data_parallel_forward(self):         pass   @require_torch class EsmMod...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...Esm does not support embedding resizing")     def test_resize_embeddings_untied(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...Esm does not support embedding resizing")     def test_resize_tokens_embeddings(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output hidden states in the normal way.")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `test_sequence_classification_problem_types`

Occurrences: 1

Context: ..._mapping = {} if is_torch_available() else {}     test_sequence_classification_problem_types = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t EsmConfig, is_torch_available from transformers.testing_utils import TestCasePlus, is_flaky, require_torch, slo...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `torch`

Occurrences: 5

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers.models.esm.modeling_esmfol...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...port TestCasePlus, is_flaky, require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... the PyTorch ESM model."""  import unittest  from transformers import EsmConfig, is_torch_available from transfo...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `transformers.models.esm.modeling_esmfold`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.esm.modeling_esmfold import EsmForProteinFolding   class EsmFoldModelT...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers import EsmConfig, is_torch_available from transformers.testing_utils import TestCasePlus, is_flaky, require_torch, slo...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...sting suite for the PyTorch ESM model."""  import unittest  from transformers import EsmConfig, is_torch_ava...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=7,         is_training=False,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=False,         vocab_size=19,         hidden_size...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...ining=False,         use_input_mask=True,         use_token_type_ids=False,         use_labels=False,         vocab_si...

[View in documentation](test_modeling_esmfold.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...type_ids=False,         use_labels=False,         vocab_size=19,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_esmfold.py_docs.md)

