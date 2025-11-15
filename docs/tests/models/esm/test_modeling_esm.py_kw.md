# Keywords: test_modeling_esm.py

**File**: `tests/models/esm/test_modeling_esm.py`
**Keywords extracted**: 136

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import BitsAndBytesConfig, EsmConfig, is_torch_available from transformers....

[View in documentation](test_modeling_esm.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmConfig`

Occurrences: 3

Context: ...est  from transformers import BitsAndBytesConfig, EsmConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmEmbeddings`

Occurrences: 5

Context: ...sformers.models.esm.modeling_esm import (         EsmEmbeddings,         create_position_ids_from_input_ids,     ...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmForMaskedLM`

Occurrences: 8

Context: ...):     import torch      from transformers import EsmForMaskedLM, EsmForSequenceClassification, EsmForTokenClassif...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmForSequenceClassification`

Occurrences: 4

Context: ...rch      from transformers import EsmForMaskedLM, EsmForSequenceClassification, EsmForTokenClassification, EsmModel     from tra...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmForTokenClassification`

Occurrences: 4

Context: ...ort EsmForMaskedLM, EsmForSequenceClassification, EsmForTokenClassification, EsmModel     from transformers.models.esm.modeli...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmModel`

Occurrences: 6

Context: ...equenceClassification, EsmForTokenClassification, EsmModel     from transformers.models.esm.modeling_esm imp...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmModelIntegrationTest`

Occurrences: 1

Context: ...tol=1e-2, rtol=1e-3)   @slow @require_torch class EsmModelIntegrationTest(TestCasePlus):     def test_inference_masked_lm(s...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EsmModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_esm.py_docs.md)

### `EsmModelTester`

Occurrences: 2

Context: ...  # copied from tests.test_modeling_roberta class EsmModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_esm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_esm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_esm.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_esm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ESM model."""  import tempfile import unittest  i...

[View in documentation](test_modeling_esm.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_esm.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_mod...

[View in documentation](test_modeling_esm.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     is_flaky,     require_bitsandbytes,     requ...

[View in documentation](test_modeling_esm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...st_modeling_roberta class EsmModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_esm.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...estCase):     test_mismatched_shapes = False      all_model_classes = (         (             EsmForMaskedLM,        ...

[View in documentation](test_modeling_esm.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...eddings(config=config)          input_ids = torch.as_tensor([[12, 31, 13, model.padding_idx]])         expect...

[View in documentation](test_modeling_esm.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ....hidden_states[-1]                  torch.testing.assert_close(logits_fa, logits, atol=1e-2, rtol=1e-3)   @slow ...

[View in documentation](test_modeling_esm.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_esm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_esm.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...                 tmpdirname, dtype=torch.float16, attn_implementation="flash_attention_2"                 )            ...

[View in documentation](test_modeling_esm.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_esm.py_docs.md)

### `choice_labels`

Occurrences: 8

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_esm.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_esm.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=EsmConfig, hidden_size=37)      def test_config(s...

[View in documentation](test_modeling_esm.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ....model_tester = EsmModelTester(self)         self.config_tester = ConfigTester(self, config_class=EsmConfig, hidd...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_token_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_and_check_forward_and_backwards`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_forward_and_backwards(         self,         config,         input_ids,...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...=self.position_embedding_type,         )      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...eling_esm import (         EsmEmbeddings,         create_position_ids_from_input_ids,     )   # copied from tests.test_modeling_robert...

[View in documentation](test_modeling_esm.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...gle_positions])         position_ids = embeddings.create_position_ids_from_inputs_embeds(inputs_embeds)         self.assertEqual(position_...

[View in documentation](test_modeling_esm.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...          model.to(torch_device)                  dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_esm.py_docs.md)

### `expected_positions`

Occurrences: 6

Context: ...tensor([[12, 31, 13, model.padding_idx]])         expected_positions = torch.as_tensor(             [                 ...

[View in documentation](test_modeling_esm.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ids)[0]              vocab_size = 33              expected_shape = torch.Size((1, 6, vocab_size))             self...

[View in documentation](test_modeling_esm.py_docs.md)

### `expected_single_positions`

Occurrences: 3

Context: ...    inputs_embeds = torch.empty(2, 4, 30)         expected_single_positions = [             0 + embeddings.padding_idx + 1,  ...

[View in documentation](test_modeling_esm.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...tEqual(output.shape, expected_shape)              expected_slice = torch.tensor(                 [[[8.9215, -10.58...

[View in documentation](test_modeling_esm.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @is_flaky()     @slow     def test_flash_attn...

[View in documentation](test_modeling_esm.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...cebook/esm2_t6_8M_UR50D"         model = EsmModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_esm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_esm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...     token_labels,         choice_labels,         gradient_checkpointing=False,     ):         model = EsmForMaskedLM(conf...

[View in documentation](test_modeling_esm.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     if gradient_checkpointing:             model.gradient_checkpointing_enable()         model.to(torch_device)         result =...

[View in documentation](test_modeling_esm.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_esm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_esm.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=33,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_esm.py_docs.md)

### `hidden_states`

Occurrences: 2

Context: ...en_states=True)                  logits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden...

[View in documentation](test_modeling_esm.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_esm.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_esm.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_esm.py_docs.md)

### `input_mask`

Occurrences: 13

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_esm.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_esm.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...mbeddings = EsmEmbeddings(config=config)          inputs_embeds = torch.empty(2, 4, 30)         expected_single_p...

[View in documentation](test_modeling_esm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_esm.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     is_flaky,     require_bitsandbytes,     require_flash_attn...

[View in documentation](test_modeling_esm.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ransformers import BitsAndBytesConfig, EsmConfig, is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_modeling_esm.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         use_input_mask=True,         use_t...

[View in documentation](test_modeling_esm.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...nput_ids)          self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_esm.py_docs.md)

### `logits_fa`

Occurrences: 2

Context: ...ogits = outputs.hidden_states[-1]                 logits_fa = outputs_fa.hidden_states[-1]                  t...

[View in documentation](test_modeling_esm.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...            dummy_input = inputs_dict[model_class.main_input_name]                 dummy_input = dummy_input.to(tor...

[View in documentation](test_modeling_esm.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_esm.py_docs.md)

### `model_class`

Occurrences: 6

Context: ... test_flash_attn_2_equivalence(self):         for model_class in self.all_model_classes:             if not mod...

[View in documentation](test_modeling_esm.py_docs.md)

### `model_fa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_fa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_esm.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "facebook/esm2_t6_8M_UR50D"         model = Esm...

[View in documentation](test_modeling_esm.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ..._sequence_classification_problem_types = True     model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         s...

[View in documentation](test_modeling_esm.py_docs.md)

### `model_tester`

Occurrences: 12

Context: ...0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = EsmModelTester(self)         self.config_tester...

[View in documentation](test_modeling_esm.py_docs.md)

### `modeling_esm`

Occurrences: 1

Context: ...cation, EsmModel     from transformers.models.esm.modeling_esm import (         EsmEmbeddings,         create_po...

[View in documentation](test_modeling_esm.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...est_inference_masked_lm(self):         with torch.no_grad():             model = EsmForMaskedLM.from_pretra...

[View in documentation](test_modeling_esm.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_esm.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,         position_embedding...

[View in documentation](test_modeling_esm.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=33,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_esm.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_esm.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...ice)                 outputs = model(dummy_input, output_hidden_states=True)                 outputs_fa = model_fa(dummy...

[View in documentation](test_modeling_esm.py_docs.md)

### `outputs_fa`

Occurrences: 2

Context: ...input, output_hidden_states=True)                 outputs_fa = model_fa(dummy_input, output_hidden_states=True...

[View in documentation](test_modeling_esm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...        hidden_size=self.hidden_size,             pad_token_id=1,             num_hidden_layers=self.num_hidden_...

[View in documentation](test_modeling_esm.py_docs.md)

### `padding_idx`

Occurrences: 12

Context: ...lable non-padding position index is EsmEmbeddings.padding_idx + 1         """         config = self.model_teste...

[View in documentation](test_modeling_esm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": E...

[View in documentation](test_modeling_esm.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_esm.py_docs.md)

### `position_embedding_type`

Occurrences: 5

Context: ...       num_choices=4,         scope=None,         position_embedding_type="rotary",     ):         self.parent = parent    ...

[View in documentation](test_modeling_esm.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...                ]             ]         )         position_ids = create_position_ids_from_input_ids(input_ids, m...

[View in documentation](test_modeling_esm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...embedding_type = position_embedding_type      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_esm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ab_size))         result.loss.backward()      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_esm.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...odel."""  import tempfile import unittest  import pytest  from transformers import BitsAndBytesConfig, Esm...

[View in documentation](test_modeling_esm.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...rained(             "facebook/esm2_t36_3B_UR50D", quantization_config=BitsAndBytesConfig(load_in_8bit=True)         )  ...

[View in documentation](test_modeling_esm.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_esm.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...tils import (     TestCasePlus,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_esm.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...Plus,     is_flaky,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_esm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_esm.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_esm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_esm.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_fa = model_clas...

[View in documentation](test_modeling_esm.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=False,         use_input_m...

[View in documentation](test_modeling_esm.py_docs.md)

### `sequence_labels`

Occurrences: 8

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_esm.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.8, 0.9]      def setUp(self):         self.model_tester = EsmModelTester...

[View in documentation](test_modeling_esm.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...sting suite for the PyTorch ESM model."""  import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ... config_class=EsmConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...h.eq(position_ids, expected_positions)))      def test_create_position_ids_from_inputs_embeds(self):         """This is a regression test for h...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_create_position_ids_respects_padding_index`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_create_position_ids_respects_padding_index(self):         """This is a regression test for h...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_esm_gradient_checkpointing`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_esm_gradient_checkpointing(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_flash_attn_2_equivalence`

Occurrences: 1

Context: ...flash_attn_test     @is_flaky()     @slow     def test_flash_attn_2_equivalence(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_inference_bitsandbytes`

Occurrences: 1

Context: ...-4, atol=1e-4)      @require_bitsandbytes     def test_inference_bitsandbytes(self):         model = EsmForMaskedLM.from_pretra...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...ss EsmModelIntegrationTest(TestCasePlus):     def test_inference_masked_lm(self):         with torch.no_grad():             ...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_no_head(self):         with torch.no_grad():             ...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     test_mismatched_shapes = False      all_model_classes = (         (     ...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..., gradient_checkpointing=True)      @slow     def test_model_from_pretrained(self):         model_name = "facebook/esm2_t6_8M_...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_modeling_roberta`

Occurrences: 1

Context: ...n_ids_from_input_ids,     )   # copied from tests.test_modeling_roberta class EsmModelTester:     def __init__(         s...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 1

Context: ...Esm does not support embedding resizing")     def test_resize_embeddings_untied(self):         pass      @unittest.skip(reason="E...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 1

Context: ...Esm does not support embedding resizing")     def test_resize_tokens_embeddings(self):         pass      @require_flash_attn     ...

[View in documentation](test_modeling_esm.py_docs.md)

### `test_sequence_classification_problem_types`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     test_sequence_classification_problem_types = True     model_split_percents = [0.5, 0.8, 0.9]...

[View in documentation](test_modeling_esm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., EsmConfig, is_torch_available from transformers.testing_utils import (     TestCasePlus,     is_flaky,     requ...

[View in documentation](test_modeling_esm.py_docs.md)

### `tests.test_modeling_roberta`

Occurrences: 1

Context: ...osition_ids_from_input_ids,     )   # copied from tests.test_modeling_roberta class EsmModelTester:     def __init__(         s...

[View in documentation](test_modeling_esm.py_docs.md)

### `token_labels`

Occurrences: 11

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_esm.py_docs.md)

### `torch`

Occurrences: 24

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import EsmForMaskedLM, Esm...

[View in documentation](test_modeling_esm.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_esm.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort tempfile import unittest  import pytest  from transformers import BitsAndBytesConfig, EsmConfig, is_torch_av...

[View in documentation](test_modeling_esm.py_docs.md)

### `transformers.models.esm.modeling_esm`

Occurrences: 1

Context: ...ion, EsmForTokenClassification, EsmModel     from transformers.models.esm.modeling_esm import (         EsmEmbeddings,         create_po...

[View in documentation](test_modeling_esm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ndBytesConfig, EsmConfig, is_torch_available from transformers.testing_utils import (     TestCasePlus,     is_flaky,     requ...

[View in documentation](test_modeling_esm.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_esm.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_esm.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...the PyTorch ESM model."""  import tempfile import unittest  import pytest  from transformers import BitsAndB...

[View in documentation](test_modeling_esm.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ... seq_length=7,         is_training=False,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_esm.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=33,         hidden_size=...

[View in documentation](test_modeling_esm.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...ining=False,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_esm.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ..._type_ids=False,         use_labels=True,         vocab_size=33,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_esm.py_docs.md)

