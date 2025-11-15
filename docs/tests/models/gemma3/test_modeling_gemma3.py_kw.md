# Keywords: test_modeling_gemma3.py

**File**: `tests/models/gemma3/test_modeling_gemma3.py`
**Keywords extracted**: 237

---

## Keyword Index

### `AssertionError`

Occurrences: 6

Context: ...riginal_sin_short)         with self.assertRaises(AssertionError):             torch.testing.assert_close(ntk_cos_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     Gemma3Config,     Gemma3TextConfig,     is_t...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester from ...generation.test_util...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `DynamicSlidingWindowLayer`

Occurrences: 3

Context: ...ts = model(**model_inputs)         self.assertIn("DynamicSlidingWindowLayer", str(forward_outputs.past_key_values))          ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `Gemma3IntegrationTest`

Occurrences: 1

Context: ...quire_torch_accelerator @require_read_token class Gemma3IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `Gemma3TextModelTest`

Occurrences: 1

Context: ...tForSequenceClassification   @require_torch class Gemma3TextModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `Gemma3TextModelTester`

Occurrences: 3

Context: ...ch_utils import is_torch_greater_or_equal   class Gemma3TextModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `Gemma3Vision2TextModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Gemma3Vision2TextModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `Gemma3Vision2TextModelTester`

Occurrences: 2

Context: ...t_close(yarn_sin_long, original_sin_long)   class Gemma3Vision2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...MModelTester from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...MP works but offload doesn't work when the SigLIP MultiheadAttention is offloaded     # TODO: One potential solution w...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Gemma3 model."""  import logging import tempfile ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_c...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `SiglipVisionModel`

Occurrences: 3

Context: ...] == 0).all().item())      @unittest.skip(reason="SiglipVisionModel (vision backbone) does not support standalone tra...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...nditionalGeneration(config)         with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(t...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...s Gemma3TextModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Gemma3TextModelTester ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `TorchExportableModuleForDecoderOnlyLM`

Occurrences: 3

Context: ... from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM          model_id = "google/gemma-3-1b-it"       ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ng)   class Gemma3Vision2TextModelTester:     def __init__(         self,         parent,         mm_tokens_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `add_generation_prompt`

Occurrences: 6

Context: ...rue,             return_tensors="pt",             add_generation_prompt=True,         ).to(torch_device)          # cache...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ... = True     model_split_percents = [0.5, 0.6]     additional_model_inputs = ["token_type_ids"]      # MP works but offload ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     all_generative_model_classes = (Gemma3ForConditionalGeneration,) if is_torch_a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (         (             Gemma3Model,           ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `apply_chat_template`

Occurrences: 6

Context: ...to(torch_device)          inputs = self.processor.apply_chat_template(             self.messages,             tokenize=...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `assert_close`

Occurrences: 17

Context: ...832, 69832, 69832, 62288]])         torch.testing.assert_close(generated_sequences, EXPECTED_OUTPUT)      @param...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ze": 37,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...           device=torch_device,         )         attention_mask = torch.ones_like(input_ids).to(torch_device)    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `attn_implementation`

Occurrences: 8

Context: ...ng/tiny-random-Gemma3ForCausalLM")         config.attn_implementation = "eager"         config.layer_types = ["full_att...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...# named location of the RoPE layer class.         base_model = self.model_tester.base_model_class(config)     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `base_model_class`

Occurrences: 2

Context: ...odelTester):     if is_torch_available():         base_model_class = Gemma3TextModel         causal_lm_class = Gemma...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...on="hybrid")         output_text = self.processor.batch_decode(output, skip_special_tokens=True)          EXPECT...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...     self.is_training = is_training          self.batch_size = 3         self.num_channels = vision_config["nu...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...per_image=2,         image_token_index=4,         boi_token_index=5,         eoi_token_index=6,         seq_length=...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `cache_implementation`

Occurrences: 23

Context: ...,                 use_cache=True,                 cache_implementation="hybrid",                 disable_compile=True,  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `cache_position`

Occurrences: 1

Context: ...ype=torch.long, device=model.device),             cache_position=torch.tensor([0], dtype=torch.long, device=model....

[View in documentation](test_modeling_gemma3.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...       base_model_class = Gemma3TextModel         causal_lm_class = Gemma3ForCausalLM         sequence_classificati...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester fro...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Gemma3Config, hidden_size=37)      def test_bidir...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `config_tester`

Occurrences: 1

Context: ...= Gemma3Vision2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Gemma3Config, h...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `crop_config`

Occurrences: 4

Context: ..., dtype=torch.bfloat16).to(torch_device)          crop_config = {             "images_kwargs": {               ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `device_map`

Occurrences: 1

Context: ... = AutoModelForCausalLM.from_pretrained(model_id, device_map="auto")          # the default cache is static sl...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `disable_compile`

Occurrences: 2

Context: ...   cache_implementation="hybrid",                 disable_compile=True,             )             # 2 generations a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `dispatch_model`

Occurrences: 1

Context: ...iglipMultiheadAttentionPoolingHead"]     # in the dispatch_model function     test_cpu_offload = False     test_di...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `do_pan_and_scan`

Occurrences: 2

Context: ...{             "images_kwargs": {                 "do_pan_and_scan": True,                 "pan_and_scan_max_num_cro...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `do_sample`

Occurrences: 13

Context: ...                max_new_tokens=1,                 do_sample=False,                 use_cache=True,           ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `eager_generated_text`

Occurrences: 3

Context: ...e_implementation="hybrid",             )          eager_generated_text = tokenizer.decode(eager_outputs[0], skip_special...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `eager_outputs`

Occurrences: 2

Context: ...s="pt")         with torch.no_grad():             eager_outputs = model.generate(                 **input_text,  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...e_size = vision_config["image_size"]         self.encoder_seq_length = seq_length         self.use_cache = use_cache  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...token_index=4,         boi_token_index=5,         eoi_token_index=6,         seq_length=25,         is_training=Tru...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `export_generated_text`

Occurrences: 3

Context: ...= AutoTokenizer.from_pretrained(model_id)         export_generated_text = TorchExportableModuleForDecoderOnlyLM.generate(...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `exportable_module`

Occurrences: 2

Context: ...xport + hybrid cache         model.eval()         exportable_module = TorchExportableModuleForDecoderOnlyLM(model, ba...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `exported_program`

Occurrences: 3

Context: ...(model, batch_size=1, max_cache_len=1024)         exported_program = exportable_module.export(             input_ids...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `flash_attn_from_config`

Occurrences: 2

Context: ...test_flash_attn_2_from_config(self):         self.flash_attn_from_config(attn_implementation="flash_attention_2", test_fwd...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `flash_attn_test`

Occurrences: 2

Context: ...quire_flash_attn     @require_torch_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_from_config(s...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `for_causal_lm`

Occurrences: 2

Context: ...       model.save_pretrained(tmp_dir)             for_causal_lm = AutoModelForCausalLM.from_pretrained(tmp_dir)  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `forward_outputs`

Occurrences: 2

Context: ...t, return_tensors="pt").to(model.device)          forward_outputs = model(**model_inputs)         self.assertIn("Dy...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `from`

Occurrences: 13

Context: ...ng import tempfile import unittest  import pytest from parameterized import parameterized from pytest im...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `from_pretrained`

Occurrences: 19

Context: ...ed.         """         config = Gemma3TextConfig.from_pretrained("hf-internal-testing/tiny-random-Gemma3ForCausalL...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `full_attention`

Occurrences: 7

Context: ...ndow`.         The model is configured with both `full_attention` and `sliding_attention` layers to make sure the ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @require_deterministic_for_xpu     def...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `generate_outputs`

Occurrences: 4

Context: ...", str(forward_outputs.past_key_values))          generate_outputs = model.generate(             **model_inputs, max...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `generated_sequences`

Occurrences: 3

Context: ...      disable_compile=True,             )         generated_sequences = output[:, input_len:].cpu()         print(gener...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...ntation, "hybrid")         self.assertEqual(model.generation_config.cache_implementation, "hybrid")          tokenize...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `get_config`

Occurrences: 4

Context: ...arent)         self.text_config = self.llm_tester.get_config()         self.vision_config = vision_config     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `get_expectation`

Occurrences: 7

Context: ... fmt: skip         EXPECTED_TEXT = EXPECTED_TEXTS.get_expectation()         self.assertEqual(output_text, EXPECTED_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `global_rotary_emb`

Occurrences: 1

Context: ...   "rotary_emb",  # most common case             "global_rotary_emb",             "local_rotary_emb",         ]      ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... 3,             "is_training": True,             "hidden_size": 32,             "num_key_value_heads": 1,      ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...ig={             "use_labels": True,             "image_size": 20,             "patch_size": 5,             "n...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `image_token_index`

Occurrences: 9

Context: ...   parent,         mm_tokens_per_image=2,         image_token_index=4,         boi_token_index=5,         eoi_token_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ...rch_device)          crop_config = {             "images_kwargs": {                 "do_pan_and_scan": True,     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...           "attention_dropout": 0.1,             "initializer_range": 0.02,         },         use_cache=False,     )...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ....to(torch_device)          input_len = 10         input_ids = torch.tensor(             [                 [42...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `input_len`

Occurrences: 2

Context: ...config=config         ).to(torch_device)          input_len = 10         input_ids = torch.tensor(           ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...ure prefill is larger than sliding window         input_size = inputs.input_ids.shape[-1]         self.assertT...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...hAttention2 is required for this test.")          input_text = [             "This is a nice place. " * 800 + ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `inputs_dict`

Occurrences: 12

Context: ...put_ids == config.image_token_index] = 1          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "intermediate_size": 37,             "dropout": 0.1,             "at...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... increase         # with scaling_factor (or that `inv_freq` decreases)         rope_params = {"rope_type": "...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...izer,     Gemma3Config,     Gemma3TextConfig,     is_torch_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `is_torch_greater_or_equal`

Occurrences: 2

Context: ...     )     from transformers.pytorch_utils import is_torch_greater_or_equal   class Gemma3TextModelTester(CausalLMModelTester...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...eoi_token_index=6,         seq_length=25,         is_training=True,         vision_config={             "use_la...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `layer_type`

Occurrences: 8

Context: ..._sin_short = original_rope(x, position_ids_short, layer_type="sliding_attention")         original_cos_long, o...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `layer_types`

Occurrences: 1

Context: ...nfig.attn_implementation = "eager"         config.layer_types = ["full_attention", "sliding_attention"]        ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `linear_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, positio...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `linear_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, positi...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `linear_scaling_rope`

Occurrences: 3

Context: ...params, "sliding_attention": rope_params}         linear_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `linear_sin_long`

Occurrences: 3

Context: ...ype="sliding_attention")         linear_cos_long, linear_sin_long = linear_scaling_rope(x, position_ids_long, layer...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `linear_sin_short`

Occurrences: 2

Context: ...onfig).to(torch_device)         linear_cos_short, linear_sin_short = linear_scaling_rope(x, position_ids_short, laye...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `llm_tester`

Occurrences: 2

Context: ...lf.eoi_token_index = eoi_token_index         self.llm_tester = Gemma3TextModelTester(self.parent)         self...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `local_rotary_emb`

Occurrences: 1

Context: ...ase             "global_rotary_emb",             "local_rotary_emb",         ]         for name, module in base_mode...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `logging`

Occurrences: 4

Context: ...ng suite for the PyTorch Gemma3 model."""  import logging import tempfile import unittest  import pytest fr...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `long_input_length`

Occurrences: 3

Context: ...ctor = 10         short_input_length = 10         long_input_length = int(config.max_position_embeddings * 1.5)      ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `mark`

Occurrences: 5

Context: ...meterized import parameterized from pytest import mark  from transformers import (     AutoModelForCausa...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `max_cache_len`

Occurrences: 1

Context: ...rtableModuleForDecoderOnlyLM(model, batch_size=1, max_cache_len=1024)         exported_program = exportable_modul...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `max_new_tokens`

Occurrences: 14

Context: ...   attention_mask=attention_mask,                 max_new_tokens=1,                 do_sample=False,              ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `max_new_tokens_to_generate`

Occurrences: 3

Context: ...prompt = "What is the capital of France?"         max_new_tokens_to_generate = 20         # Generate text with the exported mo...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...         config.sliding_window = 8         config.max_position_embeddings = 128         config.rope_parameters = {         ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 5

Context: ...f __init__(         self,         parent,         mm_tokens_per_image=2,         image_token_index=4,         boi_token...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `model_id`

Occurrences: 24

Context: ...for_xpu     def test_model_4b_bf16(self):         model_id = "google/gemma-3-4b-it"          model = Gemma3F...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...prompt = "What is the capital of France?"         model_inputs = tokenizer(prompt, return_tensors="pt").to(model...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `model_split_percents`

Occurrences: 2

Context: ...Gemma3TextModelTester     _is_stateful = True     model_split_percents = [0.5, 0.6]      @unittest.skip("Gemma3 applies ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...the model RoPE layer."""         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          #...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Gemma3TextModelTester     _is_stateful = True  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...oPE layer class from the base model class. Uses `.named_modules()` to avoid hardcoding the         # named locati...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `new_position`

Occurrences: 4

Context: ..._sin_long[:, :short_input_length, :])         for new_position in range(0, long_input_length, scaling_factor):  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...ke(input_ids).to(torch_device)         with torch.no_grad():             _ = model.generate(               ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ntk_cos_long`

Occurrences: 2

Context: ...ds_short, layer_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ntk_cos_short`

Occurrences: 2

Context: ...ope_class(config=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ntk_scaling_rope`

Occurrences: 4

Context: ...params, "sliding_attention": rope_params}         ntk_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ntk_sin_long`

Occurrences: 2

Context: ...r_type="sliding_attention")         ntk_cos_long, ntk_sin_long = ntk_scaling_rope(x, position_ids_long, layer_ty...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ntk_sin_short`

Occurrences: 2

Context: ...g=config).to(torch_device)         ntk_cos_short, ntk_sin_short = ntk_scaling_rope(x, position_ids_short, layer_t...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 37,        ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...e": 20,             "patch_size": 5,             "num_channels": 3,             "is_training": True,            ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...           "num_key_value_heads": 1,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...True,             "hidden_size": 32,             "num_key_value_heads": 1,             "num_hidden_layers": 2,         ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._device,         )         attention_mask = torch.ones_like(input_ids).to(torch_device)         with torch.no...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_cos_long`

Occurrences: 5

Context: ...ds_short, layer_type="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_id...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_cos_short`

Occurrences: 4

Context: ...ope_class(config=config).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_position`

Occurrences: 3

Context: ..., long_input_length, scaling_factor):             original_position = int(new_position // scaling_factor)            ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_rope`

Occurrences: 4

Context: ...params, "sliding_attention": rope_params}         original_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_sin_long`

Occurrences: 5

Context: ...e="sliding_attention")         original_cos_long, original_sin_long = original_rope(x, position_ids_long, layer_type=...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `original_sin_short`

Occurrences: 4

Context: ...fig).to(torch_device)         original_cos_short, original_sin_short = original_rope(x, position_ids_short, layer_type...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `output_attentions`

Occurrences: 3

Context: ...no_grad():             out = model(**inputs_dict, output_attentions=True)             # We expect a non-causal mask o...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `output_text`

Occurrences: 17

Context: ...ple=False, cache_implementation="hybrid")         output_text = self.processor.batch_decode(output, skip_specia...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...        self.seq_length = seq_length         self.pad_token_id = self.text_config.pad_token_id          self.num...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...Processor.from_pretrained("google/gemma-3-4b-it", padding_side="left")          url = "https://huggingface.co/da...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pan_and_scan_max_num_crops`

Occurrences: 2

Context: ...        "do_pan_and_scan": True,                 "pan_and_scan_max_num_crops": 448,                 "pan_and_scan_min_crop_siz...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pan_and_scan_min_crop_size`

Occurrences: 2

Context: ...an_and_scan_max_num_crops": 448,                 "pan_and_scan_min_crop_size": 32,                 "pan_and_scan_min_ratio_to_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pan_and_scan_min_ratio_to_activate`

Occurrences: 2

Context: ...pan_and_scan_min_crop_size": 32,                 "pan_and_scan_min_ratio_to_activate": 0.3,             }         }          inputs = ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...port tempfile import unittest  import pytest from parameterized import parameterized from pytest import mark  fro...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...("DynamicSlidingWindowLayer", str(forward_outputs.past_key_values))          generate_outputs = model.generate(    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ... True,             "image_size": 20,             "patch_size": 5,             "num_channels": 3,             "...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pos_emb`

Occurrences: 1

Context: ...        possible_rope_attributes = [             "pos_emb",             "rotary_emb",  # most common case  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `position_ids_long`

Occurrences: 7

Context: ...s_short = position_ids_short.unsqueeze(0)         position_ids_long = torch.arange(long_input_length, dtype=torch.lon...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `position_ids_short`

Occurrences: 7

Context: ...clusively to get the dtype and the device         position_ids_short = torch.arange(short_input_length, dtype=torch.lo...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `possible_rope_attributes`

Occurrences: 2

Context: ...elf.model_tester.base_model_class(config)         possible_rope_attributes = [             "pos_emb",             "rotary_em...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `potential_name`

Occurrences: 2

Context: ...in base_model.named_modules():             if any(potential_name in name for potential_name in possible_rope_attri...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `preload_module_classes`

Occurrences: 1

Context: ...DO: One potential solution would be to add to set preload_module_classes = ["SiglipMultiheadAttentionPoolingHead"]     # i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...mage=self.mm_tokens_per_image,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...E layer."""         config, _ = self.model_tester.prepare_config_and_inputs_for_common()          # Retrieves the RoPE layer class from ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pytest`

Occurrences: 4

Context: ...t logging import tempfile import unittest  import pytest from parameterized import parameterized from pyte...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...     Gemma3TextModel,     )     from transformers.pytorch_utils import is_torch_greater_or_equal   class Gemma3Te...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 5

Context: ...,     cleanup,     is_flash_attn_2_available,     require_deterministic_for_xpu,     require_flash_attn,     require_flash_attn_3...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_flash_attn`

Occurrences: 3

Context: ...available,     require_deterministic_for_xpu,     require_flash_attn,     require_flash_attn_3,     require_read_token...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...require_flash_attn,     require_flash_attn_3,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_flash_attn_3,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...3,     require_read_token,     require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_large_a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_torch_gpu`

Occurrences: 3

Context: ...require_torch,     require_torch_accelerator,     require_torch_gpu,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 6

Context: ...ire_torch_accelerator,     require_torch_gpu,     require_torch_large_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `resize_embeddings`

Occurrences: 1

Context: ...       # `image_token_index` is set to 0 to pass "resize_embeddings" test, do not modify         self.mm_tokens_per_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ....messages,             tokenize=True,             return_dict=True,             return_tensors="pt",           ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...*model_inputs, max_new_tokens=2, do_sample=False, return_dict_in_generate=True         )         self.assertIn("DynamicSlid...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...e=True,             return_dict=True,             return_tensors="pt",             add_generation_prompt=True,    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rope_class`

Occurrences: 5

Context: ...ame in possible_rope_attributes):                 rope_class = type(module)                 break          sca...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...nfig.max_position_embeddings = 128         config.rope_parameters = {             "full_attention": {"rope_type": "...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rope_params`

Occurrences: 12

Context: ...(0)          # Sanity check original RoPE         rope_params = {"rope_type": "default", "rope_theta": 10_000.0...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...      "full_attention": {"rope_type": "default", "rope_theta": 1000000},             "sliding_attention": {"ro...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rope_type`

Occurrences: 6

Context: ...pe_parameters = {             "full_attention": {"rope_type": "default", "rope_theta": 1000000},             ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...ttributes = [             "pos_emb",             "rotary_emb",  # most common case             "global_rotary_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...emporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)             for_causal_lm = AutoModelFor...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `saved`

Occurrences: 1

Context: ... which causes issues when loading base model from saved task model checkpoint"     )     def test_load_wi...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `scaling_factor`

Occurrences: 8

Context: ...ass = type(module)                 break          scaling_factor = 10         short_input_length = 10         long...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...token_index=5,         eoi_token_index=6,         seq_length=25,         is_training=True,         vision_conf...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `sequence_classification_class`

Occurrences: 1

Context: ...      causal_lm_class = Gemma3ForCausalLM         sequence_classification_class = Gemma3TextForSequenceClassification   @require_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `setUp`

Occurrences: 2

Context: ... False     test_disk_offload_bin = False      def setUp(self):         self.model_tester = Gemma3Vision2T...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `short_input_length`

Occurrences: 8

Context: ...       break          scaling_factor = 10         short_input_length = 10         long_input_length = int(config.max_p...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...output_text = self.processor.batch_decode(output, skip_special_tokens=True)          EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `sliding_attention`

Occurrences: 15

Context: ...del is configured with both `full_attention` and `sliding_attention` layers to make sure the hybrid cache         and...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `sliding_attention_inv_freq`

Occurrences: 2

Context: ...   self.assertTrue(             (ntk_scaling_rope.sliding_attention_inv_freq <= original_rope.sliding_attention_inv_freq).all(...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ised model whose input length is larger than the `sliding_window`.         The model is configured with both `full...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...             ],             },         ]      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...e PyTorch Gemma3 model."""  import logging import tempfile import unittest  import pytest from parameterized...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_automodelforcausallm`

Occurrences: 1

Context: ...th_mismatched_shapes(self):         pass      def test_automodelforcausallm(self):         """         Regression test for #3...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_bidirectional_image_attention`

Occurrences: 1

Context: ...nfig_class=Gemma3Config, hidden_size=37)      def test_bidirectional_image_attention(self):         """         Tests that each image ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ngHead"]     # in the dispatch_model function     test_cpu_offload = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...lse     test_disk_offload_safetensors = False     test_disk_offload_bin = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...h_model function     test_cpu_offload = False     test_disk_offload_safetensors = False     test_disk_offload_bin = False      de...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_dynamic_sliding_window_is_default`

Occurrences: 1

Context: ...rt_generated_text, eager_generated_text)      def test_dynamic_sliding_window_is_default(self):         """         Test that the dynamic ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Gemma3 a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_export_text_only_with_hybrid_cache`

Occurrences: 1

Context: ...IONS)      @pytest.mark.torch_export_test     def test_export_text_only_with_hybrid_cache(self):         if not is_torch_greater_or_equal("...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Gemma3 a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip("Gemma3 a...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_flash_attn_2_from_config`

Occurrences: 1

Context: ...h_gpu     @mark.flash_attn_test     @slow     def test_flash_attn_2_from_config(self):         self.flash_attn_from_config(attn_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_flash_attn_3_from_config`

Occurrences: 1

Context: ...gpu     @mark.flash_attn_3_test     @slow     def test_flash_attn_3_from_config(self):         self.flash_attn_from_config(attn_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_fwd_in_train`

Occurrences: 2

Context: ...m_config(attn_implementation="flash_attention_2", test_fwd_in_train=False)      @require_flash_attn_3     @require_to...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_generation_beyond_sliding_window`

Occurrences: 1

Context: ...h_attention_2",), ("sdpa",), ("eager",)])     def test_generation_beyond_sliding_window(self, attn_implementation: str):         """Test ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_generation_beyond_sliding_window_tiny_model`

Occurrences: 1

Context: ...th_mismatched_shapes(self):         pass      def test_generation_beyond_sliding_window_tiny_model(self):         """Test generation with a tiny ran...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_load_with_mismatched_shapes`

Occurrences: 2

Context: ...l from saved task model checkpoint"     )     def test_load_with_mismatched_shapes(self):         pass      def test_generation_beyo...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...Generation,) if is_torch_available() else ()      test_missing_keys = False     _is_stateful = True     model_split_p...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_1b_text_only`

Occurrences: 1

Context: ...TEXT)      @require_deterministic_for_xpu     def test_model_1b_text_only(self):         model_id = "google/gemma-3-1b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_batch`

Occurrences: 1

Context: ...erator     @require_deterministic_for_xpu     def test_model_4b_batch(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_batch_crops`

Occurrences: 1

Context: ...erator     @require_deterministic_for_xpu     def test_model_4b_batch_crops(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_bf16`

Occurrences: 1

Context: ...True)      @require_deterministic_for_xpu     def test_model_4b_bf16(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_crops`

Occurrences: 1

Context: ...XT)      @require_torch_large_accelerator     def test_model_4b_crops(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_flash_attn`

Occurrences: 1

Context: ...elerator     @pytest.mark.flash_attn_test     def test_model_4b_flash_attn(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_4b_multiimage`

Occurrences: 1

Context: ...XT)      @require_torch_large_accelerator     def test_model_4b_multiimage(self):         model_id = "google/gemma-3-4b-it" ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_rope_scaling_frequencies`

Occurrences: 1

Context: ..._scaling_from_config(self):         pass      def test_model_rope_scaling_frequencies(self):         """Tests the frequency properties ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_model_rope_scaling_from_config`

Occurrences: 1

Context: ..."TODO (joao): check why this is failing")     def test_model_rope_scaling_from_config(self):         pass      def test_model_rope_scal...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...e) does not support standalone training")     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip("Loading ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ModelTest, CausalLMModelTester from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...= Gemma3TextModelTester(self.parent)         self.text_config = self.llm_tester.get_config()         self.visio...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ...ig)         with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)      ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ...ut_ids[:, :1] = config.image_token_index          token_type_ids = torch.zeros_like(input_ids)         token_type_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `torch`

Occurrences: 47

Context: ... ids_tensor   if is_torch_available():     import torch      from transformers import (         Gemma3For...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `torch_device`

Occurrences: 30

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...put_text, EXPECTED_COMPLETIONS)      @pytest.mark.torch_export_test     def test_export_text_only_with_hybrid_cache(s...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...mport parameterized from pytest import mark  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `transformers.integrations.executorch`

Occurrences: 1

Context: ...est requires torch >= 2.6 to run.")          from transformers.integrations.executorch import TorchExportableModuleForDecoderOnlyLM     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `transformers.pytorch_utils`

Occurrences: 1

Context: ...fication,         Gemma3TextModel,     )     from transformers.pytorch_utils import is_torch_greater_or_equal   class Gemma3Te...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... Gemma3TextConfig,     is_torch_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     is_fl...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `unittest`

Occurrences: 14

Context: ... model."""  import logging import tempfile import unittest  import pytest from parameterized import paramete...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...                 do_sample=False,                 use_cache=True,                 cache_implementation="hybri...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `use_labels`

Occurrences: 1

Context: ...aining=True,         vision_config={             "use_labels": True,             "image_size": 20,            ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `vision_config`

Occurrences: 10

Context: ... seq_length=25,         is_training=True,         vision_config={             "use_labels": True,             "im...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...= self.text_config.num_hidden_layers         self.vocab_size = self.text_config.vocab_size         self.hidden...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `yarn_cos_long`

Occurrences: 3

Context: ...ds_short, layer_type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_id...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `yarn_cos_short`

Occurrences: 3

Context: ...ope_class(config=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_i...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `yarn_scaling_rope`

Occurrences: 3

Context: ...params, "sliding_attention": rope_params}         yarn_scaling_rope = rope_class(config=config).to(torch_device)     ...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `yarn_sin_long`

Occurrences: 3

Context: ..._type="sliding_attention")         yarn_cos_long, yarn_sin_long = yarn_scaling_rope(x, position_ids_long, layer_t...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `yarn_sin_short`

Occurrences: 3

Context: ...=config).to(torch_device)         yarn_cos_short, yarn_sin_short = yarn_scaling_rope(x, position_ids_short, layer_...

[View in documentation](test_modeling_gemma3.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...image_token_index          token_type_ids = torch.zeros_like(input_ids)         token_type_ids[input_ids == co...

[View in documentation](test_modeling_gemma3.py_docs.md)

