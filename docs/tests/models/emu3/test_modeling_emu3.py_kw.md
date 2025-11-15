# Keywords: test_modeling_emu3.py

**File**: `tests/models/emu3/test_modeling_emu3.py`
**Keywords extracted**: 124

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 5

Context: ... import hf_hub_download  from transformers import BitsAndBytesConfig, Emu3Config, Emu3TextConfig, is_torch_available, ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Emu3IntegrationTest`

Occurrences: 1

Context: ..._cache(self):         pass   @require_torch class Emu3IntegrationTest(unittest.TestCase):     @slow     @require_bitsan...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Emu3Text2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Emu3Text2TextModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Emu3Text2TextModelTester`

Occurrences: 2

Context: ...  Emu3Model,         Emu3Processor,     )   class Emu3Text2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Emu3Vision2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Emu3Vision2TextModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Emu3Vision2TextModelTester`

Occurrences: 2

Context: ...tom_4d_attention_mask(self):         pass   class Emu3Vision2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_emu3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_emu3.py_docs.md)

### `Image`

Occurrences: 6

Context: ...n   if is_vision_available():     from PIL import Image  if is_torch_available():     import torch      f...

[View in documentation](test_modeling_emu3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_emu3.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 3

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_emu3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch emu3 model."""  import unittest  import numpy as ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Emu3ForCausalLM,) if i...

[View in documentation](test_modeling_emu3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...,     )   class Emu3Text2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_emu3.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Emu3ForCausalLM,) if is_torch_available() else...

[View in documentation](test_modeling_emu3.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...orch.nonzero(input_ids == image_wrapper_token_id, as_tuple=True)[0][0]             offset = input_ids.shape[...

[View in documentation](test_modeling_emu3.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = input_ids.ne(self.pad_token_id).to(torch_device...

[View in documentation](test_modeling_emu3.py_docs.md)

### `attn_resolutions`

Occurrences: 1

Context: ...  "hidden_size": self.base_channels,             "attn_resolutions": [],         }         return Emu3Config(text_co...

[View in documentation](test_modeling_emu3.py_docs.md)

### `base_channels`

Occurrences: 6

Context: ...20,         temporal_downsample_factor=1,         base_channels=32,         vq_channel_multiplier=[1, 2, 1],     ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...ens=40, do_sample=False)         text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `batch_id`

Occurrences: 1

Context: ...mage_tokens          def prefix_allowed_tokens_fn(batch_id, input_ids):             height, width = HEIGHT, ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Fal...

[View in documentation](test_modeling_emu3.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...lizer_range=0.02,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,     ):         self.pa...

[View in documentation](test_modeling_emu3.py_docs.md)

### `channel_multiplier`

Occurrences: 1

Context: ..."base_channels": self.base_channels,             "channel_multiplier": self.vq_channel_multiplier,             "hidden...

[View in documentation](test_modeling_emu3.py_docs.md)

### `codebook_size`

Occurrences: 7

Context: ... image_token_id=3,         image_size=15,         codebook_size=20,         temporal_downsample_factor=1,        ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=Emu3TextConfig, hidden_size=37)      def test_con...

[View in documentation](test_modeling_emu3.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...ter = Emu3Text2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Emu3TextConfig,...

[View in documentation](test_modeling_emu3.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ...rtTrue(out.shape[1] == 54)          image = model.decode_image_tokens(image_tokens=out[:, inputs.input_ids.shape[1] :],...

[View in documentation](test_modeling_emu3.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...ids = model.generate(**inputs, max_new_tokens=40, do_sample=False)         text = processor.batch_decode(gene...

[View in documentation](test_modeling_emu3.py_docs.md)

### `eof_token_id`

Occurrences: 3

Context: ...r.pad_token_id], device=model.device)             eof_token_id = torch.tensor([processor.tokenizer.eof_token_id]...

[View in documentation](test_modeling_emu3.py_docs.md)

### `eoi_token_id`

Occurrences: 3

Context: ...apper_token_id], device=model.device)             eoi_token_id = torch.tensor([processor.tokenizer.eoi_token_id]...

[View in documentation](test_modeling_emu3.py_docs.md)

### `eol_token_id`

Occurrences: 2

Context: ...r.eof_token_id], device=model.device)             eol_token_id = processor.tokenizer.encode("<|extra_200|>", ret...

[View in documentation](test_modeling_emu3.py_docs.md)

### `eos_token_id`

Occurrences: 13

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_emu3.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_emu3.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...lf):         model = Emu3ForConditionalGeneration.from_pretrained(             "BAAI/Emu3-Chat-hf", quantization_co...

[View in documentation](test_modeling_emu3.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...ront legs stretched out in']  # fmt: skip         generated_ids = model.generate(**inputs, max_new_tokens=40, do_...

[View in documentation](test_modeling_emu3.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...token_id).to(torch_device)          config = self.get_config()          return config, input_ids, attention_ma...

[View in documentation](test_modeling_emu3.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...ECTED_TEXT_COMPLETION = EXPECTED_TEXT_COMPLETIONS.get_expectation()          generated_ids = model.generate(**input...

[View in documentation](test_modeling_emu3.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...ter = ConfigTester(self, config_class=Emu3Config, has_text_modality=False, hidden_size=37)      def test_config(self)...

[View in documentation](test_modeling_emu3.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ytest import requests from huggingface_hub import hf_hub_download  from transformers import BitsAndBytesConfig, Emu...

[View in documentation](test_modeling_emu3.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...is_training=False,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_emu3.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt numpy as np import pytest import requests from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_area`

Occurrences: 1

Context: ...    return_for_image_generation=True,             image_area=1600,         ).to(model.device)         self.ass...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_seq_length`

Occurrences: 5

Context: ...         vq_channel_multiplier=[1, 2, 1],         image_seq_length=12,         vq_img_token_start_id=3,     ):      ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...eos_token_id=2,         image_token_id=3,         image_size=15,         codebook_size=20,         temporal_do...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_sizes`

Occurrences: 10

Context: ... self.image_size,             ]         )         image_sizes = [[self.image_size, self.image_size]] * self.bat...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...  bos_token_id=1,         eos_token_id=2,         image_token_id=3,         image_size=15,         codebook_size=2...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_tokens`

Occurrences: 2

Context: ...         VISUAL_TOKENS = model.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_fn(batch_id, i...

[View in documentation](test_modeling_emu3.py_docs.md)

### `image_wrapper_token_id`

Occurrences: 3

Context: ...        visual_tokens = VISUAL_TOKENS             image_wrapper_token_id = torch.tensor([processor.tokenizer.image_wrapper...

[View in documentation](test_modeling_emu3.py_docs.md)

### `images_test`

Occurrences: 1

Context: ...download(             repo_id="raushan-testing-hf/images_test",             filename="emu3_image.npy",         ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...=37,         max_position_embeddings=512,         initializer_range=0.02,         pad_token_id=0,         bos_token_i...

[View in documentation](test_modeling_emu3.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ...ntion_mask,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_emu3.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...n_heads=2,         num_key_value_heads=2,         intermediate_size=37,         max_position_embeddings=512,         ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...eddings=self.max_position_embeddings,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_emu3.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...t BitsAndBytesConfig, Emu3Config, Emu3TextConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_emu3.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...     batch_size=13,         seq_length=7,         is_training=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_emu3.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ..., Emu3Config, Emu3TextConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_emu3.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=40, do_sample=False)         text = processor.bat...

[View in documentation](test_modeling_emu3.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...ue_heads=2,         intermediate_size=37,         max_position_embeddings=512,         initializer_range=0.02,         pad_...

[View in documentation](test_modeling_emu3.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ... else {}     )      def setUp(self):         self.model_tester = Emu3Text2TextModelTester(self)         self.con...

[View in documentation](test_modeling_emu3.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key_value_heads=2,         interme...

[View in documentation](test_modeling_emu3.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=2,         num_key...

[View in documentation](test_modeling_emu3.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ..._layers=2,         num_attention_heads=2,         num_key_value_heads=2,         intermediate_size=37,         max_posi...

[View in documentation](test_modeling_emu3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e PyTorch emu3 model."""  import unittest  import numpy as np import pytest import requests from huggingf...

[View in documentation](test_modeling_emu3.py_docs.md)

### `original_pixels`

Occurrences: 2

Context: ...           repo_type="dataset",         )         original_pixels = np.load(filepath)         self.assertTrue(np.al...

[View in documentation](test_modeling_emu3.py_docs.md)

### `pad_token_id`

Occurrences: 16

Context: ...ings=512,         initializer_range=0.02,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_emu3.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...("BAAI/Emu3-Chat-hf")         processor.tokenizer.padding_side = "left"          image = Image.open(requests.get...

[View in documentation](test_modeling_emu3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 2

Context: ...ForCausalLM,) if is_torch_available() else ()     pipeline_model_mapping = (         {             "text-generation": Emu3...

[View in documentation](test_modeling_emu3.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ...s.ne(self.pad_token_id).to(torch_device)          pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_emu3.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 3

Context: ...odel.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_fn(batch_id, input_ids):             height, width =...

[View in documentation](test_modeling_emu3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...        self.eos_token_id = eos_token_id      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_emu3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...os_token_id=self.eos_token_id,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_emu3.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...l."""  import unittest  import numpy as np import pytest import requests from huggingface_hub import hf_hu...

[View in documentation](test_modeling_emu3.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...from_pretrained(             "BAAI/Emu3-Chat-hf", quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...          filepath = hf_hub_download(             repo_id="raushan-testing-hf/images_test",             fil...

[View in documentation](test_modeling_emu3.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...           filename="emu3_image.npy",             repo_type="dataset",         )         original_pixels = np...

[View in documentation](test_modeling_emu3.py_docs.md)

### `requests`

Occurrences: 6

Context: ...unittest  import numpy as np import pytest import requests from huggingface_hub import hf_hub_download  from...

[View in documentation](test_modeling_emu3.py_docs.md)

### `require_bitsandbytes`

Occurrences: 5

Context: ...mers.testing_utils import (     Expectations,     require_bitsandbytes,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_emu3.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...(     Expectations,     require_bitsandbytes,     require_torch,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 4

Context: ...     require_bitsandbytes,     require_torch,     require_torch_large_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_emu3.py_docs.md)

### `return_for_image_generation`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             return_for_image_generation=True,             image_area=1600,         ).to(m...

[View in documentation](test_modeling_emu3.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(model.device, torch.float16)          # ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip("Doesn't work, tensors are ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=False,         vocab_size=...

[View in documentation](test_modeling_emu3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = Emu3Text2TextM...

[View in documentation](test_modeling_emu3.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...     text = processor.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_emu3.py_docs.md)

### `temporal_downsample_factor`

Occurrences: 5

Context: ... image_size=15,         codebook_size=20,         temporal_downsample_factor=1,         base_channels=32,         vq_channel_m...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...ig_class=Emu3TextConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...h prevent offloding on that module"     )     def test_cpu_offload(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...e not almost same")  # TODO raushan fixme     def test_custom_4d_attention_mask(self):         pass   class Emu3Vision2TextModelT...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...h prevent offloding on that module"     )     def test_disk_offload_bin(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...h prevent offloding on that module"     )     def test_disk_offload_safetensors(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...dynamic control flow in vision backbone")     def test_generate_with_static_cache(self):         pass   @require_torch class Emu3In...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_model_generate_images`

Occurrences: 1

Context: ...ytes     @require_torch_large_accelerator     def test_model_generate_images(self):         model = Emu3ForConditionalGenerati...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...ase):     @slow     @require_bitsandbytes     def test_model_generation(self):         model = Emu3ForConditionalGenerati...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_model_generation_batched`

Occurrences: 1

Context: ...ytes     @require_torch_large_accelerator     def test_model_generation_batched(self):         model = Emu3ForConditionalGenerati...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_model_generation_multi_image`

Occurrences: 1

Context: ...ytes     @require_torch_large_accelerator     def test_model_generation_multi_image(self):         model = Emu3ForConditionalGenerati...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_availab...

[View in documentation](test_modeling_emu3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_emu3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_emu3.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...tensor([self.batch_size, self.seq_length], config.text_config.vocab_size)         input_ids[input_ids == self.i...

[View in documentation](test_modeling_emu3.py_docs.md)

### `torch`

Occurrences: 12

Context: ...import Image  if is_torch_available():     import torch      from transformers import (         Emu3ForCa...

[View in documentation](test_modeling_emu3.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_emu3.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import BitsAndBytesConfig, Emu3Config, Emu3TextCo...

[View in documentation](test_modeling_emu3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     Expectations,     require_bitsandbyt...

[View in documentation](test_modeling_emu3.py_docs.md)

### `unittest`

Occurrences: 9

Context: ...ting suite for the PyTorch emu3 model."""  import unittest  import numpy as np import pytest import requests...

[View in documentation](test_modeling_emu3.py_docs.md)

### `visual_tokens`

Occurrences: 2

Context: ...        height, width = HEIGHT, WIDTH             visual_tokens = VISUAL_TOKENS             image_wrapper_token_i...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vocab_map`

Occurrences: 7

Context: ...ere at the beginning of total vocab size          vocab_map = {i: chr(i) for i in range(self.vocab_size)}    ...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ... seq_length=7,         is_training=False,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vocabulary_map`

Occurrences: 1

Context: ...fig(text_config=text_config, vq_config=vq_config, vocabulary_map=vocab_map)      def prepare_config_and_inputs_for...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vocabulary_mapping`

Occurrences: 1

Context: ...TH = image_sizes[0]         VISUAL_TOKENS = model.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_f...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vq_channel_multiplier`

Occurrences: 4

Context: ...ample_factor=1,         base_channels=32,         vq_channel_multiplier=[1, 2, 1],         image_seq_length=12,         v...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vq_config`

Occurrences: 3

Context: ...os_token_id=self.eos_token_id,         )          vq_config = {             "codebook_size": self.codebook_si...

[View in documentation](test_modeling_emu3.py_docs.md)

### `vq_img_token_start_id`

Occurrences: 5

Context: ...r=[1, 2, 1],         image_seq_length=12,         vq_img_token_start_id=3,     ):         self.parent = parent         se...

[View in documentation](test_modeling_emu3.py_docs.md)

