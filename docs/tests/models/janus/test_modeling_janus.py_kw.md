# Keywords: test_modeling_janus.py

**File**: `tests/models/janus/test_modeling_janus.py`
**Keywords extracted**: 176

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...t import requests  from transformers import (     AutoProcessor,     JanusConfig,     JanusForConditionalGenerati...

[View in documentation](test_modeling_janus.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_janus.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_janus.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ... 3,             "base_channels": 32,  # we have a GroupNorm of 32 groups, so can't do less             "chann...

[View in documentation](test_modeling_janus.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_janus.py_docs.md)

### `Image`

Occurrences: 6

Context: ...h   if is_vision_available():     from PIL import Image   class JanusVisionText2TextModelTester:     def ...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     JanusConfig,     JanusForConditionalGeneration,     JanusMode...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 7

Context: ... import (     AutoProcessor,     JanusConfig,     JanusForConditionalGeneration,     JanusModel,     JanusVQVAE,     JanusVQVAECo...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusIntegrationTest`

Occurrences: 1

Context: ...inting_enable_disable(self):         pass   class JanusIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusModel`

Occurrences: 2

Context: ...nusConfig,     JanusForConditionalGeneration,     JanusModel,     JanusVQVAE,     JanusVQVAEConfig,     is_tor...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusVQModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class JanusVQModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusVQModelTester`

Occurrences: 2

Context: ...del_forward_fullgraph(self):         pass   class JanusVQModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusVisionText2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class JanusVisionText2TextModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_janus.py_docs.md)

### `JanusVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class JanusVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_janus.py_docs.md)

### `MODEL_FOR_BACKBONE_MAPPING_NAMES`

Occurrences: 2

Context: ...rom transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_ut...

[View in documentation](test_modeling_janus.py_docs.md)

### `ModelTester`

Occurrences: 1

Context: ...er.is_training:             self.skipTest(reason="ModelTester is not configured to run training tests")        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_janus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Janus model."""  import re import tempfile import...

[View in documentation](test_modeling_janus.py_docs.md)

### `SigLip`

Occurrences: 1

Context: ...odel_eager.eval().to(torch_device)              # SigLip has one shared cls attr for all models, so we ass...

[View in documentation](test_modeling_janus.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_janus.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (JanusModel, JanusForCo...

[View in documentation](test_modeling_janus.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   class JanusVisionText2TextModelTester:     def __init__(         self,         parent,         image_toke...

[View in documentation](test_modeling_janus.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     all_generative_model_classes = (JanusForConditionalGeneration,) if is_torch_av...

[View in documentation](test_modeling_janus.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (JanusModel, JanusForConditionalGeneration) if ...

[View in documentation](test_modeling_janus.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...tio": 2,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_janus.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...], config.text_config.vocab_size - 1) + 1         attention_mask = input_ids.ne(self.pad_token_id).to(torch_device...

[View in documentation](test_modeling_janus.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...         "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512...

[View in documentation](test_modeling_janus.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...                  tmpdirname,                     attn_implementation="eager",                 )                 model_...

[View in documentation](test_modeling_janus.py_docs.md)

### `base_channels`

Occurrences: 6

Context: ...d_dim,             "in_channels": 3,             "base_channels": 32,  # we have a GroupNorm of 32 groups, so can...

[View in documentation](test_modeling_janus.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ..."text", do_sample=False)         text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_janus.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vision_config["nu...

[View in documentation](test_modeling_janus.py_docs.md)

### `channel_multiplier`

Occurrences: 6

Context: ...pNorm of 32 groups, so can't do less             "channel_multiplier": self.vq_channel_multiplier,             "initia...

[View in documentation](test_modeling_janus.py_docs.md)

### `check_training_gradient_checkpointing`

Occurrences: 1

Context: ...e.config._attn_implementation == "sdpa")      def check_training_gradient_checkpointing(self, gradient_checkpointing_kwargs=None):       ...

[View in documentation](test_modeling_janus.py_docs.md)

### `class_name`

Occurrences: 4

Context: ...e in model_eager.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_janus.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...             has_text_modality=False,             common_properties=["embed_dim", "num_embeddings"],         )      d...

[View in documentation](test_modeling_janus.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_janus.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=JanusConfig, has_text_modality=False)      def te...

[View in documentation](test_modeling_janus.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...anusVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=JanusConfig, ha...

[View in documentation](test_modeling_janus.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ...rocess them.         decoded_pixel_values = model.decode_image_tokens(out)         images = processor.postprocess(list(...

[View in documentation](test_modeling_janus.py_docs.md)

### `decoded_pixel_values`

Occurrences: 2

Context: ...ens to pixel values and postprocess them.         decoded_pixel_values = model.decode_image_tokens(out)         images =...

[View in documentation](test_modeling_janus.py_docs.md)

### `device_map`

Occurrences: 4

Context: ...ditionalGeneration.from_pretrained(self.model_id, device_map="auto")         model.eval()         processor = ...

[View in documentation](test_modeling_janus.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...nputs, max_new_tokens=20, generation_mode="text", do_sample=False)         EXPECTED_DECODED_TEXT = 'You are a...

[View in documentation](test_modeling_janus.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...et_vq_config(self):         return {             "embed_dim": self.vq_embed_dim,             "num_embeddings"...

[View in documentation](test_modeling_janus.py_docs.md)

### `expected_tokens`

Occurrences: 4

Context: ...(out.shape[1] == 576)          # fmt: off         expected_tokens =  Expectations(             {                 ("...

[View in documentation](test_modeling_janus.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_janus.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...ith SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_janus.py_docs.md)

### `functools`

Occurrences: 1

Context: ..."  import re import tempfile import unittest from functools import reduce  import numpy as np import pytest i...

[View in documentation](test_modeling_janus.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...figure with a long tail. This",         ]         generated_ids = model.generate(**inputs, max_new_tokens=20, gen...

[View in documentation](test_modeling_janus.py_docs.md)

### `generation_aligner`

Occurrences: 1

Context: ..._patterns = ["vqmodel", "generation_embeddings", "generation_aligner", "generation_head"]          for model_class in ...

[View in documentation](test_modeling_janus.py_docs.md)

### `generation_embeddings`

Occurrences: 1

Context: ...         """         skip_patterns = ["vqmodel", "generation_embeddings", "generation_aligner", "generation_head"]       ...

[View in documentation](test_modeling_janus.py_docs.md)

### `generation_head`

Occurrences: 1

Context: ..., "generation_embeddings", "generation_aligner", "generation_head"]          for model_class in self.all_model_clas...

[View in documentation](test_modeling_janus.py_docs.md)

### `generation_mode`

Occurrences: 8

Context: ...sk,             "labels": input_ids,             "generation_mode": "text",  # Required to perform text generation ...

[View in documentation](test_modeling_janus.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...Same as text model hidden size         }      def get_config(self):         return JanusConfig(             te...

[View in documentation](test_modeling_janus.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...   expected_tokens = torch.tensor(expected_tokens.get_expectation()).to(model.device)         # fmt: on          # ...

[View in documentation](test_modeling_janus.py_docs.md)

### `get_values`

Occurrences: 3

Context: ...available, ) from transformers.models.auto import get_values from transformers.models.auto.modeling_auto impor...

[View in documentation](test_modeling_janus.py_docs.md)

### `get_vq_config`

Occurrences: 2

Context: ...annel_multiplier = vq_channel_multiplier      def get_vq_config(self):         return {             "embed_dim": ...

[View in documentation](test_modeling_janus.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...     model.to(torch_device)                 model.gradient_checkpointing_enable(gradient_checkpointing_kwargs=gradient_checkpoint...

[View in documentation](test_modeling_janus.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 3

Context: ...  def check_training_gradient_checkpointing(self, gradient_checkpointing_kwargs=None):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_janus.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...JanusVQVAE,) if is_torch_available() else ()      has_attentions = False     test_resize_embeddings = False      d...

[View in documentation](test_modeling_janus.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...er = ConfigTester(self, config_class=JanusConfig, has_text_modality=False)      def test_sdpa_can_dispatch_composite_...

[View in documentation](test_modeling_janus.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,...

[View in documentation](test_modeling_janus.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...7,             "hidden_act": "gelu",             "hidden_dropout_prob": 0.1,             "attention_probs_dropout_prob"...

[View in documentation](test_modeling_janus.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... True,             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch   if ...

[View in documentation](test_modeling_janus.py_docs.md)

### `image_placeholder`

Occurrences: 5

Context: ...g", stream=True).raw         )         prompt = "<image_placeholder>\nDescribe what do you see here and tell me about...

[View in documentation](test_modeling_janus.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_janus.py_docs.md)

### `image_token_embed_dim`

Occurrences: 1

Context: ...e,             "projection_dim": 10,             "image_token_embed_dim": 32,  # Same as text model hidden size         }...

[View in documentation](test_modeling_janus.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...      vq_config=self.get_vq_config(),             image_token_id=self.image_token_index,         )      def prepar...

[View in documentation](test_modeling_janus.py_docs.md)

### `image_token_index`

Occurrences: 7

Context: ...f __init__(         self,         parent,         image_token_index=0,         seq_length=25,         initializer_ran...

[View in documentation](test_modeling_janus.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...latent_channels": self.vq_embed_dim,             "in_channels": 3,             "base_channels": 32,  # we have ...

[View in documentation](test_modeling_janus.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...age_token_index=0,         seq_length=25,         initializer_range=0.02,         text_config={             "model_ty...

[View in documentation](test_modeling_janus.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_janus.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ...um_image_tokens] = self.image_token_index         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_janus.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_janus.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...sModel,     JanusVQVAE,     JanusVQVAEConfig,     is_torch_available,     is_vision_available, ) from transformers.mod...

[View in documentation](test_modeling_janus.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...llama",             "seq_length": 7,             "is_training": True,             "use_input_mask": True,      ...

[View in documentation](test_modeling_janus.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...    JanusVQVAEConfig,     is_torch_available,     is_vision_available, ) from transformers.models.auto import get_value...

[View in documentation](test_modeling_janus.py_docs.md)

### `language_attn`

Occurrences: 2

Context: ...ign both submodels heer             vision_attn = language_attn = "sdpa" if model._supports_sdpa else "eager"    ...

[View in documentation](test_modeling_janus.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...el_sdpa, "vision_model") and hasattr(model_sdpa, "language_model"):                 self.assertTrue(model_sdpa.vis...

[View in documentation](test_modeling_janus.py_docs.md)

### `latent_channels`

Occurrences: 2

Context: ...num_embeddings": self.vq_num_embeds,             "latent_channels": self.vq_embed_dim,             "in_channels": 3...

[View in documentation](test_modeling_janus.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, generation_mode="text", do_sample=False)     ...

[View in documentation](test_modeling_janus.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."attention_probs_dropout_prob": 0.1,             "max_position_embeddings": 512,             "type_vocab_size": 16,        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "mlp_ratio": 2,             "dropout": 0.1,             "att...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_class`

Occurrences: 12

Context: ..._can_dispatch_composite_models(self):         for model_class in self.all_model_classes:             config, in...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...test.TestCase):     def setUp(self):         self.model_id = "deepseek-community/Janus-Pro-1B"      @slow   ...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_sdpa`

Occurrences: 9

Context: ...       # Load the model with SDPA                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...mposite = True      def setUp(self):         self.model_tester = JanusVisionText2TextModelTester(self)         s...

[View in documentation](test_modeling_janus.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...er_range=0.02,         text_config={             "model_type": "llama",             "seq_length": 7,          ...

[View in documentation](test_modeling_janus.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...o import get_values from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_janus.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...)              for name, submodule in model_eager.named_modules():                 class_name = submodule.__class...

[View in documentation](test_modeling_janus.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...e_gradient:                     for k, v in model.named_parameters():                         if v.requires_grad and...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...             "num_image_tokens": 16,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_choices`

Occurrences: 1

Context: ...: 0.02,             "num_labels": 3,             "num_choices": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...     "embed_dim": self.vq_embed_dim,             "num_embeddings": self.vq_num_embeds,             "latent_channel...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_embeds`

Occurrences: 4

Context: ...alizer_range=0.02,         image_size=30,         num_embeds=12,         base_channels=32,  # we have a GroupN...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...e": 20,             "patch_size": 5,             "num_image_tokens": 16,             "num_channels": 3,             ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...2,             "projection_dim": 32,             "num_key_value_heads": 1,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "num_labels": 3,             "num_choices": 4,             "p...

[View in documentation](test_modeling_janus.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...nnel_multiplier = channel_multiplier         self.num_patches = image_size // patch_size      def prepare_confi...

[View in documentation](test_modeling_janus.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort unittest from functools import reduce  import numpy as np import pytest import requests  from transfo...

[View in documentation](test_modeling_janus.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...s": 3,             "num_choices": 4,             "pad_token_id": 1,         },         is_training=True,        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_image_tokens": 16,         ...

[View in documentation](test_modeling_janus.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...self):         config = self.get_config()         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_janus.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...ken_id=self.image_token_index,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...   )         return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_janus.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ...True,             "hidden_size": 32,             "projection_dim": 32,             "num_key_value_heads": 1,      ...

[View in documentation](test_modeling_janus.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...unctools import reduce  import numpy as np import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_janus.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...rt tempfile import unittest from functools import reduce  import numpy as np import pytest import requests...

[View in documentation](test_modeling_janus.py_docs.md)

### `requests`

Occurrences: 6

Context: ...t reduce  import numpy as np import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_janus.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...mers.testing_utils import (     Expectations,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_janus.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ....named_parameters():                         if v.requires_grad and not reduce(lambda t, s: t | (s in k), skip_pa...

[View in documentation](test_modeling_janus.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...or p in model.parameters():                     p.requires_grad_(True)                  optimizer = torch.optim.SG...

[View in documentation](test_modeling_janus.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.image_token_ind...

[View in documentation](test_modeling_janus.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...  config.use_cache = False                 config.return_dict = True                 model = model_class(config...

[View in documentation](test_modeling_janus.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...self._prepare_for_class(inputs_dict, model_class, return_labels=True)                 loss = model(**inputs).loss...

[View in documentation](test_modeling_janus.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...mages=image, text=prompt, generation_mode="text", return_tensors="pt").to(model.device)          output = model.ge...

[View in documentation](test_modeling_janus.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip("Janus VQ module cannot off...

[View in documentation](test_modeling_janus.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_janus.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...     parent,         image_token_index=0,         seq_length=25,         initializer_range=0.02,         text_...

[View in documentation](test_modeling_janus.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...able() else ()      _is_composite = True      def setUp(self):         self.model_tester = JanusVisionTex...

[View in documentation](test_modeling_janus.py_docs.md)

### `skip_patterns`

Occurrences: 2

Context: ...es used for image generation.         """         skip_patterns = ["vqmodel", "generation_embeddings", "generatio...

[View in documentation](test_modeling_janus.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...: skip         text = processor.decode(output[0], skip_special_tokens=True)         self.assertEqual(             text,...

[View in documentation](test_modeling_janus.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...         ]                     or not model_class.supports_gradient_checkpointing                 ):                     # TODO (yd...

[View in documentation](test_modeling_janus.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...for the PyTorch Janus model."""  import re import tempfile import unittest from functools import reduce  imp...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...        optimizer.step()                  if self.test_all_params_have_gradient:                     for k, v in model.named_para...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...embed_dim", "num_embeddings"],         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...oad due to using `self.weight` directly")     def test_cpu_offload(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...oad due to using `self.weight` directly")     def test_disk_offload_bin(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...oad due to using `self.weight` directly")     def test_disk_offload_safetensors(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_generate_compile_model_forward_fullgraph`

Occurrences: 1

Context: ...ix me     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullgraph(self):         pass   class JanusVQModelTester:  ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_gradient_checkpointing_enable_disable`

Occurrences: 1

Context: ...le has no gradient checkpointing layers")     def test_gradient_checkpointing_enable_disable(self):         pass   class JanusIntegrationTest(...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...p("Janus VQ module has no hidden states")     def test_hidden_states_output(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_generate_images`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_model_generate_images(self):         model = JanusForConditionalGenerat...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...module has no get/set embeddings method")     def test_model_get_set_embeddings(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ...p("Janus VQ module has no hidden states")     def test_model_outputs_equivalence(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_text_generation`

Occurrences: 1

Context: ...epseek-community/Janus-Pro-1B"      @slow     def test_model_text_generation(self):         model = JanusForConditionalGenerat...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_text_generation_batched`

Occurrences: 1

Context: ...PECTED_DECODED_TEXT,         )      @slow     def test_model_text_generation_batched(self):         model = JanusForConditionalGenerat...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_model_text_generation_with_multi_image`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_model_text_generation_with_multi_image(self):         model = JanusForConditionalGenerat...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ailable() else ()      has_attentions = False     test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p("Janus VQ module has no hidden states")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip("Janus VQ...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...ss=JanusConfig, has_text_modality=False)      def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_janus.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_janus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...PING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_janus.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...ength=25,         initializer_range=0.02,         text_config={             "model_type": "llama",             ...

[View in documentation](test_modeling_janus.py_docs.md)

### `torch`

Occurrences: 6

Context: ... ids_tensor   if is_torch_available():     import torch   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_janus.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...  # TODO (joao, raushan): fix me     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward_fullg...

[View in documentation](test_modeling_janus.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...   Expectations,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_janus.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...t numpy as np import pytest import requests  from transformers import (     AutoProcessor,     JanusConfig,     ...

[View in documentation](test_modeling_janus.py_docs.md)

### `transformers.models.auto`

Occurrences: 2

Context: ..._torch_available,     is_vision_available, ) from transformers.models.auto import get_values from transformers.models.auto.m...

[View in documentation](test_modeling_janus.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.models.auto.modeling_auto import MODEL_FOR_BACKBONE_MAPPING_NAMES, MODEL_MA...

[View in documentation](test_modeling_janus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._BACKBONE_MAPPING_NAMES, MODEL_MAPPING_NAMES from transformers.testing_utils import (     Expectations,     require_torch,    ...

[View in documentation](test_modeling_janus.py_docs.md)

### `type_sequence_label_size`

Occurrences: 1

Context: ...,             "type_vocab_size": 16,             "type_sequence_label_size": 2,             "initializer_range": 0.02,      ...

[View in documentation](test_modeling_janus.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "type_vocab_size": 16,             "type_sequence_label_size": 2, ...

[View in documentation](test_modeling_janus.py_docs.md)

### `unittest`

Occurrences: 13

Context: ...Janus model."""  import re import tempfile import unittest from functools import reduce  import numpy as np ...

[View in documentation](test_modeling_janus.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...   "vision_feature_layer": -1,         },         use_cache=False,         vq_num_embeds=12,         vq_embed...

[View in documentation](test_modeling_janus.py_docs.md)

### `use_input_mask`

Occurrences: 1

Context: ... 7,             "is_training": True,             "use_input_mask": True,             "use_token_type_ids": False, ...

[View in documentation](test_modeling_janus.py_docs.md)

### `use_labels`

Occurrences: 2

Context: ...        "use_token_type_ids": False,             "use_labels": True,             "vocab_size": 99,            ...

[View in documentation](test_modeling_janus.py_docs.md)

### `use_token_type_ids`

Occurrences: 1

Context: ...             "use_input_mask": True,             "use_token_type_ids": False,             "use_labels": True,         ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ...els, so we assign both submodels heer             vision_attn = language_attn = "sdpa" if model._supports_sdpa ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...: 1,         },         is_training=True,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_janus.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...feature_select_strategy": "default",             "vision_feature_layer": -1,         },         use_cache=False,        ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "vision_feature_select_strategy": "default",             "vision_feature_layer": ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...else "eager"              if hasattr(model_sdpa, "vision_model") and hasattr(model_sdpa, "language_model"):     ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...lse,             "use_labels": True,             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vq_channel_multiplier`

Occurrences: 4

Context: ...q_num_embeds=12,         vq_embed_dim=12,         vq_channel_multiplier=[1, 1],     ):         self.parent = parent      ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vq_config`

Occurrences: 1

Context: ...    vision_config=self.vision_config,             vq_config=self.get_vq_config(),             image_token_id=...

[View in documentation](test_modeling_janus.py_docs.md)

### `vq_embed_dim`

Occurrences: 5

Context: ...se_cache=False,         vq_num_embeds=12,         vq_embed_dim=12,         vq_channel_multiplier=[1, 1],     ): ...

[View in documentation](test_modeling_janus.py_docs.md)

### `vq_num_embeds`

Occurrences: 4

Context: ...: -1,         },         use_cache=False,         vq_num_embeds=12,         vq_embed_dim=12,         vq_channel_m...

[View in documentation](test_modeling_janus.py_docs.md)

