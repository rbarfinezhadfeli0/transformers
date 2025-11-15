# Keywords: test_modeling_internvl.py

**File**: `tests/models/internvl/test_modeling_internvl.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AutoProcessor`

Occurrences: 17

Context: ...t import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     InternVLConfig,     ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     InternVLConfig,     is_torch_available,     ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `BytesIO`

Occurrences: 5

Context: ...nternVL model."""  import unittest from io import BytesIO  import pytest import requests  from transformers...

[View in documentation](test_modeling_internvl.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `FlashAttention`

Occurrences: 1

Context: ..._dynamic(self):         pass      @unittest.skip("FlashAttention only support fp16 and bf16 data type")     def te...

[View in documentation](test_modeling_internvl.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_internvl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_internvl.py_docs.md)

### `Image`

Occurrences: 17

Context: ...l   if is_vision_available():     from PIL import Image   class InternVLVisionText2TextModelTester:     d...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InductorError`

Occurrences: 1

Context: ...        reason="Failing with `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemo...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InternVLForConditionalGeneration`

Occurrences: 22

Context: ...):     import torch      from transformers import InternVLForConditionalGeneration, InternVLModel   if is_vision_available():     fr...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InternVLLlamaIntegrationTest`

Occurrences: 1

Context: ...       )   @slow @require_torch_accelerator class InternVLLlamaIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InternVLModelTest`

Occurrences: 1

Context: ...snan(logits).any().item())   @require_torch class InternVLModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InternVLQwen2IntegrationTest`

Occurrences: 1

Context: ...    pass   @slow @require_torch_accelerator class InternVLQwen2IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `InternVLVisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class InternVLVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_internvl.py_docs.md)

### `OutOfMemoryError`

Occurrences: 1

Context: ...ctorError: RuntimeError: No valid triton configs. OutOfMemoryError: out of resource: triton_tem_fused_0 Required: 14...

[View in documentation](test_modeling_internvl.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch InternVL model."""  import unittest from io impor...

[View in documentation](test_modeling_internvl.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ..."Failing with `torch._inductor.exc.InductorError: RuntimeError: No valid triton configs. OutOfMemoryError: out o...

[View in documentation](test_modeling_internvl.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (InternVLForConditional...

[View in documentation](test_modeling_internvl.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class InternVLVisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_internvl.py_docs.md)

### `actual_logits`

Occurrences: 8

Context: ...():             output = model(**inputs)          actual_logits = output.logits[0, -1, :5].cpu()         expected...

[View in documentation](test_modeling_internvl.py_docs.md)

### `add_generation_prompt`

Occurrences: 6

Context: ...cessor.apply_chat_template(             messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](test_modeling_internvl.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...nternVLModel) if is_torch_available() else ()     all_generative_model_classes = (InternVLForConditionalGeneration,) if is_torch...

[View in documentation](test_modeling_internvl.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (InternVLForConditionalGeneration, InternVLMode...

[View in documentation](test_modeling_internvl.py_docs.md)

### `apply_chat_template`

Occurrences: 6

Context: ...          }         ]          inputs = processor.apply_chat_template(             messages, add_generation_prompt=True...

[View in documentation](test_modeling_internvl.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_internvl.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         image_seq_length...

[View in documentation](test_modeling_internvl.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...        "tie_word_embeddings": True,             "bos_token_id": 3,             "eos_token_id": 4,             "...

[View in documentation](test_modeling_internvl.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_internvl.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=InternVLConfig, has_text_modality=False)      @un...

[View in documentation](test_modeling_internvl.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...rnVLVisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=InternVLConfig,...

[View in documentation](test_modeling_internvl.py_docs.md)

### `create_and_check_model_fp16_autocast_forward`

Occurrences: 1

Context: ...tFalse(torch.isnan(logits).any().item())      def create_and_check_model_fp16_autocast_forward(self, config, input_ids, pixel_values, attention_...

[View in documentation](test_modeling_internvl.py_docs.md)

### `create_and_check_model_fp16_forward`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def create_and_check_model_fp16_forward(self, config, input_ids, pixel_values, attention_...

[View in documentation](test_modeling_internvl.py_docs.md)

### `decoded_output`

Occurrences: 60

Context: ..., max_new_tokens=20, do_sample=False)             decoded_output = processor.decode(                 generate_ids[...

[View in documentation](test_modeling_internvl.py_docs.md)

### `device_map`

Occurrences: 14

Context: ...trained(             self.small_model_checkpoint, device_map=torch_device, dtype=torch.float16         )      ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...         model.eval()         with torch.autocast(device_type=torch_device, dtype=torch.float16):             l...

[View in documentation](test_modeling_internvl.py_docs.md)

### `different`

Occurrences: 4

Context: ...Statue of Liberty and the Golden Gate Bridge from different angles. Here are the differences:\n\n1. **Foregro...

[View in documentation](test_modeling_internvl.py_docs.md)

### `do_sample`

Occurrences: 14

Context: ...ids = model.generate(**inputs, max_new_tokens=20, do_sample=False)             decoded_output = processor.dec...

[View in documentation](test_modeling_internvl.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...True,             "bos_token_id": 3,             "eos_token_id": 4,             "pad_token_id": 5,         },   ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `expected_logits`

Occurrences: 8

Context: ...16),             }         )  # fmt: skip         expected_logits = expected_logits_all.get_expectation()          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `expected_logits_all`

Occurrences: 4

Context: ...l_logits = output.logits[0, -1, :5].cpu()         expected_logits_all = Expectations(             {                 ("x...

[View in documentation](test_modeling_internvl.py_docs.md)

### `expected_output`

Occurrences: 60

Context: ...            }         )         # fmt: on         expected_output = expected_outputs.get_expectation()          sel...

[View in documentation](test_modeling_internvl.py_docs.md)

### `expected_outputs`

Occurrences: 24

Context: ...ns=True             )          # fmt: off         expected_outputs = Expectations(             {                 (No...

[View in documentation](test_modeling_internvl.py_docs.md)

### `fixtures_videos`

Occurrences: 4

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_videos/resolve/main/tennis.mp4",                     }, ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `from_pretrained`

Occurrences: 32

Context: ...generate(self):         processor = AutoProcessor.from_pretrained(self.small_model_checkpoint)         model = Inte...

[View in documentation](test_modeling_internvl.py_docs.md)

### `gc_collect`

Occurrences: 4

Context: ...ab/InternVL3-2B-hf"         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_internvl.py_docs.md)

### `generate_ids`

Occurrences: 12

Context: ...loat16)         with torch.no_grad():             generate_ids = model.generate(**inputs, max_new_tokens=20, do_...

[View in documentation](test_modeling_internvl.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ads = text_config["num_attention_heads"]      def get_config(self):         return InternVLConfig(            ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `get_expectation`

Occurrences: 14

Context: ...mt: on         expected_output = expected_outputs.get_expectation()          self.assertEqual(decoded_output, expec...

[View in documentation](test_modeling_internvl.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=InternVLConfig, has_text_modality=False)      @unittest.skip(         reason="Faili...

[View in documentation](test_modeling_internvl.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...,             "output_channels": 64,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...wen2",             "vocab_size": 99,             "hidden_size": 128,             "intermediate_size": 37,      ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_internvl.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...ngth=64,         vision_feature_layer=-1,         ignore_index=-100,         image_token_id=1,         num_chann...

[View in documentation](test_modeling_internvl.py_docs.md)

### `im_end`

Occurrences: 14

Context: ..._CONTEXT>\nPlease describe the image explicitly.<|im_end|>\n<|im_start|>assistant\n"         )         inp...

[View in documentation](test_modeling_internvl.py_docs.md)

### `im_start`

Occurrences: 28

Context: ...eam=True).raw)          prompt = (             "<|im_start|>user\n<IMG_CONTEXT>\nPlease describe the image e...

[View in documentation](test_modeling_internvl.py_docs.md)

### `image_seq_length`

Occurrences: 7

Context: ...      batch_size=3,         seq_length=7,         image_seq_length=64,         vision_feature_layer=-1,         igno...

[View in documentation](test_modeling_internvl.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...image_token_id=1,         num_channels=3,         image_size=64,         model_type="internvl",         is_tra...

[View in documentation](test_modeling_internvl.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...ture_layer=-1,         ignore_index=-100,         image_token_id=1,         num_channels=3,         image_size=64,...

[View in documentation](test_modeling_internvl.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...ch.float16)          # Forward         with torch.inference_mode():             output = model(**inputs)          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ....image_seq_length] = self.image_token_id          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... 99,             "hidden_size": 128,             "intermediate_size": 37,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...,     BitsAndBytesConfig,     InternVLConfig,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_internvl.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...e_size=64,         model_type="internvl",         is_training=True,         text_config={             "model_ty...

[View in documentation](test_modeling_internvl.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...,     InternVLConfig,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_internvl.py_docs.md)

### `max_new_tokens`

Occurrences: 14

Context: ...          generate_ids = model.generate(**inputs, max_new_tokens=20, do_sample=False)             decoded_output =...

[View in documentation](test_modeling_internvl.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...4,             "hidden_act": "silu",             "max_position_embeddings": 512,             "rope_theta": 10000,          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `medium_model_checkpoint`

Occurrences: 6

Context: ...kpoint = "OpenGVLab/InternVL3-1B-hf"         self.medium_model_checkpoint = "OpenGVLab/InternVL3-2B-hf"         cleanup(tor...

[View in documentation](test_modeling_internvl.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...12,             "rope_theta": 10000,             "mlp_ratio": 4,             "tie_word_embeddings": True,    ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ... else {}     )      def setUp(self):         self.model_tester = InternVLVisionText2TextModelTester(self)       ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...   num_channels=3,         image_size=64,         model_type="internvl",         is_training=True,         tex...

[View in documentation](test_modeling_internvl.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...h_device, dtype=torch.float16)         with torch.no_grad():             generate_ids = model.generate(**in...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...ore_index=-100,         image_token_id=1,         num_channels=3,         image_size=64,         model_type="int...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...rue,             return_tensors="pt",             num_frames=8,         ).to(torch_device, dtype=torch.float16...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...            "intermediate_size": 37,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "output_channels": 64,          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...56 Hardware limit:101376 Reducing block sizes or `num_stages` may help.`"     )     def test_flex_attention_wi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "output_channels": 64,             "hidden_act": "silu",          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...": 3,             "eos_token_id": 4,             "pad_token_id": 5,         },         vision_config={          ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...: 128,             "image_size": 64,             "patch_size": 4,             "num_channels": 3,             "...

[View in documentation](test_modeling_internvl.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-text-to-text": I...

[View in documentation](test_modeling_internvl.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...self):         config = self.get_config()         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_internvl.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...yer=self.vision_feature_layer,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...e])          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_internvl.py_docs.md)

### `pytest`

Occurrences: 2

Context: ..."  import unittest from io import BytesIO  import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_internvl.py_docs.md)

### `quantization_config`

Occurrences: 6

Context: ..._pretrained(self.medium_model_checkpoint)         quantization_config = BitsAndBytesConfig(load_in_4bit=True)         m...

[View in documentation](test_modeling_internvl.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...    "num_channels": 3,             "hidden_act": "quick_gelu",             "use_absolute_position_embeddings":...

[View in documentation](test_modeling_internvl.py_docs.md)

### `requests`

Occurrences: 15

Context: ...test from io import BytesIO  import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `require_av`

Occurrences: 5

Context: ...utils import (     Expectations,     cleanup,     require_av,     require_bitsandbytes,     require_determinis...

[View in documentation](test_modeling_internvl.py_docs.md)

### `require_bitsandbytes`

Occurrences: 3

Context: ...   Expectations,     cleanup,     require_av,     require_bitsandbytes,     require_deterministic_for_xpu,     require_t...

[View in documentation](test_modeling_internvl.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 5

Context: ...up,     require_av,     require_bitsandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_internvl.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...sandbytes,     require_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_internvl.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...ire_deterministic_for_xpu,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_internvl.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...lues=pixel_values.to(torch.bfloat16),             return_dict=True,         )["logits"]         self.parent.ass...

[View in documentation](test_modeling_internvl.py_docs.md)

### `return_tensors`

Occurrences: 16

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(torch_device, dtype=torch.float16)      ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "rope_theta": 10000,             "mlp_ratio": 4,             ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="Compile not yet sup...

[View in documentation](test_modeling_internvl.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         image_seq_length=64,         vision_fe...

[View in documentation](test_modeling_internvl.py_docs.md)

### `setUp`

Occurrences: 3

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = InternVLVision...

[View in documentation](test_modeling_internvl.py_docs.md)

### `skip_special_tokens`

Occurrences: 22

Context: ... generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True             )          # fmt: off         ex...

[View in documentation](test_modeling_internvl.py_docs.md)

### `small_model_checkpoint`

Occurrences: 30

Context: ...test.TestCase):     def setUp(self):         self.small_model_checkpoint = "OpenGVLab/InternVL3-1B-hf"         self.medium...

[View in documentation](test_modeling_internvl.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...attention_with_grads(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...on only support fp16 and bf16 data type")     def test_flash_attn_2_fp32_ln(self):         pass   @slow @require_torch_accele...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...k sizes or `num_stages` may help.`"     )     def test_flex_attention_with_grads(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_medium_model_integration_video`

Occurrences: 1

Context: ...    @require_av     @require_bitsandbytes     def test_llama_medium_model_integration_video(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_batched_generate`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_llama_small_model_integration_batched_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_batched_generate_multi_image`

Occurrences: 1

Context: ...ed output: {expected_output}",         )      def test_llama_small_model_integration_batched_generate_multi_image(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_forward`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_llama_small_model_integration_forward(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_generate`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_llama_small_model_integration_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_generate_chat_template`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_llama_small_model_integration_generate_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_generate_text_only`

Occurrences: 1

Context: ...l_logits - expected_logits)}",         )      def test_llama_small_model_integration_generate_text_only(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_llama_small_model_integration_interleaved_images_videos`

Occurrences: 1

Context: ...cted_output}",         )      @require_av     def test_llama_small_model_integration_interleaved_images_videos(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_medium_model_integration_video`

Occurrences: 1

Context: ...    @require_av     @require_bitsandbytes     def test_qwen2_medium_model_integration_video(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_batched_generate`

Occurrences: 1

Context: ...tput)      @require_deterministic_for_xpu     def test_qwen2_small_model_integration_batched_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_batched_generate_multi_image`

Occurrences: 1

Context: ...ed output: {expected_output}",         )      def test_qwen2_small_model_integration_batched_generate_multi_image(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_forward`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_qwen2_small_model_integration_forward(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_generate`

Occurrences: 1

Context: ...True)      @require_deterministic_for_xpu     def test_qwen2_small_model_integration_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_generate_chat_template`

Occurrences: 1

Context: ...rtEqual(decoded_output, expected_output)      def test_qwen2_small_model_integration_generate_chat_template(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_generate_text_only`

Occurrences: 1

Context: ...    )      @require_deterministic_for_xpu     def test_qwen2_small_model_integration_generate_text_only(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_qwen2_small_model_integration_interleaved_images_videos`

Occurrences: 1

Context: ...ire_av     @require_deterministic_for_xpu     def test_qwen2_small_model_integration_interleaved_images_videos(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip("FlashAtt...

[View in documentation](test_modeling_internvl.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_internvl.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...ype="internvl",         is_training=True,         text_config={             "model_type": "qwen2",             ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...: 10000,             "mlp_ratio": 4,             "tie_word_embeddings": True,             "bos_token_id": 3,           ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `torch`

Occurrences: 61

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import InternVLForConditio...

[View in documentation](test_modeling_internvl.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ported because in LLava models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `torch_device`

Occurrences: 39

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_internvl.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...port BytesIO  import pytest import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_internvl.py_docs.md)

### `unittest`

Occurrences: 7

Context: ... suite for the PyTorch InternVL model."""  import unittest from io import BytesIO  import pytest import requ...

[View in documentation](test_modeling_internvl.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...         "hidden_act": "quick_gelu",             "use_absolute_position_embeddings": True,         },     ):         self.parent = p...

[View in documentation](test_modeling_internvl.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...            "pad_token_id": 5,         },         vision_config={             "hidden_size": 32,             "num...

[View in documentation](test_modeling_internvl.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...eq_length=7,         image_seq_length=64,         vision_feature_layer=-1,         ignore_index=-100,         image_toke...

[View in documentation](test_modeling_internvl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...{             "model_type": "qwen2",             "vocab_size": 99,             "hidden_size": 128,            ...

[View in documentation](test_modeling_internvl.py_docs.md)

