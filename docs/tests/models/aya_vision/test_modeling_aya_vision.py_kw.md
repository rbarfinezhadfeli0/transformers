# Keywords: test_modeling_aya_vision.py

**File**: `tests/models/aya_vision/test_modeling_aya_vision.py`
**Keywords extracted**: 125

---

## Keyword Index

### `AutoProcessor`

Occurrences: 6

Context: ...st  import pytest  from transformers import (     AutoProcessor,     AyaVisionConfig,     BitsAndBytesConfig,    ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     AyaVisionConfig,     BitsAndBytesConfig,     is_torch_available, ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionForConditionalGeneration`

Occurrences: 5

Context: ...ort torch      from transformers import (         AyaVisionForConditionalGeneration,         AyaVisionModel,     )   class AyaVisionV...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionIntegrationTest`

Occurrences: 1

Context: ...  pass   @require_read_token @require_torch class AyaVisionIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionModel`

Occurrences: 2

Context: ...       AyaVisionForConditionalGeneration,         AyaVisionModel,     )   class AyaVisionVisionText2TextModelTeste...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class AyaVisionModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `AyaVisionVisionText2TextModelTester`

Occurrences: 2

Context: ...Generation,         AyaVisionModel,     )   class AyaVisionVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...ort (     AutoProcessor,     AyaVisionConfig,     BitsAndBytesConfig,     is_torch_available, ) from transformers.test...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GotOcr2 model."""  import unittest  import pytest...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `SiglipVisionModel`

Occurrences: 4

Context: ...er.run_common_tests()      @unittest.skip(reason="SiglipVisionModel does not support standalone training")     def te...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass AyaVisionVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `actual_logits`

Occurrences: 4

Context: ...():             output = model(**inputs)          actual_logits = output.logits[0, -1, :5].cpu()          EXPECTE...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 5

Context: ...cessor.apply_chat_template(             messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     all_generative_model_classes = (AyaVisionForConditionalGeneration,) if is_torc...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             AyaVisionModel,        ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 5

Context: ...          }         ]          inputs = processor.apply_chat_template(             messages, add_generation_prompt=True...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `aya_vision`

Occurrences: 1

Context: ...els=3,         image_size=64,         model_type="aya_vision",         is_training=True,         text_config={...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         vision_feature_l...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...mple_factor=2,         ignore_index=-100,         bos_token_id=0,         eos_token_id=0,         pad_token_id=0...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=AyaVisionConfig, has_text_modality=False)      de...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...sionVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=AyaVisionConfig...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `decoded_output`

Occurrences: 16

Context: ..., max_new_tokens=25, do_sample=False)             decoded_output = processor.decode(                 generate_ids[...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...pretrained(                 cls.model_checkpoint, device_map=torch_device, dtype=dtype, quantization_config=qu...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...get_model(cls):         # Use 4-bit on T4         device_type, major, _ = get_device_properties()         load_...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...ids = model.generate(**inputs, max_new_tokens=25, do_sample=False)             decoded_output = processor.dec...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `downsample_factor`

Occurrences: 6

Context: ...ength=7,         vision_feature_layer=-1,         downsample_factor=2,         ignore_index=-100,         bos_token_i...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...gnore_index=-100,         bos_token_id=0,         eos_token_id=0,         pad_token_id=0,         image_token_in...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...75],             }         )  # fmt: skip         expected_logits = torch.tensor(EXPECTED_LOGITS.get_expectation(),...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `expected_output`

Occurrences: 16

Context: ...g.",             }         )  # fmt: skip         expected_output = expected_outputs.get_expectation()          sel...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `expected_outputs`

Occurrences: 12

Context: ..., skip_special_tokens=True             )          expected_outputs = Expectations(             {                 ("x...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...    cls.model = AyaVisionForConditionalGeneration.from_pretrained(                 cls.model_checkpoint, device_map...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...loat16)         with torch.no_grad():             generate_ids = model.generate(**inputs, max_new_tokens=25, do_...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ads = text_config["num_attention_heads"]      def get_config(self):         return AyaVisionConfig(           ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     get_device_properties,     require_deterministic_for_xpu,     require_r...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `get_expectation`

Occurrences: 7

Context: ...   expected_logits = torch.tensor(EXPECTED_LOGITS.get_expectation(), dtype=torch.float16)          self.assertTrue(...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `get_model`

Occurrences: 6

Context: ...evice, gc_collect=True)      @classmethod     def get_model(cls):         # Use 4-bit on T4         device_ty...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=AyaVisionConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...,             "output_channels": 64,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ere2",             "vocab_size": 99,             "hidden_size": 128,             "intermediate_size": 37,      ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...re_layer=-1,         downsample_factor=2,         ignore_index=-100,         bos_token_id=0,         eos_token_i...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `image_seq_length`

Occurrences: 3

Context: ...        self.image_size = image_size         self.image_seq_length = (image_size // (vision_config["patch_size"] * d...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...ge_token_index=2,         num_channels=3,         image_size=64,         model_type="aya_vision",         is_t...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `image_token_index`

Occurrences: 7

Context: ...  eos_token_id=0,         pad_token_id=0,         image_token_index=2,         num_channels=3,         image_size=64,...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...rch.float16)         # Forward         with torch.inference_mode():             output = model(**inputs)          ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...age_seq_length] = self.image_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... 99,             "hidden_size": 128,             "intermediate_size": 37,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...     AyaVisionConfig,     BitsAndBytesConfig,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...size=64,         model_type="aya_vision",         is_training=True,         text_config={             "model_ty...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...          generate_ids = model.generate(**inputs, max_new_tokens=25, do_sample=False)             decoded_output =...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...4,             "hidden_act": "silu",             "max_position_embeddings": 512,             "tie_word_embeddings": True,  ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `model_checkpoint`

Occurrences: 7

Context: ...@classmethod     def setUpClass(cls):         cls.model_checkpoint = "CohereForAI/aya-vision-8b"         cls.model =...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = AyaVisionVisionText2TextModelTester(self)      ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...   num_channels=3,         image_size=64,         model_type="aya_vision",         is_training=True,         t...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h_device, dtype=torch.float16)         with torch.no_grad():             generate_ids = model.generate(**in...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "output_channels": 64,          ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ..._token_id=0,         image_token_index=2,         num_channels=3,         image_size=64,         model_type="aya...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...            "intermediate_size": 37,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "output_channels": 64,             "hidden_act": "silu",          ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...  bos_token_id=0,         eos_token_id=0,         pad_token_id=0,         image_token_index=2,         num_chann...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...: 128,             "image_size": 64,             "patch_size": 8,             "vision_use_head": False,       ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-text-to-text": A...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...self):         config = self.get_config()         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...factor=self.downsample_factor,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...e])          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...yTorch GotOcr2 model."""  import unittest  import pytest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...rch.float16          if load_in_4bit:             quantization_config = BitsAndBytesConfig(load_in_4bit=True)         e...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 4

Context: ...ions,     cleanup,     get_device_properties,     require_deterministic_for_xpu,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...roperties,     require_deterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...eterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `require_torch_accelerator`

Occurrences: 6

Context: ...u,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         ).to(torch_devi...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         ).to(torch_device, dtype=torch.float...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="SiglipVisionModel d...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         vision_feature_layer=-1,         downs...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... else {}     )      _is_composite = True      def setUp(self):         self.model_tester = AyaVisionVisio...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model_checkpoint = "CohereForAI...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `siglip_vision_model`

Occurrences: 1

Context: ...       vision_config={             "model_type": "siglip_vision_model",             "hidden_size": 32,             "num...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ... generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True             )          expected_outputs = Ex...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       cls.model = None      @classmethod     def tearDownClass(cls):         del cls.model         cleanup(torch...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_batching_equivalence`

Occurrences: 1

Context: ...e is slightly higher than the threshold")     def test_batching_equivalence(self):         pass   @require_read_token @requir...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...yaVisionConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      # todo: yoni - fix or im...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_small_model_integration_batched_generate`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_small_model_integration_batched_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_small_model_integration_batched_generate_multi_image`

Occurrences: 1

Context: ...erator     @require_deterministic_for_xpu     def test_small_model_integration_batched_generate_multi_image(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_small_model_integration_forward`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_small_model_integration_forward(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_small_model_integration_generate_chat_template`

Occurrences: 1

Context: ...erator     @require_deterministic_for_xpu     def test_small_model_integration_generate_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_small_model_integration_generate_text_only`

Occurrences: 1

Context: ...erator     @require_deterministic_for_xpu     def test_small_model_integration_generate_text_only(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...el does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason="C...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     get_d...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...e="aya_vision",         is_training=True,         text_config={             "model_type": "cohere2",           ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "tie_word_embeddings": True,             "bos_token_id": 0,           ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `torch`

Occurrences: 16

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         AyaVision...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ported because in LLava models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `torch_device`

Occurrences: 8

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...2 model."""  import unittest  import pytest  from transformers import (     AutoProcessor,     AyaVisionConfig, ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...itsAndBytesConfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     get_d...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...g suite for the PyTorch GotOcr2 model."""  import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...            "pad_token_id": 0,         },         vision_config={             "model_type": "siglip_vision_model"...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...      batch_size=3,         seq_length=7,         vision_feature_layer=-1,         downsample_factor=2,         ignore_i...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...e": 64,             "patch_size": 8,             "vision_use_head": False,         },     ):         self.parent = ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...            "model_type": "cohere2",             "vocab_size": 99,             "hidden_size": 128,            ...

[View in documentation](test_modeling_aya_vision.py_docs.md)

