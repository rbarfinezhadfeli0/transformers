# Keywords: test_modeling_instructblipvideo.py

**File**: `tests/models/instructblipvideo/test_modeling_instructblipvideo.py`
**Keywords extracted**: 182

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...rom transformers import (     CONFIG_MAPPING,     BitsAndBytesConfig,     InstructBlipVideoConfig,     InstructBlipVid...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     ModelTe...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...h_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideo`

Occurrences: 4

Context: ...der the License. """Testing suite for the PyTorch InstructBlipVideo model."""  import inspect import tempfile import ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoConfig`

Occurrences: 6

Context: ...(     CONFIG_MAPPING,     BitsAndBytesConfig,     InstructBlipVideoConfig,     InstructBlipVideoProcessor,     InstructBlip...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGeneration`

Occurrences: 6

Context: ...import nn      from transformers import (         InstructBlipVideoForConditionalGeneration,         InstructBlipVideoModel,         Instruct...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGenerationDecoderOnlyModelTester`

Occurrences: 2

Context: ...er uses a decoder-only language model (OPT) class InstructBlipVideoForConditionalGenerationDecoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGenerationDecoderOnlyTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class InstructBlipVideoForConditionalGenerationDecoderOnlyTest(     ModelTesterMixin, GenerationTesterMixin, uni...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoModel`

Occurrences: 3

Context: ...nstructBlipVideoForConditionalGeneration,         InstructBlipVideoModel,         InstructBlipVideoVisionModel,     )   cl...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoModelIntegrationTest`

Occurrences: 1

Context: ...uire_bitsandbytes @require_accelerate @slow class InstructBlipVideoModelIntegrationTest(unittest.TestCase):     def test_inference_vicuna...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessor`

Occurrences: 2

Context: ...sAndBytesConfig,     InstructBlipVideoConfig,     InstructBlipVideoProcessor,     InstructBlipVideoQFormerConfig,     Instruct...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoQFormerModelTester`

Occurrences: 2

Context: ...name)         self.assertIsNotNone(model)   class InstructBlipVideoQFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoTextModelDecoderOnlyTester`

Occurrences: 2

Context: ...nd in tests/models/opt/test_modeling_opt.py class InstructBlipVideoTextModelDecoderOnlyTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionConfig`

Occurrences: 4

Context: ...rocessor,     InstructBlipVideoQFormerConfig,     InstructBlipVideoVisionConfig, ) from transformers.testing_utils import (     r...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionModel`

Occurrences: 6

Context: ...neration,         InstructBlipVideoModel,         InstructBlipVideoVisionModel,     )   class InstructBlipVideoVisionModelTester...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class InstructBlipVideoVisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionModelTester`

Occurrences: 3

Context: ...      InstructBlipVideoVisionModel,     )   class InstructBlipVideoVisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...gTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch InstructBlipVideo model."""  import inspect impor...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...ipVideoVisionConfig from it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretra...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...ipVideoVisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...                 ):                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...class InstructBlipVideoVisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `_check_generate_outputs`

Occurrences: 2

Context: ...thus it cannot operate in no cache format     def _check_generate_outputs(self, output, config, use_cache=False, num_return...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...oModel) if is_torch_available() else ()     )     additional_model_inputs = ["qformer_input_ids", "input_ids"]      test_re...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (InstructBlipVideoVisionModel,) if is_torch_ava...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `arg_names`

Occurrences: 6

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `attention_dropout`

Occurrences: 11

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         sco...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `attention_mask`

Occurrences: 13

Context: ...ncoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=100,        ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...new_tokens=30)         generated_text = processor.batch_decode(outputs, skip_special_tokens=True)[0].strip()    ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         frames=4,     ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.frames = self.vision_model_test...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `bos_token_id`

Occurrences: 10

Context: ...ings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `class_name`

Occurrences: 2

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `common_properties`

Occurrences: 6

Context: ... InstructBlipVideoVisionModelTester(self)         common_properties = ["num_query_tokens", "video_token_index"]      ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...f.config_tester = ConfigTester(             self, config_class=InstructBlipVideoConfig, has_text_modality=False,...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `config_tester`

Occurrences: 4

Context: ..._query_tokens", "video_token_index"]         self.config_tester = ConfigTester(             self, config_class=In...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `create_and_check_for_conditional_generation`

Occurrences: 2

Context: ..._index=self.video_token_index,         )      def create_and_check_for_conditional_generation(         self, config, input_ids, attention_mask,...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Inst...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...  pad_token_id=1,         bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=100,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `expected_arg_names`

Occurrences: 4

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `expected_seq_length`

Occurrences: 2

Context: ...sk=qformer_attention_mask,             )          expected_seq_length = (             self.num_query_tokens * self.visi...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...odeling_common import (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, )   i...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...-7b"         model = InstructBlipVideoVisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...del.generate(**inputs, max_new_tokens=30)         generated_text = processor.batch_decode(outputs, skip_special_to...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `get_config`

Occurrences: 11

Context: ... self.image_size]         )         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...rwrite this test.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `has_text_modality`

Occurrences: 2

Context: ...      self, config_class=InstructBlipVideoConfig, has_text_modality=False, common_properties=common_properties       ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download  from transformers import (     CONFIG_MAPPING,  ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ...rt (     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, )   if is_torch_avail...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         frames=4,         patch_size=2,      ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ...s InstructBlipVideo's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `inputs_dict`

Occurrences: 6

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...lipVideo's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...r the PyTorch InstructBlipVideo model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...embed_proj_dim = word_embed_proj_dim         self.is_encoder_decoder = False      def prepare_config_and_inputs(self):...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...   torch_device, ) from transformers.utils import is_torch_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `is_training`

Occurrences: 12

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...re present)                 self.assertTrue(model.language_model.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size * self.frames, num_patche...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...ration         outputs = model.generate(**inputs, max_new_tokens=30)         generated_text = processor.batch_deco...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `model_class`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `model_eager`

Occurrences: 8

Context: ..._attn_implementation == "eager")                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/instructblip-vicuna-7b"         mod...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `model_sdpa`

Occurrences: 3

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `model_tester`

Occurrences: 11

Context: ...ddings = False      def setUp(self):         self.model_tester = InstructBlipVideoVisionModelTester(self)       ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ... config, use_cache=False, num_return_sequences=1, num_beams=1):         use_cache = True  # force this to be ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...,         frames=4,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_hidden_layers`

Occurrences: 15

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...    bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_s...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_query_tokens`

Occurrences: 10

Context: ...onModelTester(self)         common_properties = ["num_query_tokens", "video_token_index"]         self.config_tester...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...te_outputs(self, output, config, use_cache=False, num_return_sequences=1, num_beams=1):         use_cache = True  # forc...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...s], dim=-1)         vision_attention_mask = torch.ones_like(vision_tokens)         attention_mask = torch.cat...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...n_embeddings=100,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         embed_dim=16, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...         image_size=30,         frames=4,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor(             [self.batch_size * s...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size * self.frames, self.hidde...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 11

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor(     ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...h_size * self.frames, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_video():     video_file = hf_hub_download(         repo...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `projection_dim`

Occurrences: 10

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `qformer_attention_mask`

Occurrences: 10

Context: ...k([self.batch_size, self.seq_length])             qformer_attention_mask = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `qformer_config`

Occurrences: 4

Context: ...elf.vision_model_tester.get_config(),             qformer_config=self.qformer_model_tester.get_config(),          ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `qformer_input_ids`

Occurrences: 11

Context: ..._size, self.seq_length], self.vocab_size)         qformer_input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `qformer_kwargs`

Occurrences: 4

Context: ...      parent,         vision_kwargs=None,         qformer_kwargs=None,         text_kwargs=None,         is_traini...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `qformer_model_tester`

Occurrences: 3

Context: ...ModelTester(parent, **vision_kwargs)         self.qformer_model_tester = InstructBlipVideoQFormerModelTester(parent, **q...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ... "Salesforce/instructblip-vicuna-7b",             quantization_config=BitsAndBytesConfig(load_in_8bit=True),         ) ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ideo():     video_file = hf_hub_download(         repo_id="raushan-testing-hf/videos-test", filename="video...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...sting-hf/videos-test", filename="video_demo.npy", repo_type="dataset"     )     video = np.load(video_file)[:...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `require_accelerate`

Occurrences: 2

Context: ...g, ) from transformers.testing_utils import (     require_accelerate,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...esting_utils import (     require_accelerate,     require_bitsandbytes,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...require_accelerate,     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = processor(images=clip, text=prompt, return_tensors="pt").to(torch_device, torch.float16)          # ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `run_common_tests`

Occurrences: 2

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="InstructBlipVideo's...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)             vision_config = Instruc...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...ention implementation through torch.nn.functional.scaled_dot_product_attention yet."     )     def test_eager_matches_sdpa_gener...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `seq_length`

Occurrences: 19

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = InstructBlipVi...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ... generated_text = processor.batch_decode(outputs, skip_special_tokens=True)[0].strip()         self.assertEqual(       ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ...nstructBlipVideo model."""  import inspect import tempfile import unittest  import numpy as np from huggingf...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...nput_ids"]      test_resize_embeddings = True     test_attention_outputs = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_config`

Occurrences: 2

Context: ...n_properties=common_properties         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ....scaled_dot_product_attention yet."     )     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_for_conditional_generation`

Occurrences: 1

Context: ...n_properties=common_properties         )      def test_for_conditional_generation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_forward_signature`

Occurrences: 2

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_inference_vicuna_7b`

Occurrences: 1

Context: ...oModelIntegrationTest(unittest.TestCase):     def test_inference_vicuna_7b(self):         processor = InstructBlipVideoProce...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...sion encoder does not use inputs_embeds")     def test_inputs_embeds(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_load_vision_qformer_text_config`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_load_vision_qformer_text_config(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_model_common_attributes`

Occurrences: 2

Context: ...l_get_set_embeddings(self):         pass      def test_model_common_attributes(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 2

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/instructb...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 1

Context: ...ision encoder is an nn.Embeddings layer")     def test_model_get_set_embeddings(self):         pass      def test_model_common_at...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     ModelTesterMixin,     floats_tensor,...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_modeling_opt`

Occurrences: 1

Context: ...sed on `OPTModelTester` found in tests/models/opt/test_modeling_opt.py class InstructBlipVideoTextModelDecoderOnlyTes...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_resize_embeddings`

Occurrences: 2

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 1

Context: ...sequences, num_beams=num_beams         )      def test_sdpa_can_dispatch_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_tied_weights_keys`

Occurrences: 1

Context: ...ts are tested in individual model tests")     def test_tied_weights_keys(self):         pass      @unittest.skip(reason="R...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...oesn't support standalone training"     )     def test_training(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...oesn't support standalone training"     )     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 1

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...ils import is_torch_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nstructBlipVideoVisionConfig, ) from transformers.testing_utils import (     require_accelerate,     require_bits...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...lf.qformer_model_tester.get_config(),             text_config=self.text_model_tester.get_config(),             ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...kwargs=None,         qformer_kwargs=None,         text_kwargs=None,         is_training=True,         num_query...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `text_model_tester`

Occurrences: 8

Context: ...odelTester(parent, **qformer_kwargs)         self.text_model_tester = InstructBlipVideoTextModelDecoderOnlyTester(par...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `tmp_dir_name`

Occurrences: 6

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...        self.assertDictEqual(config.vision_config.to_dict(), vision_config.to_dict())          # Save Instr...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ion_mask, )   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     CONFIG_MAPPING,     BitsAndBytesConf...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Config,     InstructBlipVideoVisionConfig, ) from transformers.testing_utils import (     require_accelerate,     require_bits...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available  from ...generation.tes...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `unittest`

Occurrences: 16

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...def _check_generate_outputs(self, output, config, use_cache=False, num_return_sequences=1, num_beams=1):     ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `use_labels`

Occurrences: 6

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `video_demo`

Occurrences: 1

Context: ...po_id="raushan-testing-hf/videos-test", filename="video_demo.npy", repo_type="dataset"     )     video = np.lo...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `video_file`

Occurrences: 2

Context: ...on an image of cute cats def prepare_video():     video_file = hf_hub_download(         repo_id="raushan-testi...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `video_token_index`

Occurrences: 9

Context: ...        common_properties = ["num_query_tokens", "video_token_index"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_attention_mask`

Occurrences: 2

Context: ...h.cat([vision_tokens, input_ids], dim=-1)         vision_attention_mask = torch.ones_like(vision_tokens)         attentio...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...      return InstructBlipVideoConfig(             vision_config=self.vision_model_tester.get_config(),           ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...f __init__(         self,         parent,         vision_kwargs=None,         qformer_kwargs=None,         text_k...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ... == "sdpa")                 self.assertTrue(model.vision_model.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_model_tester`

Occurrences: 6

Context: ...s = {}          self.parent = parent         self.vision_model_tester = InstructBlipVideoVisionModelTester(parent, **vi...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...values.reshape(-1, self.frames, c, h, w)          vision_tokens = (             torch.ones(                 (inpu...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `vocab_size`

Occurrences: 15

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

### `word_embed_proj_dim`

Occurrences: 5

Context: ...      embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):   ...

[View in documentation](test_modeling_instructblipvideo.py_docs.md)

