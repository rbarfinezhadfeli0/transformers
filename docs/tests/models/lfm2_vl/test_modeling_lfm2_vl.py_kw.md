# Keywords: test_modeling_lfm2_vl.py

**File**: `tests/models/lfm2_vl/test_modeling_lfm2_vl.py`
**Keywords extracted**: 139

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ... pytest import requests  from transformers import AutoProcessor, is_torch_available from transformers.models.lfm2...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ...l."""  import math import unittest from io import BytesIO  import pytest import requests  from transformers...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `CausalLMModelTester`

Occurrences: 2

Context: ...vision_available  from ...causal_lm_tester import CausalLMModelTester from ...generation.test_utils import GenerationTe...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...MModelTester from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Image`

Occurrences: 3

Context: ...r   if is_vision_available():     from PIL import Image  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2HybridConvCache`

Occurrences: 6

Context: ...rom transformers.models.lfm2.modeling_lfm2 import Lfm2HybridConvCache   class Lfm2VlModelTester(CausalLMModelTester):  ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2VlConfig`

Occurrences: 4

Context: ...):     import torch      from transformers import Lfm2VlConfig, Lfm2VlForConditionalGeneration, Lfm2VlModel     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2VlForConditionalGeneration`

Occurrences: 8

Context: ...ansformers.models.lfm2_vl.modeling_lfm2_vl import Lfm2VlForConditionalGeneration from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2VlForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...torch_accelerator @require_read_token @slow class Lfm2VlForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2VlModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Lfm2VlModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `Lfm2VlModelTester`

Occurrences: 3

Context: ....modeling_lfm2 import Lfm2HybridConvCache   class Lfm2VlModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_vision_availab...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (Lfm2VlModel, Lfm2VlFor...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e(cache2, Lfm2HybridConvCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...m_class = Lfm2VlForConditionalGeneration      def __init__(         self,         parent,         is_trainin...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ..._values.conv_cache[i].shape, conv_shape)      def _check_caches_are_equal(self, cache1: Lfm2HybridConvCache, cache2: Lfm2Hy...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...n_properties=common_properties         )      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (Lfm2VlModel, Lfm2VlForConditionalGeneration) i...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...             "layer_norm_eps": 1e-6,             "attention_dropout": 0.0,         },         text_config={          ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...mage_seq_length :] = self.image_token_id          attention_mask = input_ids.ne(1).to(torch_device)         inputs...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...le():         config_class = Lfm2VlConfig         base_model_class = Lfm2VlModel         causal_lm_class = Lfm2VlFor...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...e=False)         generated_texts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...        parent,         is_training=True,         batch_size=2,         scale_factor=2,         num_images=2, ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `block_multiple_of`

Occurrences: 1

Context: ...alse,             "conv_L_cache": 3,             "block_multiple_of": 2,             "full_attn_idxs": [0],         }...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ... 100,             "pad_token_id": 0,             "bos_token_id": 1,             "eos_token_id": 2,             "...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...ig         base_model_class = Lfm2VlModel         causal_lm_class = Lfm2VlForConditionalGeneration      def __init_...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ....import_utils import is_vision_available  from ...causal_lm_tester import CausalLMModelTester from ...generation.tes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `common_properties`

Occurrences: 3

Context: ...lf.model_tester = Lfm2VlModelTester(self)         common_properties = ["image_token_id", "projector_hidden_size"]    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...odelTester):     if is_torch_available():         config_class = Lfm2VlConfig         base_model_class = Lfm2VlM...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ..._token_id", "projector_hidden_size"]         self.config_tester = ConfigTester(             self, config_class=Lf...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `conv_bias`

Occurrences: 1

Context: ...            "rope_theta": 1000000.0,             "conv_bias": False,             "conv_L_cache": 3,          ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `conv_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_cache[i].shape, conv_shape)      def _check_caches_are_...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...ch_size, num_heads, seq_length, head_dim)         conv_shape = (batch_size, config.hidden_size, config.conv_L_...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...B",             dtype=torch.bfloat16,             device_map="auto",         )          # Create inputs       ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...ids = model.generate(**inputs, max_new_tokens=20, do_sample=False)         generated_texts = self.processor.b...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `downsample_factor`

Occurrences: 5

Context: ...[0],         },         image_token_id=4,         downsample_factor=4,         projector_hidden_size=32,     ):      ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...": 0,             "bos_token_id": 1,             "eos_token_id": 2,             "tie_word_embeddings": True,    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `expected_generated_text`

Occurrences: 6

Context: ...generated_ids, skip_special_tokens=True)          expected_generated_text = "In this image, we see a cat and a dog lying on...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_vision_available():     from ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("LiquidAI/LFM2-VL-1.6B")         self.processor.t...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...layers):             if config.layer_types[i] == "full_attention":                 self.assertEqual(past_key_value...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `full_attn_idxs`

Occurrences: 1

Context: ...             "block_multiple_of": 2,             "full_attn_idxs": [0],         },         image_token_id=4,      ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_integration_test(self):      ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...      "patch_size": 4,             "hidden_act": "gelu_pytorch_tanh",             "layer_norm_eps": 1e-6,            ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...vice=torch_device, dtype=torch.bfloat16)          generated_ids = model.generate(**inputs, max_new_tokens=20, do_...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `generated_texts`

Occurrences: 6

Context: ...puts, max_new_tokens=20, do_sample=False)         generated_texts = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...n_size         self.image_seq_length = 4      def get_config(self):         return Lfm2VlConfig(             v...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter(             self, config_class=Lfm2VlConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...nvCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `height_patches`

Occurrences: 1

Context: ...ze * patch_size])          # Spatial shapes: one (height_patches, width_patches) per image         patches = int(m...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...s": 16,             "patch_size": 4,             "hidden_act": "gelu_pytorch_tanh",             "layer_norm_ep...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...um_images=2,         vision_config={             "hidden_size": 32,             "intermediate_size": 37,       ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ..._hidden_size = projector_hidden_size         self.image_seq_length = 4      def get_config(self):         return Lfm...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...        "full_attn_idxs": [0],         },         image_token_id=4,         downsample_factor=4,         projector...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...slow,     torch_device, ) from transformers.utils.import_utils import is_vision_available  from ...causal_lm_tes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ... pixel_attention_mask = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...n_mask = input_ids.ne(1).to(torch_device)         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...fig={             "hidden_size": 32,             "intermediate_size": 37,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...requests  from transformers import AutoProcessor, is_torch_available from transformers.models.lfm2_vl.modeling_lfm2_vl...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...f __init__(         self,         parent,         is_training=True,         batch_size=2,         scale_factor=...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ce, ) from transformers.utils.import_utils import is_vision_available  from ...causal_lm_tester import CausalLMModelTes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[i].shape, attention_shape)                 self.a...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...  "hidden_act": "gelu_pytorch_tanh",             "layer_norm_eps": 1e-6,             "attention_dropout": 0.0,    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...(config.num_hidden_layers):             if config.layer_types[i] == "full_attention":                 self.asse...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `math`

Occurrences: 2

Context: ...""Testing suite for the LFM2-VL model."""  import math import unittest from io import BytesIO  import py...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=20, do_sample=False)         generated_texts = se...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "max_position_embeddings": 100,             "pad_token_id": 0,            ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = Lfm2VlModelTester(self)         common_properti...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      model_tester_class = Lfm2VlModelTester     _is_composite = True     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 2,             "num_channels": 3,             "...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...           "num_attention_heads": 2,             "num_channels": 3,             "num_patches": 16,             "...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...            "intermediate_size": 37,             "num_hidden_layers": 2,             "num_attention_heads": 2,       ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_images`

Occurrences: 7

Context: ...    batch_size=2,         scale_factor=2,         num_images=2,         vision_config={             "hidden_si...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "max_position_embeddings": 100, ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...": 2,             "num_channels": 3,             "num_patches": 16,             "patch_size": 4,             "h...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...     "max_position_embeddings": 100,             "pad_token_id": 0,             "bos_token_id": 1,             "...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...I/LFM2-VL-1.6B")         self.processor.tokenizer.padding_side = "left"         self.image = Image.open(        ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...": 3,             "num_patches": 16,             "patch_size": 4,             "hidden_act": "gelu_pytorch_tanh...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `pixel_attention_mask`

Occurrences: 5

Context: ...k: mark all patches as valid (no padding)         pixel_attention_mask = torch.ones((self.num_images, 64), dtype=torch.l...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...h_size = self.vision_config["patch_size"]         pixel_values = floats_tensor([self.num_images, 64, 3 * patch_s...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...ze=self.projector_hidden_size,         )      def prepare_config_and_inputs(self):         # Create dummy pixel values: [num_...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...es, spatial_shapes, pixel_attention_mask      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `projector_hidden_size`

Occurrences: 6

Context: ..._token_id=4,         downsample_factor=4,         projector_hidden_size=32,     ):         super().__init__(parent)      ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...th import unittest from io import BytesIO  import pytest import requests  from transformers import AutoPro...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `requests`

Occurrences: 3

Context: ...test from io import BytesIO  import pytest import requests  from transformers import AutoProcessor, is_torch...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...inputs = self.processor(text=text, images=images, return_tensors="pt")         inputs.to(device=torch_device, dtyp...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...        "tie_word_embeddings": True,             "rope_theta": 1000000.0,             "conv_bias": False,     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(         "Lfm2 backbone alt...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `scale_factor`

Occurrences: 3

Context: ...  is_training=True,         batch_size=2,         scale_factor=2,         num_images=2,         vision_config={ ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...    input_ids = ids_tensor([self.batch_size, self.seq_length], config.text_config.vocab_size - 2) + 1         ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...m2VlModelTester     _is_composite = True      def setUp(self):         self.model_tester = Lfm2VlModelTes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...exts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)          expected_generated_text = "In this...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `spatial_shapes`

Occurrences: 5

Context: ...mage         patches = int(math.sqrt(64))         spatial_shapes = torch.tensor([[patches, patches]] * self.num_im...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...       ).content             )         )      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...only returned for attention layers"     )     def test_attention_outputs(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...conv_cache[idx], cache2.conv_cache[idx])      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_integration_test`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_integration_test(self):         model = Lfm2VlForConditionalGenera...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_integration_test_batched`

Occurrences: 1

Context: ...rated_texts[0], expected_generated_text)      def test_integration_test_batched(self):         model = Lfm2VlForConditionalGenera...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_integration_test_high_resolution`

Occurrences: 1

Context: ...rated_texts[0], expected_generated_text)      def test_integration_test_high_resolution(self):         model = Lfm2VlForConditionalGenera...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...    )     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass   @require_torch_accelerator ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ter import CausalLMModelTester from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... Lfm2VlForConditionalGeneration from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...     "attention_dropout": 0.0,         },         text_config={             "vocab_size": 100,             "hid...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...": 1,             "eos_token_id": 2,             "tie_word_embeddings": True,             "rope_theta": 1000000.0,     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `torch`

Occurrences: 14

Context: ...import Image  if is_torch_available():     import torch      from transformers import Lfm2VlConfig, Lfm2V...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ic address for conv cache"     )     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...port BytesIO  import pytest import requests  from transformers import AutoProcessor, is_torch_available from tra...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `transformers.models.lfm2.modeling_lfm2`

Occurrences: 1

Context: ...2VlForConditionalGeneration, Lfm2VlModel     from transformers.models.lfm2.modeling_lfm2 import Lfm2HybridConvCache   class Lfm2VlModelTes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `transformers.models.lfm2_vl.modeling_lfm2_vl`

Occurrences: 1

Context: ...ers import AutoProcessor, is_torch_available from transformers.models.lfm2_vl.modeling_lfm2_vl import Lfm2VlForConditionalGeneration from transf...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fm2_vl import Lfm2VlForConditionalGeneration from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils.import_utils import is_vision_available  from ...causal_lm_tes...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...ite for the LFM2-VL model."""  import math import unittest from io import BytesIO  import pytest import requ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[i].shape, attention_shape)             else:     ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...    scale_factor=2,         num_images=2,         vision_config={             "hidden_size": 32,             "int...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ....0,         },         text_config={             "vocab_size": 100,             "hidden_size": 32,            ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

### `width_patches`

Occurrences: 1

Context: ...)          # Spatial shapes: one (height_patches, width_patches) per image         patches = int(math.sqrt(64))  ...

[View in documentation](test_modeling_lfm2_vl.py_docs.md)

