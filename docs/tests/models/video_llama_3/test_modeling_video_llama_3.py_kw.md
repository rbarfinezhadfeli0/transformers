# Keywords: test_modeling_video_llama_3.py

**File**: `tests/models/video_llama_3/test_modeling_video_llama_3.py`
**Keywords extracted**: 219

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     AutoProcessor,     VideoLlama3Config,     VideoLlama3ForConditi...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...n_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `Image`

Occurrences: 9

Context: ...arameterized import parameterized from PIL import Image  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     sdpa_kern...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...tions under the License. """Testing suite for the PyTorch VideoLLaMA3 model."""  import copy import gc impo...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `SiglipVision`

Occurrences: 1

Context: ...he magnitude is larger. We have some models like `SiglipVision` with             # this test passing all the tim...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...odel = model_class(config)          with tempfile.TemporaryDirectory() as tmpdirname:             model.save_pretraine...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...oLlama3VisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...s, attn_implementation="sdpa")             except ValueError:                 model_sdpa = model_class.from_pr...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `VideoLlama3IntegrationTest`

Occurrences: 1

Context: ... rtol=tol, atol=tol)   @require_torch @slow class VideoLlama3IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `VideoLlama3ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VideoLlama3ModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class VideoLlama3VisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionModelTester`

Occurrences: 2

Context: ...              f"{rtol}"                 )   class VideoLlama3VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionText2TextModelTester`

Occurrences: 2

Context: ...inference_equivalence(self):         pass   class VideoLlama3VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...") or "use_mask_token" in inspect.signature(model.__init__).parameters:                 model_from_pretraine...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `_test_encoder_eager_matches_sdpa_inference`

Occurrences: 2

Context: ...  if is_torch_available():     import torch   def _test_encoder_eager_matches_sdpa_inference(     self,     dtype,     output_attentions,     ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `add_generation_prompt`

Occurrences: 9

Context: ...pply_chat_template(self.messages, tokenize=False, add_generation_prompt=True)         inputs = self.processor(text=[text]...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `additional_model_inputs`

Occurrences: 3

Context: ...nput_name]              for key in getattr(self, "additional_model_inputs", []):                 # Some models don't have a...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...x_new_tokens = 30         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.model_tes...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `all_model_classes`

Occurrences: 10

Context: ...re does not support attentions")      if not self.all_model_classes[0]._supports_sdpa:         self.skipTest(f"{self....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `apply_chat_template`

Occurrences: 9

Context: ...h_device         )          text = self.processor.apply_chat_template(self.messages, tokenize=False, add_generation_pro...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...torch.bfloat16).eps                 torch.testing.assert_close(logits_padded, logits_padfree, rtol=tol, atol=tol...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...on_heads=4,         intermediate_size=37,         attention_dropout=0.1,         initializer_range=0.02,         scop...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `attention_mask_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...e_sizes=image_merge_sizes,             )      def attention_mask_padding_matches_padding_free_with_position_ids(         self, attn_implementation: str, fa_kwarg...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `attn_implementation`

Occurrences: 9

Context: ...s.from_pretrained(**model_from_pretrained_kwargs, attn_implementation="sdpa")             except ValueError:           ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     backend_empty_cache,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ...     self.assertEqual(             self.processor.batch_decode(output, skip_special_tokens=True),             EX...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...sdpa)          # TODO: if we can also check with `batch_size=1` without being flaky?         for batch_size in...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...           "attention_dropout": 0.0,             "bos_token_id": 0,             "eos_token_id": 1,             "...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `computed_atol`

Occurrences: 2

Context: ...adjust the `rtol` instead of `atol`).             computed_atol = outputs_magnitude * 3e-2             if dtype =...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=VideoLlama3VisionConfig, has_text_modality=False)...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ...= VideoLlama3VisionModelTester(self)         self.config_tester = ConfigTester(self, config_class=VideoLlama3Visi...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `cu_seq_lens`

Occurrences: 6

Context: ...                if fa_kwargs:                     cu_seq_lens = [0] + dummy_attention_mask.sum(1).tolist()     ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "cu_seq_lens_k": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...                   {                             "cu_seq_lens_q": cu_seq_lens.cumsum(-1).to(dtype=torch.int32),  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `curr_input_dict`

Occurrences: 13

Context: ... model_class(config).to(torch_device)             curr_input_dict = copy.deepcopy(input_dict)             _ = model...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...l/VideoLLaMA3-2B-Image-HF", dtype=torch.bfloat16, device_map=torch_device         )          text = self.proce...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False, repetition_penalty=None)         # fmt: of...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `dummy_attention_mask`

Occurrences: 5

Context: ...ts_dict["attention_mask"].flip(1)                 dummy_attention_mask = inputs_dict["attention_mask"]                 i...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `dummy_input`

Occurrences: 5

Context: ...epare_config_and_inputs_for_common()              dummy_input = inputs_dict[model_class.main_input_name]       ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `enable_flash`

Occurrences: 1

Context: ...            with sdpa_kernel(                     enable_flash=enable_kernels,                     enable_math=T...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `enable_kernels`

Occurrences: 9

Context: ...(     self,     dtype,     output_attentions,     enable_kernels,     atols=None,     rtols=None, ):     """     T...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `enable_math`

Occurrences: 1

Context: ... enable_flash=enable_kernels,                     enable_math=True,                     enable_mem_efficient=en...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `enable_mem_efficient`

Occurrences: 1

Context: ...            enable_math=True,                     enable_mem_efficient=enable_kernels,                 ):               ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `encoder_key_length`

Occurrences: 3

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `encoder_seq_length`

Occurrences: 5

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ... 0.0,             "bos_token_id": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ...], return_tensors="pt").to(torch_device)          expected_input_ids = [151644, 872, 198] + [151655] * 10549 + [198, 7...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `expected_pixel_slice`

Occurrences: 2

Context: ...input_ids, inputs.input_ids[0].tolist())          expected_pixel_slice = torch.tensor(             [                 [-0...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `fa_kwargs`

Occurrences: 2

Context: ...tion_ids(         self, attn_implementation: str, fa_kwargs: bool = False     ):         max_new_tokens = 30 ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_f...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `floats_tensor`

Occurrences: 3

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     sdpa_kernel, )   if is_torch...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...    try:                 model_sdpa = model_class.from_pretrained(**model_from_pretrained_kwargs, attn_implementati...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...tention_dropout": 0.0,             "hidden_act": "gelu_pytorch_tanh",             "hidden_size": 32,             "int...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...self.image_size // self.patch_size) ** 2      def get_config(self):         return VideoLlama3VisionConfig(   ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...in a striking red dress",             }         ).get_expectation()         # fmt: on          self.assertEqual(   ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...nput_ids"][~dummy_attention_mask.bool()] = config.get_text_config().pad_token_id                  model = (        ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `grid_thw`

Occurrences: 8

Context: ... *value.shape[1:])                     if key == "grid_thw":                         extension = torch.randi...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `has_attentions`

Occurrences: 5

Context: ...ction from the namespace.     """     if not self.has_attentions:         self.skipTest(reason="Model architecture...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...ester(self, config_class=VideoLlama3VisionConfig, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...": 1,             "pad_token_id": 2,             "hidden_act": "silu",             "hidden_size": 32,         ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ... image_size=14,         is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...model_sdpa(**prepared_inputs)              key = "hidden_states"              # TODO: rename logits -> hidden_sta...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     sdpa_kernel, )   if is_torch_available():   ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 14

Context: ...       "pixel_values": pixel_values,             "image_grid_thw": torch.tensor([[1, 1, 1]] * self.batch_size, dev...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `image_merge_sizes`

Occurrences: 14

Context: ...lf.batch_size, device=torch_device),             "image_merge_sizes": torch.tensor([1] * self.batch_size, device=torc...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...    patch_size=2,         num_channels=3,         image_size=14,         is_training=True,         hidden_size...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...   },         use_token_compression=True,         image_token_id=3,         video_token_id=4,     ):         self....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e_size=37,         attention_dropout=0.1,         initializer_range=0.02,         scope=None,     ):         self.par...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `input_data_batch_size`

Occurrences: 6

Context: ...flaky?         for batch_size in [7]:             input_data_batch_size = batch_size              processed_inputs = {}  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ...ultiple image tokens.         """         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...f test_modeling_common.py, as SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `inputs_dict`

Occurrences: 41

Context: ..._class in self.all_model_classes:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...ling_common.py, as SIGLIP does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...deoLLaMA3 model."""  import copy import gc import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         attention_dropout=0.1,         initia...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions              self.assertE...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...rocessed_inputs.items():                 if torch.is_floating_point(value):                     value = value.to(dtyp...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ama3VisionConfig,     VideoLlama3VisionModel,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `is_training`

Occurrences: 6

Context: ...   num_channels=3,         image_size=14,         is_training=True,         hidden_size=64,         num_hidden_...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)          for model_class in...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...            "intermediate_size": 64,             "layer_norm_eps": 1e-06,             "model_type": "video_llama_3...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `logits_eager`

Occurrences: 5

Context: ... TODO: rename logits -> hidden_states             logits_eager = outputs_eager[key][-1]             logits_sdpa ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `logits_padded`

Occurrences: 2

Context: ...ee_inputs_dict, use_cache=False)                  logits_padded = res_padded.logits[inputs_dict["attention_mask"]...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `logits_padfree`

Occurrences: 2

Context: ...ts_dict["attention_mask"].bool()]                 logits_padfree = res_padfree.logits[0]                  # accept...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `logits_sdpa`

Occurrences: 4

Context: ...logits_eager = outputs_eager[key][-1]             logits_sdpa = outputs_sdpa[key][-1]              if torch_dev...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...ed_inputs = {}             processed_inputs[model.main_input_name] = inputs_dict[model.main_input_name]            ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...eq_lens, device=torch_device)                     max_length = cu_seq_lens.diff().max().item()                ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...ngth_q": max_length,                             "max_length_k": max_length,                         }          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...(dtype=torch.int32),                             "max_length_q": max_length,                             "max_le...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...tion: str, fa_kwargs: bool = False     ):         max_new_tokens = 30         for model_class in self.all_generati...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...            "intermediate_size": 37,             "max_position_embeddings": 512,             "max_window_layers": 3,       ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "max_window_layers": 3,             "model_type": "qwen2",          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `mean_relative_diff`

Occurrences: 2

Context: ...       if np.mean(results) < 0.8:                 mean_relative_diff = ((logits_sdpa - logits_eager).abs() / (logits_e...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `merge_sizes`

Occurrences: 8

Context: ...ce=torch_device)                     elif key == "merge_sizes":                         extension = torch.ones(...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_class`

Occurrences: 30

Context: ...", True, torch.float16): 5e-3,         }      for model_class in self.all_model_classes:         config, inputs...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_eager`

Occurrences: 5

Context: ...= model_sdpa.eval().to(torch_device)              model_eager = model_class.from_pretrained(**model_from_pretra...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_from_pretrained_kwargs`

Occurrences: 5

Context: ...    model.save_pretrained(tmpdirname)             model_from_pretrained_kwargs = {                 "pretrained_model_name_or_pat...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...ave a shared API             try:                 model_sdpa = model_class.from_pretrained(**model_from_pretra...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_tester`

Occurrences: 21

Context: ...model_classes:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         se...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...             "max_window_layers": 3,             "model_type": "qwen2",             "num_attention_heads": 4, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ... well (& for FA2 as well!)             with torch.no_grad():                 with sdpa_kernel(             ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...den_size=64,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         attentio...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 11

Context: ...     batch_size=12,         patch_size=2,         num_channels=3,         image_size=14,         is_training=Tru...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_hidden_layers`

Occurrences: 13

Context: ...is_training=True,         hidden_size=64,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...self.video_token_id = video_token_id         self.num_image_tokens = 32         self.seq_length = seq_length + self....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "num_key_value_heads": 2,             "rms_norm_eps": 1e-06,          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ... config, pixel_values = config_and_inputs         num_patches = self.image_size // config.patch_size         in...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest import requests import torch....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `one_img_length`

Occurrences: 3

Context: ...ize = config.vision_config.patch_size             one_img_length = (self.model_tester.image_size**2) // (patch_siz...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `others`

Occurrences: 1

Context: ..., True, torch.bfloat16): 3e-2,  # (different from others)             ("cuda", True, torch.float16): 5e-3,...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...h, encoder_key_length],             )             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `output_attentions`

Occurrences: 13

Context: ..._matches_sdpa_inference(     self,     dtype,     output_attentions,     enable_kernels,     atols=None,     rtols=No...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...ts.update(                 {                     "output_hidden_states": True,                     "output_attentions": ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `outputs_eager`

Occurrences: 2

Context: ...items()                     }                     outputs_eager = model_eager(**prepared_inputs)                 ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `outputs_magnitude`

Occurrences: 3

Context: ...s with maximal values around 3.0/4.0.             outputs_magnitude = float(                 (torch.max(logits_sdpa.a...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `outputs_sdpa`

Occurrences: 2

Context: ...odel_eager(**prepared_inputs)                     outputs_sdpa = model_sdpa(**prepared_inputs)              key ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...": 0,             "eos_token_id": 1,             "pad_token_id": 2,             "hidden_act": "silu",           ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...atches_sdpa_inference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_ke...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `padfree_inputs_dict`

Occurrences: 3

Context: ...g().unsqueeze(0).to(torch_device)                 padfree_inputs_dict = {                     "pixel_values": inputs_di...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `padfree_positions`

Occurrences: 4

Context: ...     )                  # flatten                 padfree_positions = torch.cat(                     [torch.arange(le...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...pytest import requests import torch.nn as nn from parameterized import parameterized from PIL import Image  from ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ...f,         parent,         batch_size=12,         patch_size=2,         num_channels=3,         image_size=14,...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": VideoLlama3ForConditiona...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 35

Context: ...lue = value.to(dtype)                  if key == "pixel_values":                     continue                  #...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...n_mask.bool()].unsqueeze(0),                     "position_ids": padfree_positions,                 }           ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 9

Context: ...:         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         set_config_for_less_flaky_test(config) ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `prepared_inputs`

Occurrences: 5

Context: ...e_kernels,                 ):                     prepared_inputs = self._prepare_for_class(processed_inputs, model...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 1

Context: ...model_from_pretrained_kwargs = {                 "pretrained_model_name_or_path": tmpdirname,                 "dtype": dtype,    ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `processed_inputs`

Occurrences: 11

Context: ...  input_data_batch_size = batch_size              processed_inputs = {}             processed_inputs[model.main_inpu...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest import requests import torch.nn as nn from parame...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `repetition_penalty`

Occurrences: 6

Context: ...ate(**inputs, max_new_tokens=20, do_sample=False, repetition_penalty=None)         # fmt: off         EXPECTED_DECODED...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `requests`

Occurrences: 2

Context: ...unittest  import numpy as np import pytest import requests import torch.nn as nn from parameterized import p...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ... (     Expectations,     backend_empty_cache,     require_flash_attn,     require_torch,     require_torch_gpu,     se...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ... backend_empty_cache,     require_flash_attn,     require_torch,     require_torch_gpu,     set_config_for_less_f...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...e,     require_flash_attn,     require_torch,     require_torch_gpu,     set_config_for_less_flaky_test,     set_mode...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `res_padded`

Occurrences: 2

Context: ...igger packed SDPA/FLEX/EAGER path                 res_padded = model(**inputs_dict, use_cache=False)          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `res_padfree`

Occurrences: 2

Context: ...l(**inputs_dict, use_cache=False)                 res_padfree = model(**padfree_inputs_dict, use_cache=False)  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `retain_grad`

Occurrences: 2

Context: ... = outputs.hidden_states[0]         hidden_states.retain_grad()          if self.has_attentions:             at...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `retain_graph`

Occurrences: 1

Context: ...tain_grad()          output.flatten()[0].backward(retain_graph=True)          self.assertIsNotNone(hidden_states...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True         # force eager attention to support...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ... self.processor(text=[text], images=[self.image], return_tensors="pt").to(torch_device)          expected_input_id...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...           "num_key_value_heads": 2,             "rms_norm_eps": 1e-06,             "rope_scaling": None,       ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `rope_scaling`

Occurrences: 1

Context: ...,             "rms_norm_eps": 1e-06,             "rope_scaling": None,             "rope_theta": 1000000.0,     ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...6,             "rope_scaling": None,             "rope_theta": 1000000.0,             "sliding_window": None, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_get_set_embeddings(self):  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...oraryDirectory() as tmpdirname:             model.save_pretrained(tmpdirname)             model_from_pretrained_kwa...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `sdpa_kernel`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     sdpa_kernel, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `sdpa_kernels_enabled`

Occurrences: 1

Context: ...olerances for eager <> sdpa tests. Key = (device, sdpa_kernels_enabled, dtype)     if atols is None:         atols = {  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...   config._attn_implementation = "eager"          seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...zer_range         self.scope = scope         self.seq_length = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `setUp`

Occurrences: 3

Context: ... False     test_disk_offload_bin = False      def setUp(self):         self.model_tester = VideoLlama3Vis...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `set_config_for_less_flaky_test`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,    ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `set_model_for_less_flaky_test`

Occurrences: 3

Context: ...orch_gpu,     set_config_for_less_flaky_test,     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ...ual(             self.processor.decode(output[0], skip_special_tokens=True),             EXPECTED_DECODED_TEXT,        ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...            "rope_theta": 1000000.0,             "sliding_window": None,             "tie_word_embeddings": True, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `sub_configs`

Occurrences: 4

Context: ...put_attentions = True             for k in config.sub_configs:                 getattr(config, k).output_attent...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `target_len`

Occurrences: 5

Context: ...es = processed_inputs["pixel_values"]             target_len = torch.sum(processed_inputs["grid_thw"].prod(dim...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...open(requests.get(url, stream=True).raw)      def tearDown(self):         gc.collect()         backend_empty...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...."""  import copy import gc import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...type, output_attentions, enable_kernels)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...a3VisionConfig, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...eddings = False     test_head_masking = False     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ..._masking = False     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False      de...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ..._MATCHES_SDPA_INFERENCE_PARAMETERIZATION)     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_flash_attn_2_inference_equivalence`

Occurrences: 1

Context: ...ional inputs (grid_thw and merge_sizes)")     def test_flash_attn_2_inference_equivalence(self):         pass      @unittest.skip("Vision m...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...ional inputs (grid_thw and merge_sizes)")     def test_flash_attn_2_inference_equivalence_right_padding(self):         pass      @unittest.skip("Vision m...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_flash_attn_kernels_inference_equivalence`

Occurrences: 1

Context: ...ional inputs (grid_thw and merge_sizes)")     def test_flash_attn_kernels_inference_equivalence(self):         pass   class VideoLlama3VisionText...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_head_masking`

Occurrences: 2

Context: ...ge_sizes"]     test_resize_embeddings = False     test_head_masking = False     test_cpu_offload = False     test_dis...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ngth, encoder_key_length],             )      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_mismatching_num_image_tokens`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_mismatching_num_image_tokens(self):         """         Tests that VLMs throug...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_pruning`

Occurrences: 1

Context: ...o-text": VideoLlama3ForConditionalGeneration}     test_pruning = False     test_head_masking = False     _is_com...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...al_model_inputs = ["grid_thw", "merge_sizes"]     test_resize_embeddings = False     test_head_masking = False     test_cp...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_small_model_integration_test(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test_batch`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test_batch_different_resolutions`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch_different_resolutions(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test_batch_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_flashatt2(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test_batch_wo_image`

Occurrences: 1

Context: ...        EXPECTED_DECODED_TEXT,         )      def test_small_model_integration_test_batch_wo_image(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_small_model_integration_test_batch_wo_image_flashatt2`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_small_model_integration_test_batch_wo_image_flashatt2(self):         model = VideoLlama3ForConditionalG...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...h_fp16_available_on_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odel,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `text_config`

Occurrences: 12

Context: ... image_size=14,         is_training=True,         text_config={             "attention_dropout": 0.0,          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...             "sliding_window": None,             "tie_word_embeddings": True,             "vocab_size": 99,         }, ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `torch`

Occurrences: 82

Context: ... numpy as np import pytest import requests import torch.nn as nn from parameterized import parameterized ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ... numpy as np import pytest import requests import torch.nn as nn from parameterized import parameterized fro...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `torch_device`

Occurrences: 45

Context: ...     set_model_for_less_flaky_test,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... import parameterized from PIL import Image  from transformers import (     AutoProcessor,     VideoLlama3Config...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Llama3VisionModel,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     backend_empty_cach...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ss_flaky_test,     slow,     torch_device, ) from transformers.utils import (     is_torch_bf16_available_on_device,  ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...y import gc import inspect import tempfile import unittest  import numpy as np import pytest import requests...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `use_attention_mask`

Occurrences: 2

Context: ...ference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):        ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...                res_padded = model(**inputs_dict, use_cache=False)                 res_padfree = model(**padf...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `use_mask_token`

Occurrences: 3

Context: ...e,             }              if hasattr(config, "use_mask_token") or "use_mask_token" in inspect.signature(model....

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `use_token_compression`

Occurrences: 5

Context: ...             "patch_size": 14,         },         use_token_compression=True,         image_token_id=3,         video_tok...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `video_token_id`

Occurrences: 6

Context: ...mpression=True,         image_token_id=3,         video_token_id=4,     ):         self.parent = parent         se...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...             "vocab_size": 99,         },         vision_config={             "attention_dropout": 0.0,          ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...        "tie_word_embeddings": True,             "vocab_size": 99,         },         vision_config={         ...

[View in documentation](test_modeling_video_llama_3.py_docs.md)

