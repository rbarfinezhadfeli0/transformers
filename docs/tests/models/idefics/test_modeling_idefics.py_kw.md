# Keywords: test_modeling_idefics.py

**File**: `tests/models/idefics/test_modeling_idefics.py`
**Keywords extracted**: 233

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import BitsAndBytesConfig, IdeficsConfig, is_torch_available, is_vision_ava...

[View in documentation](test_modeling_idefics.py_docs.md)

### `ConfigTester`

Occurrences: 3

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_idefics.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...h_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_idefics.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsConfig`

Occurrences: 4

Context: ...zed  from transformers import BitsAndBytesConfig, IdeficsConfig, is_torch_available, is_vision_available from tra...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsForVisionText2Text`

Occurrences: 10

Context: ...):     import torch      from transformers import IdeficsForVisionText2Text, IdeficsModel, IdeficsProcessor     from transfor...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsForVisionText2TextTest`

Occurrences: 2

Context: ...lass, return_labels=return_labels)         # XXX: IdeficsForVisionText2TextTest has no MODEL_FOR group yet, but it should be the ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsModel`

Occurrences: 13

Context: ...om transformers import IdeficsForVisionText2Text, IdeficsModel, IdeficsProcessor     from transformers.models.id...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsModelIntegrationTest`

Occurrences: 1

Context: ...      pass   @require_torch @require_vision class IdeficsModelIntegrationTest(TestCasePlus):     @cached_property     def defau...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsModelTest`

Occurrences: 2

Context: ...ge_size, self.image_size])   @require_torch class IdeficsModelTest(ModelTesterMixin, PipelineTesterMixin, Generation...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsModelTester`

Occurrences: 3

Context: ...on_available():     from PIL import Image   class IdeficsModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsPerceiverConfig`

Occurrences: 2

Context: ...rmers.models.idefics.configuration_idefics import IdeficsPerceiverConfig, IdeficsVisionConfig  if is_vision_available():  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsProcessor`

Occurrences: 2

Context: ...s import IdeficsForVisionText2Text, IdeficsModel, IdeficsProcessor     from transformers.models.idefics.configuratio...

[View in documentation](test_modeling_idefics.py_docs.md)

### `IdeficsVisionConfig`

Occurrences: 2

Context: ...figuration_idefics import IdeficsPerceiverConfig, IdeficsVisionConfig  if is_vision_available():     from PIL import Im...

[View in documentation](test_modeling_idefics.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ig  if is_vision_available():     from PIL import Image   class IdeficsModelTester:     def __init__(    ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_idefics.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Idefics model."""  import unittest from functools...

[View in documentation](test_modeling_idefics.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...elineTesterMixin, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (IdeficsModel, IdeficsF...

[View in documentation](test_modeling_idefics.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... import Image   class IdeficsModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_idefics.py_docs.md)

### `_check_attentions_for_generate`

Occurrences: 1

Context: ...y_values, cached_output.past_key_values)      def _check_attentions_for_generate(         self, batch_size, attentions, prompt_len...

[View in documentation](test_modeling_idefics.py_docs.md)

### `_prepare_for_class`

Occurrences: 8

Context: ..._torch_available()         else {}     )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_idefics.py_docs.md)

### `all_generative_model_classes`

Occurrences: 3

Context: ...s `generate` call         for model_class in self.all_generative_model_classes:             config, inputs = self.model_tester.p...

[View in documentation](test_modeling_idefics.py_docs.md)

### `all_model_classes`

Occurrences: 9

Context: ...n, GenerationTesterMixin, unittest.TestCase):     all_model_classes = (IdeficsModel, IdeficsForVisionText2Text) if is...

[View in documentation](test_modeling_idefics.py_docs.md)

### `alpha_initializer`

Occurrences: 5

Context: ...l_size=2,         initializer_range=0.02,         alpha_initializer="ones",         num_labels=3,         scope=None,...

[View in documentation](test_modeling_idefics.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...ixel_values.clone().fill_(0.3),         ]         attention_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager")             config = model.config       ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ax_length=100)         generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=1,         seq_length=7,         image_size=30,  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...rwise the attn mask will be [0]         if config.bos_token_id == config.pad_token_id:             config.pad_to...

[View in documentation](test_modeling_idefics.py_docs.md)

### `cached_output`

Occurrences: 3

Context: ..."image_attention_mask"][..., -1:, :]              cached_output = model.generate(**inputs, max_new_tokens=1, **ge...

[View in documentation](test_modeling_idefics.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  import pytest from parameterized import paramete...

[View in documentation](test_modeling_idefics.py_docs.md)

### `cat_image_path`

Occurrences: 2

Context: ..._natural_language_visual_reasoning(self):         cat_image_path = self.tests_dir / "fixtures/tests_samples/COCO/0...

[View in documentation](test_modeling_idefics.py_docs.md)

### `cats_image_obj`

Occurrences: 3

Context: ...ures/tests_samples/COCO/000000039769.png"         cats_image_obj = Image.open(cat_image_path)  # 2 cats         do...

[View in documentation](test_modeling_idefics.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_idefics.py_docs.md)

### `combined_output_sequences`

Occurrences: 2

Context: ...ed outputs match the full generation.             combined_output_sequences = torch.concat([initial_output.sequences, cached_...

[View in documentation](test_modeling_idefics.py_docs.md)

### `config_and_inputs`

Occurrences: 18

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...)         self.config_tester = ConfigTester(self, config_class=IdeficsConfig, hidden_size=37)      def test_conf...

[View in documentation](test_modeling_idefics.py_docs.md)

### `config_tester`

Occurrences: 3

Context: ...el_tester = IdeficsModelTester(self)         self.config_tester = ConfigTester(self, config_class=IdeficsConfig, ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `configuration_idefics`

Occurrences: 1

Context: ...icsProcessor     from transformers.models.idefics.configuration_idefics import IdeficsPerceiverConfig, IdeficsVisionConfi...

[View in documentation](test_modeling_idefics.py_docs.md)

### `continued_embeds`

Occurrences: 2

Context: ... + initial_output.sequences.shape[-1]             continued_embeds = torch.cat([input_embeds, model.get_input_embedd...

[View in documentation](test_modeling_idefics.py_docs.md)

### `create_and_check_model`

Occurrences: 7

Context: ...ion_config=self.vision_config,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_idefics.py_docs.md)

### `create_and_check_model_gen`

Occurrences: 3

Context: ...ds.shape[1], self.hidden_size)         )      def create_and_check_model_gen(         self,         config,         input_ids,...

[View in documentation](test_modeling_idefics.py_docs.md)

### `decoder_past_key_values`

Occurrences: 1

Context: ...attentions, prompt_length, output_length, config, decoder_past_key_values     ):         """         Overwrite from generat...

[View in documentation](test_modeling_idefics.py_docs.md)

### `default_processor`

Occurrences: 2

Context: ...nTest(TestCasePlus):     @cached_property     def default_processor(self):         return (             IdeficsProces...

[View in documentation](test_modeling_idefics.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ics-9b", quantization_config=quantization_config, device_map="auto"         )         processor = self.default...

[View in documentation](test_modeling_idefics.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...es             outputs = model.generate(**inputs, do_sample=False, max_new_tokens=4, return_dict_in_generate=...

[View in documentation](test_modeling_idefics.py_docs.md)

### `dogs_image_url`

Occurrences: 3

Context: ...bj = Image.open(cat_image_path)  # 2 cats         dogs_image_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_idefics.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ....vision_config = IdeficsVisionConfig(             embed_dim=self.vision_embed_dim,             patch_size=sel...

[View in documentation](test_modeling_idefics.py_docs.md)

### `enable_kernels`

Occurrences: 4

Context: ...ding_side, use_attention_mask, output_attentions, enable_kernels     ):         pass      def test_model_outputs_e...

[View in documentation](test_modeling_idefics.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attenti...

[View in documentation](test_modeling_idefics.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...odel_class))              hidden_states = outputs.encoder_hidden_states if config.is_encoder_decoder else outputs.hidden_...

[View in documentation](test_modeling_idefics.py_docs.md)

### `encoder_no_repeat_ngram_size`

Occurrences: 3

Context: ...y default on some models             # 5. ignore `encoder_no_repeat_ngram_size`, which is set by default in some encoder-decoder...

[View in documentation](test_modeling_idefics.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ion_config.pad_token_id = model.generation_config.eos_token_id = -1             model.generation_config.forced_e...

[View in documentation](test_modeling_idefics.py_docs.md)

### `expected_num_hidden_layers`

Occurrences: 1

Context: ...rs = getattr(                 self.model_tester, "expected_num_hidden_layers", self.model_tester.num_hidden_layers + 1        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `expected_num_layers`

Occurrences: 2

Context: ...r_decoder else outputs.hidden_states              expected_num_layers = getattr(                 self.model_tester, "ex...

[View in documentation](test_modeling_idefics.py_docs.md)

### `expected_seq_len`

Occurrences: 1

Context: ... image patches + 1 for the CLS token         self.expected_seq_len = self.seq_length + (self.image_size // self.patc...

[View in documentation](test_modeling_idefics.py_docs.md)

### `extra_img_mask`

Occurrences: 2

Context: ...e[0], 32, image_attention_mask.shape[-1])         extra_img_mask = torch.zeros(pad_size_img, dtype=image_attention...

[View in documentation](test_modeling_idefics.py_docs.md)

### `floats_tensor`

Occurrences: 4

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_idefics.py_docs.md)

### `forced_eos_token_id`

Occurrences: 3

Context: ...type_ids` for simplicity             # 4. ignore `forced_eos_token_id`, which requires further manipulation of the cont...

[View in documentation](test_modeling_idefics.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ngFaceM4/idefics-9b"         model = IdeficsModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `functools`

Occurrences: 1

Context: ...e PyTorch Idefics model."""  import unittest from functools import cached_property  import pytest from parame...

[View in documentation](test_modeling_idefics.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ..."pt", padding="longest").to(torch_device)         generated_ids = model.generate(**inputs, max_length=100)       ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `generated_text`

Occurrences: 4

Context: ... model.generate(**inputs, max_length=100)         generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_idefics.py_docs.md)

### `generation`

Occurrences: 5

Context: ...re_vision,     slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...t...

[View in documentation](test_modeling_idefics.py_docs.md)

### `generation_config`

Occurrences: 9

Context: ...evice)             model.eval()             model.generation_config.pad_token_id = model.generation_config.eos_token_...

[View in documentation](test_modeling_idefics.py_docs.md)

### `generation_kwargs`

Occurrences: 4

Context: ...el.get_input_embeddings()(input_ids)              generation_kwargs = {                 "return_dict_in_generate": Tr...

[View in documentation](test_modeling_idefics.py_docs.md)

### `get_config`

Occurrences: 3

Context: ...f.seq_length, num_images])          config = self.get_config()         return (config, input_ids, input_mask, ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...pop("input_ids")             input_embeds = model.get_input_embeddings()(input_ids)              generation_kwargs = {  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...         model.to(torch_device)             model.gradient_checkpointing_enable()             model.train()             inputs = ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=37,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_idefics.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...for_class(inputs_dict, model_class))              hidden_states = outputs.encoder_hidden_states if config.is_enco...

[View in documentation](test_modeling_idefics.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_idefics.py_docs.md)

### `image_attention_mask`

Occurrences: 41

Context: ...mask([self.batch_size, self.seq_length])          image_attention_mask = random_attention_mask([self.batch_size, self.se...

[View in documentation](test_modeling_idefics.py_docs.md)

### `image_attention_mask_list`

Occurrences: 2

Context: ...sk([self.batch_size, self.seq_length, 1])         image_attention_mask_list = [             image_attention_mask.clone().fill...

[View in documentation](test_modeling_idefics.py_docs.md)

### `image_expansion`

Occurrences: 11

Context: ...lf, num_images=1, interpolate_pos_encoding=False, image_expansion=0):         input_ids = ids_tensor([self.batch_si...

[View in documentation](test_modeling_idefics.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...      batch_size=1,         seq_length=7,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_idefics.py_docs.md)

### `initial_output`

Occurrences: 5

Context: ...ate` calls (like the attention mask).             initial_output = model.generate(**inputs, max_new_tokens=3, **ge...

[View in documentation](test_modeling_idefics.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         alpha_initializer="ones",         n...

[View in documentation](test_modeling_idefics.py_docs.md)

### `input_dict`

Occurrences: 3

Context: ...quires image at input always."""          config, input_dict = self.prepare_config_and_inputs_for_generate()  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...  input_ids = inputs.pop("input_ids")             input_embeds = model.get_input_embeddings()(input_ids)        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...e_pos_encoding=False, image_expansion=0):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `input_mask`

Occurrences: 9

Context: ... image_expansion,             ]         )         input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `inputs_dict`

Occurrences: 30

Context: ...s_encoding,         ) = config_and_inputs         inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...ttention mask is processed while continuing from `inputs_embeds`."""          for model_class in self.all_generat...

[View in documentation](test_modeling_idefics.py_docs.md)

### `inputs_list`

Occurrences: 4

Context: ...    ]          config = self.get_config()         inputs_list = []         for pixel_values, image_attention_ma...

[View in documentation](test_modeling_idefics.py_docs.md)

### `inputs_w_same_img`

Occurrences: 4

Context: ...ncoding,                 }             )          inputs_w_same_img = inputs_list[:2]         inputs_w_0_img_attn = i...

[View in documentation](test_modeling_idefics.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_idefics.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 22

Context: ...def prepare_config_and_inputs(self, num_images=1, interpolate_pos_encoding=False, image_expansion=0):         input_ids = id...

[View in documentation](test_modeling_idefics.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_idefics.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...attentions = outputs.encoder_attentions if config.is_encoder_decoder else outputs.attentions              self.assertE...

[View in documentation](test_modeling_idefics.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...formers import BitsAndBytesConfig, IdeficsConfig, is_torch_available, is_vision_available from transformers.testing_ut...

[View in documentation](test_modeling_idefics.py_docs.md)

### `is_training`

Occurrences: 7

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_idefics.py_docs.md)

### `is_vision_available`

Occurrences: 3

Context: ...ndBytesConfig, IdeficsConfig, is_torch_available, is_vision_available from transformers.testing_utils import (     Test...

[View in documentation](test_modeling_idefics.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.last_hidden_state.shape, (self.batch_size, input_ids.shape[1], self...

[View in documentation](test_modeling_idefics.py_docs.md)

### `last_hidden_states`

Occurrences: 5

Context: ...            with torch.no_grad():                 last_hidden_states = model(**inputs).last_hidden_state             l...

[View in documentation](test_modeling_idefics.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...os_encoding=interpolate_pos_encoding,             max_length=self.seq_length + 2,         )      def prepare_c...

[View in documentation](test_modeling_idefics.py_docs.md)

### `max_new_tokens`

Occurrences: 8

Context: ...tputs = model.generate(**inputs, do_sample=False, max_new_tokens=4, return_dict_in_generate=True)              # L...

[View in documentation](test_modeling_idefics.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_idefics.py_docs.md)

### `modality_type_vocab_size`

Occurrences: 6

Context: ...        num_labels=3,         scope=None,         modality_type_vocab_size=2,         vision_embed_dim=32,         vision_pa...

[View in documentation](test_modeling_idefics.py_docs.md)

### `model_class`

Occurrences: 29

Context: ... )      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_idefics.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "HuggingFaceM4/idefics-9b"         model = Idef...

[View in documentation](test_modeling_idefics.py_docs.md)

### `model_tester`

Occurrences: 38

Context: ...ct["labels"] = torch.zeros(                 (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_idefics.py_docs.md)

### `new_attention_len`

Occurrences: 4

Context: ...es"] = outputs_cached.past_key_values             new_attention_len = outputs_cached.sequences.shape[-1]             ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...puts in inputs_w_same_img:             with torch.no_grad():                 last_hidden_states = model(**i...

[View in documentation](test_modeling_idefics.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_idefics.py_docs.md)

### `num_channels`

Occurrences: 8

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_idefics.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_idefics.py_docs.md)

### `num_images`

Occurrences: 11

Context: ...** 2 + 1      def prepare_config_and_inputs(self, num_images=1, interpolate_pos_encoding=False, image_expansio...

[View in documentation](test_modeling_idefics.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ...e=0.02,         alpha_initializer="ones",         num_labels=3,         scope=None,         modality_type_voca...

[View in documentation](test_modeling_idefics.py_docs.md)

### `out_len`

Occurrences: 2

Context: ... self.model_tester.num_hidden_layers)             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...f, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):         pass      def test...

[View in documentation](test_modeling_idefics.py_docs.md)

### `output_hidden_states`

Occurrences: 6

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `output_ids_generate`

Occurrences: 2

Context: ...rch_device)             model.eval()              output_ids_generate = model.generate(                 pixel_values=pi...

[View in documentation](test_modeling_idefics.py_docs.md)

### `output_length`

Occurrences: 1

Context: ...     self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values     ):         "...

[View in documentation](test_modeling_idefics.py_docs.md)

### `outputs_cached`

Occurrences: 7

Context: ...ate` calls (like the attention mask).             outputs_cached = model.generate(**inputs, do_sample=False, max_n...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pad_size_img`

Occurrences: 2

Context: ...sk = inputs_dict["image_attention_mask"]          pad_size_img = (input_ids.shape[0], 32, image_attention_mask.s...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... model.eval()             model.generation_config.pad_token_id = model.generation_config.eos_token_id = -1      ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `padded_custom_inputs`

Occurrences: 3

Context: ...ge_attention_mask": image_attention_mask}         padded_custom_inputs = {"image_attention_mask": padded_image_attention...

[View in documentation](test_modeling_idefics.py_docs.md)

### `padded_image_attention_mask`

Occurrences: 2

Context: ...ttention_mask.dtype, device=torch_device)         padded_image_attention_mask = torch.cat([extra_img_mask, image_attention_mask...

[View in documentation](test_modeling_idefics.py_docs.md)

### `padding_side`

Occurrences: 4

Context: ...atches_sdpa_inference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_ke...

[View in documentation](test_modeling_idefics.py_docs.md)

### `parameterized`

Occurrences: 4

Context: ...ctools import cached_property  import pytest from parameterized import parameterized  from transformers import Bi...

[View in documentation](test_modeling_idefics.py_docs.md)

### `past`

Occurrences: 6

Context: ...     # Tests that we can continue generating from past key values, returned from a previous `generate` c...

[View in documentation](test_modeling_idefics.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...paring the inputs accordingly             inputs["past_key_values"] = outputs_cached.past_key_values             ne...

[View in documentation](test_modeling_idefics.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...     seq_length=7,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_config`

Occurrences: 1

Context: ...nts = perceiver_resampler_n_latents          self.perceiver_config = IdeficsPerceiverConfig(             qk_layer_no...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_qk_layer_norms_perceiver`

Occurrences: 4

Context: ...s=2,         vision_intermediate_size=37,         perceiver_qk_layer_norms_perceiver=False,         perceiver_resampler_depth=2,      ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_resampler_depth`

Occurrences: 4

Context: ...perceiver_qk_layer_norms_perceiver=False,         perceiver_resampler_depth=2,         perceiver_resampler_head_dim=8,       ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_resampler_head_dim`

Occurrences: 4

Context: ...lse,         perceiver_resampler_depth=2,         perceiver_resampler_head_dim=8,         perceiver_resampler_n_heads=2,        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_resampler_n_heads`

Occurrences: 4

Context: ...,         perceiver_resampler_head_dim=8,         perceiver_resampler_n_heads=2,         perceiver_resampler_n_latents=16,     ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `perceiver_resampler_n_latents`

Occurrences: 4

Context: ...8,         perceiver_resampler_n_heads=2,         perceiver_resampler_n_latents=16,     ):         self.parent = parent         s...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ionText2Text) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": IdeficsModel, ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...size, self.seq_length], self.vocab_size)          pixel_values = floats_tensor(             [                 se...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pixel_values_list`

Occurrences: 2

Context: ... self.image_size,             ]         )         pixel_values_list = [             pixel_values.clone(),            ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 10

Context: ....image_size // self.patch_size) ** 2 + 1      def prepare_config_and_inputs(self, num_images=1, interpolate_pos_encoding=Fals...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 7

Context: ...ax_length=self.seq_length + 2,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prepare_config_and_inputs_for_generate`

Occurrences: 3

Context: ... padded accordingly         _, inputs_dict = self.prepare_config_and_inputs_for_generate()         input_ids = inputs_dict["input_ids"]   ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prepare_config_and_inputs_gate_tests`

Occurrences: 2

Context: ...ttention_mask, interpolate_pos_encoding)      def prepare_config_and_inputs_gate_tests(self):         # Create a list of configs and inp...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prepare_pixel_values`

Occurrences: 1

Context: ...    }         return config, inputs_dict      def prepare_pixel_values(self):         return floats_tensor([self.batch_s...

[View in documentation](test_modeling_idefics.py_docs.md)

### `prompt_length`

Occurrences: 1

Context: ...r_generate(         self, batch_size, attentions, prompt_length, output_length, config, decoder_past_key_values  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `pytest`

Occurrences: 7

Context: ...est from functools import cached_property  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_modeling_idefics.py_docs.md)

### `qk_layer_norms_perceiver`

Occurrences: 1

Context: ...iver_config = IdeficsPerceiverConfig(             qk_layer_norms_perceiver=self.perceiver_qk_layer_norms_perceiver,         ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...gpu is small so using quantization to fit         quantization_config = BitsAndBytesConfig(             load_in_4bit=Tr...

[View in documentation](test_modeling_idefics.py_docs.md)

### `random_attention_mask`

Occurrences: 5

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `remove_invalid_values`

Occurrences: 1

Context: ...x_new_tokens=self.max_new_tokens,                 remove_invalid_values=True,             )             self.assertIsNotN...

[View in documentation](test_modeling_idefics.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     require_bitsandbytes,     require_torch,     require_vision,     slow,...

[View in documentation](test_modeling_idefics.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...(     TestCasePlus,     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_vision,     slow,     torch_device, )  from ...generatio...

[View in documentation](test_modeling_idefics.py_docs.md)

### `resampler_depth`

Occurrences: 1

Context: ...f.perceiver_qk_layer_norms_perceiver,             resampler_depth=self.perceiver_resampler_depth,             resam...

[View in documentation](test_modeling_idefics.py_docs.md)

### `resampler_head_dim`

Occurrences: 1

Context: ...depth=self.perceiver_resampler_depth,             resampler_head_dim=self.perceiver_resampler_head_dim,             re...

[View in documentation](test_modeling_idefics.py_docs.md)

### `resampler_n_heads`

Occurrences: 1

Context: ...im=self.perceiver_resampler_head_dim,             resampler_n_heads=self.perceiver_resampler_n_heads,             res...

[View in documentation](test_modeling_idefics.py_docs.md)

### `resampler_n_latents`

Occurrences: 1

Context: ...ads=self.perceiver_resampler_n_heads,             resampler_n_latents=self.perceiver_resampler_n_latents,         )    ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...config_and_inputs_for_common()             config.return_dict = True              model = model_class(config)  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `return_dict_in_generate`

Occurrences: 6

Context: ...      # Traditional way of generating text, with `return_dict_in_generate` to return the past key values             output...

[View in documentation](test_modeling_idefics.py_docs.md)

### `return_labels`

Occurrences: 6

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_idefics.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...rocessor         inputs = processor(text=prompts, return_tensors="pt", padding="longest").to(torch_device)        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_single_image(self):        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ...sertEqual(out_len + 1, len(outputs))              self_attentions = outputs.encoder_attentions if config.is_encoder...

[View in documentation](test_modeling_idefics.py_docs.md)

### `seq_length`

Occurrences: 15

Context: ...lf,         parent,         batch_size=1,         seq_length=7,         image_size=30,         patch_size=2,  ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...           self.all_model_classes = orig      def setUp(self):         self.model_tester = IdeficsModelTe...

[View in documentation](test_modeling_idefics.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)          # keep for debugging         for i...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...e_from_inputs_embeds(self):         pass      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...fig_class=IdeficsConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_cross_attention_gates`

Occurrences: 1

Context: ..._and_check_model_gen(*config_and_inputs)      def test_cross_attention_gates(self):         config, inputs_w_same_img, inputs_...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_custom_4d_attention_mask`

Occurrences: 1

Context: ...the model that takes in multiple images")     def test_custom_4d_attention_mask(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 2

Context: ...ich is currently not done in this test.")     def test_eager_matches_sdpa_inference(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...nference (test filters non-text inputs)")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...the model that takes in multiple images")     def test_for_token_classification(self):         pass      @unittest.skip(reason=""...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_continue_from_inputs_embeds`

Occurrences: 2

Context: ...not generate with no images provided!""")     def test_generate_continue_from_inputs_embeds(self):         pass      def test_attention_outpu...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_continue_from_past_key_values`

Occurrences: 1

Context: ...:         pass      @pytest.mark.generate     def test_generate_continue_from_past_key_values(self):         """Overwrite because IDEFICS needs...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_from_random_inputs_embeds`

Occurrences: 2

Context: ...n="Idefics can't do text-only inference")     def test_generate_from_random_inputs_embeds(         self, name, dtype, padding_side, use_att...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_with_image_pos_embeddings_interpolation_multiple_images`

Occurrences: 1

Context: ..._and_check_model_gen(*config_and_inputs)      def test_generate_with_image_pos_embeddings_interpolation_multiple_images(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_with_image_pos_embeddings_interpolation_single_image`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_generate_with_image_pos_embeddings_interpolation_single_image(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...namic control flow when checking inputs")     def test_generate_with_static_cache(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generate_without_input_ids`

Occurrences: 2

Context: ...not generate with no images provided!""")     def test_generate_without_input_ids(self):         pass      @pytest.mark.generate   ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_generation_tester_mixin_inheritance`

Occurrences: 1

Context: ...itance, causing this check to fail"     )     def test_generation_tester_mixin_inheritance(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ....assertFalse(self_attentions[0] is None)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_inference_natural_language_visual_reasoning`

Occurrences: 1

Context: ...   )      @require_bitsandbytes     @slow     def test_inference_natural_language_visual_reasoning(self):         cat_image_path = self.tests_dir / ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 2

Context: ...:         pass      @pytest.mark.generate     def test_left_padding_compatibility(self):         # Overwrite -- Idefics needs to pr...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...the model that takes in multiple images")     def test_model(self):         pass      @unittest.skip(reason="W...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...uts_dict, config, model_class)      @slow     def test_model_from_pretrained(self):         model_name = "HuggingFaceM4/idefic...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_multiple_images`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_multiple_images(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 2

Context: ...ions, enable_kernels     ):         pass      def test_model_outputs_equivalence(self):         try:             orig = self.all_m...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_single_image`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_single_image(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_with_image_pos_embeddings_interpolation_multiple_images`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_image_pos_embeddings_interpolation_multiple_images(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_model_with_image_pos_embeddings_interpolation_single_image`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_model_with_image_pos_embeddings_interpolation_single_image(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...ts of the hidden states and attention""")     def test_retain_grad_hidden_states_attentions(self):         return      @pytest.mark.generate ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_sdpa_can_dispatch_non_composite_models`

Occurrences: 2

Context: ..."Idefics has a hard requirement on SDPA")     def test_sdpa_can_dispatch_non_composite_models(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...nference (test filters non-text inputs)")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class Idefic...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_training`

Occurrences: 1

Context: ....item(), test_2_results[1].sum().item())      def test_training(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 1

Context: ...inputs).loss             loss.backward()      def test_training_gradient_checkpointing(self):         if not self.model_tester.is_traini...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 2

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @unittest.skip(reason=""...

[View in documentation](test_modeling_idefics.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...    slow,     torch_device, )  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_idefics.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.testing_utils import (     TestCasePlus,     require_bitsandbyt...

[View in documentation](test_modeling_idefics.py_docs.md)

### `tests_dir`

Occurrences: 1

Context: ...al_reasoning(self):         cat_image_path = self.tests_dir / "fixtures/tests_samples/COCO/000000039769.png" ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...      cat_image_path = self.tests_dir / "fixtures/tests_samples/COCO/000000039769.png"         cats_image_obj = I...

[View in documentation](test_modeling_idefics.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ate_size=self.vision_intermediate_size,         ).to_dict()          self.perceiver_qk_layer_norms_perceive...

[View in documentation](test_modeling_idefics.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ate beyond an EOS token)             # 3. ignore `token_type_ids` for simplicity             # 4. ignore `forced_e...

[View in documentation](test_modeling_idefics.py_docs.md)

### `torch`

Occurrences: 15

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import IdeficsForVisionTex...

[View in documentation](test_modeling_idefics.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ... require_torch,     require_vision,     slow,     torch_device, )  from ...generation.test_utils import Generati...

[View in documentation](test_modeling_idefics.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...est from parameterized import parameterized  from transformers import BitsAndBytesConfig, IdeficsConfig, is_torc...

[View in documentation](test_modeling_idefics.py_docs.md)

### `transformers.models.idefics.configuration_idefics`

Occurrences: 1

Context: ...ext2Text, IdeficsModel, IdeficsProcessor     from transformers.models.idefics.configuration_idefics import IdeficsPerceiverConfig, IdeficsVisionConfi...

[View in documentation](test_modeling_idefics.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...fig, is_torch_available, is_vision_available from transformers.testing_utils import (     TestCasePlus,     require_bitsandbyt...

[View in documentation](test_modeling_idefics.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         alpha_...

[View in documentation](test_modeling_idefics.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_idefics.py_docs.md)

### `unicode_escape`

Occurrences: 1

Context: ..._text):             t = bytes(t, "utf-8").decode("unicode_escape")             print(f"{i}:\n{t}\n")          self...

[View in documentation](test_modeling_idefics.py_docs.md)

### `unittest`

Occurrences: 24

Context: ...g suite for the PyTorch Idefics model."""  import unittest from functools import cached_property  import pyt...

[View in documentation](test_modeling_idefics.py_docs.md)

### `unpadded_custom_inputs`

Occurrences: 3

Context: ... test to be valid -- we need to pass both         unpadded_custom_inputs = {"image_attention_mask": image_attention_mask} ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...ference(         self, name, dtype, padding_side, use_attention_mask, output_attentions, enable_kernels     ):        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...config_and_inputs_for_common()             config.use_cache = False             config.return_dict = True    ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `use_input_mask`

Occurrences: 5

Context: ...num_channels=3,         is_training=True,         use_input_mask=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_idefics.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...sk=True,         use_token_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_idefics.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...ate_size = vision_intermediate_size          self.vision_config = IdeficsVisionConfig(             embed_dim=self...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_embed_dim`

Occurrences: 4

Context: ...None,         modality_type_vocab_size=2,         vision_embed_dim=32,         vision_patch_size=2,         vision_i...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_image_size`

Occurrences: 4

Context: ...mbed_dim=32,         vision_patch_size=2,         vision_image_size=30,         vision_num_attention_heads=4,        ...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_intermediate_size`

Occurrences: 4

Context: ...ds=4,         vision_num_hidden_layers=2,         vision_intermediate_size=37,         perceiver_qk_layer_norms_perceiver=Fa...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_num_attention_heads`

Occurrences: 4

Context: ...tch_size=2,         vision_image_size=30,         vision_num_attention_heads=4,         vision_num_hidden_layers=2,         vi...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_num_hidden_layers`

Occurrences: 4

Context: ...30,         vision_num_attention_heads=4,         vision_num_hidden_layers=2,         vision_intermediate_size=37,         p...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vision_patch_size`

Occurrences: 4

Context: ...ocab_size=2,         vision_embed_dim=32,         vision_patch_size=2,         vision_image_size=30,         vision_n...

[View in documentation](test_modeling_idefics.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...n_type_ids=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_idefics.py_docs.md)

