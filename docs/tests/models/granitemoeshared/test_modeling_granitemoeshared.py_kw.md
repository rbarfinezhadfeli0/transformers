# Keywords: test_modeling_granitemoeshared.py

**File**: `tests/models/granitemoeshared/test_modeling_granitemoeshared.py`
**Keywords extracted**: 95

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import AutoTokenizer, GraniteMoeSharedConfig, is_torch_available from ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeShared`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch GraniteMoeShared model."""  import unittest  from transformers imp...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedConfig`

Occurrences: 3

Context: ...unittest  from transformers import AutoTokenizer, GraniteMoeSharedConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedIntegrationTest`

Occurrences: 1

Context: ...ig_and_inputs)   @require_torch_accelerator class GraniteMoeSharedIntegrationTest(unittest.TestCase):     @slow     @require_read_t...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModel`

Occurrences: 4

Context: ...rt (         GraniteMoeSharedForCausalLM,         GraniteMoeSharedModel,     )   class GraniteMoeSharedModelTester:     d...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GraniteMoeSharedModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `GraniteMoeSharedModelTester`

Occurrences: 2

Context: ...lLM,         GraniteMoeSharedModel,     )   class GraniteMoeSharedModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GraniteMoeShared model."""  import unittest  from...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   )   class GraniteMoeSharedModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (         (             GraniteMoeSharedModel, ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...TED_MEANS.get_expectation()         torch.testing.assert_close(EXPECTED_MEAN.to(torch_device), out.logits.float(...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `choice_labels`

Occurrences: 5

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GraniteMoeSharedConfig, hidden_size=37)      def ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ... = GraniteMoeSharedModelTester(self)         self.config_tester = ConfigTester(self, config_class=GraniteMoeShare...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...self.shared_intermediate_size,         )      def create_and_check_model(         self, config, input_ids, token_type_ids,...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...redForCausalLM.from_pretrained("ibm/PowerMoE-3b", device_map="auto")          with torch.no_grad():           ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ts, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...338]          model = GraniteMoeSharedForCausalLM.from_pretrained("ibm/PowerMoE-3b", device_map="auto")          wi...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(**model_inputs, max_new_tokens=6...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, token_type_i...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ...        )          EXPECTED_MEAN = EXPECTED_MEANS.get_expectation()         torch.testing.assert_close(EXPECTED_MEA...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...37,         shared_intermediate_size=174,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...iate_size=174,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         shared_intermediate_size=174,        ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ers import AutoTokenizer, GraniteMoeSharedConfig, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...   generated_ids = model.generate(**model_inputs, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)  ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...ned("ibm/PowerMoE-3b", device_map="auto")         model_inputs = tokenizer(prompt, return_tensors="pt").to(model...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         s...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = GraniteMoeSharedModelTester(self)         self....

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...erMoE-3b", device_map="auto")          with torch.no_grad():             out = model(torch.tensor([input_id...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         shared_i...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...t_mask:             input_mask = torch.tril(torch.ones_like(input_ids).to(torch_device))          token_type_...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": G...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ... pad_token_id         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...t (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...="auto")         model_inputs = tokenizer(prompt, return_tensors="pt").to(model.device)          # greedy generati...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `sequence_labels`

Occurrences: 5

Context: ... self.seq_length], self.type_vocab_size)          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...  model_split_percents = [0.5, 0.7, 0.8]      def setUp(self):         self.model_tester = GraniteMoeShar...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `shared_intermediate_size`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         shared_intermediate_size=174,         hidden_act="gelu",         hidden_dr...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)          self.assertEqual(EXPECTED_TEXT_COM...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...=GraniteMoeSharedConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ... )      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_model_3b_generation`

Occurrences: 1

Context: ...=1e-3,             )         )      @slow     def test_model_3b_generation(self):         # fmt: off         EXPECTED_TEXT_C...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_model_3b_logits`

Occurrences: 1

Context: ...tCase):     @slow     @require_read_token     def test_model_3b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor   if is_torch...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...haredConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `token_labels`

Occurrences: 5

Context: ...cab_size)          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ...h.ones_like(input_ids).to(torch_device))          token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...model.generate(**model_inputs, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         tex...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `torch`

Occurrences: 13

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import (         GraniteMo...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...GraniteMoeShared model."""  import unittest  from transformers import AutoTokenizer, GraniteMoeSharedConfig, is_...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..., GraniteMoeSharedConfig, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...or the PyTorch GraniteMoeShared model."""  import unittest  from transformers import AutoTokenizer, GraniteM...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_granitemoeshared.py_docs.md)

