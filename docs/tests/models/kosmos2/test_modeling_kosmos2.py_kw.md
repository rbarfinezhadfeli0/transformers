# Keywords: test_modeling_kosmos2.py

**File**: `tests/models/kosmos2/test_modeling_kosmos2.py`
**Keywords extracted**: 214

---

## Keyword Index

### `AutoModelForImageTextToText`

Occurrences: 3

Context: ...ed import parameterized  from transformers import AutoModelForImageTextToText, AutoProcessor, Kosmos2Config from transformers.m...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `AutoProcessor`

Occurrences: 5

Context: ... transformers import AutoModelForImageTextToText, AutoProcessor, Kosmos2Config from transformers.models.kosmos2.c...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ..._outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...vailable, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_config...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Image`

Occurrences: 7

Context: ...l   if is_vision_available():     from PIL import Image   class Kosmos2VisionModelTester:     def __init_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ImageTextToTextPipelineTests`

Occurrences: 1

Context: ...Tests"             or pipeline_test_case_name == "ImageTextToTextPipelineTests"         )      def _prepare_for_class(self, inpu...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ImageToTextPipelineTests`

Occurrences: 1

Context: ... return (             pipeline_test_case_name == "ImageToTextPipelineTests"             or pipeline_test_case_name == "Image...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2ForConditionalGeneration`

Occurrences: 5

Context: ...):     import torch      from transformers import Kosmos2ForConditionalGeneration, Kosmos2Model   if is_vision_available():     fro...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2ModelIntegrationTest`

Occurrences: 1

Context: ...n im   @require_vision @require_torch @slow class Kosmos2ModelIntegrationTest(unittest.TestCase):     def run_example(self, pro...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Kosmos2ModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2ModelTester`

Occurrences: 2

Context: ..._mask}         return config, inputs_dict   class Kosmos2ModelTester:     def __init__(self, parent, text_kwargs=None,...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2TextConfig`

Occurrences: 2

Context: ...rmers.models.kosmos2.configuration_kosmos2 import Kosmos2TextConfig, Kosmos2VisionConfig from transformers.testing_ut...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2TextModelTester`

Occurrences: 2

Context: ...alues}         return config, inputs_dict   class Kosmos2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `Kosmos2VisionModelTester`

Occurrences: 2

Context: ...on_available():     from PIL import Image   class Kosmos2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `OrderedDict`

Occurrences: 1

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch KOSMOS-2 model."""  import copy import inspect im...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...l = model_class(config)             with tempfile.TemporaryDirectory() as d:                 model.save_pretrained(d) ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Kosmos2Model, Kosmos2F...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...return value error         with self.assertRaises(ValueError, msg="doesn't match model"):             with tor...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...t Image   class Kosmos2VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `_prepare_for_class`

Occurrences: 2

Context: ..."ImageTextToTextPipelineTests"         )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `_prepare_image_embeds_position_mask`

Occurrences: 3

Context: ...input_ids = inputs_dict["input_ids"]          def _prepare_image_embeds_position_mask(input_ids, pad_size):             image_embeds_po...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `additional_model_inputs`

Occurrences: 1

Context: ...alGeneration) if is_torch_available() else ()     additional_model_inputs = ["input_ids", "image_embeds_position_mask"]    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `all_entities`

Occurrences: 4

Context: ... [x[0] for x in final_text_with_entities]         all_entities = [x[1] for x in final_text_with_entities]       ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `all_final_text`

Occurrences: 4

Context: ...* len(prompt), model, processor         )         all_final_text = [x[0] for x in final_text_with_entities]       ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...eration` function         for model_class in self.all_generative_model_classes:             config, inputs_dict = self.prepare_c...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (Kosmos2Model, Kosmos2ForConditionalGeneration)...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `arg_names`

Occurrences: 3

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `assert_allclose`

Occurrences: 4

Context: ...M or IS_XPU_SYSTEM) else 1e-5          np.testing.assert_allclose(             torch.concat(scores[1:4])[:3, :3].to...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...from reloaded")                     torch.testing.assert_close(                         v, reloaded_state[k], ms...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `attention_dropout`

Occurrences: 10

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         sco...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...       layers=self.num_hidden_layers,             attention_heads=self.num_attention_heads,             ffn_dim=sel...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `attention_mask`

Occurrences: 10

Context: ...s         inputs_dict = {"input_ids": input_ids, "attention_mask": input_mask}         return config, inputs_dict ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...puts.sequences         generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=32,         patch_size=4, ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `batching_equivalence`

Occurrences: 1

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.seq_length = self.text_model_te...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `cleanup_and_extract`

Occurrences: 2

Context: ...ids, skip_special_tokens=True)         # Specify `cleanup_and_extract=False` in order to see the raw model generation. ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `common`

Occurrences: 1

Context: ...fos["missing_keys"], set())      # overwrite from common in order to use `self.model_tester.text_model_tes...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `common_properties`

Occurrences: 1

Context: ...fig_class=Kosmos2Config, has_text_modality=False, common_properties=["latent_query_num"]         )      def test_conf...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `config_and_inputs`

Occurrences: 8

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...el_tester = Kosmos2ModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Ko...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...ery_num=self.latent_query_num,         )      def create_and_check_model(self, config, input_ids, attention_mask, image_em...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...smos-2-patch14-224", size={"shortest_edge": 180}, crop_size={"height": 180, "width": 180}         )          ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...         "num_beams": num_beams,                 "do_sample": False,                 "max_new_tokens": 5,    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             embed_dim=self.hidden_size,             layers=self.num_hid...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `embeds`

Occurrences: 2

Context: ...s with ids prepares position ids differently from embeds         # If the model get ids, all pad tokens ar...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `enable_kernels`

Occurrences: 1

Context: ...ding_side, use_attention_mask, output_attentions, enable_kernels     ):         pass      @unittest.skip("KOSMOS-2...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `expected_arg_names`

Occurrences: 2

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...              self.model_tester,                 "expected_num_hidden_layers",                 self.model_tester.text_model_te...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...idden_states = outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester,    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...coding=True)          # verify the logits         expected_shape = torch.Size((1, 145, 1024))          self.assert...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...last_hidden_state.shape, expected_shape)          expected_slice = torch.tensor(             [[0.9148, -1.4148, 3....

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return ( ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `final_text`

Occurrences: 4

Context: ...       processed_text = processed_text[0]         final_text, entities = final_text_with_entities[0]          ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `final_text_with_entities`

Occurrences: 12

Context: ...s cleanup and the entities are extracted.         final_text_with_entities = [processor.post_process_generation(x) for x in ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `from_pretrained`

Occurrences: 9

Context: ...              model_reloaded, infos = model_class.from_pretrained(d, output_loading_info=True)                 # Ch...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `generated_ids`

Occurrences: 9

Context: ...       scores = generation_outputs.scores         generated_ids = generation_outputs.sequences         generated_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `generated_text`

Occurrences: 8

Context: ...erated_ids = generation_outputs.sequences         generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `generation_kwargs`

Occurrences: 4

Context: ...g.get_text_config().pad_token_id] = 0             generation_kwargs = {                 "return_dict_in_generate": Tr...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `generation_outputs`

Occurrences: 3

Context: ...ors="pt", padding=True).to(torch_device)          generation_outputs = model.generate(             pixel_values=inputs...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `get_config`

Occurrences: 8

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ld be the same.             inputs_embeds = model.get_input_embeddings()(input_ids)             outputs_from_embeds = mo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...t_ids")             input_ids[input_ids == config.get_text_config().pad_token_id] = 0             generation_kwargs...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `has_similar_generate_outputs`

Occurrences: 3

Context: ...neration.test_utils import GenerationTesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `has_text_modality`

Occurrences: 1

Context: ...er(             self, config_class=Kosmos2Config, has_text_modality=False, common_properties=["latent_query_num"]    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.hidden_states              expected_num...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.image_embeds.shape,             (self.text_model_tester.batch_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `image_embeds_position_mask`

Occurrences: 19

Context: ...ter.prepare_config_and_inputs()          # build `image_embeds_position_mask`         image_embeds_position_mask = torch.zeros...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...f,         parent,         batch_size=12,         image_size=32,         patch_size=4,         num_channels=3,...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `input`

Occurrences: 2

Context: ...hape[1] + 5))              # Same thing, but from input embeddings (`input_ids` is passed so the prompt i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `inputs_dict`

Occurrences: 25

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `inputs_embeds`

Occurrences: 8

Context: ...ams):         """Tests that we can generate from `inputs_embeds` instead of `input_ids` in LLMs, VLMs, etc"""    ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...he PyTorch KOSMOS-2 model."""  import copy import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `intermediate_size`

Occurrences: 9

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...pos_encoding(self):         # ViT models have an `interpolate_pos_encoding` argument in their forward method,         # allo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `interpolate_pos_encodiung`

Occurrences: 1

Context: ... return_tensors="pt").to(torch_device)          # interpolate_pos_encodiung false should return value error         with self...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...nfig_and_inputs_for_generate()             config.is_decoder = True              # Skip models without explici...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...not compatible with num_image_tokens=64).     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ch_device, ) from transformers.utils import (     is_torch_available,     is_vision_available, )  from ...generation.t...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `is_training`

Occurrences: 9

Context: ...    patch_size=4,         num_channels=3,         is_training=True,         hidden_size=32,         num_hidden_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ormers.utils import (     is_torch_available,     is_vision_available, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape,             (self.text_model_tester.batch_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `latent_query_num`

Occurrences: 10

Context: ...lf, parent, text_kwargs=None, vision_kwargs=None, latent_query_num=3, is_training=True):         if text_kwargs is N...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...             "do_sample": False,                 "max_new_tokens": 5,                 "min_new_tokens": 5,  # gene...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         scope=None,     ):         self.pare...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ...            "max_new_tokens": 5,                 "min_new_tokens": 5,  # generate exactly 5 tokens                ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...g weights                 self.assertEqual(infos["missing_keys"], set())      # overwrite from common in order t...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `model_class`

Occurrences: 16

Context: ... )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "microsoft/kosmos-2-patch14-224"         model ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `model_reloaded`

Occurrences: 2

Context: ...        model.save_pretrained(d)                  model_reloaded, infos = model_class.from_pretrained(d, output_lo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `model_tester`

Occurrences: 14

Context: ...labels"] = torch.zeros(                     (self.model_tester.text_model_tester.batch_size, self.model_tester.t...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `new_image`

Occurrences: 4

Context: ...ts.get(url, stream=True).raw)         image.save("new_image.jpg")         image = Image.open("new_image.jpg")...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...onfig).to(torch_device).eval()         with torch.no_grad():             result = model(pixel_values, input...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...    def test_generate_from_inputs_embeds(self, _, num_beams):         """Tests that we can generate from `inp...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=32,         patch_size=4,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_hidden_layers`

Occurrences: 11

Context: ...is_training=True,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...-to-text` (latent_query_num=3 not compatible with num_image_tokens=64).     def is_pipeline_test_to_skip(         se...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `numpy`

Occurrences: 7

Context: ...t inspect import tempfile import unittest  import numpy as np import pytest import requests from paramete...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...f, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):         pass      @unittes...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ... self.all_model_classes:             inputs_dict["output_hidden_states"] = True             check_hidden_states_output(i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `output_loading_info`

Occurrences: 1

Context: ..._reloaded, infos = model_class.from_pretrained(d, output_loading_info=True)                 # Checking the state dicts ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `output_scores`

Occurrences: 2

Context: ..."return_dict_in_generate": True,                 "output_scores": True,                 "num_beams": num_beams,  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `outputs_from_embeds`

Occurrences: 5

Context: ...del.get_input_embeddings()(input_ids)             outputs_from_embeds = model.generate(                 input_ids=input...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `outputs_from_embeds_wo_ids`

Occurrences: 2

Context: ...tokens will             # be the same             outputs_from_embeds_wo_ids = model.generate(                 inputs_embeds=i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `outputs_from_ids`

Occurrences: 3

Context: ...     "use_cache": True,             }             outputs_from_ids = model.generate(input_ids=input_ids, **generatio...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...ef _prepare_image_embeds_position_mask(input_ids, pad_size):             image_embeds_position_mask = torch....

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...  input_ids[input_ids == config.get_text_config().pad_token_id] = 0             generation_kwargs = {           ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `padded_custom_inputs`

Occurrences: 3

Context: ...image_embeds_position_mask(input_ids, 0)}         padded_custom_inputs = {"image_embeds_position_mask": _prepare_image_e...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...atches_sdpa_inference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_ke...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...rt numpy as np import pytest import requests from parameterized import parameterized  from transformers import Au...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...    batch_size=12,         image_size=32,         patch_size=4,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...= ["input_ids", "image_embeds_position_mask"]     pipeline_model_mapping = (         {             "feature-extraction": K...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 3

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `position`

Occurrences: 3

Context: ...OTE: overwritten because Kosmos with ids prepares position ids differently from embeds         # If the mode...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `post_process_generation`

Occurrences: 2

Context: ...l generation.         processed_text = [processor.post_process_generation(x, cleanup_and_extract=False) for x in generated_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 9

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 6

Context: ..._range=self.initializer_range,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 3

Context: ... padded accordingly         _, inputs_dict = self.prepare_config_and_inputs_for_generate()         input_ids = inputs_dict["input_ids"]   ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `prepare_img`

Occurrences: 1

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "https://huggingface.co/hf-internal-...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...      # if fails, you should probably update the `prepare_inputs_for_generation` function         for model_class in self.all_gen...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `processed_text`

Occurrences: 14

Context: ...in order to see the raw model generation.         processed_text = [processor.post_process_generation(x, cleanup_a...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return (             pipeline_tes...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...mpfile import unittest  import numpy as np import pytest import requests from parameterized import paramet...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `reloaded`

Occurrences: 1

Context: ...rtIn(k, reloaded_state, f"Key {k} is missing from reloaded")                     torch.testing.assert_close(...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `reloaded_state`

Occurrences: 3

Context: ...cking the state dicts are correct                 reloaded_state = model_reloaded.state_dict()                 for...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `requests`

Occurrences: 4

Context: ...unittest  import numpy as np import pytest import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...port (     IS_ROCM_SYSTEM,     IS_XPU_SYSTEM,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...SYSTEM,     IS_XPU_SYSTEM,     require_torch,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...           generation_kwargs = {                 "return_dict_in_generate": True,                 "output_scores": True,   ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = processor(text=prompt, images=image, return_tensors="pt", padding=True).to(torch_device)          gen...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `run_example`

Occurrences: 5

Context: ...2ModelIntegrationTest(unittest.TestCase):     def run_example(self, prompt, image, model, processor):         i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ....TemporaryDirectory() as d:                 model.save_pretrained(d)                  model_reloaded, infos = model...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...           )          return inputs_dict      def setUp(self):         self.model_tester = Kosmos2ModelTe...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...         "microsoft/kosmos-2-patch14-224", size={"shortest_edge": 180}, crop_size={"height": 180, "width": 180}  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         # Specify `cleanup_and_extract=Fals...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...t                 reloaded_state = model_reloaded.state_dict()                 for k, v in model.state_dict()....

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...OS-2 model."""  import copy import inspect import tempfile import unittest  import numpy as np import pytest...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ... {}     )      test_resize_embeddings = False     test_attention_outputs = False     _is_composite = True      # TODO: `im...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...roperties=["latent_query_num"]         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...TesterMixin, has_similar_generate_outputs from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ....skip("KOSMOS-2 doesn't support padding")     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ....skip("KOSMOS-2 doesn't support padding")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("KOSMOS-2...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ....skip("KOSMOS-2 doesn't support padding")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("KOSMOS-2...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs`

Occurrences: 1

Context: ....skip("KOSMOS-2 doesn't support padding")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids_and_fa_kwargs(self):         pass      @unittest.skip("KOSMOS-2...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_forward_signature`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_forward_signature(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_generate_from_inputs_embeds`

Occurrences: 1

Context: ...pand([("greedy", 1), ("beam search", 2)])     def test_generate_from_inputs_embeds(self, _, num_beams):         """Tests that we can...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...ster.text_model_tester.num_hidden_layers`     def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ...ities[0], EXPECTED_ENTITIES_0)      @slow     def test_inference_interpolate_pos_encoding(self):         # ViT models have an `interpolate_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...:         pass      @pytest.mark.generate     def test_left_padding_compatibility(self):         # Overwrite -- kosmos2 needs to pr...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_load_save_without_tied_weights(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...padded_custom_inputs         )      @slow     def test_model_from_pretrained(self):         model_name = "microsoft/kosmos-2-p...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      test_resize_embeddings = False     test_attention_outputs = False     _i...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ....skip("KOSMOS-2 doesn't support padding")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_snowman_image_captioning`

Occurrences: 1

Context: ...processed_text, final_text_with_entities      def test_snowman_image_captioning(self):         url = "https://huggingface.co/micr...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_snowman_image_captioning_batch`

Occurrences: 1

Context: ...tEqual(entities, EXPECTED_ENTITIES_LONG)      def test_snowman_image_captioning_batch(self):         url = "https://huggingface.co/micr...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...e,     is_vision_available, )  from ...generation.test_utils import GenerationTesterMixin, has_similar_generat...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...TextConfig, Kosmos2VisionConfig from transformers.testing_utils import (     IS_ROCM_SYSTEM,     IS_XPU_SYSTEM,  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...  )          image = Image.open("./tests/fixtures/tests_samples/COCO/000000039769.png")         inputs = processo...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...     def prepare_config_and_inputs(self):         text_config, input_ids, attention_mask = self.text_model_test...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...osmos2ModelTester:     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, latent_query_num=3, is_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `text_model_tester`

Occurrences: 16

Context: ...s = {}          self.parent = parent         self.text_model_tester = Kosmos2TextModelTester(parent, **text_kwargs)  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...nd_inputs_for_common()         config.text_config.tie_word_embeddings = False         for model_class in self.all_model...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...(             self.text_model_tester.get_config().to_dict(),             self.vision_model_tester.get_confi...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `torch`

Occurrences: 17

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import Kosmos2ForCondition...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ... require_torch,     require_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...sts from parameterized import parameterized  from transformers import AutoModelForImageTextToText, AutoProcessor...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `transformers.models.kosmos2.configuration_kosmos2`

Occurrences: 1

Context: ...mageTextToText, AutoProcessor, Kosmos2Config from transformers.models.kosmos2.configuration_kosmos2 import Kosmos2TextConfig, Kosmos2VisionConfig fro...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport Kosmos2TextConfig, Kosmos2VisionConfig from transformers.testing_utils import (     IS_ROCM_SYSTEM,     IS_XPU_SYSTEM,  ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import (     is_torch_available,     is_vision_av...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...import copy import inspect import tempfile import unittest  import numpy as np import pytest import requests...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... test to be valid -- we need to pass both         unpadded_custom_inputs = {"image_embeds_position_mask": _prepare_image_e...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `use_attention_mask`

Occurrences: 1

Context: ...ference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):        ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ... 5,  # generate exactly 5 tokens                 "use_cache": True,             }             outputs_from_id...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ..._model_tester.prepare_config_and_inputs()         vision_config, pixel_values = self.vision_model_tester.prepare_...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `vision_kwargs`

Occurrences: 4

Context: ...     def __init__(self, parent, text_kwargs=None, vision_kwargs=None, latent_query_num=3, is_training=True):     ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `vision_model_output`

Occurrences: 2

Context: ...(1, 145, 1024))          self.assertEqual(outputs.vision_model_output.last_hidden_state.shape, expected_shape)         ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `vision_model_tester`

Occurrences: 3

Context: ...xtModelTester(parent, **text_kwargs)         self.vision_model_tester = Kosmos2VisionModelTester(parent, **vision_kwarg...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_kosmos2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..._mask`         image_embeds_position_mask = torch.zeros_like(input_ids)         image_embeds_position_mask[:, ...

[View in documentation](test_modeling_kosmos2.py_docs.md)

