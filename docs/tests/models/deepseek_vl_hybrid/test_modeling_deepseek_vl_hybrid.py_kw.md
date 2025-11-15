# Keywords: test_modeling_deepseek_vl_hybrid.py

**File**: `tests/models/deepseek_vl_hybrid/test_modeling_deepseek_vl_hybrid.py`
**Keywords extracted**: 107

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...e import unittest  from transformers import (     AutoProcessor,     DeepseekVLHybridConfig,     DeepseekVLHybrid...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridIntegrationTest`

Occurrences: 1

Context: ...uire_torch @require_torch_accelerator @slow class DeepseekVLHybridIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class DeepseekVLHybridModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridModelTester`

Occurrences: 2

Context: ...if is_torch_available():     import torch   class DeepseekVLHybridModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DeepseekVLHybrid model."""  import re import temp...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (         (DeepseekVLHy...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...orch   class DeepseekVLHybridModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...cessor.apply_chat_template(             messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (         (DeepseekVLHybridModel, DeepseekVLHyb...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `apply_chat_template`

Occurrences: 3

Context: ...ow. The'  # fmt: skip          inputs = processor.apply_chat_template(             messages, add_generation_prompt=True...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ts_embeds, **inputs)[0]             torch.testing.assert_close(out_embeds, out_ids)      def test_sdpa_can_dispa...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...], config.text_config.vocab_size - 2) + 1         attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...                  tmpdirname,                     attn_implementation="sdpa",                 )                 model_s...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=20, do_sample=False)         text = processor.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=25,         num_channels=3,...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `class_name`

Occurrences: 4

Context: ...e in model_eager.named_modules():                 class_name = submodule.__class__.__name__                 if...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=DeepseekVLHybridConfig, has_text_modality=False) ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ... = DeepseekVLHybridModelTester(self)         self.config_tester = ConfigTester(self, config_class=DeepseekVLHybri...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...trained(             self.model_id, dtype="auto", device_map="auto"         )         model.to(torch_device)  ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         text = processor.decode(output[0],...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_torch_...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ith SDPA                 model_sdpa = model_class.from_pretrained(                     tmpdirname,                 ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...elf.image_token_id = self.vocab_size - 1      def get_config(self):         return DeepseekVLHybridConfig(    ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ..."high_res_pixel_values"]              wte = model.get_input_embeddings()             inputs["inputs_embeds"] = wte(input...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `global_attn_indexes`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "global_attn_indexes": [0],             "hidden_size": 16,            ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...Tester(self, config_class=DeepseekVLHybridConfig, has_text_modality=False)      # overwrite inputs_embeds tests becau...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...e": 32,             "patch_size": 8,             "hidden_act": "gelu",             "vision_use_head": False,  ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...s": 2,             "vocab_size": 99,             "hidden_size": 16,             "intermediate_size": 37,       ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_size`

Occurrences: 3

Context: ...= text_config["num_attention_heads"]         self.high_res_image_size = high_res_vision_config["image_size"]         se...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 7

Context: ... self.image_size,             ]         )         high_res_pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_config`

Occurrences: 7

Context: ...     "num_attention_heads": 4,         },         high_res_vision_config={             "num_hidden_layers": 2,            ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_model`

Occurrences: 3

Context: ..._model")                 and hasattr(model_sdpa, "high_res_vision_model")                 and hasattr(model_sdpa, "langua...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_torch_available():...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...            "intermediate_size": 37,             "image_size": 32,             "patch_size": 8,             "h...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ken_id = text_config["pad_token_id"]         self.image_token_id = self.vocab_size - 1      def get_config(self): ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `image_tokens`

Occurrences: 1

Context: ...mage_size,             ]         )         # fill image_tokens         input_ids[:, : self.num_image_tokens] = s...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...   seq_length=25,         num_channels=3,         initializer_range=0.02,         is_training=True,         use_cache...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...          # create text and vision inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `inputs_dict`

Occurrences: 7

Context: ...high_res_pixel_values = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `inputs_embeds`

Occurrences: 6

Context: ...Config, has_text_modality=False)      # overwrite inputs_embeds tests because we need to delete "pixel values" fo...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...: 99,             "hidden_size": 16,             "intermediate_size": 37,             "max_position_embeddings": 512,...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...itionalGeneration,     DeepseekVLHybridModel,     is_torch_available, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...annels=3,         initializer_range=0.02,         is_training=True,         use_cache=False,         text_confi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `language_model`

Occurrences: 3

Context: ..._model")                 and hasattr(model_sdpa, "language_model")             ):                 self.assertTrue(...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ....dtype)         output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         text = processor.dec...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "max_position_embeddings": 512,             "num_attention_heads": 4,     ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "mlp_dim": 24,             "output_channels": 4,          ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `model_eager`

Occurrences: 7

Context: ...# Load model with eager attention                 model_eager = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `model_id`

Occurrences: 7

Context: ...test.TestCase):     def setUp(self):         self.model_id = "deepseek-community/deepseek-vl-7b-chat"      d...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `model_sdpa`

Occurrences: 11

Context: ...       # Load the model with SDPA                 model_sdpa = model_class.from_pretrained(                   ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...mposite = True      def setUp(self):         self.model_tester = DeepseekVLHybridModelTester(self)         self....

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...)              for name, submodule in model_eager.named_modules():                 class_name = submodule.__class...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...embeds"] = wte(input_ids)              with torch.no_grad():                 model(**inputs)      # overwri...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...     "max_position_embeddings": 512,             "num_attention_heads": 4,             "pad_token_id": 1,         },   ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...     batch_size=2,         seq_length=25,         num_channels=3,         initializer_range=0.02,         is_tra...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...e_cache=False,         text_config={             "num_hidden_layers": 2,             "vocab_size": 99,             "h...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ...e_size = vision_config["image_size"]         self.num_image_tokens = vision_config["image_size"] // vision_config["p...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...input_ids=input_ids, **inputs)[0]                 out_embeds = model(inputs_embeds=inputs_embeds, **inputs)[0]...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...            with torch.no_grad():                 out_ids = model(input_ids=input_ids, **inputs)[0]        ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...ize": 37,             "mlp_dim": 24,             "output_channels": 4,             "image_size": 128,             "...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...           "num_attention_heads": 4,             "pad_token_id": 1,         },         vision_config={          ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...": 37,             "image_size": 32,             "patch_size": 8,             "hidden_act": "gelu",           ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ration) if is_torch_available() else ()     )     pipeline_model_mapping = (         {             "feature-extraction": D...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ..._mask([self.batch_size, self.seq_length])         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._token_id=self.image_token_id,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ask, pixel_values, high_res_pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask   if is_torch_available():     import torch   cla...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...e, ) from transformers.testing_utils import (     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...ers.testing_utils import (     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         )         input...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         )         inputs = inputs.to(model.d...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                  # Load the model wit...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...lf,         parent,         batch_size=2,         seq_length=25,         num_channels=3,         initializer_r...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  else {}     )     _is_composite = True      def setUp(self):         self.model_tester = DeepseekVLHybr...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...False)         text = processor.decode(output[0], skip_special_tokens=True)          self.assertEqual(             text...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...orch DeepseekVLHybrid model."""  import re import tempfile import unittest  from transformers import (     A...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...e need to delete "pixel values" for LVLMs     def test_inputs_embeds(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...e need to delete "pixel values" for VLMs.     def test_inputs_embeds_matches_input_ids(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_model_text_generation`

Occurrences: 1

Context: ..."deepseek-community/deepseek-vl-7b-chat"      def test_model_text_generation(self):         model = DeepseekVLHybridForConditi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_model_text_generation_batched`

Occurrences: 1

Context: ...xt,             EXPECTED_TEXT,         )      def test_model_text_generation_batched(self):         model = DeepseekVLHybridForConditi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_model_text_generation_with_multi_image`

Occurrences: 1

Context: ...   self.assertEqual(EXPECTED_TEXT, text)      def test_model_text_generation_with_multi_image(self):         model = DeepseekVLHybridForConditi...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...esting.assert_close(out_embeds, out_ids)      def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...s_training=True,         use_cache=False,         text_config={             "num_hidden_layers": 2,            ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ention_mask   if is_torch_available():     import torch   class DeepseekVLHybridModelTester:     def __in...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...  import re import tempfile import unittest  from transformers import (     AutoProcessor,     DeepseekVLHybridC...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...seekVLHybridModel,     is_torch_available, ) from transformers.testing_utils import (     require_torch,     require_torch_acc...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ybrid model."""  import re import tempfile import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...zer_range=0.02,         is_training=True,         use_cache=False,         text_config={             "num_hid...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...            "pad_token_id": 1,         },         vision_config={             "num_hidden_layers": 1,            ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...        if (                 hasattr(model_sdpa, "vision_model")                 and hasattr(model_sdpa, "high_r...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...8,             "hidden_act": "gelu",             "vision_use_head": False,             "num_attention_heads": 4,   ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...             "num_hidden_layers": 2,             "vocab_size": 99,             "hidden_size": 16,             ...

[View in documentation](test_modeling_deepseek_vl_hybrid.py_docs.md)

