# Keywords: test_modeling_colqwen2.py

**File**: `tests/models/colqwen2/test_modeling_colqwen2.py`
**Keywords extracted**: 142

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...loats_tensor, ids_tensor from transformers import BitsAndBytesConfig, is_torch_available from transformers.models.colq...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ClassVar`

Occurrences: 2

Context: ...en2 model."""  import unittest from typing import ClassVar  import pytest import torch from datasets import ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2Config`

Occurrences: 3

Context: ...ers.models.colqwen2.configuration_colqwen2 import ColQwen2Config from transformers.models.colqwen2.modeling_colqwe...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2ForRetrieval`

Occurrences: 5

Context: ...sformers.models.colqwen2.modeling_colqwen2 import ColQwen2ForRetrieval, ColQwen2ForRetrievalOutput from transformers.mod...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2ForRetrievalModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ColQwen2ForRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2ForRetrievalModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class ColQwen2ForRetrievalModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2ModelIntegrationTest`

Occurrences: 1

Context: ...ynamic(self):         pass   @require_torch class ColQwen2ModelIntegrationTest(unittest.TestCase):     model_name: ClassVar[str]...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ColQwen2Processor`

Occurrences: 3

Context: ...ormers.models.colqwen2.processing_colqwen2 import ColQwen2Processor from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...aset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_common import ModelTeste...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...nfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers impo...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch ColQwen2 model."""  import unittest from typing i...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...2ForRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `ColQwen2ForRetrie...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...   class ColQwen2ForRetrievalModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...l tester for `ColQwen2ForRetrieval`.     """      all_model_classes = (ColQwen2ForRetrieval,) if is_torch_available()...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...,             )             + 1         )         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...utils.rnn.pad_sequence(             pixel_values, batch_first=True         )  # (batch_size, max_num_patches, p...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `batch_images`

Occurrences: 4

Context: ...test")          # Preprocess the examples         batch_images = self.processor(images=ds["image"]).to(torch_dev...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `batch_queries`

Occurrences: 4

Context: ...ssor(images=ds["image"]).to(torch_device)         batch_queries = self.processor(text=ds["query"]).to(torch_devic...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vlm_config["visio...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._path": "Qwen/Qwen2-VL-2B-Instruct",             "bos_token_id": 0,             "eos_token_id": 1,             "...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ColQwen2Config, has_text_modality=False)      def...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...olQwen2ForRetrievalModelTester(self)         self.config_tester = ConfigTester(self, config_class=ColQwen2Config,...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import ClassVar  import pytest import torch from datasets import load_dataset  from tests.test_configuratio...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...    "Sahil-Kabir/colqwen2.5-v0.2-hf",             device_map=torch_device,             dtype=torch.bfloat16,  ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...": {                 "depth": 2,                 "embed_dim": 32,                 "hidden_act": "quick_gelu",...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `embedding_dim`

Occurrences: 5

Context: ...             "vocab_size": 99,         },         embedding_dim=32,         initializer_range=0.02,     ):       ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...config["vision_config"]["in_chans"]          self.encoder_seq_length = self.seq_length         self.use_cache = use_ca...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...uct",             "bos_token_id": 0,             "eos_token_id": 1,             "vision_start_token_id": 3,     ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `expected_scores`

Occurrences: 6

Context: ...               ],             }         )         expected_scores = torch.tensor(expectations.get_expectation(), dt...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...sts.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import BitsAndBytes...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...self):         self.processor = ColQwen2Processor.from_pretrained(self.model_name)      def tearDown(self):        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @require_bitsandbytes     @slow     de...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...lf.initializer_range = initializer_range      def get_config(self):         return ColQwen2Config(            ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...      expected_scores = torch.tensor(expectations.get_expectation(), dtype=scores.dtype)          assert torch.allc...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...l inputs["pixel_values"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=ColQwen2Config, has_text_modality=False)      def test_inputs_embeds(self):        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...                "embed_dim": 32,                 "hidden_act": "quick_gelu",                 "hidden_size": 64...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... 4,             "video_token_id": 5,             "hidden_size": 64,             "intermediate_size": 2,        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from transformers import BitsAndBytesConfig, is_t...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...f __init__(         self,         parent,         ignore_index=-100,         pad_token_id=2,         projector_h...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `image_embeddings`

Occurrences: 4

Context: ...         with torch.inference_mode():             image_embeddings = model(**batch_images).embeddings             qu...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `image_grid_thw`

Occurrences: 7

Context: ...ss you modified image size or patch size!         image_grid_thw = torch.tensor([1, 4, 4]).repeat(self.batch_size,...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...eature_layer = vision_feature_layer          self.image_size = 56         self.num_image_tokens = 4          s...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `image_token_id`

Occurrences: 5

Context: ...         "vision_start_token_id": 3,             "image_token_id": 4,             "video_token_id": 5,            ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `image_token_index`

Occurrences: 2

Context: ...     self.pad_token_id = pad_token_id          # `image_token_index` is set to 0 to pass "resize_embeddings" test, do...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ...               "patch_size": 14,                 "in_chans": 3,                 "spatial_merge_size": 1,    ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...vice)          # Run inference         with torch.inference_mode():             image_embeddings = model(**batch_i...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ... 99,         },         embedding_dim=32,         initializer_range=0.02,     ):         self.parent = parent        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...alues, image_grid_thw = config_and_inputs         input_ids = (             ids_tensor(                 shape...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `inputs_dict`

Occurrences: 8

Context: ...sion_start_token_id] = self.pad_token_id          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ... model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input_ids)              with torch.no_gra...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...": 5,             "hidden_size": 64,             "intermediate_size": 2,             "max_window_layers": 2,         ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...nsor from transformers import BitsAndBytesConfig, is_torch_available from transformers.models.colqwen2.configuration_c...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...ture_layer=-1,         projection_dim=32,         is_training=False,         use_cache=False,         vlm_confi...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...  import pytest import torch from datasets import load_dataset  from tests.test_configuration_common import Conf...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...alues, batch_first=True         )  # (batch_size, max_num_patches, pixel_values)          return config, pixel_valu...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...             "intermediate_size": 2,             "max_window_layers": 2,             "model_type": "qwen2_vl",       ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...              "hidden_size": 64,                 "mlp_ratio": 4,                 "num_heads": 4,             ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `model_class`

Occurrences: 9

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...Qwen2ModelIntegrationTest(unittest.TestCase):     model_name: ClassVar[str] = "vidore/colqwen2-v1.0-hf"      d...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...eddings = True      def setUp(self):         self.model_tester = ColQwen2ForRetrievalModelTester(self)         s...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...             "max_window_layers": 2,             "model_type": "qwen2_vl",             "num_attention_heads": ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...orm_eps": 1e-06,             "rope_parameters": {"mrope_section": [4, 6, 6], "rope_type": "default", "type": "def...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)      # overwri...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...           "model_type": "qwen2_vl",             "num_attention_heads": 2,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...raining          self.batch_size = 3         self.num_channels = vlm_config["vision_config"]["in_chans"]        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...                 "mlp_ratio": 4,                 "num_heads": 4,                 "patch_size": 14,           ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...           "num_attention_heads": 2,             "num_hidden_layers": 2,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ..._layer          self.image_size = 56         self.num_image_tokens = 4          self.seq_length = seq_length + self....

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "num_key_value_heads": 2,             "rms_norm_eps": 1e-06,          ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_passages`

Occurrences: 1

Context: ...ings=image_embeddings,         )  # (num_queries, num_passages)          assert scores.ndim == 2, f"Expected 2D ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...nputs are square images of the same size.         num_patches = (self.image_size // patch_size) ** 2         pi...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_patches_image_n`

Occurrences: 1

Context: ... )  # [(num_patches_image_0, pixel_values), ..., (num_patches_image_n, pixel_values)]         pixel_values = torch.nn.u...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...assage_embeddings=image_embeddings,         )  # (num_queries, num_passages)          assert scores.ndim == 2, ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...input_ids=input_ids, **inputs)[0]                 out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...            with torch.no_grad():                 out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ...alues)]         pixel_values = torch.nn.utils.rnn.pad_sequence(             pixel_values, batch_first=True      ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         pad_token_id=2,         projector_hidden_act="gelu",         s...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `passage_embeddings`

Occurrences: 2

Context: ...   query_embeddings=query_embeddings,             passage_embeddings=image_embeddings,         )  # (num_queries, num_...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...                 "num_heads": 4,                 "patch_size": 14,                 "in_chans": 3,             ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...es = (self.image_size // patch_size) ** 2         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...urn config, pixel_values, image_grid_thw      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `projection_dim`

Occurrences: 3

Context: ...efault",         vision_feature_layer=-1,         projection_dim=32,         is_training=False,         use_cache=...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `projector_hidden_act`

Occurrences: 3

Context: ...gnore_index=-100,         pad_token_id=2,         projector_hidden_act="gelu",         seq_length=11,         vision_fea...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...port unittest from typing import ClassVar  import pytest import torch from datasets import load_dataset  f...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...ame,             dtype=torch.float16,             quantization_config=BitsAndBytesConfig(load_in_8bit=True),         )....

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `query_embeddings`

Occurrences: 6

Context: ...gs = model(**batch_images).embeddings             query_embeddings = model(**batch_queries).embeddings          # Co...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...  "embed_dim": 32,                 "hidden_act": "quick_gelu",                 "hidden_size": 64,             ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...tions,     cleanup,     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.image_token_ind...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...grad():                 outputs = model(**inputs, return_dict=True)              self.assertIsInstance(outputs,...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "rms_norm_eps": 1e-06,             "rope_parameters": {"mrope_s...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...,             "rms_norm_eps": 1e-06,             "rope_parameters": {"mrope_section": [4, 6, 6], "rope_type": "defa...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ... "rope_parameters": {"mrope_section": [4, 6, 6], "rope_type": "default", "type": "default"},             "sli...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `score_retrieval`

Occurrences: 2

Context: ... retrieval scores         scores = self.processor.score_retrieval(             query_embeddings=query_embeddings,  ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...d=2,         projector_hidden_act="gelu",         seq_length=11,         vision_feature_select_strategy="defau...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...se ()      test_resize_embeddings = True      def setUp(self):         self.model_tester = ColQwen2ForRet...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...ype": "default", "type": "default"},             "sliding_window": 32768,             "tie_word_embeddings": True,...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...,                 "in_chans": 3,                 "spatial_merge_size": 1,                 "temporal_patch_size": 2,   ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...ocessor.from_pretrained(self.model_name)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...        "spatial_merge_size": 1,                 "temporal_patch_size": 2,             },             "vision_end_token...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_colqwen2_forward_inputs`

Occurrences: 1

Context: ... out_ids))      @slow     @require_vision     def test_colqwen2_forward_inputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...rch from datasets import load_dataset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ColQwen2Config, has_text_modality=False)      def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...models require pixel_values to be present     def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_model_integration_test`

Occurrences: 1

Context: ...rue)      @require_bitsandbytes     @slow     def test_model_integration_test(self):         """         Test if the model is a...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_model_integration_test_2`

Occurrences: 1

Context: ...xpected_scores}, got {scores}"      @slow     def test_model_integration_test_2(self):         """         Test if the model is a...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...est versions of Qwen2-VL. Skip for now.")     def test_model_parallelism(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...nfiguration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...rRetrieval,) if is_torch_available() else ()      test_resize_embeddings = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...ne`")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass   @require_torch class ColQwe...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...2 requires `attention_mask is not None`")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip(reason="P...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...lqwen2 import ColQwen2Processor from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `tests.test_configuration_common`

Occurrences: 1

Context: ...ort torch from datasets import load_dataset  from tests.test_configuration_common import ConfigTester from tests.test_modeling_comm...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `tests.test_modeling_common`

Occurrences: 1

Context: ...est_configuration_common import ConfigTester from tests.test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...            "sliding_window": 32768,             "tie_word_embeddings": True,             "vision_config": {           ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `torch`

Occurrences: 21

Context: ...from typing import ClassVar  import pytest import torch from datasets import load_dataset  from tests.tes...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...s `attention_mask is not None`")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ... require_torch,     require_vision,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... ModelTesterMixin, floats_tensor, ids_tensor from transformers import BitsAndBytesConfig, is_torch_available fro...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `transformers.models.colqwen2.configuration_colqwen2`

Occurrences: 1

Context: ...mport BitsAndBytesConfig, is_torch_available from transformers.models.colqwen2.configuration_colqwen2 import ColQwen2Config from transformers.models.co...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `transformers.models.colqwen2.modeling_colqwen2`

Occurrences: 1

Context: ...configuration_colqwen2 import ColQwen2Config from transformers.models.colqwen2.modeling_colqwen2 import ColQwen2ForRetrieval, ColQwen2ForRetrieval...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `transformers.models.colqwen2.processing_colqwen2`

Occurrences: 1

Context: ...wen2ForRetrieval, ColQwen2ForRetrievalOutput from transformers.models.colqwen2.processing_colqwen2 import ColQwen2Processor from transformers.testin...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...processing_colqwen2 import ColQwen2Processor from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...from_pretrained("Sahil-Kabir/colqwen2.5-v0.2-hf", trust_remote_code=True)          # Load the test dataset         ds...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... PyTorch ColQwen2 model."""  import unittest from typing import ClassVar  import pytest import torch from ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `unittest`

Occurrences: 6

Context: ... suite for the PyTorch ColQwen2 model."""  import unittest from typing import ClassVar  import pytest import...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ection_dim=32,         is_training=False,         use_cache=False,         vlm_config={             "_name_or...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `video_token_id`

Occurrences: 4

Context: ... 3,             "image_token_id": 4,             "video_token_id": 5,             "hidden_size": 64,             "...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...        "tie_word_embeddings": True,             "vision_config": {                 "depth": 2,                 "...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_end_token_id`

Occurrences: 1

Context: ...poral_patch_size": 2,             },             "vision_end_token_id": 151653,             "vision_token_id": 151654, ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_feature_layer`

Occurrences: 3

Context: ...vision_feature_select_strategy="default",         vision_feature_layer=-1,         projection_dim=32,         is_trainin...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 3

Context: ...hidden_act="gelu",         seq_length=11,         vision_feature_select_strategy="default",         vision_feature_layer=-1,      ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...": 0,             "eos_token_id": 1,             "vision_start_token_id": 3,             "image_token_id": 4,            ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vision_token_id`

Occurrences: 1

Context: ...      "vision_end_token_id": 151653,             "vision_token_id": 151654,             "vocab_size": 99,         }...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vlm_config`

Occurrences: 17

Context: ..._training=False,         use_cache=False,         vlm_config={             "_name_or_path": "Qwen/Qwen2-VL-2B-...

[View in documentation](test_modeling_colqwen2.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...          "vision_token_id": 151654,             "vocab_size": 99,         },         embedding_dim=32,       ...

[View in documentation](test_modeling_colqwen2.py_docs.md)

