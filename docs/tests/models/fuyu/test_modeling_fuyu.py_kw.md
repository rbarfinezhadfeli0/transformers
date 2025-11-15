# Keywords: test_modeling_fuyu.py

**File**: `tests/models/fuyu/test_modeling_fuyu.py`
**Keywords extracted**: 134

---

## Keyword Index

### `FuyuConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import FuyuConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuForCausalLM`

Occurrences: 5

Context: ...s_torch_available():     from transformers import FuyuForCausalLM, FuyuModel   class FuyuModelTester:     def __ini...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuModel`

Occurrences: 2

Context: ...():     from transformers import FuyuForCausalLM, FuyuModel   class FuyuModelTester:     def __init__(       ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuModelIntegrationTest`

Occurrences: 1

Context: ...    pass   @slow @require_torch_accelerator class FuyuModelIntegrationTest(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class FuyuModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuModelTester`

Occurrences: 2

Context: ...formers import FuyuForCausalLM, FuyuModel   class FuyuModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `FuyuProcessor`

Occurrences: 2

Context: ..._vision_available():     from transformers import FuyuProcessor   if is_torch_available():     from transformers ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `Image`

Occurrences: 4

Context: ...n   if is_vision_available():     from PIL import Image   if is_torch_available() and is_vision_available...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...onTesterMixin from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_available():     from PIL import I...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Fuyu model."""  import copy import io import unit...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...hes"][1:, ...]             with self.assertRaises(ValueError):                 _ = model(input_ids=input_ids, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...salLM, FuyuModel   class FuyuModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             FuyuModel,             ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...)         inputs_dict = {"input_ids": input_ids, "attention_mask": input_mask, "image_patches": image_patches}    ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...nd decode them         generated_text = processor.batch_decode(generated_ids[:, -8:], skip_special_tokens=True)[...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         num_image_token...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `bbox_image_pil`

Occurrences: 2

Context: ...oning/resolve/main/bbox_sample_image.png"         bbox_image_pil = Image.open(io.BytesIO(requests.get(bbox_image_u...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `bbox_image_url`

Occurrences: 2

Context: ... bounding box.\\nWilliams"  # noqa: E231          bbox_image_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `bbox_sample_image`

Occurrences: 1

Context: ...internal-testing/fixtures-captioning/resolve/main/bbox_sample_image.png"         bbox_image_pil = Image.open(io.Bytes...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `bus_image_pil`

Occurrences: 1

Context: ...processor(text=text_prompt_bus_color, images=self.bus_image_pil)          generated_tokens = self.model.generate(...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `cached_property`

Occurrences: 3

Context: ...y import io import unittest from functools import cached_property  import pytest import requests import torch from ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `chart_image_pil`

Occurrences: 2

Context: ...tioning/resolve/main/chart.png"         )         chart_image_pil = Image.open(io.BytesIO(requests.get(chart_image_...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `chart_image_url`

Occurrences: 2

Context: ...est life expectancy at birth of male?\n"          chart_image_url = (             "https://huggingface.co/datasets/...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `clean_sequence`

Occurrences: 6

Context: ...  end_sequence = text[0].split("\x04")[1]         clean_sequence = (             end_sequence[: end_sequence.find(...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `curr_input_dict`

Occurrences: 6

Context: ... model_class(config).to(torch_device)             curr_input_dict = copy.deepcopy(input_dict)  # in=place modificat...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `default_model`

Occurrences: 2

Context: ...ed("adept/fuyu-8b")      @cached_property     def default_model(self):         return FuyuForCausalLM.from_pretra...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `default_processor`

Occurrences: 2

Context: ...(unittest.TestCase):     @cached_property     def default_processor(self):         return FuyuProcessor.from_pretrain...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained("adept/fuyu-8b", dtype="float16", device_map=torch_device)      def test_greedy_generation(sel...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `end_sequence`

Occurrences: 15

Context: ....tokenizer.batch_decode(generated_tokens)         end_sequence = text[0].split("\x04")[1]         clean_sequence...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `expected_text_completion`

Occurrences: 2

Context: ..."7",".","\n","|ENDOFTEXT|",]  # fmt: skip         expected_text_completion = " ".join(EXPECTED_TEXT_TOKENS)  # TODO make sur...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ult_processor(self):         return FuyuProcessor.from_pretrained("adept/fuyu-8b")      @cached_property     def de...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `functools`

Occurrences: 1

Context: ...l."""  import copy import io import unittest from functools import cached_property  import pytest import requ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...    torch_device, torch.float16         )         generated_ids = model.generate(**inputs, max_new_tokens=10)    ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...pecial \n\x04 characters) and decode them         generated_text = processor.batch_decode(generated_ids[:, -8:], s...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `generated_tokens`

Occurrences: 6

Context: ...pt_bus_color, images=self.bus_image_pil)          generated_tokens = self.model.generate(**model_inputs_bus_color, m...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...re_config_and_inputs(self):         config = self.get_config()          input_ids = ids_tensor([self.batch_siz...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `ids_tensor`

Occurrences: 4

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `image_patches`

Occurrences: 11

Context: ...ken_labels,         ) = config_and_inputs         image_patches = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...seq_length=7,         num_image_tokens=2,         image_size=30,         patch_size=15,         num_channels=3...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...  num_choices=4,         pad_token_id=10,         image_token_id=1,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `input_dict`

Occurrences: 2

Context: ..._mismatching_image_patches(self):         config, input_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...elf):         config = self.get_config()          input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `input_mask`

Occurrences: 5

Context: ...um_image_tokens] = config.image_token_id          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...hannels * config.patch_size**2]         )         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...rameterized  from transformers import FuyuConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...   patch_size=15,         num_channels=3,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ansformers import FuyuConfig, is_torch_available, is_vision_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=10)          # take the last 8 tokens (in order t...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...repare_config_and_inputs_for_common()         for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `model_inputs_bbox`

Occurrences: 2

Context: ...O(requests.get(bbox_image_url).content))          model_inputs_bbox = self.processor(text=text_prompt_bbox, images=bb...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `model_inputs_bus_color`

Occurrences: 2

Context: ...pt_bus_color = "What color is the bus?\n"         model_inputs_bus_color = self.processor(text=text_prompt_bus_color, imag...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `model_inputs_chart_vqa`

Occurrences: 2

Context: ...(requests.get(chart_image_url).content))          model_inputs_chart_vqa = self.processor(text=text_prompt_chart_vqa, imag...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...ffload = False      def setUp(self):         self.model_tester = FuyuModelTester(self)      def test_mismatching...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...    image_size=30,         patch_size=15,         num_channels=3,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=10,         image_token_i...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_image_tokens`

Occurrences: 6

Context: ...     batch_size=13,         seq_length=7,         num_image_tokens=2,         image_size=30,         patch_size=15, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=10...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=10,         image_token_id=1,         scope=None,...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...  import pytest import requests import torch from parameterized import parameterized  from transformers import Fu...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...um_image_tokens=2,         image_size=30,         patch_size=15,         num_channels=3,         is_training=T...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {"text-generation": FuyuForCausalLM, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...mage_token_id         self.scope = scope      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ..._token_id=self.image_token_id,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...l_parallelism()      @unittest.skip(reason="Fuyu `prepare_inputs_for_generation` function doesn't have cache position.")     def ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...est from functools import cached_property  import pytest import requests import torch from parameterized i...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...port ModelTesterMixin, floats_tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `requests`

Occurrences: 4

Context: ...ools import cached_property  import pytest import requests import torch from parameterized import parameteri...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch, require_torch_accelerator, slow, torch_device  f...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `require_torch_accelerator`

Occurrences: 5

Context: ... transformers.testing_utils import require_torch, require_torch_accelerator, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...r(images=image, text=text_prompt_coco_captioning, return_tensors="pt").to(             torch_device, torch.float16...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...f,         parent,         batch_size=13,         seq_length=7,         num_image_tokens=2,         image_size...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `sequence_labels`

Occurrences: 4

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         if sel...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ad = False     test_disk_offload = False      def setUp(self):         self.model_tester = FuyuModelTeste...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...t = processor.batch_decode(generated_ids[:, -8:], skip_special_tokens=True)[0]         self.assertEqual(generated_text,...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_assisted_decoding_matches_greedy_search`

Occurrences: 1

Context: ...ed to crop/extend image patches indices")     def test_assisted_decoding_matches_greedy_search(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_assisted_decoding_sample`

Occurrences: 1

Context: ...ed to crop/extend image patches indices")     def test_assisted_decoding_sample(self):         pass      # TODO: Fix me (once thi...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...salLM} if is_torch_available() else {}     )      test_cpu_offload = False     test_disk_offload = False      def se...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_disk_offload`

Occurrences: 3

Context: ...) else {}     )      test_cpu_offload = False     test_disk_offload = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...eason="Does not work on the tiny model.")     def test_disk_offload_bin(self):         super().test_disk_offload()      #...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...eason="Does not work on the tiny model.")     def test_disk_offload_safetensors(self):         super().test_disk_offload()      #...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 1

Context: ...` function doesn't have cache position.")     def test_generate_continue_from_inputs_embeds(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_greedy_generation`

Occurrences: 1

Context: ...type="float16", device_map=torch_device)      def test_greedy_generation(self):         processor = self.default_processor...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_mismatching_image_patches`

Occurrences: 1

Context: ...elf.model_tester = FuyuModelTester(self)      def test_mismatching_image_patches(self):         config, input_dict = self.model_te...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_model_8b_chat_greedy_generation_bounding_box`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_model_8b_chat_greedy_generation_bounding_box(self):         EXPECTED_TEXT_COMPLETION = "\x0019...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_model_8b_chat_greedy_generation_bus_color`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_model_8b_chat_greedy_generation_bus_color(self):         EXPECTED_TEXT_COMPLETION = "The bu...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_model_8b_chat_greedy_generation_chart_vqa`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_model_8b_chat_greedy_generation_chart_vqa(self):         EXPECTED_TEXT_TOKENS = ["The","lif...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_model_parallelism`

Occurrences: 2

Context: ...eason="Does not work on the tiny model.")     def test_model_parallelism(self):         super().test_model_parallelism()  ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...tensor, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_vision_availab...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass   @slow @require_torch_accele...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @parameterized.expand([(...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...celerator, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_modelin...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `text`

Occurrences: 17

Context: ...()     )     pipeline_model_mapping = (         {"text-generation": FuyuForCausalLM, "image-text-to-text...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `text_prompt_bbox`

Occurrences: 2

Context: ...ETION = "\x00194213202244\x01|ENDOFTEXT|"         text_prompt_bbox = "When presented with a box, perform OCR to extr...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `text_prompt_bus_color`

Occurrences: 2

Context: ...PLETION = "The bus is blue.\n|ENDOFTEXT|"         text_prompt_bus_color = "What color is the bus?\n"         model_inputs...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `text_prompt_chart_vqa`

Occurrences: 2

Context: ... # TODO make sure the end string matches          text_prompt_chart_vqa = "What is the highest life expectancy at birth o...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `text_prompt_coco_captioning`

Occurrences: 2

Context: ...n(io.BytesIO(requests.get(url).content))          text_prompt_coco_captioning = "Generate a coco-style caption.\n"          inp...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `token_labels`

Occurrences: 4

Context: ..._length])          sequence_labels = None         token_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ed_property  import pytest import requests import torch from parameterized import parameterized  from tra...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...t require_torch, require_torch_accelerator, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...rch from parameterized import parameterized  from transformers import FuyuConfig, is_torch_available, is_vision_...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `unittest`

Occurrences: 16

Context: ...orch Fuyu model."""  import copy import io import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...num_channels=3,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_fuyu.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_fuyu.py_docs.md)

