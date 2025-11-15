# Keywords: test_modeling_florence2.py

**File**: `tests/models/florence2/test_modeling_florence2.py`
**Keywords extracted**: 120

---

## Keyword Index

### `AutoProcessor`

Occurrences: 9

Context: ...  import requests  from transformers import (     AutoProcessor,     Florence2Config,     Florence2ForConditional...

[View in documentation](test_modeling_florence2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_florence2.py_docs.md)

### `Florence2ForConditionalGenerationIntegrationTest`

Occurrences: 1

Context: ...aw)     return image   @slow @require_torch class Florence2ForConditionalGenerationIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `Florence2ForConditionalGenerationModelTest`

Occurrences: 1

Context: ..._flash(self):         pass   @require_torch class Florence2ForConditionalGenerationModelTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_florence2.py_docs.md)

### `Florence2VisionText2TextModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Florence2VisionText2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_florence2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ch  if is_vision_available():     from PIL import Image   class Florence2VisionText2TextModelTester:     ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_availabl...

[View in documentation](test_modeling_florence2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Florence2 model."""  import unittest  import requ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ModelTesterMixin, GenerationTesterMixin, unittest.TestCase):     """     Model tester for `Florence2ForCondi...

[View in documentation](test_modeling_florence2.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...lass Florence2VisionText2TextModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_florence2.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...  "attention_dropout": self.dropout,             "activation_dropout": self.dropout,             "eos_token_id": self....

[View in documentation](test_modeling_florence2.py_docs.md)

### `activation_function`

Occurrences: 7

Context: ...um_attention_heads=1,         d_model=16,         activation_function="gelu",         dropout=0.1,         eos_token_id...

[View in documentation](test_modeling_florence2.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...`Florence2ForConditionalGeneration`.     """      all_model_classes = (Florence2Model, Florence2ForConditionalGenerat...

[View in documentation](test_modeling_florence2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...            "dropout": self.dropout,             "attention_dropout": self.dropout,             "activation_dropout":...

[View in documentation](test_modeling_florence2.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...16_forward(self, config, input_ids, pixel_values, attention_mask):         model = Florence2ForConditionalGenerati...

[View in documentation](test_modeling_florence2.py_docs.md)

### `attn_implementation`

Occurrences: 8

Context: ...ConditionalGeneration.from_pretrained(model_name, attn_implementation="eager").to(             torch_device         )  ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `batch_decode`

Occurrences: 8

Context: ...EDICTION_IDS)          generated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0]        ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=13,         num_channels=3,         image_size=8,...

[View in documentation](test_modeling_florence2.py_docs.md)

### `bboxes_labels`

Occurrences: 2

Context: ...73], [455, 275, 554, 371], [95, 278, 194, 371]], "bboxes_labels": ["wheels", "wheels", "wheels"], "polygons": [],...

[View in documentation](test_modeling_florence2.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...     dropout=0.1,         eos_token_id=2,         bos_token_id=0,         pad_token_id=1,         image_token_id...

[View in documentation](test_modeling_florence2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=Florence2Config, has_text_modality=False)      de...

[View in documentation](test_modeling_florence2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...nce2VisionText2TextModelTester(self)         self.config_tester = ConfigTester(self, config_class=Florence2Config...

[View in documentation](test_modeling_florence2.py_docs.md)

### `create_and_check_florence2_model_fp16_forward`

Occurrences: 1

Context: ...uts()         return config, inputs_dict      def create_and_check_florence2_model_fp16_forward(self, config, input_ids, pixel_values, attention_...

[View in documentation](test_modeling_florence2.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...fn_dim=16,         num_attention_heads=1,         d_model=16,         activation_function="gelu",         d...

[View in documentation](test_modeling_florence2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...oder_ffn_dim": self.decoder_ffn_dim,             "decoder_attention_heads": self.num_attention_heads,             "d_model"...

[View in documentation](test_modeling_florence2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ..._size, self.seq_length], self.vocab_size)         decoder_attention_mask = decoder_input_ids.ne(self.pad_token_id)        ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 5

Context: ...der_ffn_dim=16,         decoder_layers=1,         decoder_ffn_dim=16,         num_attention_heads=1,         d_mode...

[View in documentation](test_modeling_florence2.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...     input_ids[:, -1] = self.eos_token_id         decoder_input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...der_layers=1,         encoder_ffn_dim=16,         decoder_layers=1,         decoder_ffn_dim=16,         num_attent...

[View in documentation](test_modeling_florence2.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...         model.eval()         with torch.autocast(device_type="cuda", dtype=torch.float16):             logits ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `do_sample`

Occurrences: 4

Context: ...e)         predictions = model.generate(**inputs, do_sample=False, max_new_tokens=100)          EXPECTED_PRED...

[View in documentation](test_modeling_florence2.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...  num_groups=[1],         window_size=12,         drop_path_rate=0.1,         projection_dim=16,     ):         se...

[View in documentation](test_modeling_florence2.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...dding=[3],         patch_prenorm=[False],         embed_dim=[16],         num_heads=[1],         num_groups=[...

[View in documentation](test_modeling_florence2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...oder_ffn_dim": self.encoder_ffn_dim,             "encoder_attention_heads": self.num_attention_heads,             "decoder_...

[View in documentation](test_modeling_florence2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 5

Context: ..._embeddings=64,         encoder_layers=1,         encoder_ffn_dim=16,         decoder_layers=1,         decoder_ffn...

[View in documentation](test_modeling_florence2.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...e=99,         max_position_embeddings=64,         encoder_layers=1,         encoder_ffn_dim=16,         decoder_la...

[View in documentation](test_modeling_florence2.py_docs.md)

### `encoder_seq_length`

Occurrences: 4

Context: ...     image_size=8,         seq_length=13,         encoder_seq_length=18,         is_training=True,         vocab_size=...

[View in documentation](test_modeling_florence2.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...ion_function="gelu",         dropout=0.1,         eos_token_id=2,         bos_token_id=0,         pad_token_id=1...

[View in documentation](test_modeling_florence2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import...

[View in documentation](test_modeling_florence2.py_docs.md)

### `from_pretrained`

Occurrences: 16

Context: ...lorence-2-base"         processor = AutoProcessor.from_pretrained(model_name)         model = Florence2ForCondition...

[View in documentation](test_modeling_florence2.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_base_model_inference_eager(se...

[View in documentation](test_modeling_florence2.py_docs.md)

### `generated_text`

Occurrences: 10

Context: ...tions.tolist(), EXPECTED_PREDICTION_IDS)          generated_text = processor.batch_decode(predictions, skip_specia...

[View in documentation](test_modeling_florence2.py_docs.md)

### `generated_texts`

Occurrences: 14

Context: ...tions.tolist(), EXPECTED_PREDICTION_IDS)          generated_texts = processor.batch_decode(predictions, skip_specia...

[View in documentation](test_modeling_florence2.py_docs.md)

### `get_config`

Occurrences: 2

Context: ....encoder_seq_length = encoder_seq_length      def get_config(self):         text_config = {             "model...

[View in documentation](test_modeling_florence2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ... ConfigTester(self, config_class=Florence2Config, has_text_modality=False)      def test_config(self):         self.c...

[View in documentation](test_modeling_florence2.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...f.num_hidden_layers = decoder_layers         self.hidden_size = d_model          # Language model configs      ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ng_common import ModelTesterMixin, floats_tensor, ids_tensor   if is_torch_available():     import torch  if i...

[View in documentation](test_modeling_florence2.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...   batch_size=13,         num_channels=3,         image_size=8,         seq_length=13,         encoder_seq_len...

[View in documentation](test_modeling_florence2.py_docs.md)

### `image_token_id`

Occurrences: 19

Context: ...  bos_token_id=0,         pad_token_id=1,         image_token_id=4,         depths=[1],         patch_size=[7],   ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...  image_token_id=self.image_token_id,             initializer_range=0.02,         )      def prepare_config_and_input...

[View in documentation](test_modeling_florence2.py_docs.md)

### `input_ids`

Occurrences: 18

Context: ... self.image_size,             ]         )         input_ids = ids_tensor([self.batch_size, self.encoder_seq_l...

[View in documentation](test_modeling_florence2.py_docs.md)

### `inputs_dict`

Occurrences: 4

Context: ... decoder_input_ids.ne(self.pad_token_id)          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ForConditionalGeneration,     Florence2Model,     is_torch_available,     is_vision_available, ) from transformers.tes...

[View in documentation](test_modeling_florence2.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...length=13,         encoder_seq_length=18,         is_training=True,         vocab_size=99,         max_position...

[View in documentation](test_modeling_florence2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...,     Florence2Model,     is_torch_available,     is_vision_available, ) from transformers.testing_utils import (     c...

[View in documentation](test_modeling_florence2.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...)          predictions = model.generate(**inputs, max_new_tokens=100)          EXPECTED_PREDICTION_IDS = [[2, 0, 1...

[View in documentation](test_modeling_florence2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ... is_training=True,         vocab_size=99,         max_position_embeddings=64,         encoder_layers=1,         encoder_ffn...

[View in documentation](test_modeling_florence2.py_docs.md)

### `model_name`

Occurrences: 24

Context: ...ef test_base_model_inference_eager(self):         model_name = "florence-community/Florence-2-base"         pr...

[View in documentation](test_modeling_florence2.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...mposite = True      def setUp(self):         self.model_tester = Florence2VisionText2TextModelTester(self)      ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...onfig(self):         text_config = {             "model_type": "bart",             "vocab_size": self.vocab_si...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...der_layers=1,         decoder_ffn_dim=16,         num_attention_heads=1,         d_model=16,         activation_functio...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...f,         parent,         batch_size=13,         num_channels=3,         image_size=8,         seq_length=13,  ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_groups`

Occurrences: 5

Context: ...   embed_dim=[16],         num_heads=[1],         num_groups=[1],         window_size=12,         drop_path_ra...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ..._prenorm=[False],         embed_dim=[16],         num_heads=[1],         num_groups=[1],         window_size=...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...      self.is_training = is_training         self.num_hidden_layers = decoder_layers         self.hidden_size = d_mod...

[View in documentation](test_modeling_florence2.py_docs.md)

### `num_image_tokens`

Occurrences: 15

Context: ...n_dim          self.num_channels = 3         self.num_image_tokens = 5         self.seq_length = seq_length + self.n...

[View in documentation](test_modeling_florence2.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...  eos_token_id=2,         bos_token_id=0,         pad_token_id=1,         image_token_id=4,         depths=[1], ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `parsed_answer`

Occurrences: 8

Context: ...generated_text, EXPECTED_GENERATED_TEXT)          parsed_answer = processor.post_process_generation(             ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `patch_padding`

Occurrences: 5

Context: ...patch_size=[7],         patch_stride=[4],         patch_padding=[3],         patch_prenorm=[False],         embed...

[View in documentation](test_modeling_florence2.py_docs.md)

### `patch_prenorm`

Occurrences: 5

Context: ...ch_stride=[4],         patch_padding=[3],         patch_prenorm=[False],         embed_dim=[16],         num_head...

[View in documentation](test_modeling_florence2.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ...    image_token_id=4,         depths=[1],         patch_size=[7],         patch_stride=[4],         patch_padd...

[View in documentation](test_modeling_florence2.py_docs.md)

### `patch_stride`

Occurrences: 5

Context: ...      depths=[1],         patch_size=[7],         patch_stride=[4],         patch_padding=[3],         patch_pre...

[View in documentation](test_modeling_florence2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     pipeline_model_mapping = (         {             "image-to-text": Floren...

[View in documentation](test_modeling_florence2.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_florence2.py_docs.md)

### `polygons_labels`

Occurrences: 2

Context: ... ["wheels", "wheels", "wheels"], "polygons": [], "polygons_labels": []}}  # fmt: skip          self.assertEqual(par...

[View in documentation](test_modeling_florence2.py_docs.md)

### `post_process_generation`

Occurrences: 8

Context: ...RATED_TEXTS)          parsed_answer_0 = processor.post_process_generation(             generated_texts[0], task="<REGION_PR...

[View in documentation](test_modeling_florence2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 2

Context: ...       initializer_range=0.02,         )      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...fig()         return config, inputs_dict      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_florence2.py_docs.md)

### `prepare_img`

Occurrences: 1

Context: ...      self.config_tester.run_common_tests()   def prepare_img():     url = "https://huggingface.co/datasets/hug...

[View in documentation](test_modeling_florence2.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ...ndow_size=12,         drop_path_rate=0.1,         projection_dim=16,     ):         self.parent = parent         s...

[View in documentation](test_modeling_florence2.py_docs.md)

### `quad_boxes`

Occurrences: 1

Context: ... EXPECTED_PARSED_ANSWER = {'<OCR_WITH_REGION>': {'quad_boxes': [[693, 60, 849, 60, 849, 112, 693, 112], [1, 90...

[View in documentation](test_modeling_florence2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...orch Florence2 model."""  import unittest  import requests  from transformers import (     AutoProcessor,   ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_florence2.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...s=pixel_values.to(torch.float16),                 return_dict=True,             )["logits"]         self.parent...

[View in documentation](test_modeling_florence2.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...puts = processor(images=self.image1, text=prompt, return_tensors="pt")         inputs.to(device=torch_device)     ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()   def prepare_img():     url = "https://hugging...

[View in documentation](test_modeling_florence2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...    num_channels=3,         image_size=8,         seq_length=13,         encoder_seq_length=18,         is_tra...

[View in documentation](test_modeling_florence2.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...outputs = False     _is_composite = True      def setUp(self):         self.model_tester = Florence2Visio...

[View in documentation](test_modeling_florence2.py_docs.md)

### `skip_special_tokens`

Occurrences: 8

Context: ...erated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0]          EXPECTED_GENERATED_TEXT = "The ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...stream=True,             ).raw         )      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_attention_outputs = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_base_model_batching_inference_eager`

Occurrences: 1

Context: ...generated_text, EXPECTED_GENERATED_TEXT)      def test_base_model_batching_inference_eager(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_base_model_batching_inference_sdpa`

Occurrences: 1

Context: ...l(parsed_answer, EXPECTED_PARSED_ANSWER)      def test_base_model_batching_inference_sdpa(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_base_model_inference_eager`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_base_model_inference_eager(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_base_model_inference_sdpa`

Occurrences: 1

Context: ...rsed_answer_1, EXPECTED_PARSED_ANSWER_1)      def test_base_model_inference_sdpa(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...lorence2Config, has_text_modality=False)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_large_model_batching_inference_eager`

Occurrences: 1

Context: ...generated_text, EXPECTED_GENERATED_TEXT)      def test_large_model_batching_inference_eager(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_large_model_batching_inference_sdpa`

Occurrences: 1

Context: ...l(parsed_answer, EXPECTED_PARSED_ANSWER)      def test_large_model_batching_inference_sdpa(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_large_model_inference_eager`

Occurrences: 1

Context: ...l(parsed_answer, EXPECTED_PARSED_ANSWER)      def test_large_model_inference_eager(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_large_model_inference_sdpa`

Occurrences: 1

Context: ...rsed_answer_1, EXPECTED_PARSED_ANSWER_1)      def test_large_model_inference_sdpa(self):         model_name = "florence-community/F...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass      @unittest.skip(reason="S...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, floats_tensor, ids_tenso...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_sdpa_can_dispatch_on_flash`

Occurrences: 1

Context: ... on flash due to unsupported qkv stride")     def test_sdpa_can_dispatch_on_flash(self):         pass   @require_torch class Floren...

[View in documentation](test_modeling_florence2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_florence2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ble,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_florence2.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...der_seq_length      def get_config(self):         text_config = {             "model_type": "bart",            ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `torch`

Occurrences: 5

Context: ... ids_tensor   if is_torch_available():     import torch  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_florence2.py_docs.md)

### `torch_device`

Occurrences: 19

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_florence2.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...model."""  import unittest  import requests  from transformers import (     AutoProcessor,     Florence2Config, ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ..._torch_available,     is_vision_available, ) from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_florence2.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...suite for the PyTorch Florence2 model."""  import unittest  import requests  from transformers import (     ...

[View in documentation](test_modeling_florence2.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ..._token_id": self.pad_token_id,         }          vision_config = {             "drop_path_rate": self.drop_path_...

[View in documentation](test_modeling_florence2.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ..._seq_length=18,         is_training=True,         vocab_size=99,         max_position_embeddings=64,         e...

[View in documentation](test_modeling_florence2.py_docs.md)

### `window_size`

Occurrences: 5

Context: ...   num_heads=[1],         num_groups=[1],         window_size=12,         drop_path_rate=0.1,         projectio...

[View in documentation](test_modeling_florence2.py_docs.md)

