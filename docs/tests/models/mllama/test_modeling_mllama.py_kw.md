# Keywords: test_modeling_mllama.py

**File**: `tests/models/mllama/test_modeling_mllama.py`
**Keywords extracted**: 181

---

## Keyword Index

### `AssertionError`

Occurrences: 1

Context: ...c(self):         pass      @unittest.skip(reason="AssertionError: Items in the second set but not the first: might...

[View in documentation](test_modeling_mllama.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...t import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     MllamaConfig,     Ml...

[View in documentation](test_modeling_mllama.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 6

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     MllamaConfig,     MllamaForCausalLM,     Mll...

[View in documentation](test_modeling_mllama.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...available, ) from transformers.cache_utils import Cache from transformers.models.mllama.configuration_mll...

[View in documentation](test_modeling_mllama.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_mllama.py_docs.md)

### `CrossAttention`

Occurrences: 1

Context: ...skip("For some unknown reasons the tests fails in CrossAttention layer when doing torch.sdpa(). ")     @pytest.mar...

[View in documentation](test_modeling_mllama.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_mllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_mllama.py_docs.md)

### `Image`

Occurrences: 7

Context: ...ch  if is_vision_available():     from PIL import Image   class MllamaText2TextModelTester:     def __ini...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaConfig`

Occurrences: 3

Context: ... (     AutoProcessor,     BitsAndBytesConfig,     MllamaConfig,     MllamaForCausalLM,     MllamaForConditionalG...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaForCausalLMModelTest`

Occurrences: 1

Context: ...snan(logits).any().item())   @require_torch class MllamaForCausalLMModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaForConditionalGeneration`

Occurrences: 13

Context: ...fig,     MllamaConfig,     MllamaForCausalLM,     MllamaForConditionalGeneration,     MllamaModel,     is_torch_available,     is_...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...ed_custom_inputs         )   @require_torch class MllamaForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaForConditionalGenerationModelTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class MllamaForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaModel`

Occurrences: 2

Context: ...CausalLM,     MllamaForConditionalGeneration,     MllamaModel,     is_torch_available,     is_vision_available,...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class MllamaText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaTextConfig`

Occurrences: 3

Context: ...formers.models.mllama.configuration_mllama import MllamaTextConfig from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_mllama.py_docs.md)

### `MllamaVisionText2TextModelTester`

Occurrences: 2

Context: ...MllamaTextConfig, has_text_modality=True)   class MllamaVisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_mllama.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Mllama model."""  import unittest  import pytest ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `MllamaForConditio...

[View in documentation](test_modeling_mllama.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...Image   class MllamaText2TextModelTester:     def __init__(         self,         parent,         ignore_ind...

[View in documentation](test_modeling_mllama.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 1

Context: ...       self.assertTrue("loss" in output)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_mllama.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...ecial cache for self and cross attentions     def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_mllama.py_docs.md)

### `actual_logits`

Occurrences: 7

Context: ...():             output = model(**inputs)          actual_logits = output.logits[0, -1, :5].cpu()         expected...

[View in documentation](test_modeling_mllama.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...mpt = processor.apply_chat_template(conversation, add_generation_prompt=True)         inputs = processor(text=prompt, ima...

[View in documentation](test_modeling_mllama.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...uts_for_common()          for model_class in self.all_generative_model_classes:             model = model_class(config)         ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...or `MllamaForConditionalGeneration`.     """      all_model_classes = (MllamaForCausalLM,) if is_torch_available() el...

[View in documentation](test_modeling_mllama.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...         },         ]          prompt = processor.apply_chat_template(conversation, add_generation_prompt=True)        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 5

Context: ...ig["image_size"],             ]         )         aspect_ratio_ids = torch.tensor([[6] * self.batch_size], device=to...

[View in documentation](test_modeling_mllama.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 7

Context: ...ze], device=torch_device).transpose(0, 1)         aspect_ratio_mask = torch.ones(self.batch_size, self.max_num_images...

[View in documentation](test_modeling_mllama.py_docs.md)

### `attention_mask`

Occurrences: 16

Context: ...f.seq_length], config.vocab_size - 1) + 1         attention_mask = input_ids.ne(1).to(torch_device)         return...

[View in documentation](test_modeling_mllama.py_docs.md)

### `base_model_checkpoint`

Occurrences: 9

Context: ...test.TestCase):     def setUp(self):         self.base_model_checkpoint = "meta-llama/Llama-3.2-11B-Vision"         self....

[View in documentation](test_modeling_mllama.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...d = self.text_config["pad_token_id"]         self.batch_size = 3      def get_config(self):         return Mll...

[View in documentation](test_modeling_mllama.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...lt"},             "pad_token_id": 0,             "bos_token_id": 1,             "eos_token_id": 2,         },   ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.cache_utils import Cache from transformers.models.mllama.conf...

[View in documentation](test_modeling_mllama.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...nfig_class=MllamaConfig, has_text_modality=False, common_properties=["image_token_index"]         )      def test_con...

[View in documentation](test_modeling_mllama.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_mllama.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=MllamaTextConfig, has_text_modality=True)   class...

[View in documentation](test_modeling_mllama.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...r = MllamaText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=MllamaTextConfi...

[View in documentation](test_modeling_mllama.py_docs.md)

### `configuration_mllama`

Occurrences: 1

Context: ...tils import Cache from transformers.models.mllama.configuration_mllama import MllamaTextConfig from transformers.testing...

[View in documentation](test_modeling_mllama.py_docs.md)

### `create_and_check_mllama_model_fp16_forward`

Occurrences: 2

Context: ...mask}         return config, inputs_dict      def create_and_check_mllama_model_fp16_forward(self, config, input_ids, attention_mask):        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `cross_attention_layers`

Occurrences: 5

Context: ...": 1,             "eos_token_id": 2,             "cross_attention_layers": [1],         },         vision_config={        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `cross_attention_mask`

Occurrences: 13

Context: ...mask = aspect_ratio_mask.to(torch_device)         cross_attention_mask = torch.ones(             (self.batch_size, self....

[View in documentation](test_modeling_mllama.py_docs.md)

### `decoded_output`

Occurrences: 15

Context: ...uts, do_sample=False, max_new_tokens=25)          decoded_output = processor.decode(output[0], skip_special_tokens...

[View in documentation](test_modeling_mllama.py_docs.md)

### `decoder_past_key_values`

Occurrences: 2

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         # Mllama has cross attention layer...

[View in documentation](test_modeling_mllama.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...         model.eval()         with torch.autocast(device_type="cuda", dtype=torch.float16):             logits ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...enerate         output = model.generate(**inputs, do_sample=False, max_new_tokens=25)          decoded_output...

[View in documentation](test_modeling_mllama.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...": 0,             "bos_token_id": 1,             "eos_token_id": 2,         },     ):         self.parent = pare...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_input_ids`

Occurrences: 4

Context: ...ce),             }         )  # fmt: skip         expected_input_ids = expected_input_ids_all.get_expectation()       ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_input_ids_all`

Occurrences: 4

Context: ...["input_ids"]          # Check inputs ids         expected_input_ids_all = Expectations(             {                 ("x...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_logits`

Occurrences: 4

Context: ...l_logits.dtype),             }         )          expected_logits = expected_logits_all.get_expectation()         s...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_logits_all`

Occurrences: 2

Context: ...l_logits = output.logits[0, -1, :5].cpu()         expected_logits_all = Expectations(             {                 ("x...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_output`

Occurrences: 15

Context: ...             }             )  # fmt: skip         expected_output = expected_outputs.get_expectation()          sel...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_outputs`

Occurrences: 8

Context: ...code(output[0], skip_special_tokens=True)         expected_outputs = Expectations(                 {                ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_shape`

Occurrences: 6

Context: ...h = prompt_length + generated_length              expected_shape = (                 batch_size,                 c...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_shape_cross`

Occurrences: 2

Context: ...         query_length,             )              expected_shape_cross = (                 batch_size,                 c...

[View in documentation](test_modeling_mllama.py_docs.md)

### `expected_shapes`

Occurrences: 2

Context: ...l_tester.image_length,             )              expected_shapes = [                 expected_shape if layer_idx n...

[View in documentation](test_modeling_mllama.py_docs.md)

### `extra_cross_attn_mask`

Occurrences: 2

Context: ...[0], 32, *cross_attention_mask.shape[2:])         extra_cross_attn_mask = torch.zeros(pad_cross_attn_size, dtype=cross_at...

[View in documentation](test_modeling_mllama.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_mllama.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ... Prepare inputs         processor = AutoProcessor.from_pretrained(self.base_model_checkpoint)          prompt = "<|...

[View in documentation](test_modeling_mllama.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_torch_accelerator  ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `generated_length`

Occurrences: 4

Context: ... decoder_past_key_values is not None          for generated_length, iter_attentions in enumerate(attentions):       ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `generated_output`

Occurrences: 2

Context: ..._tokens=25)          # Check first output         generated_output = output[0][prompt_len:]         decoded_output =...

[View in documentation](test_modeling_mllama.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...d_token_id"]         self.batch_size = 3      def get_config(self):         return MllamaTextConfig(**self.tex...

[View in documentation](test_modeling_mllama.py_docs.md)

### `get_expectation`

Occurrences: 7

Context: ...      expected_input_ids = expected_input_ids_all.get_expectation()         self.assertTrue(torch.equal(input_ids, ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...o(torch_device)         model_vocab_size = config.get_text_config().vocab_size         inputs = self._prepare_for_c...

[View in documentation](test_modeling_mllama.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...ConfigTester(self, config_class=MllamaTextConfig, has_text_modality=True)   class MllamaVisionText2TextModelTester:  ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...value_heads", config.num_attention_heads)         head_dim = getattr(config, "head_dim", config.hidden_size ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...            "intermediate_size": 37,             "hidden_act": "gelu",             "max_position_embeddings": ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...lama",             "vocab_size": 99,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch  if i...

[View in documentation](test_modeling_mllama.py_docs.md)

### `ignore_index`

Occurrences: 6

Context: ...f __init__(         self,         parent,         ignore_index=-100,         seq_length=7,         is_training=T...

[View in documentation](test_modeling_mllama.py_docs.md)

### `image_length`

Occurrences: 3

Context: ...= 1         self.max_image_tiles = 4         self.image_length = 904      def get_config(self):         return M...

[View in documentation](test_modeling_mllama.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...,         },         vision_config={             "image_size": 30,             "patch_size": 2,             "n...

[View in documentation](test_modeling_mllama.py_docs.md)

### `image_token_index`

Occurrences: 8

Context: ...       parent,         ignore_index=-100,         image_token_index=4,         seq_length=7,         is_training=True...

[View in documentation](test_modeling_mllama.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...g         )          # Forward         with torch.inference_mode():             output = model(**inputs)          ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...     "max_position_embeddings": 512,             "initializer_range": 0.02,             "rope_parameters": {"rope_typ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...self):         config = self.get_config()         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...n_mask = self.prepare_config_and_inputs()         inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_mllama.py_docs.md)

### `instruct_model_checkpoint`

Occurrences: 3

Context: ... = "meta-llama/Llama-3.2-11B-Vision"         self.instruct_model_checkpoint = "meta-llama/Llama-3.2-11B-Vision-Instruct"     ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `intermediate_layers_indices`

Occurrences: 1

Context: ...": 3,             "hidden_size": 16,             "intermediate_layers_indices": [0],             "vision_output_dim": 32,      ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...           "num_key_value_heads": 4,             "intermediate_size": 37,             "hidden_act": "gelu",          ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...amaForConditionalGeneration,     MllamaModel,     is_torch_available,     is_vision_available, ) from transformers.cac...

[View in documentation](test_modeling_mllama.py_docs.md)

### `is_training`

Occurrences: 6

Context: ... ignore_index=-100,         seq_length=7,         is_training=True,         text_config={             "model_ty...

[View in documentation](test_modeling_mllama.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ion,     MllamaModel,     is_torch_available,     is_vision_available, ) from transformers.cache_utils import Cache fro...

[View in documentation](test_modeling_mllama.py_docs.md)

### `iter_attentions`

Occurrences: 5

Context: ...    self.assertListEqual(             [isinstance(iter_attentions, tuple) for iter_attentions in attentions], [True...

[View in documentation](test_modeling_mllama.py_docs.md)

### `layer_attention`

Occurrences: 2

Context: ...             ]              self.assertListEqual([layer_attention.shape for layer_attention in iter_attentions], ex...

[View in documentation](test_modeling_mllama.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...cted_shapes = [                 expected_shape if layer_idx not in cross_attention_layers else expected_shape...

[View in documentation](test_modeling_mllama.py_docs.md)

### `max_image_tiles`

Occurrences: 4

Context: ... 224         self.max_num_images = 1         self.max_image_tiles = 4         self.image_length = 904      def get_...

[View in documentation](test_modeling_mllama.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...utput = model.generate(**inputs, do_sample=False, max_new_tokens=25)          decoded_output = processor.decode(ou...

[View in documentation](test_modeling_mllama.py_docs.md)

### `max_num_images`

Occurrences: 4

Context: ...ls = 3         self.image_size = 224         self.max_num_images = 1         self.max_image_tiles = 4         self...

[View in documentation](test_modeling_mllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...7,             "hidden_act": "gelu",             "max_position_embeddings": 512,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `model_class`

Occurrences: 3

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_generative_model_classes:            ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `model_input_length`

Occurrences: 4

Context: ...e_cache and generated_length > 0:                 model_input_length = 1             else:                 model_input...

[View in documentation](test_modeling_mllama.py_docs.md)

### `model_tester`

Occurrences: 8

Context: ...able() else ()      def setUp(self):         self.model_tester = MllamaText2TextModelTester(self)         self.c...

[View in documentation](test_modeling_mllama.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...training=True,         text_config={             "model_type": "mllama",             "vocab_size": 99,        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `model_vocab_size`

Occurrences: 2

Context: ...tionalGeneration(config).to(torch_device)         model_vocab_size = config.get_text_config().vocab_size         inp...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 4,       ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...e": 30,             "patch_size": 2,             "num_channels": 3,             "hidden_size": 16,             "...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_global_layers`

Occurrences: 1

Context: ...             "num_hidden_layers": 2,             "num_global_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...assertIsInstance(past_key_values, Cache)          num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...: 99,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `output_length`

Occurrences: 2

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         #...

[View in documentation](test_modeling_mllama.py_docs.md)

### `pad_cross_attn_size`

Occurrences: 2

Context: ...sk = inputs_dict["cross_attention_mask"]          pad_cross_attn_size = (input_ids.shape[0], 32, *cross_attention_mask....

[View in documentation](test_modeling_mllama.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...rameters": {"rope_type": "default"},             "pad_token_id": 0,             "bos_token_id": 1,             "...

[View in documentation](test_modeling_mllama.py_docs.md)

### `padded_cross_attention_mask`

Occurrences: 2

Context: ...ttention_mask.dtype, device=torch_device)         padded_cross_attention_mask = torch.cat([extra_cross_attn_mask, cross_attenti...

[View in documentation](test_modeling_mllama.py_docs.md)

### `padded_custom_inputs`

Occurrences: 3

Context: ...ss_attention_mask": cross_attention_mask}         padded_custom_inputs = {"cross_attention_mask": padded_cross_attention...

[View in documentation](test_modeling_mllama.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_mllama.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...nfig={             "image_size": 30,             "patch_size": 2,             "num_channels": 3,             "...

[View in documentation](test_modeling_mllama.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = {"image-text-to-text": MllamaForConditionalGene...

[View in documentation](test_modeling_mllama.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_mllama.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...urn MllamaTextConfig(**self.text_config)      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...return config, input_ids, attention_mask      def prepare_config_and_inputs_for_common(self):         config, input_ids, attention_mask ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 2

Context: ... padded accordingly         _, inputs_dict = self.prepare_config_and_inputs_for_generate()         input_ids = inputs_dict["input_ids"]   ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...            "vision_output_dim": 32,             "projection_dim": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `prompt_len`

Occurrences: 2

Context: ...]], return_tensors="pt").to(torch_device)         prompt_len = inputs["input_ids"].shape[-1]          # Load m...

[View in documentation](test_modeling_mllama.py_docs.md)

### `prompt_length`

Occurrences: 4

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...PyTorch Mllama model."""  import unittest  import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_mllama.py_docs.md)

### `quantization_config`

Occurrences: 15

Context: ...nput_ids))          # Load model in 4 bit         quantization_config = BitsAndBytesConfig(load_in_4bit=True)         m...

[View in documentation](test_modeling_mllama.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...th = prompt_length + generated_length             query_length = prompt_length + generated_length              e...

[View in documentation](test_modeling_mllama.py_docs.md)

### `requests`

Occurrences: 7

Context: ... model."""  import unittest  import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `require_bitsandbytes`

Occurrences: 6

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_optimum_quanto,     require_read_tok...

[View in documentation](test_modeling_mllama.py_docs.md)

### `require_optimum_quanto`

Occurrences: 2

Context: ...tions,     cleanup,     require_bitsandbytes,     require_optimum_quanto,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_mllama.py_docs.md)

### `require_read_token`

Occurrences: 6

Context: ...ire_bitsandbytes,     require_optimum_quanto,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_mllama.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...quire_optimum_quanto,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_mllama.py_docs.md)

### `require_torch_accelerator`

Occurrences: 6

Context: ...o,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_mllama.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ... Resize embeddings and call forward         model.resize_token_embeddings(model_vocab_size + 10)         output = model(   ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...   attention_mask=attention_mask,                 return_dict=True,             )["logits"]         self.parent...

[View in documentation](test_modeling_mllama.py_docs.md)

### `return_labels`

Occurrences: 1

Context: ...for_class(inputs, MllamaForConditionalGeneration, return_labels=True)         # Resize embeddings and call forwar...

[View in documentation](test_modeling_mllama.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...    inputs = processor(text=prompt, images=image, return_tensors="pt").to(torch_device)          input_ids = input...

[View in documentation](test_modeling_mllama.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...          "initializer_range": 0.02,             "rope_parameters": {"rope_type": "default"},             "pad_toke...

[View in documentation](test_modeling_mllama.py_docs.md)

### `rope_type`

Occurrences: 2

Context: ...er_range": 0.02,             "rope_parameters": {"rope_type": "default"},             "pad_token_id": 0,     ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_resize_embeddings_results_in_succ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...       parent,         ignore_index=-100,         seq_length=7,         is_training=True,         text_config=...

[View in documentation](test_modeling_mllama.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...usalLM,) if is_torch_available() else ()      def setUp(self):         self.model_tester = MllamaText2Tex...

[View in documentation](test_modeling_mllama.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...     decoded_output = processor.decode(output[0], skip_special_tokens=True)         expected_outputs = Expectations(   ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `supported_aspect_ratios`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "supported_aspect_ratios": [[1, 1], [1, 2], [1, 3], [1, 4], [2, 1], [2, 2]...

[View in documentation](test_modeling_mllama.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...eta-llama/Llama-3.2-11B-Vision-Instruct"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_11b_model_integration_batched_generate`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_11b_model_integration_batched_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_11b_model_integration_forward`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_11b_model_integration_forward(self):         # Prepare inputs         processor...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_11b_model_integration_generate`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_11b_model_integration_generate(self):         # Prepare inputs         processor...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_11b_model_integration_generate_text_only`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_11b_model_integration_generate_text_only(self):         # Prepare inputs         processor...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_11b_model_integration_multi_image_generate`

Occurrences: 1

Context: ...uire_bitsandbytes     @require_read_token     def test_11b_model_integration_multi_image_generate(self):         processor = AutoProcessor.from_pre...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_assisted_decoding_with_num_logits_to_keep`

Occurrences: 1

Context: ... due to cache format and `Cache.crop()`")     def test_assisted_decoding_with_num_logits_to_keep(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...operties=["image_token_index"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ausing device mismatch when offloading`")     def test_cpu_offload(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...ausing device mismatch when offloading`")     def test_disk_offload_bin(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...ausing device mismatch when offloading`")     def test_disk_offload_safetensors(self):         pass      @unittest.skip("Mllama a...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 2

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Mllama a...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Mllama a...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip("Mllama a...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_generate_text_only_with_cache`

Occurrences: 1

Context: ...layer_idx].values.shape, expected_shape)      def test_generate_text_only_with_cache(self):         """         Tests that our cached ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_generate_with_quant_cache`

Occurrences: 1

Context: ...che and thus can't supports quant cache")     def test_generate_with_quant_cache(self):         pass      @unittest.skip("For some...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...se_cache=True)      @pytest.mark.generate     def test_left_padding_compatibility(self):         # Overwrite -- mllama needs to pre...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_model_parallelism`

Occurrences: 1

Context: ...not the first: might be a setting issue")     def test_model_parallelism(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_resize_embeddings_results_in_successful_loss`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_resize_embeddings_results_in_successful_loss(self):         # resizing embeddings should resul...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_sdpa_can_compile_dynamic`

Occurrences: 1

Context: ...). ")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):         pass      @unittest.skip(reason="A...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 2

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class Mllama...

[View in documentation](test_modeling_mllama.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_mllama.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._mllama import MllamaTextConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_mllama.py_docs.md)

### `text_config`

Occurrences: 22

Context: ...  seq_length=7,         is_training=True,         text_config={             "model_type": "mllama",            ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `torch`

Occurrences: 24

Context: ... ids_tensor   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_mllama.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ayer when doing torch.sdpa(). ")     @pytest.mark.torch_compile_test     def test_sdpa_can_compile_dynamic(self):     ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `torch_device`

Occurrences: 20

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_mllama.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ort unittest  import pytest import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_mllama.py_docs.md)

### `transformers.cache_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.cache_utils import Cache from transformers.models.mllama.conf...

[View in documentation](test_modeling_mllama.py_docs.md)

### `transformers.models.mllama.configuration_mllama`

Occurrences: 1

Context: ...) from transformers.cache_utils import Cache from transformers.models.mllama.configuration_mllama import MllamaTextConfig from transformers.testing...

[View in documentation](test_modeling_mllama.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...configuration_mllama import MllamaTextConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_mllama.py_docs.md)

### `unittest`

Occurrences: 17

Context: ...ng suite for the PyTorch Mllama model."""  import unittest  import pytest import requests  from transformers...

[View in documentation](test_modeling_mllama.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... test to be valid -- we need to pass both         unpadded_custom_inputs = {"cross_attention_mask": cross_attention_mask} ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...tention_mask": cross_attention_mask,             "use_cache": True,         }         return config, inputs_d...

[View in documentation](test_modeling_mllama.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ..."cross_attention_layers": [1],         },         vision_config={             "image_size": 30,             "patc...

[View in documentation](test_modeling_mllama.py_docs.md)

### `vision_output_dim`

Occurrences: 1

Context: ... "intermediate_layers_indices": [0],             "vision_output_dim": 32,             "projection_dim": 32,          ...

[View in documentation](test_modeling_mllama.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...             "model_type": "mllama",             "vocab_size": 99,             "hidden_size": 32,             ...

[View in documentation](test_modeling_mllama.py_docs.md)

