# Keywords: test_modeling_got_ocr2.py

**File**: `tests/models/got_ocr2/test_modeling_got_ocr2.py`
**Keywords extracted**: 111

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...  import unittest  from transformers import (     AutoProcessor,     GotOcr2Config,     is_torch_available,     i...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `GotOcr2IntegrationTest`

Occurrences: 1

Context: ..._tester.run_common_tests()   @require_torch class GotOcr2IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `GotOcr2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class GotOcr2ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionText2TextModelTester`

Occurrences: 2

Context: ...ransformers.image_utils import load_image   class GotOcr2VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2024 The Qwen team, Alibaba Group and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...or, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GotOcr2 model."""  import unittest  from transfor...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... class GotOcr2VisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             GotOcr2Model,          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         attention_mask = torch.ones(input_ids.shape, dtype=torch.long, d...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...tokens=4)         decoded_output = self.processor.batch_decode(             generate_ids[:, inputs["input_ids"]....

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...f __init__(         self,         parent,         batch_size=3,         seq_length=7,         num_channels=3, ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...        "tie_word_embeddings": True,             "bos_token_id": 2,             "eos_token_id": 3,             "...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `cleanup`

Occurrences: 2

Context: ...ailable, ) from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...gener...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `config_and_inputs`

Occurrences: 2

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=GotOcr2Config, has_text_modality=False)      def ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...Ocr2VisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=GotOcr2Config, ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `crop_to_patches`

Occurrences: 1

Context: ...puts = self.processor(image, return_tensors="pt", crop_to_patches=True).to(torch_device)         generate_ids = mod...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `decoded_output`

Occurrences: 12

Context: ...           max_new_tokens=4096,         )         decoded_output = self.processor.decode(             generate_ids...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `device_map`

Occurrences: 6

Context: ...orConditionalGeneration.from_pretrained(model_id, device_map=torch_device)         image = load_image(        ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `do_sample`

Occurrences: 6

Context: ...model.generate(             **inputs,             do_sample=False,             num_beams=1,             token...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...True,             "bos_token_id": 2,             "eos_token_id": 3,             "pad_token_id": 4,         },   ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `expected_output`

Occurrences: 12

Context: ...1] :], skip_special_tokens=True         )         expected_output = "industre"         self.assertEqual(decoded_out...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `fixtures_got_ocr`

Occurrences: 7

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_got_ocr/resolve/main/image_ocr.jpg"         )          in...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `fixtures_ocr`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_ocr/resolve/main/iam_picture.jpeg"         )         ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...tUp(self):         self.processor = AutoProcessor.from_pretrained("stepfun-ai/GOT-OCR-2.0-hf")      def tearDown(se...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      @slow     def test_small_model_integra...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `generate_ids`

Occurrences: 12

Context: ...ge, return_tensors="pt").to(torch_device)         generate_ids = model.generate(             **inputs,          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ads = text_config["num_attention_heads"]      def get_config(self):         return GotOcr2Config(             ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... = ConfigTester(self, config_class=GotOcr2Config, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...,             "output_channels": 64,             "hidden_act": "silu",             "max_position_embeddings": ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...wen2",             "vocab_size": 99,             "hidden_size": 128,             "intermediate_size": 37,      ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `iam_picture`

Occurrences: 1

Context: ...ets/hf-internal-testing/fixtures_ocr/resolve/main/iam_picture.jpeg"         )          inputs = self.processor(...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `ignore_index`

Occurrences: 3

Context: ...    seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=64,         image_token_...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ....processor.tokenizer,             stop_strings="<|im_end|>",             max_new_tokens=4096,         )   ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `image_ocr`

Occurrences: 2

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/image_ocr.jpg"         )          inputs = self.processor(i...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...um_channels=3,         ignore_index=-100,         image_size=64,         image_token_index=1,         model_ty...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `image_token_index`

Occurrences: 7

Context: ...ignore_index=-100,         image_size=64,         image_token_index=1,         model_type="got_ocr2",         is_trai...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_utils import load_image   class GotOcr2VisionText2TextM...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ... config, pixel_values = config_and_inputs         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...m_image_tokens] = self.image_token_index          inputs_dict = {             "pixel_values": pixel_values,    ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... 99,             "hidden_size": 128,             "intermediate_size": 37,             "num_hidden_layers": 2,        ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...mport (     AutoProcessor,     GotOcr2Config,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...n_index=1,         model_type="got_ocr2",         is_training=True,         text_config={             "model_ty...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...r,     GotOcr2Config,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import cleanup...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `load_image`

Occurrences: 9

Context: ...lable():     from transformers.image_utils import load_image   class GotOcr2VisionText2TextModelTester:     de...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `max_new_tokens`

Occurrences: 6

Context: ...           stop_strings="<|im_end|>",             max_new_tokens=4096,         )         decoded_output = self.pro...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...4,             "hidden_act": "silu",             "max_position_embeddings": 512,             "rope_theta": 10000,          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...elu",             "hidden_size": 32,             "mlp_dim": 128,             "num_attention_heads": 4,     ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...12,             "rope_theta": 10000,             "mlp_ratio": 4,             "tie_word_embeddings": True,    ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `model_id`

Occurrences: 12

Context: ...egration_test_got_ocr_stop_strings(self):         model_id = "stepfun-ai/GOT-OCR-2.0-hf"         model = Got...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ... else {}     )      def setUp(self):         self.model_tester = GotOcr2VisionText2TextModelTester(self)        ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...age_size=64,         image_token_index=1,         model_type="got_ocr2",         is_training=True,         tex...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `multi_box`

Occurrences: 3

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/multi_box.png"         )          inputs = self.processor(i...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `multi_page`

Occurrences: 1

Context: ....processor([image1, image2], return_tensors="pt", multi_page=True).to(torch_device)         generate_ids = mod...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             "num_hidden_layers": 2,             "num_attention_heads": 4,             "num_key_value_heads": 2,       ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...*inputs,             do_sample=False,             num_beams=1,             tokenizer=self.processor.tokenizer...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...      batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-100,         image_size=...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...            "intermediate_size": 37,             "num_hidden_layers": 2,             "num_attention_heads": 4,       ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...      self.is_training = is_training         self.num_image_tokens = 64         self.seq_length = seq_length + self....

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "num_key_value_heads": 2,             "output_channels": 64,          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `one_column`

Occurrences: 2

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/one_column.png"         )          inputs = self.processor(i...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `output_channels`

Occurrences: 2

Context: ...           "num_key_value_heads": 2,             "output_channels": 64,             "hidden_act": "silu",          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...": 2,             "eos_token_id": 3,             "pad_token_id": 4,         },         vision_config={          ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...           "num_attention_heads": 4,             "patch_size": 2,             "image_size": 64,         },    ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "image-to-text": GotOcr...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...self):         config = self.get_config()         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ..._index=self.image_token_index,         )      def prepare_config_and_inputs(self):         config = self.get_config()        ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...e])          return config, pixel_values      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ..."output_channels": 64,             "hidden_act": "quick_gelu",             "hidden_size": 32,             "mlp...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...) from transformers.testing_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_util...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...        )          inputs = self.processor(image, return_tensors="pt").to(torch_device)         generate_ids = mod...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...     "max_position_embeddings": 512,             "rope_theta": 10000,             "mlp_ratio": 4,             ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()   @require_torch class GotOcr2IntegrationTest(u...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...lf,         parent,         batch_size=3,         seq_length=7,         num_channels=3,         ignore_index=-...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ..._torch_available()         else {}     )      def setUp(self):         self.model_tester = GotOcr2VisionT...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `skip_special_tokens`

Occurrences: 6

Context: ... generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True         )         expected_output = "industr...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `stop_strings`

Occurrences: 1

Context: ...  tokenizer=self.processor.tokenizer,             stop_strings="<|im_end|>",             max_new_tokens=4096,   ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ..._pretrained("stepfun-ai/GOT-OCR-2.0-hf")      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...=GotOcr2Config, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...delTesterMixin, floats_tensor, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_batched`

Occurrences: 1

Context: ...coded_output, expected_output)      @slow     def test_small_model_integration_test_got_ocr_batched(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_crop_to_patches`

Occurrences: 1

Context: ...coded_output, expected_output)      @slow     def test_small_model_integration_test_got_ocr_crop_to_patches(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_fine_grained`

Occurrences: 1

Context: ...coded_output, expected_output)      @slow     def test_small_model_integration_test_got_ocr_fine_grained(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_format`

Occurrences: 1

Context: ...coded_output, expected_output)      @slow     def test_small_model_integration_test_got_ocr_format(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_multi_pages`

Occurrences: 1

Context: ...coded_output, expected_output)      @slow     def test_small_model_integration_test_got_ocr_multi_pages(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_small_model_integration_test_got_ocr_stop_strings`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_small_model_integration_test_got_ocr_stop_strings(self):         model_id = "stepfun-ai/GOT-OCR-2.0...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ire_torch, slow, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...ype="got_ocr2",         is_training=True,         text_config={             "model_type": "qwen2",             ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...: 10000,             "mlp_ratio": 4,             "tie_word_embeddings": True,             "bos_token_id": 2,           ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `torch`

Occurrences: 3

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         GotOcr2Fo...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `torch_device`

Occurrences: 15

Context: ...esting_utils import cleanup, require_torch, slow, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... PyTorch GotOcr2 model."""  import unittest  from transformers import (     AutoProcessor,     GotOcr2Config,   ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...Model,     )   if is_vision_available():     from transformers.image_utils import load_image   class GotOcr2VisionText2TextM...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import cleanup, require_torch, slow, torch_device...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch GotOcr2 model."""  import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...            "pad_token_id": 4,         },         vision_config={             "num_hidden_layers": 2,            ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...{             "model_type": "qwen2",             "vocab_size": 99,             "hidden_size": 128,            ...

[View in documentation](test_modeling_got_ocr2.py_docs.md)

