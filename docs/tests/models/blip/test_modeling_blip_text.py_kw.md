# Keywords: test_modeling_blip_text.py

**File**: `tests/models/blip/test_modeling_blip_text.py`
**Keywords extracted**: 73

---

## Keyword Index

### `BlipTextConfig`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import BlipTextConfig from transformers.testing_utils import require_to...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `BlipTextModel`

Occurrences: 4

Context: ...):     import torch      from transformers import BlipTextModel   class BlipTextModelTester:     def __init__(   ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `BlipTextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class BlipTextModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `BlipTextModelTester`

Occurrences: 2

Context: ...   from transformers import BlipTextModel   class BlipTextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...ailable  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask   if is_torch_...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Blip model."""  import unittest  import numpy as ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...lass BlipTextModelTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (BlipTextModel,) if is_...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lipTextModel   class BlipTextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...delTest(ModelTesterMixin, unittest.TestCase):     all_model_classes = (BlipTextModel,) if is_torch_available() else (...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ....no_grad():             result = model(input_ids, attention_mask=input_mask)             result = model(input_ids)...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         batch_size=12,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=BlipTextConfig, hidden_size=37)      def test_con...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...l_tester = BlipTextModelTester(self)         self.config_tester = ConfigTester(self, config_class=BlipTextConfig,...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...os_token_id=self.bos_token_id,         )      def create_and_check_model(self, config, input_ids, input_mask):         mod...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...orce/blip-vqa-base"         model = BlipTextModel.from_pretrained(model_name)         self.assertIsNotNone(model) ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...tch_idx, start_index:] = 0          config = self.get_config()          return config, input_ids, input_mask  ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask   if is_torch_available():...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `input_mask`

Occurrences: 11

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...input_ids, input_mask = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ass      @unittest.skip(reason="Blip does not use inputs_embeds")     def test_inputs_embeds(self):         pass ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...slow, torch_device from transformers.utils import is_torch_available  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=12,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/blip-vqa-base"         model = Blip...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...able() else ()      def setUp(self):         self.model_tester = BlipTextModelTester(self)         self.config_t...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(input_ids, attentio...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e PyTorch Blip model."""  import unittest  import numpy as np  from transformers import BlipTextConfig fr...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...        self.bos_token_id = bos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...TextConfig from transformers.testing_utils import require_torch, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...f,         parent,         batch_size=12,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...tModel,) if is_torch_available() else ()      def setUp(self):         self.model_tester = BlipTextModelT...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...ig_class=BlipTextConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...reason="Blip does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_embeds(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/blip-vqa-...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import BlipTextConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ention_mask   if is_torch_available():     import torch      from transformers import BlipTextModel   cla...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...formers.testing_utils import require_torch, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...el."""  import unittest  import numpy as np  from transformers import BlipTextConfig from transformers.testing_u...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... np  from transformers import BlipTextConfig from transformers.testing_utils import require_torch, slow, torch_device from tra...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ils import require_torch, slow, torch_device from transformers.utils import is_torch_available  from ...test_configura...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...ting suite for the PyTorch Blip model."""  import unittest  import numpy as np  from transformers import Bli...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_blip_text.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_blip_text.py_docs.md)

