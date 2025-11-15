# Keywords: test_modeling_vision_text_dual_encoder.py

**File**: `tests/models/vision_text_dual_encoder/test_modeling_vision_text_dual_encoder.py`
**Keywords extracted**: 121

---

## Keyword Index

### `BertModel`

Occurrences: 3

Context: ...ort torch      from transformers import (         BertModel,         CLIPVisionModel,         DeiTModel,     ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `BertModelTester`

Occurrences: 3

Context: ...ention_mask from ..bert.test_modeling_bert import BertModelTester from ..clip.test_modeling_clip import CLIPVisionM...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `CLIPVisionBertModelTest`

Occurrences: 1

Context: ...: choice_labels,         }   @require_torch class CLIPVisionBertModelTest(VisionTextDualEncoderMixin, unittest.TestCase):  ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `CLIPVisionModelTester`

Occurrences: 2

Context: ...ModelTester from ..clip.test_modeling_clip import CLIPVisionModelTester from ..deit.test_modeling_deit import DeiTModelTe...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `DeiTModelTester`

Occurrences: 2

Context: ...ModelTester from ..deit.test_modeling_deit import DeiTModelTester from ..roberta.test_modeling_roberta import Rober...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `DeiTRobertaModelTest`

Occurrences: 1

Context: ...: choice_labels,         }   @require_torch class DeiTRobertaModelTest(VisionTextDualEncoderMixin, unittest.TestCase):  ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import VisionTextDualEncod...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch VisionTextDualEncoder model."""  import collectio...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `RobertaModel`

Occurrences: 2

Context: ...      CLIPVisionModel,         DeiTModel,         RobertaModel,         VisionTextDualEncoderConfig,         Vis...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `RobertaModelTester`

Occurrences: 2

Context: ...ester from ..roberta.test_modeling_roberta import RobertaModelTester from ..vit.test_modeling_vit import ViTModelTeste...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...utput[0].cpu().numpy()              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `TestCase`

Occurrences: 4

Context: ...ertModelTest(VisionTextDualEncoderMixin, unittest.TestCase):     def get_pretrained_model_and_inputs(self): ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `ViTBertModelTest`

Occurrences: 1

Context: ...tLessEqual(max_diff, 1e-5)   @require_torch class ViTBertModelTest(VisionTextDualEncoderMixin, unittest.TestCase):  ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `ViTModelTester`

Occurrences: 2

Context: ...taModelTester from ..vit.test_modeling_vit import ViTModelTester   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoder`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch VisionTextDualEncoder model."""  import collections import tempfile imp...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderConfig`

Occurrences: 2

Context: ...         DeiTModel,         RobertaModel,         VisionTextDualEncoderConfig,         VisionTextDualEncoderModel,         ViTM...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderIntegrationTest`

Occurrences: 1

Context: ...         }   @require_vision @require_torch class VisionTextDualEncoderIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderMixin`

Occurrences: 4

Context: ...return x     return (x, x)   @require_torch class VisionTextDualEncoderMixin:     def get_vision_text_model(self, config, text...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderModel`

Occurrences: 13

Context: ...del,         VisionTextDualEncoderConfig,         VisionTextDualEncoderModel,         ViTModel,     )   if is_vision_available...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import VisionTextDualEncoderProcessor   # Inspired by # https://github.com/rwightman/py...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `after_output`

Occurrences: 2

Context: ...          model.to(torch_device)                  after_output = model(input_ids=input_ids, pixel_values=pixel_v...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `after_outputs`

Occurrences: 2

Context: ...        model_1.to(torch_device)                  after_outputs = model_1(**inputs)                 out_1 = after...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...([[1.2284727, 0.3104122]])          torch.testing.assert_close(outputs.logits_per_image, expected_logits, rtol=1...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...ed_configs(         self, text_config, input_ids, attention_mask, vision_config, pixel_values=None, **kwargs     )...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ..."hf-internal-testing/tiny-bert"         )         batch_size = 13         pixel_values = floats_tensor(       ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `bert_model_tester`

Occurrences: 6

Context: ...  vit_model_tester = ViTModelTester(self)         bert_model_tester = BertModelTester(self)         vision_config_and...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `check_model_from_pretrained_configs`

Occurrences: 2

Context: ...ned_model_and_inputs(self):         pass      def check_model_from_pretrained_configs(         self, text_config, input_ids, attention_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `check_save_load`

Occurrences: 2

Context: ....shape[0], model.config.projection_dim))      def check_save_load(self, text_config, input_ids, attention_mask, vis...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `check_vision_text_dual_encoder_from_pretrained`

Occurrences: 2

Context: ....shape[0], model.config.projection_dim))      def check_vision_text_dual_encoder_from_pretrained(         self, text_config, input_ids, attention_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `check_vision_text_dual_encoder_model`

Occurrences: 2

Context: ...values.shape[0], config.projection_dim))      def check_vision_text_dual_encoder_model(         self, text_config, input_ids, attention_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `check_vision_text_output_attention`

Occurrences: 3

Context: ...    self.assertLessEqual(max_diff, 1e-5)      def check_vision_text_output_attention(         self, text_config, input_ids, attention_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `choice_labels`

Occurrences: 6

Context: ...nce_labels,             token_labels,             choice_labels,         ) = text_config_and_inputs          retu...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `clip_model_tester`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         clip_model_tester = CLIPVisionModelTester(self)         bert_model_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `collections`

Occurrences: 2

Context: ...e PyTorch VisionTextDualEncoder model."""  import collections import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...inputs.pixel_values.shape[0]),         )          expected_logits = torch.tensor([[1.2284727, 0.3104122]])         ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ...on_available  from ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.te...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...               model = VisionTextDualEncoderModel.from_pretrained(tmpdirname).eval()                 model.to(torch...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `from_vision_text_configs`

Occurrences: 1

Context: ...  ):         config = VisionTextDualEncoderConfig.from_vision_text_configs(vision_config, text_config)          model = Visi...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `from_vision_text_pretrained`

Occurrences: 4

Context: ...model}         model = VisionTextDualEncoderModel.from_vision_text_pretrained(**kwargs)         model.to(torch_device)         ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `get_pretrained_model_and_inputs`

Occurrences: 5

Context: ...re_config_and_inputs(self):         pass      def get_pretrained_model_and_inputs(self):         pass      def check_model_from_pre...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `get_vision_text_model`

Occurrences: 9

Context: ...e_torch class VisionTextDualEncoderMixin:     def get_vision_text_model(self, config, text_config):         pass      def...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `ids_tensor`

Occurrences: 4

Context: ...rom ...test_modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.test_modeling_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ...projection_dim))         self.assertEqual(output["image_embeds"].shape, (pixel_values.shape[0], config.projectio...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `image_size`

Occurrences: 14

Context: ...atches + 1 (we add 1 for the [CLS] token)         image_size = to_2tuple(vision_model.config.image_size)      ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `input_ids`

Occurrences: 47

Context: ...om_pretrained_configs(         self, text_config, input_ids, attention_mask, vision_config, pixel_values=None...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `input_mask`

Occurrences: 6

Context: ...nput_ids,             token_type_ids,             input_mask,             sequence_labels,             token_l...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `inputs_dict`

Occurrences: 10

Context: ...est_vision_text_dual_encoder_model(self):         inputs_dict = self.prepare_config_and_inputs()         self.c...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...slow, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_modeling_commo...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_modeling_common import floats_tenso...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...odel.from_pretrained("clip-italian/clip-italian", logit_scale_init_value=1.0)         processor = VisionTextDualEncoderPro...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `logits_per_image`

Occurrences: 2

Context: ...erify the logits         self.assertEqual(outputs.logits_per_image.shape, (inputs.pixel_values.shape[0], inputs.inpu...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...]))         self.assertEqual(             outputs.logits_per_text.shape,             (inputs.input_ids.shape[0], in...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `max_diff`

Occurrences: 4

Context: ...2 = after_output[0].cpu().numpy()                 max_diff = np.amax(np.abs(out_2 - out_1))                 ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._device)         model.eval()          with torch.no_grad():             output = model(input_ids=input_ids...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...l(vision_attentions[0].shape[-3:], (vision_config.num_attention_heads, seq_len, seq_len))          text_attentions = ou...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...h_size,                 model.vision_model.config.num_channels,                 model.vision_model.config.image_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...assertEqual(len(vision_attentions), vision_config.num_hidden_layers)          # in ViT, the seq_len equals the number...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...to_2tuple(vision_model.config.patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...llections import tempfile import unittest  import numpy as np  from transformers.testing_utils import req...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...lues=pixel_values, attention_mask=attention_mask, output_attentions=True         )          vision_attentions = outpu...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...to_2tuple(vision_model.config.image_size)         patch_size = to_2tuple(vision_model.config.patch_size)      ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `pixel_values`

Occurrences: 43

Context: ...config, input_ids, attention_mask, vision_config, pixel_values=None, **kwargs     ):         config = VisionText...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 15

Context: ...self, config, text_config):         pass      def prepare_config_and_inputs(self):         pass      def get_pretrained_model...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ..."text_embeds"].shape, (input_ids.shape[0], config.projection_dim))         self.assertEqual(output["image_embeds"]...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `random_attention_mask`

Occurrences: 4

Context: ...modeling_common import floats_tensor, ids_tensor, random_attention_mask from ..bert.test_modeling_bert import BertModelTe...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `require_torch`

Occurrences: 6

Context: ...mpy as np  from transformers.testing_utils import require_torch, require_vision, slow, torch_device from transfor...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_vision, slow, torch_device from transformers.utils impor...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...na foto di un cane"], images=image, padding=True, return_tensors="pt"         )          outputs = model(**inputs)...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model = VisionTextDua...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ..._config.num_hidden_layers)          # in ViT, the seq_len equals the number of patches + 1 (we add 1 for th...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `sequence_labels`

Occurrences: 6

Context: ...ken_type_ids,             input_mask,             sequence_labels,             token_labels,             choice_lab...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...tDualEncoder model."""  import collections import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_inference`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference(self):         model = VisionTextDualEncoderModel...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_model_from_pretrained_configs`

Occurrences: 1

Context: ...n_text_dual_encoder_model(**inputs_dict)      def test_model_from_pretrained_configs(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_bert`

Occurrences: 1

Context: ...or, ids_tensor, random_attention_mask from ..bert.test_modeling_bert import BertModelTester from ..clip.test_modeling_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_clip`

Occurrences: 1

Context: ..._modeling_bert import BertModelTester from ..clip.test_modeling_clip import CLIPVisionModelTester from ..deit.test_mod...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ... is_torch_available, is_vision_available  from ...test_modeling_common import floats_tensor, ids_tensor, random_attentio...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_deit`

Occurrences: 1

Context: ...ing_clip import CLIPVisionModelTester from ..deit.test_modeling_deit import DeiTModelTester from ..roberta.test_modeli...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_roberta`

Occurrences: 1

Context: ...deling_deit import DeiTModelTester from ..roberta.test_modeling_roberta import RobertaModelTester from ..vit.test_modelin...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_modeling_vit`

Occurrences: 1

Context: ...ling_roberta import RobertaModelTester from ..vit.test_modeling_vit import ViTModelTester   if is_torch_available(): ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_real_model_save_load_from_pretrained`

Occurrences: 1

Context: ...utput_attention(**inputs_dict)      @slow     def test_real_model_save_load_from_pretrained(self):         model_2, inputs = self.get_pretrai...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_save_load`

Occurrences: 1

Context: ...l_encoder_from_pretrained(**inputs_dict)      def test_save_load(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_vision_text_dual_encoder_from_pretrained`

Occurrences: 1

Context: ...l_from_pretrained_configs(**inputs_dict)      def test_vision_text_dual_encoder_from_pretrained(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_vision_text_dual_encoder_model`

Occurrences: 1

Context: ...ape[-1], input_ids.shape[-1]),         )      def test_vision_text_dual_encoder_model(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `test_vision_text_output_attention`

Occurrences: 1

Context: ...     self.check_save_load(**inputs_dict)      def test_vision_text_output_attention(self):         inputs_dict = self.prepare_config_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...t unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...n")          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_attentions`

Occurrences: 6

Context: ....num_attention_heads, seq_len, seq_len))          text_attentions = output.text_model_output.attentions         sel...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_choice_labels`

Occurrences: 3

Context: ...  "text_token_labels": token_labels,             "text_choice_labels": choice_labels,         }   @require_torch class...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_config`

Occurrences: 34

Context: ...ixin:     def get_vision_text_model(self, config, text_config):         pass      def prepare_config_and_inputs...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_config_and_inputs`

Occurrences: 6

Context: ..._model_tester.prepare_config_and_inputs()         text_config_and_inputs = bert_model_tester.prepare_config_and_inputs()  ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_embeds`

Occurrences: 3

Context: ...attention_mask)          self.assertEqual(output["text_embeds"].shape, (input_ids.shape[0], config.projection_d...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_model`

Occurrences: 24

Context: ...alues=None, **kwargs     ):         vision_model, text_model = self.get_vision_text_model(vision_config, text_...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_model_output`

Occurrences: 2

Context: ..._len, seq_len))          text_attentions = output.text_model_output.attentions         self.assertEqual(len(text_atte...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_sequence_labels`

Occurrences: 3

Context: ...ext_token_type_ids": token_type_ids,             "text_sequence_labels": sequence_labels,             "text_token_labels...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_token_labels`

Occurrences: 3

Context: ...t_sequence_labels": sequence_labels,             "text_token_labels": token_labels,             "text_choice_labels":...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `text_token_type_ids`

Occurrences: 3

Context: ...             "input_ids": input_ids,             "text_token_type_ids": token_type_ids,             "text_sequence_labe...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `tmp_dirname`

Occurrences: 3

Context: ...            with tempfile.TemporaryDirectory() as tmp_dirname:                 model_2.save_pretrained(tmp_dirn...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `to_2tuple`

Occurrences: 5

Context: ...ls/layers/helpers.py # From PyTorch internals def to_2tuple(x):     if isinstance(x, collections.abc.Iterable...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `token_labels`

Occurrences: 6

Context: ...ut_mask,             sequence_labels,             token_labels,             choice_labels,         ) = text_conf...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...  text_config,             input_ids,             token_type_ids,             input_mask,             sequence_lab...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         BertModel...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...utils import require_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_visio...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...empfile import unittest  import numpy as np  from transformers.testing_utils import require_torch, require_vision, slow, torch...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...re_torch, require_vision, slow, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...el."""  import collections import tempfile import unittest  import numpy as np  from transformers.testing_ut...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vision_attentions`

Occurrences: 6

Context: ...n_mask, output_attentions=True         )          vision_attentions = output.vision_model_output.attentions         s...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vision_config`

Occurrences: 33

Context: ...    self, text_config, input_ids, attention_mask, vision_config, pixel_values=None, **kwargs     ):         confi...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vision_config_and_inputs`

Occurrences: 6

Context: ...bert_model_tester = BertModelTester(self)         vision_config_and_inputs = vit_model_tester.prepare_config_and_inputs()   ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vision_model`

Occurrences: 34

Context: ...onfig, pixel_values=None, **kwargs     ):         vision_model, text_model = self.get_vision_text_model(vision_c...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...rue         )          vision_attentions = output.vision_model_output.attentions         self.assertEqual(len(vision_at...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vit_model_tester`

Occurrences: 4

Context: ...     def prepare_config_and_inputs(self):         vit_model_tester = ViTModelTester(self)         bert_model_tester ...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...s_tensor([batch_size, 4], model.text_model.config.vocab_size)         attention_mask = random_attention_mask([...

[View in documentation](test_modeling_vision_text_dual_encoder.py_docs.md)

