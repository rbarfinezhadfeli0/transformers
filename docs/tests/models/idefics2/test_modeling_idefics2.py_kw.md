# Keywords: test_modeling_idefics2.py

**File**: `tests/models/idefics2/test_modeling_idefics2.py`
**Keywords extracted**: 162

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...t import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfig,     Idefics2Config,     ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 5

Context: ...from transformers import (     AutoProcessor,     BitsAndBytesConfig,     Idefics2Config,     Idefics2ForConditionalGe...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `BytesIO`

Occurrences: 4

Context: ...py import tempfile import unittest from io import BytesIO  import pytest import requests  from transformers...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `Idefics2ForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...close(out_embeds, out_ids)   @require_torch class Idefics2ForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `Idefics2ForConditionalGenerationModelTest`

Occurrences: 1

Context: ...ve SDPA attention layers")   @require_torch class Idefics2ForConditionalGenerationModelTest(GenerationTesterMixin, ModelTesterMixin, unittest...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `Idefics2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Idefics2ModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `Idefics2VisionText2TextModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class Idefics2VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image   class Idefics2VisionText2TextModelTester:     d...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Idefics2 model."""  import copy import tempfile i...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `SdpaAttention`

Occurrences: 1

Context: ...module.__class__.__name__                     if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_na...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `SdpaSelfAttention`

Occurrences: 1

Context: ...             if "SdpaAttention" in class_name or "SdpaSelfAttention" in class_name:                         raise Val...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...lass Idefics2ModelTest(ModelTesterMixin, unittest.TestCase):     """     Model tester for `Idefics2`.     ""...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...     with self.assertRaisesRegex(                 ValueError,                 "Asking to pad the embedding mat...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...class Idefics2VisionText2TextModelTester:     def __init__(         self,         parent,         is_trainin...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `all_model_classes`

Occurrences: 8

Context: ..."""     Model tester for `Idefics2`.     """      all_model_classes = (Idefics2Model,) if is_torch_available() else (...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...uts, max_new_tokens=2)              torch.testing.assert_close(out_embeds, out_ids)   @require_torch class Idefi...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...ze": 32,             "dropout": 0.1,             "attention_dropout": 0.1,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._tokens_per_batch:] = self.image_token_id         attention_mask = input_ids.ne(1).to(torch_device)         inputs...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `batch_decode`

Occurrences: 7

Context: ...kens=10)         generated_texts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...        parent,         is_training=True,         batch_size=2,         num_images=2,         seq_length=10,  ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `batched_generated_texts`

Occurrences: 3

Context: ...del.generate(**inputs, max_new_tokens=64)         batched_generated_texts = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...stral, we set it to the unk_token_id             "bos_token_id": 1,             "eos_token_id": 2,             "...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `class_name`

Occurrences: 3

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `cloned_embeddings`

Occurrences: 8

Context: ...ze_token_embeddings(model_vocab_size)             cloned_embeddings = model_embed.weight.clone()              # Check...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...ig_class=Idefics2Config, has_text_modality=False, common_properties=["image_token_id"]         )      def test_config...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=Idefics2Config, has_text_modality=False, common_p...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...ics2VisionText2TextModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Id...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `configuration_mistral`

Occurrences: 1

Context: ...       "pad_token_id": 0,  # None in the original configuration_mistral, we set it to the unk_token_id             "bos_t...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `copy`

Occurrences: 10

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...Config(load_in_4bit=True)         )          from datasets import load_dataset          dataset = load_datas...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...odel.image_token_id              # make sure that decoder_input_ids are resized as well             if "decoder_input...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...e",             dtype=torch.bfloat16,             device_map="auto",         )          # Create inputs       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...en_id             "bos_token_id": 1,             "eos_token_id": 2,             "image_token_id": 99,           ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `expected_generated_text`

Occurrences: 2

Context: ...Statue of Liberty in the foreground and']         expected_generated_text = "In this image, we see the Statue of Liberty, t...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `expected_generated_texts`

Occurrences: 2

Context: ...generated_ids, skip_special_tokens=True)          expected_generated_texts = Expectations(             {                 ("x...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ..._texts[1], generated_text_1[0])      @pytest.mark.flash_attn_test     @require_flash_attn     @require_torch_gpu   ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...dirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)                 model_sdpa = model_sd...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     @require_torch_multi_acceler...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `generated_ids`

Occurrences: 10

Context: ...ng=True)         inputs.to(torch_device)          generated_ids = model.generate(**inputs, max_new_tokens=10)    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `generated_ids_eager`

Occurrences: 2

Context: ...BytesConfig(load_in_4bit=True),         )         generated_ids_eager = model_eager.generate(**inputs, max_new_tokens=1...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `generated_texts`

Occurrences: 4

Context: ...del.generate(**inputs, max_new_tokens=10)         generated_texts = self.processor.batch_decode(generated_ids, skip...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `generated_texts_eager`

Occurrences: 2

Context: ...ger.generate(**inputs, max_new_tokens=10)         generated_texts_eager = self.processor.batch_decode(generated_ids_eager...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...g         self.text_config = text_config      def get_config(self):         return Idefics2Config(            ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...XPECTED_GENERATED_TEXT = expected_generated_texts.get_expectation()         self.assertEqual(generated_texts[0], EX...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...en_id is not None else 1              wte = model.get_input_embeddings()              input_ids = inputs["input_ids"]   ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `get_output_embeddings`

Occurrences: 5

Context: ...put embeddings -> leave test             if model.get_output_embeddings() is None:                 continue              ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...r(             self, config_class=Idefics2Config, has_text_modality=False, common_properties=["image_token_id"]      ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...       },         perceiver_config={             "hidden_act": "silu",             "resampler_n_latents": 2,  ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...: 12,             "num_channels": 3,             "hidden_size": 32,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch  if i...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...q_length=10,         vision_config={             "image_size": 12,             "patch_size": 12,             "...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `image_token_id`

Occurrences: 17

Context: ...": 1,             "eos_token_id": 2,             "image_token_id": 99,             "tie_word_embeddings": False,  ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...           "attention_dropout": 0.1,             "initializer_range": 0.02,         },         perceiver_config={    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...er.run_common_tests()      @unittest.skip(reason="input_embeds cannot be passed in without input_ids")     def t...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ...n_mask = input_ids.ne(1).to(torch_device)         inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...d             del inputs["input_ids"]             inputs_embeds = wte(input_ids)             out_ids = model.gene...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           "num_attention_heads": 4,             "intermediate_size": 32,             "dropout": 0.1,             "at...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...2ForConditionalGeneration,     Idefics2Model,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...f __init__(         self,         parent,         is_training=True,         batch_size=2,         num_images=2,...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...n,     Idefics2Model,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     E...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...bit=True)         )          from datasets import load_dataset          dataset = load_dataset("nielsr/docvqa_12...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `max_new_tokens`

Occurrences: 9

Context: ...s = model.generate(input_ids=input_ids, **inputs, max_new_tokens=2)             out_embeds = model.generate(input_...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...2,             "hidden_act": "silu",             "max_position_embeddings": 256,             "initializer_range": 0.02,    ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_class`

Occurrences: 25

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             config = c...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_eager`

Occurrences: 10

Context: ...._attn_implementation == "sdpa")                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_embed`

Occurrences: 28

Context: ...trieve the embeddings and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...mposite = True      def setUp(self):         self.model_tester = Idefics2VisionText2TextModelTester(self)       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `model_vocab_size`

Occurrences: 51

Context: ... False:                 model.eval()              model_vocab_size = config.text_config.vocab_size             # Ret...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `models_equal`

Occurrences: 6

Context: ...e first part of the embedding matrix.             models_equal = True             for p1, p2 in zip(cloned_embed...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `n_image_tokens_per_batch`

Occurrences: 2

Context: ... set the last n tokens to the image token         n_image_tokens_per_batch = self.num_images * self.perceiver_config["resamp...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `n_images`

Occurrences: 8

Context: ...clamp_(max=model_vocab_size - 15 - 2)             n_images = self.model_tester.num_images * self.model_teste...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `not_pad_token_id`

Occurrences: 2

Context: ... make sure no padding is in input ids             not_pad_token_id = pad_token_id + 1 if max(0, pad_token_id - 1) ==...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "intermediate_size": 32,        ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...": 12,             "patch_size": 12,             "num_channels": 3,             "hidden_size": 32,             "...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...": 3,             "hidden_size": 32,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `num_images`

Occurrences: 9

Context: ...  is_training=True,         batch_size=2,         num_images=2,         seq_length=10,         vision_config={...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...             "resampler_n_heads": 2,             "num_key_value_heads": 1,             "resampler_head_dim": 12,       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `original_config`

Occurrences: 12

Context: ...def test_resize_tokens_embeddings(self):         (original_config, inputs_dict) = self.model_tester.prepare_config_...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `out_embeds`

Occurrences: 2

Context: ...nput_ids, **inputs, max_new_tokens=2)             out_embeds = model.generate(input_ids=input_ids, inputs_embe...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...       inputs_embeds = wte(input_ids)             out_ids = model.generate(input_ids=input_ids, **inputs, m...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `output_embeds`

Occurrences: 16

Context: ...ig.vocab_size, model_vocab_size + 10)             output_embeds = model.get_output_embeddings()             self....

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pad_to_multiple`

Occurrences: 2

Context: ...   # Check that resizing a model to a multiple of pad_to_multiple leads to a model of exactly that size            ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 10

Context: ...el.resize_token_embeddings(model_vocab_size + 10, pad_to_multiple_of=1)             self.assertTrue(model.config.text_...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...ferently when input ids             # by check if pad_token let's make sure no padding is in input ids       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...2,             "rms_norm_eps": 1e-6,             "pad_token_id": 0,  # None in the original configuration_mistra...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...nfig={             "image_size": 12,             "patch_size": 12,             "num_channels": 3,             ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `perceiver_config`

Occurrences: 10

Context: ...    "initializer_range": 0.02,         },         perceiver_config={             "hidden_act": "silu",             "...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `perceiver_resampler`

Occurrences: 2

Context: ...             self.assertTrue(model_sdpa.connector.perceiver_resampler.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...lGeneration,) if is_torch_available() else ()     pipeline_model_mapping = {"image-text-to-text": Idefics2ForConditionalGe...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...   vocab_size=self.vocab_size,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...g()          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...le import unittest from io import BytesIO  import pytest import requests  from transformers import (     A...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `quantization_config`

Occurrences: 4

Context: ...ed(             "HuggingFaceM4/idefics2-8b-base", quantization_config=BitsAndBytesConfig(load_in_4bit=True)         )  ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...test from io import BytesIO  import pytest import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `require_bitsandbytes`

Occurrences: 4

Context: ...utils import (     Expectations,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...tions,     cleanup,     require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     re...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     require_torch_gpu,     require_torch_multi_a...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_gpu,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...tn,     require_torch,     require_torch_gpu,     require_torch_multi_accelerator,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `resampler_depth`

Occurrences: 1

Context: ...           "resampler_n_latents": 2,             "resampler_depth": 2,             "resampler_n_heads": 2,         ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `resampler_head_dim`

Occurrences: 1

Context: ...           "num_key_value_heads": 1,             "resampler_head_dim": 12,             "attention_dropout": 0.0,      ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `resampler_n_heads`

Occurrences: 1

Context: ...2,             "resampler_depth": 2,             "resampler_n_heads": 2,             "num_key_value_heads": 1,       ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `resampler_n_latents`

Occurrences: 6

Context: ...={             "hidden_act": "silu",             "resampler_n_latents": 2,             "resampler_depth": 2,           ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `resize_token_embeddings`

Occurrences: 20

Context: ...s and clone theme             model_embed = model.resize_token_embeddings(model_vocab_size)             cloned_embeddings =...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...inputs = self.processor(text=text, images=images, return_tensors="pt", padding=True)         inputs.to(torch_devic...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...          "initializer_range": 0.02,             "rms_norm_eps": 1e-6,             "pad_token_id": 0,  # None in...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       "tie_word_embeddings": False,             "rope_theta": 10000.0,             "sliding_window": 32,     ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="input_embeds cannot...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...      batch_size=2,         num_images=2,         seq_length=10,         vision_config={             "image_si...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `setUp`

Occurrences: 3

Context: ...beddings = True     _is_composite = True      def setUp(self):         self.model_tester = Idefics2Vision...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `skip_special_tokens`

Occurrences: 7

Context: ...exts = self.processor.batch_decode(generated_ids, skip_special_tokens=True)          # Batch affects generated text. Si...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...,             "rope_theta": 10000.0,             "sliding_window": 32,             "attention_dropout": 0.0,      ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `target_dimension`

Occurrences: 6

Context: ...leads to a model of exactly that size             target_dimension = 128             model_embed = model.resize_toke...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...       ).content             )         )      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...he PyTorch Idefics2 model."""  import copy import tempfile import unittest from io import BytesIO  import py...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._properties=["image_token_id"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...bones has only eager/FA2 attention"     )     def test_eager_matches_sdpa_generate(self):         pass      # We need to override as...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_flash_attn_2_eager_equivalence`

Occurrences: 1

Context: ...quire_torch_gpu     @require_bitsandbytes     def test_flash_attn_2_eager_equivalence(self):         # Create inputs         text = "<i...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_flash_attn_2_generate_padding_right`

Occurrences: 2

Context: ...n="Model does not support padding right")     def test_flash_attn_2_generate_padding_right(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_flash_attn_2_inference_padding_right`

Occurrences: 2

Context: ...n="Model does not support padding right")     def test_flash_attn_2_inference_padding_right(self):         pass      # We need to override as...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...s cannot be passed in without input_ids")     def test_inputs_embeds():         pass      @unittest.skip(reason="input...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 1

Context: ...s cannot be passed in without input_ids")     def test_inputs_embeds_matches_input_ids(self):         pass      @unittest.skip(reason="M...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_inputs_embeds_matches_input_ids_with_generate`

Occurrences: 1

Context: ...are_for_class(inputs_dict, model_class))      def test_inputs_embeds_matches_input_ids_with_generate(self):         # overwrite because IDEFICS needs ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_integration_test`

Occurrences: 1

Context: ...slow     @require_torch_multi_accelerator     def test_integration_test(self):         model = Idefics2ForConditionalGene...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_integration_test_4bit`

Occurrences: 1

Context: ...ext)      @slow     @require_bitsandbytes     def test_integration_test_4bit(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_integration_test_4bit_batch2`

Occurrences: 1

Context: ...EXT)      @slow     @require_bitsandbytes     def test_integration_test_4bit_batch2(self):         # Let' s make sure we test the pre...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...fics2Model,) if is_torch_available() else ()      test_resize_embeddings = True     _is_composite = True      def setUp(se...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_resize_embeddings_untied`

Occurrences: 2

Context: ...ch that the image token is the last token     def test_resize_embeddings_untied(self):         (original_config, inputs_dict) = s...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_resize_tokens_embeddings`

Occurrences: 2

Context: ...ch that the image token is the last token     def test_resize_tokens_embeddings(self):         (original_config, inputs_dict) = s...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...are_for_class(inputs_dict, model_class))      def test_sdpa_can_dispatch_composite_models(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `text_config`

Occurrences: 31

Context: ...     "attention_dropout": 0.0,         },         text_config={             "vocab_size": 100,             "hid...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...2,             "image_token_id": 99,             "tie_word_embeddings": False,             "rope_theta": 10000.0,      ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `torch`

Occurrences: 3

Context: ... ids_tensor   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port BytesIO  import pytest import requests  from transformers import (     AutoProcessor,     BitsAndBytesConfi...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `unittest`

Occurrences: 12

Context: ...cs2 model."""  import copy import tempfile import unittest from io import BytesIO  import pytest import requ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ... original configuration_mistral, we set it to the unk_token_id             "bos_token_id": 1,             "eos_t...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...     "attention_dropout": 0.0,         },         use_cache=False,         tie_word_embeddings=False,        ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...     num_images=2,         seq_length=10,         vision_config={             "image_size": 12,             "patc...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...sdpa")                 self.assertTrue(model_sdpa.vision_model.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_idefics2.py_docs.md)

### `vocab_size`

Occurrences: 28

Context: ....0,         },         text_config={             "vocab_size": 100,             "hidden_size": 64,            ...

[View in documentation](test_modeling_idefics2.py_docs.md)

