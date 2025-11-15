# Keywords: test_modeling_mistral3.py

**File**: `tests/models/mistral3/test_modeling_mistral3.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoProcessor`

Occurrences: 5

Context: ...ate import pytest  from transformers import (     AutoProcessor,     Mistral3Config,     is_torch_available, ) fr...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `FlashAttention`

Occurrences: 1

Context: ..._dynamic(self):         pass      @unittest.skip("FlashAttention only support fp16 and bf16 data type")     def te...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `Mistral3IntegrationTest`

Occurrences: 1

Context: ...    pass   @slow @require_torch_accelerator class Mistral3IntegrationTest(unittest.TestCase):     @require_read_token     d...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `Mistral3ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Mistral3ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `Mistral3VisionText2TextModelTester`

Occurrences: 2

Context: ...lGeneration,         Mistral3Model,     )   class Mistral3VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GotOcr2 model."""  import unittest  import accele...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class Mistral3VisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...yTorch GotOcr2 model."""  import unittest  import accelerate import pytest  from transformers import (     Aut...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `add_generation_prompt`

Occurrences: 4

Context: ...cessor.apply_chat_template(             messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     all_generative_model_classes = (Mistral3ForConditionalGeneration,) if is_torch...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             Mistral3Model,         ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `apply_chat_template`

Occurrences: 4

Context: ...          }         ]          inputs = processor.apply_chat_template(             messages, add_generation_prompt=True...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...tral",             "vocab_size": 99,             "attention_dropout": 0.0,             "hidden_act": "silu",         ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         image_seq_length...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...             "sliding_window": None,             "bos_token_id": 2,             "eos_token_id": 3,             "...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `chat_template`

Occurrences: 8

Context: ...etrained(self.model_checkpoint)         processor.chat_template = processor.chat_template.replace('strftime_now("...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `check_config_can_be_init_without_params`

Occurrences: 3

Context: ...once there is a better fix for #36077         def check_config_can_be_init_without_params():             config = self.config_tester.config...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=Mistral3Config, has_text_modality=False)      def...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `config_tester`

Occurrences: 5

Context: ...ral3VisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Mistral3Config,...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `cpu_offload`

Occurrences: 1

Context: ...ckpoint, dtype=torch.bfloat16)         accelerate.cpu_offload(self.model, execution_device=torch_device)      d...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `decoded_output`

Occurrences: 16

Context: ... max_new_tokens=200, do_sample=False)             decoded_output = processor.decode(                 generate_ids[...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...self.model.generate(**inputs, max_new_tokens=200, do_sample=False)             decoded_output = processor.dec...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...None,             "bos_token_id": 2,             "eos_token_id": 3,             "pad_token_id": 4,         },   ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `execution_device`

Occurrences: 1

Context: ...oat16)         accelerate.cpu_offload(self.model, execution_device=torch_device)      def tearDown(self):         cl...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `expected_output`

Occurrences: 16

Context: ...e.",             }         )  # fmt: skip         expected_output = expected_outputs.get_expectation()         self...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `expected_outputs`

Occurrences: 12

Context: ...], skip_special_tokens=True             )         expected_outputs = Expectations(             {                 ("x...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...    self.model = Mistral3ForConditionalGeneration.from_pretrained(self.model_checkpoint, dtype=torch.bfloat16)     ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)         self.model_checkpoint = "mistralai/...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `gen_tokens`

Occurrences: 6

Context: ...uts, do_sample=False, max_new_tokens=25)          gen_tokens = output[:, inputs["input_ids"].shape[1] :]      ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...oat16)          with torch.no_grad():             generate_ids = self.model.generate(**inputs, max_new_tokens=20...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ads = text_config["num_attention_heads"]      def get_config(self):         return Mistral3Config(            ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `get_expectation`

Occurrences: 6

Context: ...: skip         expected_output = expected_outputs.get_expectation()         self.assertEqual(decoded_output, expect...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...= ConfigTester(self, config_class=Mistral3Config, has_text_modality=False)      def test_config(self):         # over...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...           "attention_dropout": 0.0,             "hidden_act": "silu",             "hidden_size": 32,         ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...0,             "hidden_act": "silu",             "hidden_size": 32,             "initializer_range": 0.02,     ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...ength=4,         vision_feature_layer=-1,         ignore_index=-100,         image_token_index=1,         num_ch...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `image_seq_length`

Occurrences: 7

Context: ...      batch_size=3,         seq_length=7,         image_seq_length=4,         vision_feature_layer=-1,         ignor...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...ge_token_index=1,         num_channels=3,         image_size=30,         model_type="mistral3",         is_tra...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...e, dtype=torch.long, device=torch_device)         image_sizes = torch.tensor(             [[self.image_size, se...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `image_token_index`

Occurrences: 7

Context: ...ture_layer=-1,         ignore_index=-100,         image_token_index=1,         num_channels=3,         image_size=30,...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ilu",             "hidden_size": 32,             "initializer_range": 0.02,             "intermediate_size": 37,     ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...age_seq_length] = self.image_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...          "initializer_range": 0.02,             "intermediate_size": 37,             "max_position_embeddings": 512,...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...port (     AutoProcessor,     Mistral3Config,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...e_size=30,         model_type="mistral3",         is_training=True,         text_config={             "model_ty...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...     generate_ids = self.model.generate(**inputs, max_new_tokens=200, do_sample=False)             decoded_output ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...            "intermediate_size": 37,             "max_position_embeddings": 512,             "num_attention_heads": 4,     ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `model_checkpoint`

Occurrences: 6

Context: ...eanup(torch_device, gc_collect=True)         self.model_checkpoint = "mistralai/Mistral-Small-3.1-24B-Instruct-2503"...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = Mistral3VisionText2TextModelTester(self)       ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...   num_channels=3,         image_size=30,         model_type="mistral3",         is_training=True,         tex...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...device, dtype=torch.bfloat16)          with torch.no_grad():             generate_ids = self.model.generate...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...     "max_position_embeddings": 512,             "num_attention_heads": 4,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ..._index=-100,         image_token_index=1,         num_channels=3,         image_size=30,         model_type="mis...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...           "num_attention_heads": 4,             "num_hidden_layers": 2,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "num_key_value_heads": 2,             "rms_norm_eps": 1e-05,          ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...": 2,             "eos_token_id": 3,             "pad_token_id": 4,         },         vision_config={          ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...": 37,             "image_size": 30,             "patch_size": 6,             "num_channels": 3,             "...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-text-to-text": M...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...self):         config = self.get_config()         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...yer=self.vision_feature_layer,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...e])          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...el."""  import unittest  import accelerate import pytest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 4

Context: ...utils import (     Expectations,     cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `require_read_token`

Occurrences: 6

Context: ...  cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...eterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...u,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...sages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         ).to(torch_devi...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"         ).to(torch_device, dtype=torch.bfloa...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "rms_norm_eps": 1e-05,             "rope_theta": 1000000000.0, ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...,             "rms_norm_eps": 1e-05,             "rope_theta": 1000000000.0,             "sliding_window": Non...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...be_init_without_params         self.config_tester.run_common_tests()      @unittest.skip(reason="Compile not yet sup...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         image_seq_length=4,         vision_fea...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...  else {}     )     _is_composite = True      def setUp(self):         self.model_tester = Mistral3Vision...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ... generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True             )         expected_outputs = Exp...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...         "rope_theta": 1000000000.0,             "sliding_window": None,             "bos_token_id": 2,           ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `strftime_now`

Occurrences: 4

Context: ....chat_template = processor.chat_template.replace('strftime_now("%Y-%m-%d")', '"2025-06-20"')          messages =...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...lf.model, execution_device=torch_device)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...Mistral3Config, has_text_modality=False)      def test_config(self):         # overwritten from `tests/test_con...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_configuration_common`

Occurrences: 2

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_eager_matches_fa2_generate`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_eager_matches_fa2_generate(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_flash_attn_2_fp32_ln`

Occurrences: 1

Context: ...on only support fp16 and bf16 data type")     def test_flash_attn_2_fp32_ln(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_flash_attn_2_from_config(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_flash_attn_2_inference_equivalence(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_flex_attention_with_grads(self):         pass   @slow @require_torch_accele...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_mistral3_integration_batched_generate`

Occurrences: 1

Context: ..._token     @require_deterministic_for_xpu     def test_mistral3_integration_batched_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_mistral3_integration_batched_generate_multi_image`

Occurrences: 1

Context: ..._token     @require_deterministic_for_xpu     def test_mistral3_integration_batched_generate_multi_image(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_mistral3_integration_generate`

Occurrences: 1

Context: ..._token     @require_deterministic_for_xpu     def test_mistral3_integration_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_mistral3_integration_generate_text_only`

Occurrences: 1

Context: ...gc_collect=True)      @require_read_token     def test_mistral3_integration_generate_text_only(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...els")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip("FlashAtt...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ... does not support attention interfaces.")     def test_sdpa_can_dispatch_on_flash(self):         pass      @unittest.skip("Pixtral ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...ype="mistral3",         is_training=True,         text_config={             "model_type": "mistral",           ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `torch`

Occurrences: 12

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         Mistral3F...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ported because in LLava models")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...t unittest  import accelerate import pytest  from transformers import (     AutoProcessor,     Mistral3Config,  ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...   Mistral3Config,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...g suite for the PyTorch GotOcr2 model."""  import unittest  import accelerate import pytest  from transforme...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...            "pad_token_id": 4,         },         vision_config={             "model_type": "pixtral",           ...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `vision_feature_layer`

Occurrences: 5

Context: ...seq_length=7,         image_seq_length=4,         vision_feature_layer=-1,         ignore_index=-100,         image_toke...

[View in documentation](test_modeling_mistral3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...            "model_type": "mistral",             "vocab_size": 99,             "attention_dropout": 0.0,      ...

[View in documentation](test_modeling_mistral3.py_docs.md)

