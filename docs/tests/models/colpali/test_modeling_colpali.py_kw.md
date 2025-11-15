# Keywords: test_modeling_colpali.py

**File**: `tests/models/colpali/test_modeling_colpali.py`
**Keywords extracted**: 129

---

## Keyword Index

### `ClassVar`

Occurrences: 2

Context: ..."""  import gc import unittest from typing import ClassVar  import pytest import torch from datasets import ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...der the License. """Testing suite for the PyTorch ColPali model."""  import gc import unittest from typing ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliConfig`

Occurrences: 3

Context: ...rmers.models.colpali.configuration_colpali import ColPaliConfig from transformers.models.colpali.modeling_colpali...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 4

Context: ...ansformers.models.colpali.modeling_colpali import ColPaliForRetrieval, ColPaliForRetrievalOutput from transformers.mode...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliForRetrievalModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ColPaliForRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliForRetrievalModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class ColPaliForRetrievalModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliForRetrievalOutput`

Occurrences: 2

Context: ...pali.modeling_colpali import ColPaliForRetrieval, ColPaliForRetrievalOutput from transformers.models.colpali.processing_colpa...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliModelIntegrationTest`

Occurrences: 1

Context: ...ynamic(self):         pass   @require_torch class ColPaliModelIntegrationTest(unittest.TestCase):     model_name: ClassVar[str]...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ColPaliProcessor`

Occurrences: 2

Context: ...sformers.models.colpali.processing_colpali import ColPaliProcessor from transformers.testing_utils import (     back...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...aset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_common import ModelTeste...

[View in documentation](test_modeling_colpali.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...nfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers impo...

[View in documentation](test_modeling_colpali.py_docs.md)

### `PaliGemma`

Occurrences: 2

Context: ...   pass      @unittest.skip(         reason="From PaliGemma: Some undefined behavior encountered with test ve...

[View in documentation](test_modeling_colpali.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ColPali model."""  import gc import unittest from...

[View in documentation](test_modeling_colpali.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...iForRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `ColPaliForRetriev...

[View in documentation](test_modeling_colpali.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...h   class ColPaliForRetrievalModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_colpali.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...e() else ()     test_resize_embeddings = True     additional_model_inputs = ["token_type_ids"]      def setUp(self):       ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...el tester for `ColPaliForRetrieval`.     """      all_model_classes = (ColPaliForRetrieval,) if is_torch_available() ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...lm_config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(1).to(torch_device)         # set ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_colpali.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...ssor from transformers.testing_utils import (     backend_empty_cache,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_colpali.py_docs.md)

### `batch_images`

Occurrences: 2

Context: ...test")          # Preprocess the examples         batch_images = self.processor(images=ds["image"]).to(torch_dev...

[View in documentation](test_modeling_colpali.py_docs.md)

### `batch_queries`

Occurrences: 2

Context: ...ssor(images=ds["image"]).to(torch_device)         batch_queries = self.processor(text=ds["query"]).to(torch_devic...

[View in documentation](test_modeling_colpali.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vision_config["nu...

[View in documentation](test_modeling_colpali.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_colpali.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ColPaliConfig, has_text_modality=False)      @slo...

[View in documentation](test_modeling_colpali.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...ColPaliForRetrievalModelTester(self)         self.config_tester = ConfigTester(self, config_class=ColPaliConfig, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `configuration_colpali`

Occurrences: 1

Context: ...rch_available, ) from transformers.models.colpali.configuration_colpali import ColPaliConfig from transformers.models.col...

[View in documentation](test_modeling_colpali.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import ClassVar  import pytest import torch from datasets import load_dataset  from tests.test_configuratio...

[View in documentation](test_modeling_colpali.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...me,             dtype=torch.bfloat16,             device_map=torch_device,         ).eval()          # Load th...

[View in documentation](test_modeling_colpali.py_docs.md)

### `embedding_dim`

Occurrences: 5

Context: ...0.02,         },         use_cache=False,         embedding_dim=128,     ):         self.parent = parent         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...e_size = vision_config["image_size"]         self.encoder_seq_length = seq_length         self.use_cache = use_cache  ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `expected_scores`

Occurrences: 3

Context: ...ed score from the original implementation         expected_scores = torch.tensor(             [                 [15...

[View in documentation](test_modeling_colpali.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...sts.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import (     is_tor...

[View in documentation](test_modeling_colpali.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...(self):         self.processor = ColPaliProcessor.from_pretrained(self.model_name)      def tearDown(self):        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...iate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...r": self.vision_feature_layer,         }      def get_config(self):         return ColPaliConfig(             ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=ColPaliConfig, has_text_modality=False)      @slow     @require_vision     def tes...

[View in documentation](test_modeling_colpali.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...           "num_key_value_heads": 1,             "head_dim": 8,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_activation": "gelu_pytorch_tanh",             "hidden_dropou...

[View in documentation](test_modeling_colpali.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...en_activation": "gelu_pytorch_tanh",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_colpali.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import (     is_torch_available...

[View in documentation](test_modeling_colpali.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...f __init__(         self,         parent,         ignore_index=-100,         image_token_index=0,         projec...

[View in documentation](test_modeling_colpali.py_docs.md)

### `image_embeddings`

Occurrences: 2

Context: ...         with torch.inference_mode():             image_embeddings = model(**batch_images).embeddings             qu...

[View in documentation](test_modeling_colpali.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_colpali.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=0,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_colpali.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...vice)          # Run inference         with torch.inference_mode():             image_embeddings = model(**batch_i...

[View in documentation](test_modeling_colpali.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...      "type_sequence_label_size": 2,             "initializer_range": 0.02,             "num_labels": 3,             ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...16] = config.vlm_config.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...eads": 1,             "head_dim": 8,             "intermediate_size": 37,             "hidden_activation": "gelu_pyto...

[View in documentation](test_modeling_colpali.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...tensor, ids_tensor from transformers import (     is_torch_available, ) from transformers.models.colpali.configuration...

[View in documentation](test_modeling_colpali.py_docs.md)

### `is_training`

Occurrences: 5

Context: ...mma",             "seq_length": 128,             "is_training": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...  import pytest import torch from datasets import load_dataset  from tests.test_configuration_common import Conf...

[View in documentation](test_modeling_colpali.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_colpali.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...lPaliModelIntegrationTest(unittest.TestCase):     model_name: ClassVar[str] = "vidore/colpali-v1.2-hf"      de...

[View in documentation](test_modeling_colpali.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ken_type_ids"]      def setUp(self):         self.model_tester = ColPaliForRetrievalModelTester(self)         se...

[View in documentation](test_modeling_colpali.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...ection_dim=32,         text_config={             "model_type": "gemma",             "seq_length": 128,        ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `modeling_colpali`

Occurrences: 1

Context: ...rt ColPaliConfig from transformers.models.colpali.modeling_colpali import ColPaliForRetrieval, ColPaliForRetrievalOu...

[View in documentation](test_modeling_colpali.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...inputs_dict, model_class)              with torch.no_grad():                 outputs = model(**inputs, retu...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 1,       ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...,             "num_image_tokens": 4,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...e": 20,             "patch_size": 5,             "num_image_tokens": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 1,             "head_dim": 8,             "inte...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_passages`

Occurrences: 1

Context: ...ings=image_embeddings,         )  # (num_queries, num_passages)          assert scores.ndim == 2, f"Expected 2D ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...assage_embeddings=image_embeddings,         )  # (num_queries, num_passages)          assert scores.ndim == 2, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=False,       ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `passage_embeddings`

Occurrences: 1

Context: ...   query_embeddings=query_embeddings,             passage_embeddings=image_embeddings,         )  # (num_queries, num_...

[View in documentation](test_modeling_colpali.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_image_tokens": 4,          ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_colpali.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...edding_dim=self.embedding_dim,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_colpali.py_docs.md)

### `processing_colpali`

Occurrences: 1

Context: ...rRetrievalOutput from transformers.models.colpali.processing_colpali import ColPaliProcessor from transformers.testing...

[View in documentation](test_modeling_colpali.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...efault",         vision_feature_layer=-1,         projection_dim=32,         text_config={             "model_type...

[View in documentation](test_modeling_colpali.py_docs.md)

### `projector_hidden_act`

Occurrences: 5

Context: ..._index=-100,         image_token_index=0,         projector_hidden_act="gelu",         seq_length=25,         vision_fea...

[View in documentation](test_modeling_colpali.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...port unittest from typing import ClassVar  import pytest import torch from datasets import load_dataset  f...

[View in documentation](test_modeling_colpali.py_docs.md)

### `query_embeddings`

Occurrences: 3

Context: ...gs = model(**batch_images).embeddings             query_embeddings = model(**batch_queries).embeddings          # Co...

[View in documentation](test_modeling_colpali.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...(     backend_empty_cache,     require_torch,     require_vision,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_colpali.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.image_token_ind...

[View in documentation](test_modeling_colpali.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...grad():                 outputs = model(**inputs, return_dict=True)              self.assertIsInstance(outputs,...

[View in documentation](test_modeling_colpali.py_docs.md)

### `score_retrieval`

Occurrences: 1

Context: ... retrieval scores         scores = self.processor.score_retrieval(             query_embeddings=query_embeddings,  ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...x=0,         projector_hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="defau...

[View in documentation](test_modeling_colpali.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...tional_model_inputs = ["token_type_ids"]      def setUp(self):         self.model_tester = ColPaliForRetr...

[View in documentation](test_modeling_colpali.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ocessor.from_pretrained(self.model_name)      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_colpali_forward_inputs`

Occurrences: 1

Context: ...ity=False)      @slow     @require_vision     def test_colpali_forward_inputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rch from datasets import load_dataset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_model_integration_test`

Occurrences: 1

Context: ...kend_empty_cache(torch_device)      @slow     def test_model_integration_test(self):         """         Test if the model is a...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...iGemma has currently one output format.")     def test_model_outputs_equivalence(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...sions of this model. Skip for now."     )     def test_model_parallelism(self):         pass      # TODO extend valid outp...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...nfiguration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...orRetrieval,) if is_torch_available() else ()     test_resize_embeddings = True     additional_model_inputs = ["token_type...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...ne`")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass   @require_torch class ColPal...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...i requires `attention_mask is not None`")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...colpali import ColPaliProcessor from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_colpali.py_docs.md)

### `tests.test_configuration_common`

Occurrences: 1

Context: ...ort torch from datasets import load_dataset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_colpali.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ...est_configuration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_colpali.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...ture_layer=-1,         projection_dim=32,         text_config={             "model_type": "gemma",             ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...sk,             "labels": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `torch`

Occurrences: 9

Context: ...from typing import ClassVar  import pytest import torch from datasets import load_dataset  from tests.tes...

[View in documentation](test_modeling_colpali.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...s `attention_mask is not None`")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... require_torch,     require_vision,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `transformers`

Occurrences: 8

Context: ... ModelTesterMixin, floats_tensor, ids_tensor from transformers import (     is_torch_available, ) from transform...

[View in documentation](test_modeling_colpali.py_docs.md)

### `transformers.models.colpali.configuration_colpali`

Occurrences: 1

Context: ...nsformers import (     is_torch_available, ) from transformers.models.colpali.configuration_colpali import ColPaliConfig from transformers.models.col...

[View in documentation](test_modeling_colpali.py_docs.md)

### `transformers.models.colpali.modeling_colpali`

Occurrences: 1

Context: ...i.configuration_colpali import ColPaliConfig from transformers.models.colpali.modeling_colpali import ColPaliForRetrieval, ColPaliForRetrievalOu...

[View in documentation](test_modeling_colpali.py_docs.md)

### `transformers.models.colpali.processing_colpali`

Occurrences: 1

Context: ...lPaliForRetrieval, ColPaliForRetrievalOutput from transformers.models.colpali.processing_colpali import ColPaliProcessor from transformers.testing...

[View in documentation](test_modeling_colpali.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...i.processing_colpali import ColPaliProcessor from transformers.testing_utils import (     backend_empty_cache,     require_tor...

[View in documentation](test_modeling_colpali.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ColPali model."""  import gc import unittest from typing import ClassVar  import pytest import torch from ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `unittest`

Occurrences: 10

Context: ...r the PyTorch ColPali model."""  import gc import unittest from typing import ClassVar  import pytest import...

[View in documentation](test_modeling_colpali.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...    "initializer_range": 0.02,         },         use_cache=False,         embedding_dim=128,     ):         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `use_labels`

Occurrences: 2

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...28,             "is_training": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ... 1,         },         is_training=False,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_colpali.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         projection_dim=32,         text_confi...

[View in documentation](test_modeling_colpali.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ...hidden_act="gelu",         seq_length=25,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `vlm_config`

Occurrences: 6

Context: ...  self.embedding_dim = embedding_dim         self.vlm_config = {             "model_type": "paligemma",       ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_colpali.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...": input_ids,             "token_type_ids": torch.zeros_like(input_ids),         }         return config, inpu...

[View in documentation](test_modeling_colpali.py_docs.md)

