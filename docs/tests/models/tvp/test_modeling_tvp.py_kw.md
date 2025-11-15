# Keywords: test_modeling_tvp.py

**File**: `tests/models/tvp/test_modeling_tvp.py`
**Keywords extracted**: 116

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The Intel Team Authors, The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_tvp.py_docs.md)

### `Image`

Occurrences: 2

Context: ...el  if is_vision_available():     from PIL import Image      from transformers import TvpImageProcessor  ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...ilable  from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_tvp.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch TVP model."""  import unittest from functools imp...

[View in documentation](test_modeling_tvp.py_docs.md)

### `ResNetConfig`

Occurrences: 3

Context: ... import cached_property  from transformers import ResNetConfig, TimmBackboneConfig, TvpConfig from transformers....

[View in documentation](test_modeling_tvp.py_docs.md)

### `TVPModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TVPModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TVPModelTester`

Occurrences: 2

Context: ...omae.VideoMAEModelTester with VideoMAE->TVP class TVPModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TimmBackboneConfig`

Occurrences: 2

Context: ..._property  from transformers import ResNetConfig, TimmBackboneConfig, TvpConfig from transformers.testing_utils import...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TvpConfig`

Occurrences: 2

Context: ...sformers import ResNetConfig, TimmBackboneConfig, TvpConfig from transformers.testing_utils import require_ti...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TvpForVideoGrounding`

Occurrences: 6

Context: ...):     import torch      from transformers import TvpForVideoGrounding, TvpModel  if is_vision_available():     from PIL...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TvpImageProcessor`

Occurrences: 2

Context: ...om PIL import Image      from transformers import TvpImageProcessor   # Copied from test.models.videomae.test_modelin...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TvpModel`

Occurrences: 7

Context: ...   from transformers import TvpForVideoGrounding, TvpModel  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_tvp.py_docs.md)

### `TvpModelIntegrationTests`

Occurrences: 1

Context: ...turn image   @require_vision @require_torch class TvpModelIntegrationTests(unittest.TestCase):     @cached_property     def ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... with VideoMAE->TVP class TVPModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_tvp.py_docs.md)

### `_validate_backbone_init`

Occurrences: 3

Context: ...   def test_backbone_selection(self):         def _validate_backbone_init():             for model_class in self.all_model_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...xtual and visual inputs, and prompt.     """      all_model_classes = (TvpModel, TvpForVideoGrounding) if is_torch_av...

[View in documentation](test_modeling_tvp.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...         ).to(torch_device)         torch.testing.assert_close(outputs.last_hidden_state[0, :3, :3], expected_sl...

[View in documentation](test_modeling_tvp.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ..., self.input_id_length], self.vocab_size)         attention_mask = random_attention_mask([self.batch_size, self.in...

[View in documentation](test_modeling_tvp.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...ad_token_id=0,         type_vocab_size=2,         attention_probs_dropout_prob=0.1,     ):         self.parent = parent         ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...,         )         return TvpConfig(             backbone_config=resnet_config,             backbone=None,        ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...ig.use_pretrained_backbone = False         config.backbone_kwargs = None          # Load a timm backbone         # ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ...f __init__(         self,         parent,         batch_size=1,         seq_length=2,         alpha=1.0,      ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from transformers import ResNetConfig, TimmBackb...

[View in documentation](test_modeling_tvp.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_tvp.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...cab_size=self.type_vocab_size,         )      def create_and_check_model(self, config, input_ids, pixel_values, attention_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `default_image_processor`

Occurrences: 5

Context: ...(unittest.TestCase):     @cached_property     def default_image_processor(self):         return TvpImageProcessor.from_pret...

[View in documentation](test_modeling_tvp.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...turn_tensors="pt", do_resize=False, do_pad=False, do_center_crop=False         )         input_ids = torch.tensor(...

[View in documentation](test_modeling_tvp.py_docs.md)

### `do_pad`

Occurrences: 2

Context: ...ages=image, return_tensors="pt", do_resize=False, do_pad=False, do_center_crop=False         )         inp...

[View in documentation](test_modeling_tvp.py_docs.md)

### `do_resize`

Occurrences: 2

Context: ...r(             images=image, return_tensors="pt", do_resize=False, do_pad=False, do_center_crop=False        ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `embeddings_size`

Occurrences: 1

Context: ...etConfig(             num_channels=3,             embeddings_size=64,             hidden_sizes=[64, 128],          ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...             outputs = model(**encoding)          expected_shape = torch.Size((1, 796, 128))         assert output...

[View in documentation](test_modeling_tvp.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...last_hidden_state.shape == expected_shape         expected_slice = torch.tensor(             [[-0.4902, -0.4121, -...

[View in documentation](test_modeling_tvp.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_tvp.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...F backbone         backbone_config = ResNetConfig.from_pretrained("facebook/dinov2-small", out_indices=[-2, -1])   ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `functools`

Occurrences: 1

Context: ...r the PyTorch TVP model."""  import unittest from functools import cached_property  from transformers import ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...lf.max_img_size]         )          config = self.get_config()          return (config, input_ids, pixel_value...

[View in documentation](test_modeling_tvp.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...ings=30,         hidden_dropout_prob=0.1,         hidden_act="gelu",         layer_norm_eps=1e-12,         ini...

[View in documentation](test_modeling_tvp.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...     max_grid_row_position_embeddings=30,         hidden_dropout_prob=0.1,         hidden_act="gelu",         layer_nor...

[View in documentation](test_modeling_tvp.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...l_prompt_size=96,         vocab_size=100,         hidden_size=32,         intermediate_size=32,         num_hid...

[View in documentation](test_modeling_tvp.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...ls=3,             embeddings_size=64,             hidden_sizes=[64, 128],             depths=[2, 2],            ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...torch.Size((1, 1212, 128))         assert outputs.hidden_states[-1].shape == expected_shape ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_tvp.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ..., revision="refs/pr/1").to(torch_device)          image_processor = self.default_image_processor         image = pr...

[View in documentation](test_modeling_tvp.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...act="gelu",         layer_norm_eps=1e-12,         initializer_range=0.02,         pad_token_id=0,         type_vocab_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `input_id_length`

Occurrences: 3

Context: ...        self.batch_size = batch_size         self.input_id_length = seq_length         self.seq_length = seq_length...

[View in documentation](test_modeling_tvp.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.input_id_leng...

[View in documentation](test_modeling_tvp.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ...alues, attention_mask = config_and_inputs         inputs_dict = {"input_ids": input_ids, "pixel_values": pixel_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ... of test_modeling_common.py, as TVP does not use, inputs_embeds.     The seq_length in TVP contain textual and vi...

[View in documentation](test_modeling_tvp.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...  vocab_size=100,         hidden_size=32,         intermediate_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_tvp.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 2

Context: ...o_grad():             outputs = model(**encoding, interpolate_pos_encoding=True)          expected_shape = torch.Size((1, 12...

[View in documentation](test_modeling_tvp.py_docs.md)

### `is_hybrid`

Occurrences: 1

Context: ...        # Force load_backbone path         config.is_hybrid = False          # We load through configs, as th...

[View in documentation](test_modeling_tvp.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...sion, torch_device from transformers.utils import is_torch_available, is_vision_available  from ...test_modeling_commo...

[View in documentation](test_modeling_tvp.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...lf.type_vocab_size = type_vocab_size         self.is_training = False         self.num_channels = 3      def pr...

[View in documentation](test_modeling_tvp.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...test_modeling_common import (     ModelT...

[View in documentation](test_modeling_tvp.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...tion_mask)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_tvp.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...pout_prob=0.1,         hidden_act="gelu",         layer_norm_eps=1e-12,         initializer_range=0.02,         pa...

[View in documentation](test_modeling_tvp.py_docs.md)

### `load_backbone`

Occurrences: 1

Context: ...re_config_and_inputs_for_common()         # Force load_backbone path         config.is_hybrid = False          # ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `max_grid_col_position_embeddings`

Occurrences: 5

Context: ...ds=4,         max_position_embeddings=30,         max_grid_col_position_embeddings=30,         max_grid_row_position_embeddings=30, ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `max_grid_row_position_embeddings`

Occurrences: 5

Context: ...     max_grid_col_position_embeddings=30,         max_grid_row_position_embeddings=30,         hidden_dropout_prob=0.1,         hidd...

[View in documentation](test_modeling_tvp.py_docs.md)

### `max_img_size`

Occurrences: 7

Context: ...er_apply="replace",         num_frames=2,         max_img_size=448,         visual_prompt_size=96,         vocab...

[View in documentation](test_modeling_tvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         max_position_embeddings=30,         max_grid_col_position_embeddings=30, ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `model_class`

Occurrences: 2

Context: ...   def _validate_backbone_init():             for model_class in self.all_model_classes:                 model ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `model_tester`

Occurrences: 4

Context: ...ets more usage      def setUp(self):         self.model_tester = TVPModelTester(self)      def test_model(self):...

[View in documentation](test_modeling_tvp.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...    encoding.to(torch_device)          with torch.no_grad():             outputs = model(**encoding)       ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...ate_size=32,         num_hidden_layers=2,         num_attention_heads=4,         max_position_embeddings=30,         ma...

[View in documentation](test_modeling_tvp.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ize         self.is_training = False         self.num_channels = 3      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...         visual_prompter_apply="replace",         num_frames=2,         max_img_size=448,         visual_promp...

[View in documentation](test_modeling_tvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...en_size=32,         intermediate_size=32,         num_hidden_layers=2,         num_attention_heads=4,         max_pos...

[View in documentation](test_modeling_tvp.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...2, 2],             hidden_act="relu",             out_features=["stage2"],             out_indices=[2],         ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ...             out_features=["stage2"],             out_indices=[2],         )         return TvpConfig(         ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ... model(**encoding, interpolate_pos_encoding=True, output_hidden_states=True)          expected_shape = torch.Size((1, 12...

[View in documentation](test_modeling_tvp.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ps=1e-12,         initializer_range=0.02,         pad_token_id=0,         type_vocab_size=2,         attention_p...

[View in documentation](test_modeling_tvp.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...deoGrounding) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": TvpModel, "tem...

[View in documentation](test_modeling_tvp.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...([self.batch_size, self.input_id_length])         pixel_values = floats_tensor(             [self.batch_size, se...

[View in documentation](test_modeling_tvp.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...ng = False         self.num_channels = 3      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_tvp.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_tvp.py_docs.md)

### `prepare_img`

Occurrences: 5

Context: ...l verify our results on an image of cute cats def prepare_img():     image = Image.open("./tests/fixtures/tests...

[View in documentation](test_modeling_tvp.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_tvp.py_docs.md)

### `require_timm`

Occurrences: 2

Context: ... TvpConfig from transformers.testing_utils import require_timm, require_torch, require_vision, torch_device from...

[View in documentation](test_modeling_tvp.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...m transformers.testing_utils import require_timm, require_torch, require_vision, torch_device from transformers.u...

[View in documentation](test_modeling_tvp.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...testing_utils import require_timm, require_torch, require_vision, torch_device from transformers.utils import is_t...

[View in documentation](test_modeling_tvp.py_docs.md)

### `resnet_config`

Occurrences: 2

Context: ...ttention_mask)      def get_config(self):         resnet_config = ResNetConfig(             num_channels=3,      ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...         encoding = image_processor(images=image, return_tensors="pt")         input_ids = torch.tensor([[1, 2]]) ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=1,         seq_length=2,         alpha=1.0,         beta=0.1,         v...

[View in documentation](test_modeling_tvp.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ble this once this model gets more usage      def setUp(self):         self.model_tester = TVPModelTester...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test.models.videomae.test_modeling_videomae.VideoMAEModelTester`

Occurrences: 1

Context: ...sformers import TvpImageProcessor   # Copied from test.models.videomae.test_modeling_videomae.VideoMAEModelTester with VideoMAE->TVP class TVPModelTester:     def ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_backbone_selection`

Occurrences: 1

Context: ...gs(self):         pass      @require_timm     def test_backbone_selection(self):         def _validate_backbone_init():    ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: .../tiny-random-tvp", revision="refs/pr/1")      def test_inference_no_head(self):         model = TvpModel.from_pretrained("...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_inference_with_head`

Occurrences: 1

Context: ...], expected_slice, rtol=1e-4, atol=1e-4)      def test_inference_with_head(self):         model = TvpForVideoGrounding.from_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...(reason="TVP does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="T...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_interpolate_inference_no_head`

Occurrences: 1

Context: ...s, expected_slice, rtol=1e-4, atol=1e-4)      def test_interpolate_inference_no_head(self):         model = TvpModel.from_pretrained("...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_interpolate_inference_with_head`

Occurrences: 1

Context: ...ast_hidden_state.shape == expected_shape      def test_interpolate_inference_with_head(self):         model = TvpForVideoGrounding.from_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...self.model_tester = TVPModelTester(self)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...l does not have input/output embeddings")     def test_model_get_set_embeddings(self):         pass      @require_timm     def te...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ... is_torch_available, is_vision_available  from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_modeling_videomae`

Occurrences: 1

Context: ...ageProcessor   # Copied from test.models.videomae.test_modeling_videomae.VideoMAEModelTester with VideoMAE->TVP class TVPM...

[View in documentation](test_modeling_tvp.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_tvp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..., TimmBackboneConfig, TvpConfig from transformers.testing_utils import require_timm, require_torch, require_visio...

[View in documentation](test_modeling_tvp.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...e_img():     image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")     return image   @requi...

[View in documentation](test_modeling_tvp.py_docs.md)

### `torch`

Occurrences: 21

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import TvpForVideoGroundin...

[View in documentation](test_modeling_tvp.py_docs.md)

### `torch_device`

Occurrences: 13

Context: ...port require_timm, require_torch, require_vision, torch_device from transformers.utils import is_torch_available...

[View in documentation](test_modeling_tvp.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ttest from functools import cached_property  from transformers import ResNetConfig, TimmBackboneConfig, TvpConfi...

[View in documentation](test_modeling_tvp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... ResNetConfig, TimmBackboneConfig, TvpConfig from transformers.testing_utils import require_timm, require_torch, require_visio...

[View in documentation](test_modeling_tvp.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... require_torch, require_vision, torch_device from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_tvp.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...lizer_range=0.02,         pad_token_id=0,         type_vocab_size=2,         attention_probs_dropout_prob=0.1,     ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...sting suite for the PyTorch TVP model."""  import unittest from functools import cached_property  from trans...

[View in documentation](test_modeling_tvp.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...nfig.backbone_config is always set         config.use_pretrained_backbone = False         config.backbone_kwargs = None    ...

[View in documentation](test_modeling_tvp.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...":                     self.assertEqual(len(model.vision_model.backbone.out_indices), 2)                 elif mo...

[View in documentation](test_modeling_tvp.py_docs.md)

### `visual_prompt_size`

Occurrences: 5

Context: ...  num_frames=2,         max_img_size=448,         visual_prompt_size=96,         vocab_size=100,         hidden_size=3...

[View in documentation](test_modeling_tvp.py_docs.md)

### `visual_prompter_apply`

Occurrences: 5

Context: ...         visual_prompter_type="framepad",         visual_prompter_apply="replace",         num_frames=2,         max_img_...

[View in documentation](test_modeling_tvp.py_docs.md)

### `visual_prompter_type`

Occurrences: 5

Context: ...h=2,         alpha=1.0,         beta=0.1,         visual_prompter_type="framepad",         visual_prompter_apply="replac...

[View in documentation](test_modeling_tvp.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ..._size=448,         visual_prompt_size=96,         vocab_size=100,         hidden_size=32,         intermediate...

[View in documentation](test_modeling_tvp.py_docs.md)

