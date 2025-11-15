# Keywords: test_modeling_paligemma2.py

**File**: `tests/models/paligemma2/test_modeling_paligemma2.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `LlavaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...opied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mi...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PaliGemma`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch PaliGemma model."""  import copy import unittest  from tran...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PaliGemma2ForConditionalGenerationModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class PaliGemma2ForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PaliGemma2VisionText2TextModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class PaliGemma2VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 3

Context: ...y import unittest  from transformers import (     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     is_to...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 4

Context: ...om transformers import (     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch PaliGemma model."""  import copy import unittest ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `PaliGemmaForCondi...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es"][-1:, ...]             with self.assertRaises(ValueError):                 _ = model(**curr_input_dict)   ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ass PaliGemma2VisionText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...`PaliGemmaForConditionalGeneration`.     """      all_model_classes = (PaliGemmaForConditionalGeneration,) if is_torc...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(self.pad_token_id).to(torch_device...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vision_config["nu...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=PaliGemmaConfig, has_text_modality=False)      # ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...mma2VisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=PaliGemmaConfig...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `curr_input_dict`

Occurrences: 7

Context: ...orch_device)             model.eval()             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...e_size = vision_config["image_size"]         self.encoder_seq_length = seq_length         self.use_cache = use_cache  ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...iate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,        ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ength         self.use_cache = use_cache      def get_config(self):         return PaliGemmaConfig(           ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=PaliGemmaConfig, has_text_modality=False)      # Copied from tests.models.llava.test...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...           "num_key_value_heads": 1,             "head_dim": 8,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropou...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...en_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...ut_ids[:, :16] = config.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...eads": 1,             "head_dim": 8,             "intermediate_size": 37,             "hidden_activation": "gelu_pyto...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...onfig,     PaliGemmaForConditionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...ma2",             "seq_length": 128,             "is_training": True,             # "use_input_mask": True,    ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...mposite = True      def setUp(self):         self.model_tester = PaliGemma2VisionText2TextModelTester(self)     ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...ection_dim=32,         text_config={             "model_type": "gemma2",             "seq_length": 128,       ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 1,       ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...,             "num_image_tokens": 4,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...e": 20,             "patch_size": 5,             "num_image_tokens": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 1,             "head_dim": 8,             "inte...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_image_tokens": 4,          ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = {"image-text-to-text": PaliGemmaForConditionalG...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...yer=self.vision_feature_layer,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...efault",         vision_feature_layer=-1,         projection_dim=32,         text_config={             "model_type...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=25,         vision_fea...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...e, ) from transformers.testing_utils import (     require_torch,     torch_device, )  from ...generation.test_uti...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.image_token_ind...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="defau...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...nalGeneration}      _is_composite = True      def setUp(self):         self.model_tester = PaliGemma2Visi...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_cpu_offload(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_determinism`

Occurrences: 1

Context: ...ss nan values in testing configuration.")     def test_determinism(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...p("Paligemma position ids are 1 indexed")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Paligemm...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_feed_forward_chunking`

Occurrences: 1

Context: ...emma does not use feedforward chunking.")     def test_feed_forward_chunking(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ... Can be tested as part of LLM test"     )     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Paligemm...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 2

Context: ...ling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...iGemma has currently one output format.")     def test_model_outputs_equivalence(self):         pass      # TODO fix the loss = na...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...t versions of this model. Skip for now.")     def test_model_parallelism(self):         pass      # TODO extend valid outp...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_modeling_llava`

Occurrences: 1

Context: ...lity=False)      # Copied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_misma...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...p("Paligemma position ids are 1 indexed")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...re_torch,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tion,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     torch_device, )  ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...nfig, has_text_modality=False)      # Copied from tests.models.llava.test_modeling_llava.LlavaForConditionalGenerationModelTest.test_mismatching_num_image_tokens     def test_mismatching_num_image_tokens(self): ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...ture_layer=-1,         projection_dim=32,         text_config={             "model_type": "gemma2",            ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...sk,             "labels": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `torch`

Occurrences: 4

Context: ... ids_tensor   if is_torch_available():     import torch   class PaliGemma2VisionText2TextModelTester:    ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...ers.testing_utils import (     require_torch,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...emma model."""  import copy import unittest  from transformers import (     PaliGemmaConfig,     PaliGemmaForCon...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itionalGeneration,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     torch_device, )  ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `unittest`

Occurrences: 15

Context: ...e PyTorch PaliGemma model."""  import copy import unittest  from transformers import (     PaliGemmaConfig, ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...    "initializer_range": 0.02,         },         use_cache=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ...,             "is_training": True,             # "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `use_labels`

Occurrences: 2

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...           # "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ...: 1,         },         is_training=True,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         projection_dim=32,         text_confi...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ...hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_paligemma2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         return config, inpu...

[View in documentation](test_modeling_paligemma2.py_docs.md)

