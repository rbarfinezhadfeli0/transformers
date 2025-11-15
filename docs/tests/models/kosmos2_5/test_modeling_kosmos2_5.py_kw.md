# Keywords: test_modeling_kosmos2_5.py

**File**: `tests/models/kosmos2_5/test_modeling_kosmos2_5.py`
**Keywords extracted**: 176

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...ed import parameterized  from transformers import AutoProcessor, Kosmos2_5Config from transformers.models.kosmos2...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...n_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Image`

Occurrences: 4

Context: ...l   if is_vision_available():     from PIL import Image   class Kosmos2_5VisionModelTester:     def __ini...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `ImageToTextPipelineTests`

Occurrences: 1

Context: ...   ):         return pipeline_test_casse_name == "ImageToTextPipelineTests"      def _prepare_for_class(self, inputs_dict, m...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ForConditionalGeneration`

Occurrences: 9

Context: ...):     import torch      from transformers import Kosmos2_5ForConditionalGeneration, Kosmos2_5Model   if is_vision_available():     f...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ModelIntegrationTest`

Occurrences: 1

Context: ...   )   @require_vision @require_torch @slow class Kosmos2_5ModelIntegrationTest(unittest.TestCase):     # This variable is used t...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Kosmos2_5ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5ModelTester`

Occurrences: 2

Context: ..._mask}         return config, inputs_dict   class Kosmos2_5ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5TextModelTester`

Occurrences: 2

Context: ...tches}         return config, inputs_dict   class Kosmos2_5TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Kosmos2_5VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch KOSMOS-2.5 model."""  import copy import inspect ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...l = model_class(config)             with tempfile.TemporaryDirectory() as d:                 model.save_pretrained(d) ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Kosmos2_5Model, Kosmos...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...Image   class Kosmos2_5VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ...casse_name == "ImageToTextPipelineTests"      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `_prepare_image_embeds_position_mask`

Occurrences: 3

Context: ...input_ids = inputs_dict["input_ids"]          def _prepare_image_embeds_position_mask(input_ids, pad_size):             image_embeds_po...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     all_generative_model_classes = (Kosmos2_5ForConditionalGeneration,) if is_torc...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Kosmos2_5Model, Kosmos2_5ForConditionalGenerat...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...from reloaded")                     torch.testing.assert_close(                         v,                      ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...num_attention_heads=4,         dropout=0,         attention_dropout=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...       layers=self.num_hidden_layers,             attention_heads=self.num_attention_heads,             dropout=sel...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...s         inputs_dict = {"input_ids": input_ids, "attention_mask": input_mask}         return config, inputs_dict ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...      repo, device_map=torch_device, dtype=dtype, attn_implementation="eager"         )         processor = AutoProcess...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ration_outputs         generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=6,         image_size=32,         patch_size=4,  ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.seq_length = self.text_model_te...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `common`

Occurrences: 1

Context: ...fos["missing_keys"], set())      # overwrite from common in order to use `self.model_tester.text_model_tes...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...  self,         pipeline_test_casse_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ..._tester = Kosmos2_5ModelTester(self)         self.config_tester = ConfigTester(self, config_class=Kosmos2_5Config...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ery_num=self.latent_query_num,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `cuda_compute_capability_major_version`

Occurrences: 6

Context: ...ardware we get different logits / generations     cuda_compute_capability_major_version = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...onalGeneration.from_pretrained(             repo, device_map=torch_device, dtype=dtype, attn_implementation="e...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             embed_dim=self.hidden_size,             ffn_dim=self.ffn_di...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["input_ids"]             self.assertListEqual(...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...              self.model_tester,                 "expected_num_hidden_layers",                 self.model_tester.text_model_te...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester,    ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `ffn_dim`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         ffn_dim=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_FA2(self):         url = "...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `flattened_patches`

Occurrences: 14

Context: ...     def prepare_config_and_inputs(self):         flattened_patches = floats_tensor([self.batch_size, self.seq_length...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...              model_reloaded, infos = model_class.from_pretrained(d, output_loading_info=True)                 # Ch...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `generated_ids`

Occurrences: 9

Context: ...           max_new_tokens=1024,         )         generated_ids = generation_outputs         generated_text = pro...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `generated_text`

Occurrences: 14

Context: ...       generated_ids = generation_outputs         generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `generation_outputs`

Occurrences: 2

Context: ...uts["flattened_patches"].to(model.dtype)          generation_outputs = model.generate(             **inputs,          ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...tch_embed_hidden_size + 2])         config = self.get_config()          return config, flattened_patches      ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...uda_compute_capability_major_version = torch.cuda.get_device_capability()[0]      def run_example(self, prompt, image, mo...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         intermediate_size=64,         num_hid...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `image_embeds`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.image_embeds.shape,             (                 self.text_mo...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 21

Context: ...ter.prepare_config_and_inputs()          # build `image_embeds_position_mask`         image_embeds_position_mask = torch.zeros...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...lf,         parent,         batch_size=6,         image_size=32,         patch_size=4,         num_channels=3,...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ...ig, flattened_patches = config_and_inputs         inputs_dict = {"flattened_patches": flattened_patches}       ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `inspect`

Occurrences: 2

Context: ... PyTorch KOSMOS-2.5 model."""  import copy import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...is_training=True,         hidden_size=32,         intermediate_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...):         if is_torch_available() and torch.cuda.is_available():             # 8 is for A100 / A10 and 7 for T4...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ... pipeline for this model needs Processor.     def is_pipeline_test_to_skip(         self,         pipeline_test_casse_name, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...generation.test_uti...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=4,         num_channels=3,         is_training=True,         hidden_size=32,         intermediat...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (                 self.text_mo...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `latent_query_num`

Occurrences: 9

Context: ..._kwargs=None,         vision_kwargs=None,         latent_query_num=3,         is_training=True,     ):         if te...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...model.generate(             **inputs,             max_new_tokens=1024,         )         generated_ids = generatio...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...  dropout=0,         attention_dropout=0,         max_position_embeddings=512,         scope=None,     ):         self.pare...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...g weights                 self.assertEqual(infos["missing_keys"], set())      # overwrite from common in order t...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ne_test_casse_name,         config_class,         model_architecture,         tokenizer_name,         processor_name, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `model_class`

Occurrences: 15

Context: ...s"      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/kosmos-2.5"         model = Kosmos2_...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `model_reloaded`

Occurrences: 2

Context: ...        model.save_pretrained(d)                  model_reloaded, infos = model_class.from_pretrained(d, output_lo...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...                   (                         self.model_tester.text_model_tester.batch_size,                    ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...onfig).to(torch_device).eval()         with torch.no_grad():             result = model(input_ids, flattene...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...ate_size=64,         num_hidden_layers=2,         num_attention_heads=4,         dropout=0,         attention_dropout=0...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=32,         patch_size=4,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...en_size=32,         intermediate_size=64,         num_hidden_layers=2,         num_attention_heads=4,         dropout...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest import requests from paramete...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ..._reloaded, infos = model_class.from_pretrained(d, output_loading_info=True)                 # Checking the state dicts ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...ef _prepare_image_embeds_position_mask(input_ids, pad_size):             image_embeds_position_mask = torch....

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `padded_custom_inputs`

Occurrences: 3

Context: ...image_embeds_position_mask(input_ids, 0)}         padded_custom_inputs = {"image_embeds_position_mask": _prepare_image_e...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...rt numpy as np import pytest import requests from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 4

Context: ...ttention_heads = num_attention_heads         self.patch_embed_hidden_size = patch_size * patch_size * num_channels         ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...     batch_size=6,         image_size=32,         patch_size=4,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": K...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `pipeline_test_casse_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_casse_name,         config_class,         model_architecture...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         flattened_patches = floats_tensor(...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ...ropout=self.attention_dropout,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ... padded accordingly         _, inputs_dict = self.prepare_config_and_inputs_for_generate()         input_ids = inputs_dict["input_ids"]   ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         processor_name,     ):         return pipeline_test_casse_name =...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...mpfile import unittest  import numpy as np import pytest import requests from parameterized import paramet...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `reloaded`

Occurrences: 1

Context: ...rtIn(k, reloaded_state, f"Key {k} is missing from reloaded")                     torch.testing.assert_close(...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `reloaded_state`

Occurrences: 3

Context: ...cking the state dicts are correct                 reloaded_state = model_reloaded.state_dict()                 for...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `requests`

Occurrences: 4

Context: ...unittest  import numpy as np import pytest import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...g, ) from transformers.testing_utils import (     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...esting_utils import (     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     s...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ... (     require_flash_attn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    inputs = processor(text=prompt, images=image, return_tensors="pt")         inputs = {k: v.to(torch_device) if ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `run_example`

Occurrences: 7

Context: ... = torch.cuda.get_device_capability()[0]      def run_example(self, prompt, image, model, processor):         i...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ....TemporaryDirectory() as d:                 model.save_pretrained(d)                  model_reloaded, infos = model...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `seq_length`

Occurrences: 17

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...uery_num] = 1         return inputs_dict      def setUp(self):         self.model_tester = Kosmos2_5Model...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ty_major_version = None      @classmethod     def setUpClass(cls):         if is_torch_available() and torch.c...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)          return generated_ids, generated_te...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...t                 reloaded_state = model_reloaded.state_dict()                 for k, v in model.state_dict()....

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...-2.5 model."""  import copy import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_FA2`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_FA2(self):         url = "https://huggingface.co/micr...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...mage_embeds_position_mask` length."     )     def test_assisted_decoding_matches_greedy_search(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...mage_embeds_position_mask` length."     )     def test_assisted_decoding_sample(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_attention_outputs = False     _is_composite = True      # TODO: `im...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_eager`

Occurrences: 1

Context: ...    return generated_ids, generated_text      def test_eager(self):         url = "https://huggingface.co/micr...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_eager_matches_sdpa_inference_1_bfloat16`

Occurrences: 1

Context: ...kip(reason="doesn't support padding yet")     def test_eager_matches_sdpa_inference_1_bfloat16(self):         pass      # TODO: ydshieh     @uni...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...kip("KOSMOS-2.5 doesn't support padding")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("KOSMOS-2...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...timodal model (float type as an input).")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Kosmos 2...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...timodal model (float type as an input).")     def test_flash_attn_2_fp32_ln(self):         pass      @unittest.skip("This tes...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ...e model hasn't been added to auto class")     def test_flash_attn_2_from_config(self):         pass      @unittest.skip("This tes...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_flash_attn_2_generate_reuse_cache`

Occurrences: 1

Context: ...ltimodel and has specific input shapes.")     def test_flash_attn_2_generate_reuse_cache(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_generate_from_inputs_embeds`

Occurrences: 1

Context: ...OS-2 has `generate()` overwritten",     )     def test_generate_from_inputs_embeds(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ster.text_model_tester.num_hidden_layers`     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...:         pass      @pytest.mark.generate     def test_left_padding_compatibility(self):         # Overwrite -- Kosmos-2.5 needs to...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_load_save_without_tied_weights(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...atches_greedy_search(self):         pass      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/kosmos-2.5...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_model_parallelism(self):         pass      # TODO: ydshieh     @req...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_prompt_lookup_decoding_matches_greedy_search`

Occurrences: 1

Context: ...mage_embeds_position_mask` length."     )     def test_prompt_lookup_decoding_matches_greedy_search(self):         pass      def test_model(self):   ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_attention_outputs = False     _i...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_sdpa`

Occurrences: 1

Context: ....cuda_compute_capability_major_version])      def test_sdpa(self):         url = "https://huggingface.co/micr...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ...t implemented yet which fails this test")     def test_sdpa_can_dispatch_on_flash(self):         pass      # TODO: ydshieh     @uni...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...kip("KOSMOS-2.5 doesn't support padding")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...vailable, is_vision_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...g,     Kosmos2_5VisionConfig, ) from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         text_kwargs=None,         vision_kwargs=None,         latent_...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `text_model_tester`

Occurrences: 18

Context: ...s = {}          self.parent = parent         self.text_model_tester = Kosmos2_5TextModelTester(parent, **text_kwargs)...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...nd_inputs_for_common()         config.text_config.tie_word_embeddings = False         for model_class in self.all_model...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...(             self.text_model_tester.get_config().to_dict(),             self.vision_model_tester.get_confi...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         processor_name,     ):         return pi...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import Kosmos2_5ForConditi...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...uire_torch_gpu,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...sts from parameterized import parameterized  from transformers import AutoProcessor, Kosmos2_5Config from transf...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `transformers.models.kosmos2_5.configuration_kosmos2_5`

Occurrences: 1

Context: ...ormers import AutoProcessor, Kosmos2_5Config from transformers.models.kosmos2_5.configuration_kosmos2_5 import (     Kosmos2_5TextConfig,     Kosmos2_5Vi...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s2_5TextConfig,     Kosmos2_5VisionConfig, ) from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `unittest`

Occurrences: 16

Context: ...import copy import inspect import tempfile import unittest  import numpy as np import pytest import requests...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... test to be valid -- we need to pass both         unpadded_custom_inputs = {"image_embeds_position_mask": _prepare_image_e...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, flattened_patches = self.vision_model_tester.pre...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...        parent,         text_kwargs=None,         vision_kwargs=None,         latent_query_num=3,         is_trai...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `vision_model_tester`

Occurrences: 3

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Kosmos2_5VisionModelTester(parent, **vision_kwa...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         ffn_dim=64,  ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._mask`         image_embeds_position_mask = torch.zeros_like(input_ids)         image_embeds_position_mask[:, ...

[View in documentation](test_modeling_kosmos2_5.py_docs.md)

