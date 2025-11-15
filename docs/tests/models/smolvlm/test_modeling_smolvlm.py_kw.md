# Keywords: test_modeling_smolvlm.py

**File**: `tests/models/smolvlm/test_modeling_smolvlm.py`
**Keywords extracted**: 155

---

## Keyword Index

### `AutoConfig`

Occurrences: 6

Context: ...n_encoder(self):         from transformers import AutoConfig         from transformers.integrations.executorch...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort parameterized  from transformers import (     AutoProcessor,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ...l."""  import copy import unittest from io import BytesIO  import pytest import requests from parameterized...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ExecuTorch`

Occurrences: 3

Context: ...ther flash attention is used or not         # For ExecuTorch, flash attention is not supported, so the way of ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ExportedProgram`

Occurrences: 3

Context: ...f.assertIsInstance(exported_program, torch.export.ExportedProgram)      @slow     def test_export_smolvlm_connector...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...ort torch      from transformers import (         GenerationConfig,         SmolVLMConfig,         SmolVLMForConditi...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `Image`

Occurrences: 2

Context: ... )  if is_vision_available():     from PIL import Image   class SmolVLMVisionText2TextModelTester:     de...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SmolVLM model."""  import copy import unittest fr...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `SmolVLMForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...inputs_dict, model_class))   @require_torch class SmolVLMForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `SmolVLMForConditionalGenerationModelTest`

Occurrences: 1

Context: ...inputs_dict, model_class))   @require_torch class SmolVLMForConditionalGenerationModelTest(GenerationTesterMixin, ModelTesterMixin, unittest...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `SmolVLMModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class SmolVLMModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `SmolVLMVisionText2TextModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class SmolVLMVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...class SmolVLMModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `SmolVLM`.     """...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `TorchExportableModuleForVLM`

Occurrences: 6

Context: ... from transformers.integrations.executorch import TorchExportableModuleForVLM          model_id = "HuggingFaceTB/SmolVLM2-256M-...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     with self.assertRaisesRegex(                 ValueError,                 "Asking to pad the embedding mat...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... class SmolVLMVisionText2TextModelTester:     def __init__(         self,         parent,         is_trainin...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ate(             self.video_messages,             add_generation_prompt=True,             tokenize=True,             retu...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     all_generative_model_classes = (SmolVLMForConditionalGeneration,) if is_torch_...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `all_model_classes`

Occurrences: 6

Context: ... """     Model tester for `SmolVLM`.     """      all_model_classes = (SmolVLMModel,) if is_torch_available() else ()...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  # Create inputs         inputs = self.processor.apply_chat_template(             self.video_messages,             add...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `assistant_type`

Occurrences: 1

Context: ...est_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      # We need to override as we n...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...ze": 32,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ..._tokens_per_batch:] = self.image_token_id         attention_mask = input_ids.ne(1).to(torch_device)         inputs...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...onfig.use_cache = True         config.text_config.attn_implementation = "sdpa"          generation_config = GenerationC...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...okens=9)         generated_texts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...        parent,         is_training=True,         batch_size=2,         scale_factor=2,         num_images=2, ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...1e-6,             "pad_token_id": 2,             "bos_token_id": 0,             "eos_token_id": 1,             "...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `cache_config`

Occurrences: 1

Context: ...static",             max_length=1234,             cache_config={                 "batch_size": 1,               ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...onConfig(             use_cache=True,             cache_implementation="static",             max_length=1234,           ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `cloned_embeddings`

Occurrences: 8

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...fig_class=SmolVLMConfig, has_text_modality=False, common_properties=["image_token_id"]         )      def test_config...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=SmolVLMConfig, has_text_modality=False, common_pr...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...lVLMVisionText2TextModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Sm...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `copy`

Occurrences: 9

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...odel.image_token_id              # make sure that decoder_input_ids are resized as well             if "decoder_input...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...t",             dtype=torch.bfloat16,             device_map="auto",         )          # Create inputs       ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...": 2,             "bos_token_id": 0,             "eos_token_id": 1,             "image_token_id": 57,           ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `expected_generated_text`

Occurrences: 4

Context: ...generated_ids, skip_special_tokens=True)          expected_generated_text = "\n\n\n\nIn this image, we see a view of the St...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `export_connector`

Occurrences: 1

Context: ...del)         exported_program = exportable_module.export_connector()         self.assertIsInstance(exported_program,...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `export_text_decoder`

Occurrences: 1

Context: ...del)         exported_program = exportable_module.export_text_decoder()         self.assertIsInstance(exported_program,...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `export_vision_encoder`

Occurrences: 1

Context: ...del)         exported_program = exportable_module.export_vision_encoder()         self.assertIsInstance(exported_program,...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `exportable_module`

Occurrences: 6

Context: ...32,             config=config,         )          exportable_module = TorchExportableModuleForVLM(model)         expo...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `exported_program`

Occurrences: 6

Context: ...dule = TorchExportableModuleForVLM(model)         exported_program = exportable_module.export_vision_encoder()      ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("HuggingFaceTB/SmolVLM2-256M-Video-Instruct")    ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     def test_integration_test(se...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...vice=torch_device, dtype=torch.bfloat16)          generated_ids = model.generate(**inputs, max_new_tokens=9)     ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `generated_texts`

Occurrences: 4

Context: ...odel.generate(**inputs, max_new_tokens=9)         generated_texts = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...text_config.attn_implementation = "sdpa"          generation_config = GenerationConfig(             use_cache=True,  ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...g         self.text_config = text_config      def get_config(self):         return SmolVLMConfig(             ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...odel, which is designed',             }         ).get_expectation()  # fmt: skip         self.assertEqual(generated...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `get_output_embeddings`

Occurrences: 5

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...er(             self, config_class=SmolVLMConfig, has_text_modality=False, common_properties=["image_token_id"]      ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...e": 16,             "patch_size": 4,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...um_images=2,         vision_config={             "image_size": 16,             "patch_size": 4,             "h...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `image_token_id`

Occurrences: 16

Context: ...": 0,             "eos_token_id": 1,             "image_token_id": 57,             "tie_word_embeddings": False,  ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...           "attention_dropout": 0.1,             "initializer_range": 0.02,         },         text_config={         ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `inputs_dict`

Occurrences: 24

Context: ...n_mask = input_ids.ne(1).to(torch_device)         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 32,             "dropout": 0.1,             "at...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `is_flaky`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     is_flaky,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...from transformers import (     AutoProcessor,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...f __init__(         self,         parent,         is_training=True,         batch_size=2,         scale_factor=...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ... (     AutoProcessor,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...                "batch_size": 1,                 "max_cache_len": 1234,             },         )          # Load ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...       cache_implementation="static",             max_length=1234,             cache_config={                 ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=9)         generated_texts = self.processor.batch...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...2,             "hidden_act": "silu",             "max_position_embeddings": 256,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `model_class`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             config = c...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `model_embed`

Occurrences: 28

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...torch import TorchExportableModuleForVLM          model_id = "HuggingFaceTB/SmolVLM2-256M-Video-Instruct"   ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...eddings = True      def setUp(self):         self.model_tester = SmolVLMVisionText2TextModelTester(self)        ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `model_vocab_size`

Occurrences: 51

Context: ... False:                 model.eval()              model_vocab_size = config.text_config.vocab_size             # Ret...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `models_equal`

Occurrences: 6

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `n_image_tokens_per_batch`

Occurrences: 2

Context: ... set the last n tokens to the image token         n_image_tokens_per_batch = self.seq_length         input_ids[:, -n_image_t...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `n_images`

Occurrences: 8

Context: ...clamp_(max=model_vocab_size - 15 - 2)             n_images = self.model_tester.num_images * self.model_teste...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 32,        ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...": 4,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `num_images`

Occurrences: 9

Context: ...    batch_size=2,         scale_factor=2,         num_images=2,         vision_config={             "image_siz...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 2,             "num_key_value_heads": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `original_config`

Occurrences: 12

Context: ...def test_resize_tokens_embeddings(self):         (original_config, inputs_dict) = self.model_tester.prepare_config_...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `output_embeds`

Occurrences: 16

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pad_to_multiple`

Occurrences: 2

Context: ...   # Check that resizing a model to a multiple of pad_to_multiple leads to a model of exactly that size            ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 10

Context: ...el.resize_token_embeddings(model_vocab_size + 10, pad_to_multiple_of=1)             self.assertTrue(model.config.text_...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...2,             "rms_norm_eps": 1e-6,             "pad_token_id": 2,             "bos_token_id": 0,             "...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...mport BytesIO  import pytest import requests from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...nfig={             "image_size": 16,             "patch_size": 4,             "hidden_size": 32,             "...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = {"image-text-to-text": SmolVLMForConditionalGen...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...cale_factor=self.scale_factor,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 5

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...py import unittest from io import BytesIO  import pytest import requests from parameterized import paramet...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `requests`

Occurrences: 2

Context: ...test from io import BytesIO  import pytest import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...     Expectations,     cleanup,     is_flaky,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `resize_token_embeddings`

Occurrences: 20

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...ompt=True,             tokenize=True,             return_dict=True,             return_tensors="pt",         )....

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...inputs = self.processor(text=text, images=images, return_tensors="pt", padding=True)         inputs.to(device=torc...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "rms_norm_eps": 1e-6,             "pad_token_id": 2,           ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       "tie_word_embeddings": False,             "rope_theta": 10000.0,             "sliding_window": 32,     ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Model does not supp...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `scale_factor`

Occurrences: 6

Context: ...  is_training=True,         batch_size=2,         scale_factor=2,         num_images=2,         vision_config={ ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...    self.scale_factor = scale_factor         self.seq_length = (             int(((vision_config["image_size"]...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...se ()      test_resize_embeddings = True      def setUp(self):         self.model_tester = SmolVLMVisionT...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...exts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)          expected_generated_text = "\n\n\n\...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...,             "rope_theta": 10000.0,             "sliding_window": 32,             "attention_dropout": 0.0,      ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `target_dimension`

Occurrences: 6

Context: ...leads to a model of exactly that size             target_dimension = 128             model_embed = model.resize_toke...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...             ],             },         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...leaving out image tokens, FIXME raushan")     def test_assisted_decoding_matches_greedy_search(self, assistant_type):         pass      # We nee...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._properties=["image_token_id"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...bones has only eager/FA2 attention"     )     def test_eager_matches_sdpa_generate(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_export_smolvlm_connector`

Occurrences: 1

Context: ... torch.export.ExportedProgram)      @slow     def test_export_smolvlm_connector(self):         from transformers import AutoConfi...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_export_smolvlm_text_decoder`

Occurrences: 1

Context: ... torch.export.ExportedProgram)      @slow     def test_export_smolvlm_text_decoder(self):         from transformers import AutoConfi...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_export_smolvlm_vision_encoder`

Occurrences: 1

Context: ...s[0], expected_generated_text)      @slow     def test_export_smolvlm_vision_encoder(self):         from transformers import AutoConfi...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_flash_attn_2_inference_padding_right`

Occurrences: 2

Context: ...n="Model does not support padding right")     def test_flash_attn_2_inference_padding_right(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_generate_methods_with_logits_to_keep`

Occurrences: 2

Context: ...laky(description="TODO: check why flaky")     def test_generate_methods_with_logits_to_keep(self):         super().test_generate_methods_with...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...     @unittest.skip(reason="Unsupported")     def test_generate_with_static_cache(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_integration_test`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_integration_test(self):         model = SmolVLMForConditionalGener...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_integration_test_video`

Occurrences: 1

Context: ...s[0], expected_generated_text)      @slow     def test_integration_test_video(self):         model = SmolVLMForConditionalGener...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...olVLMModel,) if is_torch_available() else ()      test_resize_embeddings = True      def setUp(self):         self.model_t...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 2

Context: ...ch that the image token is the last token     def test_resize_embeddings_untied(self):         (original_config, inputs_dict) = s...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...ch that the image token is the last token     def test_resize_tokens_embeddings(self):         (original_config, inputs_dict) = s...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 2

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 2

Context: ...ile not yet supported in SmolVLM models")     def test_sdpa_can_dispatch_on_flash(self):         pass      # We need to override as...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...with_logits_to_keep()      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="U...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `text_config`

Occurrences: 35

Context: ...    "initializer_range": 0.02,         },         text_config={             "vocab_size": 100,             "hid...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `text_decoder`

Occurrences: 2

Context: ...el.generation_config = generation_config          text_decoder = model.model.text_model         text_decoder.eva...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `text_model`

Occurrences: 2

Context: ...    config=config,         )          model.model.text_model.generation_config = generation_config          te...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...1,             "image_token_id": 57,             "tie_word_embeddings": False,             "rope_theta": 10000.0,      ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `torch`

Occurrences: 11

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import (         Generatio...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...et supported in SmolVLM models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...p,     is_flaky,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...sts from parameterized import parameterized  from transformers import (     AutoProcessor,     is_torch_availabl...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 3

Context: ... from transformers import AutoConfig         from transformers.integrations.executorch import TorchExportableModuleForVLM          model...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `unittest`

Occurrences: 16

Context: ...the PyTorch SmolVLM model."""  import copy import unittest from io import BytesIO  import pytest import requ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...     "attention_dropout": 0.0,         },         use_cache=False,         tie_word_embeddings=False,        ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `video_messages`

Occurrences: 2

Context: ...  ).content             )         )          self.video_messages = [             {                 "role": "user",...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...    scale_factor=2,         num_images=2,         vision_config={             "image_size": 16,             "patc...

[View in documentation](test_modeling_smolvlm.py_docs.md)

### `vocab_size`

Occurrences: 28

Context: ...02,         },         text_config={             "vocab_size": 100,             "hidden_size": 64,            ...

[View in documentation](test_modeling_smolvlm.py_docs.md)

