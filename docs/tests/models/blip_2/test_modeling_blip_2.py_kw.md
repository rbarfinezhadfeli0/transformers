# Keywords: test_modeling_blip_2.py

**File**: `tests/models/blip_2/test_modeling_blip_2.py`
**Keywords extracted**: 269

---

## Keyword Index

### `Blip2ForConditionalGenerationDecoderOnlyModelTester`

Occurrences: 2

Context: ...er uses a decoder-only language model (OPT) class Blip2ForConditionalGenerationDecoderOnlyModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2ForConditionalGenerationDecoderOnlyTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Blip2ForConditionalGenerationDecoderOnlyTest(ModelTesterMixin, GenerationTesterMixin, unittest...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2ModelIntegrationTest`

Occurrences: 1

Context: ...mage   @require_vision @require_torch @slow class Blip2ModelIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2ModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Blip2ModelTest(ModelTesterMixin, PipelineTesterMixin, Generation...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2ModelTester`

Occurrences: 2

Context: ...uses an encoder-decoder language model (T5) class Blip2ModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2Processor`

Occurrences: 12

Context: ...om PIL import Image      from transformers import Blip2Processor   class Blip2VisionModelTester:     def __init__(...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2QFormerModelTester`

Occurrences: 6

Context: ...name)         self.assertIsNotNone(model)   class Blip2QFormerModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextModelDecoderOnlyTester`

Occurrences: 2

Context: ...nd in tests/models/opt/test_modeling_opt.py class Blip2TextModelDecoderOnlyTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextModelTester`

Occurrences: 2

Context: ...ound in tests/models/t5/test_modeling_t5.py class Blip2TextModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextModelWithProjectionTest`

Occurrences: 1

Context: ...ntions[1], result2[3][1]))   @require_torch class Blip2TextModelWithProjectionTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextModelWithProjectionTester`

Occurrences: 2

Context: ...sdpa_inference(self, *args):         pass   class Blip2TextModelWithProjectionTester:     def __init__(self, parent, vision_kwargs=Non...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextRetrievalModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Blip2TextRetrievalModelTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2TextRetrievalModelTester`

Occurrences: 2

Context: ...ext_hidden_size,             ),         )   class Blip2TextRetrievalModelTester:     def __init__(self, parent, vision_kwargs=Non...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2VisionModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class Blip2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2VisionModelTester`

Occurrences: 7

Context: ...  from transformers import Blip2Processor   class Blip2VisionModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2VisionModelWithProjectionTest`

Occurrences: 1

Context: ...ntions[1], result2[3][1]))   @require_torch class Blip2VisionModelWithProjectionTest(ModelTesterMixin, unittest.TestCase):     all_mod...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Blip2VisionModelWithProjectionTester`

Occurrences: 2

Context: ...ext_hidden_size,             ),         )   class Blip2VisionModelWithProjectionTester:     def __init__(self, parent, vision_kwargs=Non...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...ed import parameterized  from transformers import CONFIG_MAPPING, Blip2Config, Blip2QFormerConfig, Blip2VisionConf...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ConfigTester`

Occurrences: 4

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 3

Context: ...n_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...)   if is_vision_available():     from PIL import Image      from transformers import Blip2Processor   cl...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `LayerNormKernelImpl`

Occurrences: 1

Context: ...PipelineTests":             # Get `RuntimeError: "LayerNormKernelImpl" not implemented for 'Half'`.             return ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...   inputs_dict = {             "input_ids": torch.LongTensor([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]).to(torch_devic...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ModelTesterMixin`

Occurrences: 7

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_at...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `OrderedDict`

Occurrences: 6

Context: ...forward)             # signature.parameters is an OrderedDict => so arg_names order is deterministic           ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch     f...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch BLIP-2 model."""  import inspect import tempfile ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...estionAnsweringPipelineTests":             # Get `RuntimeError: "LayerNormKernelImpl" not implemented for 'Half'...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `TemporaryDirectory`

Occurrences: 8

Context: ... = model_class(config)              with tempfile.TemporaryDirectory() as tmpdirname:                 model.save_pretr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...s Blip2VisionModelTest(ModelTesterMixin, unittest.TestCase):     """     Here we also overwrite some of the ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...                 ):                         raise ValueError("The eager model should not have SDPA attention l...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `VisualQuestionAnsweringPipelineTests`

Occurrences: 1

Context: ...me,     ):         if pipeline_test_case_name == "VisualQuestionAnsweringPipelineTests":             # Get `RuntimeError: "LayerNormKern...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...Processor   class Blip2VisionModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `_check_generate_outputs`

Occurrences: 2

Context: ...thus it cannot operate in no cache format     def _check_generate_outputs(self, output, config, use_cache=False, num_return...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `additional_model_inputs`

Occurrences: 3

Context: ...lGeneration,) if is_torch_available() else ()     additional_model_inputs = ["input_ids"]      test_resize_embeddings = Fal...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `all_model_classes`

Occurrences: 18

Context: ...,     attention_mask and seq_length.     """      all_model_classes = (Blip2VisionModel,) if is_torch_available() els...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `arg_names`

Occurrences: 19

Context: ...   # signature.parameters is an OrderedDict => so arg_names order is deterministic             arg_names = [*...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ....Tensor([[0.0238, 0.9762]])         torch.testing.assert_close(torch.nn.Softmax()(out_itm[0].cpu()), expected_sc...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `attention_dropout`

Occurrences: 11

Context: ...ntermediate_size=37,         dropout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         sco...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...ncoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      all_model_classes = ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...l_eager = model_class.from_pretrained(tmpdirname, attn_implementation="eager")                 model_eager = model_eage...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `batch_decode`

Occurrences: 9

Context: ...rate(**inputs)         generated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0].strip()...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...q_length - 1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `batch_size`

Occurrences: 51

Context: ...f __init__(         self,         parent,         batch_size=12,         image_size=30,         patch_size=2, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `batching_equivalence`

Occurrences: 5

Context: ... self.text_model_tester.batch_size  # need bs for batching_equivalence test         self.seq_length = self.text_model_te...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `bos_token_id`

Occurrences: 11

Context: ...ings=512,         initializer_range=0.02,         bos_token_id=0,         scope=None,         use_qformer_text_i...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `class_name`

Occurrences: 4

Context: ... model_eager.named_modules():                     class_name = submodule.__class__.__name__                   ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `common_properties`

Occurrences: 6

Context: ...nalGenerationDecoderOnlyModelTester(self)         common_properties = ["image_token_index", "num_query_tokens", "imag...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `config_and_inputs`

Occurrences: 24

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `config_class`

Occurrences: 4

Context: ...f.config_tester = ConfigTester(             self, config_class=Blip2VisionConfig, has_text_modality=False, hidde...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `config_tester`

Occurrences: 6

Context: ...ester = Blip2VisionModelTester(self)         self.config_tester = ConfigTester(             self, config_class=Bl...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `create_and_check_for_conditional_generation`

Occurrences: 4

Context: ..._index=self.image_token_index,         )      def create_and_check_for_conditional_generation(self, config, input_ids, attention_mask, pixel_va...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `create_and_check_model`

Occurrences: 8

Context: ..._range=self.initializer_range,         )      def create_and_check_model(self, config, pixel_values):         model = Blip...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `d_ff`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `d_kv`

Occurrences: 1

Context: ...den_size,             d_ff=self.d_ff,             d_kv=self.hidden_size // self.num_attention_heads,    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...          vocab_size=self.vocab_size,             d_model=self.hidden_size,             d_ff=self.d_ff,    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 12

Context: ...ocab_size)          attention_mask = None         decoder_attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `decoder_input_ids`

Occurrences: 13

Context: ...elf.encoder_seq_length], self.vocab_size)         decoder_input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...der_start_token_id=0,         scope=None,         decoder_layers=None,     ):         self.parent = parent        ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `decoder_seq_length`

Occurrences: 7

Context: ...ch_size=12,         encoder_seq_length=7,         decoder_seq_length=9,         # For common tests         is_training...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...  eos_token_id=1,         pad_token_id=0,         decoder_start_token_id=0,         scope=None,         decoder_layers=Non...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `device_map`

Occurrences: 4

Context: ..."Salesforce/blip2-opt-2.7b", dtype=torch.float16, device_map="balanced"         )          # prepare image    ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `dropout_rate`

Occurrences: 5

Context: ...        relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eo...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...  pad_token_id=1,         bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `encoder_seq_length`

Occurrences: 7

Context: ...    vocab_size=99,         batch_size=12,         encoder_seq_length=7,         decoder_seq_length=9,         # For co...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...0.1,         max_position_embeddings=512,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_arg_names`

Occurrences: 16

Context: ...mes = [*signature.parameters.keys()]              expected_arg_names = ["pixel_values"]             self.assertListEqu...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_ids`

Occurrences: 13

Context: ...s=True)[0].strip()          # Test output         expected_ids = [50265, 50265, 50265, 50265, 50265, 50265, 5026...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_ids_and_text`

Occurrences: 6

Context: ...s=True)[0].strip()          # Test output         expected_ids_and_text = Expectations(             {                 ("c...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_image_embeds`

Occurrences: 2

Context: ...  out = model(**inputs)          # verify         expected_image_embeds = [             -0.093994140625,             -0.0...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_outputs`

Occurrences: 6

Context: ...               ],             }         )         expected_outputs = expectations.get_expectation()          # Test ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_predictions`

Occurrences: 3

Context: ...               ],             }         )         expected_predictions = expectations.get_expectation()          # Test ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_scores`

Occurrences: 4

Context: ...  out = model(**inputs)          # verify         expected_scores = torch.Tensor([[0.0238, 0.9762]])         torch....

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_seq_length`

Occurrences: 2

Context: ...pixel_values, input_ids, attention_mask)          expected_seq_length = self.num_query_tokens + self.text_model_tester....

[View in documentation](test_modeling_blip_2.py_docs.md)

### `expected_text_embeds`

Occurrences: 2

Context: ...  out = model(**inputs)          # verify         expected_text_embeds = [             -0.1082763671875,             0.0...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         if pipeli...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ffn_dim`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             ffn_dim=self.intermediate_size,             dropout=self....

[View in documentation](test_modeling_blip_2.py_docs.md)

### `floats_tensor`

Occurrences: 2

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `from_pretrained`

Occurrences: 38

Context: .../blip2-opt-2.7b"         model = Blip2VisionModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `generated_text`

Occurrences: 18

Context: ...   predictions = model.generate(**inputs)         generated_text = processor.batch_decode(predictions, skip_specia...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_config`

Occurrences: 30

Context: ...age_size, self.image_size])         config = self.get_config()          return config, pixel_values      def g...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_expectation`

Occurrences: 5

Context: ...        )         expected_outputs = expectations.get_expectation()          # Test output         self.assertEqual...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ...      model.eval()         image_features = model.get_image_features(**inputs_dict)         self.assertEqual(         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...s(config)             self.assertIsInstance(model.get_input_embeddings(), (nn.Module))             x = model.get_output_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ..._embeddings(), (nn.Module))             x = model.get_output_embeddings()             self.assertTrue(x is None or isinst...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_qformer_features`

Occurrences: 1

Context: ...    model.eval()         qformer_features = model.get_qformer_features(**inputs_dict)         self.assertEqual(         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `get_text_features`

Occurrences: 1

Context: ...       model.eval()         text_features = model.get_text_features(**inputs_dict)         self.assertEqual(text_feat...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `greedy`

Occurrences: 2

Context: ...est output (in this case, slightly different from greedy search)         expected_ids = [50265, 50265, 502...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `has_attentions`

Occurrences: 2

Context: ...rwrite this test.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `has_text_modality`

Occurrences: 3

Context: ...            self, config_class=Blip2VisionConfig, has_text_modality=False, hidden_size=37         )      def test_con...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ion_heads=4,         intermediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...ediate_size=4,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...num_channels=3,         is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...     self.parent.assertTrue(torch.allclose(result.hidden_states[0], result2[2][0]))         self.parent.assertTru...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ids_tensor`

Occurrences: 8

Context: ...ION,     ModelTesterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_embeds`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.image_embeds.shape,             (                 self.vision_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         image_features = model.get_image_features(**inputs_dict)        ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...         torch_device         )         processor.image_processor.size = {"height": 500, "width": 500}          ima...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...f,         parent,         batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_text_hidden_size`

Occurrences: 6

Context: ...ties = ["image_token_index", "num_query_tokens", "image_text_hidden_size"]         self.config_tester = ConfigTester(     ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `image_token_index`

Occurrences: 14

Context: ...aining=True,         num_query_tokens=10,         image_token_index=4,     ):         if vision_kwargs is None:      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `initializer_factor`

Occurrences: 5

Context: ..._num_buckets=8,         dropout_rate=0.1,         initializer_factor=0.002,         eos_token_id=1,         pad_token_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `initializer_range`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         initializer_range=1e-10,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `input_ids`

Occurrences: 64

Context: ...ommon.py, as BLIP-2's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `input_mask`

Occurrences: 7

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `inputs_dict`

Occurrences: 22

Context: ... config, pixel_values = config_and_inputs         inputs_dict = {"pixel_values": pixel_values}         return c...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...s BLIP-2's vision encoder does not use input_ids, inputs_embeds,     attention_mask and seq_length.     """      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `inspect`

Occurrences: 7

Context: ...ng suite for the PyTorch BLIP-2 model."""  import inspect import tempfile import unittest  import numpy as ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=0.1,         attention_dropou...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...)          predictions = model.generate(**inputs, interpolate_pos_encoding=True)         generated_text = processor.batch_de...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...embed_proj_dim = word_embed_proj_dim         self.is_encoder_decoder = False      def prepare_config_and_inputs(self):...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ... = True      # TODO: Fix the failed tests     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `is_torch_available`

Occurrences: 9

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available  from ...generation.test_uti...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `is_training`

Occurrences: 27

Context: ...    patch_size=2,         num_channels=3,         is_training=True,         hidden_size=32,         projection_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `keys_to_pop`

Occurrences: 4

Context: ...r.prepare_config_and_inputs_for_common()          keys_to_pop = ["input_ids", "attention_mask", "decoder_input_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `language_model`

Occurrences: 5

Context: ...re present)                 self.assertTrue(model.language_model.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `language_projection`

Occurrences: 1

Context: ... 0,             "language_model": 1,             "language_projection": 0,             "qformer": 0,         }         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...h_size[0])         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, num_patches + 1, self.hi...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `lm_labels`

Occurrences: 5

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `logits_per_image`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.logits_per_image.shape,             (self.vision_model_tester.batc...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...      self.parent.assertEqual(             result.logits_per_text.shape, (self.qformer_model_tester.batch_size, sel...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ....to(torch_device, dtype=torch.float16)          # max_length for BLIP includes prompt length from now on, use ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ... for BLIP includes prompt length from now on, use max_new_tokens         predictions = model.generate(**inputs, ma...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `max_position_embeddings`

Occurrences: 10

Context: ...opout=0.1,         attention_dropout=0.1,         max_position_embeddings=512,         initializer_range=0.02,         bos_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_class`

Occurrences: 24

Context: ...epare_config_and_inputs_for_common()          for model_class in self.all_model_classes:             model = mo...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_eager`

Occurrences: 16

Context: ..._attn_implementation == "eager")                  model_eager = model_class.from_pretrained(tmpdirname, attn_im...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_name`

Occurrences: 24

Context: ...    def test_model_from_pretrained(self):         model_name = "Salesforce/blip2-opt-2.7b"         model = Bli...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_sdpa`

Occurrences: 6

Context: ...model.save_pretrained(tmpdirname)                 model_sdpa = model_class.from_pretrained(tmpdirname)        ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `model_tester`

Occurrences: 42

Context: ...ddings = False      def setUp(self):         self.model_tester = Blip2VisionModelTester(self)         self.confi...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...               for name, submodule in model_eager.named_modules():                     class_name = submodule.__c...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `no_grad`

Occurrences: 13

Context: ...h_device)         model.eval()         with torch.no_grad():             result = model(pixel_values)      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_attention_heads`

Occurrences: 22

Context: ...tion_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         dropout=...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_beams`

Occurrences: 5

Context: ... config, use_cache=False, num_return_sequences=1, num_beams=1):         use_cache = True  # force this to be ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...     image_size=30,         patch_size=2,         num_channels=3,         is_training=True,         hidden_size=...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...   num_layers=self.num_hidden_layers,             num_decoder_layers=self.decoder_layers,             num_heads=self.n...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...m_decoder_layers=self.decoder_layers,             num_heads=self.num_attention_heads,             relative_at...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_hidden_layers`

Occurrences: 21

Context: ...idden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...    bos_token_id=0,         embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_s...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...den_size // self.num_attention_heads,             num_layers=self.num_hidden_layers,             num_decoder_l...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...atches + 1 (we add 1 for the [CLS] token)         num_patches = (image_size // patch_size) ** 2         self.se...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_query_tokens`

Occurrences: 16

Context: ...xt_kwargs=None,         is_training=True,         num_query_tokens=10,         image_token_index=4,     ):         i...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ...te_outputs(self, output, config, use_cache=False, num_return_sequences=1, num_beams=1):         use_cache = True  # forc...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t inspect import tempfile import unittest  import numpy as np import requests from parameterized import p...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...s], dim=-1)         vision_attention_mask = torch.ones_like(vision_tokens)         attention_mask = torch.cat...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `out_itm`

Occurrences: 4

Context: ....to(torch_device)          # forward pass         out_itm = model(**inputs, use_image_text_matching_head=Tr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...= model(input_ids, attention_mask=attention_mask, output_attentions=True, output_hidden_states=True)          self.pa...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `output_hidden_states`

Occurrences: 4

Context: ...tion_mask=attention_mask, output_attentions=True, output_hidden_states=True)          self.parent.assertEqual(          ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...n_embeddings=512,         eos_token_id=2,         pad_token_id=1,         bos_token_id=0,         embed_dim=16, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...unittest  import numpy as np import requests from parameterized import parameterized  from transformers import CO...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...    batch_size=12,         image_size=30,         patch_size=2,         num_channels=3,         is_training=Tr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...l_inputs = ["input_ids", "decoder_input_ids"]     pipeline_model_mapping = (         {             "feature-extraction": B...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 2

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `pixel_values`

Occurrences: 50

Context: ...     def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self.batch_size, self.num_channe...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...den_size))         self.parent.assertEqual(result.pooler_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...cted_arg_names = ["input_ids", "attention_mask", "position_ids"]             self.assertListEqual(arg_names[: le...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 32

Context: ...       self.seq_length = num_patches + 1      def prepare_config_and_inputs(self):         pixel_values = floats_tensor([self...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 22

Context: ...pe, (self.batch_size, self.hidden_size))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `prepare_img`

Occurrences: 11

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "https://huggingface.co/hf-internal-...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         if pipeline_test_case_name == "Vi...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `projection_dim`

Occurrences: 10

Context: ...is_training=True,         hidden_size=32,         projection_dim=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `qformer_config`

Occurrences: 14

Context: ...elf.vision_model_tester.get_config(),             qformer_config=self.qformer_model_tester.get_config(),          ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `qformer_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         qformer_features = model.get_qformer_features(**inputs_dict)      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `qformer_kwargs`

Occurrences: 20

Context: ...      parent,         vision_kwargs=None,         qformer_kwargs=None,         text_kwargs=None,         is_traini...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `qformer_model_tester`

Occurrences: 19

Context: ...ModelTester(parent, **vision_kwargs)         self.qformer_model_tester = Blip2QFormerModelTester(parent, **qformer_kwarg...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `query_tokens`

Occurrences: 1

Context: ...-flan-t5-xl")         device_map = {             "query_tokens": 0,             "vision_model": 0,             "...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...sterMixin,     floats_tensor,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 5

Context: ...  num_attention_heads=4,         d_ff=37,         relative_attention_num_buckets=8,         dropout_rate=0.1,         initializer_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...mpfile import unittest  import numpy as np import requests from parameterized import parameterized  from tra...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `require_torch`

Occurrences: 8

Context: ...utils import (     Expectations,     cleanup,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `require_torch_accelerator`

Occurrences: 8

Context: ...Expectations,     cleanup,     require_torch,     require_torch_accelerator,     require_torch_fp16,     require_torch_multi_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 3

Context: ...re_torch_accelerator,     require_torch_fp16,     require_torch_multi_accelerator,     require_vision,     slow,     torch_device, ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `require_vision`

Occurrences: 2

Context: ...ch_fp16,     require_torch_multi_accelerator,     require_vision,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_blip_2.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...   attention_mask=attention_mask,                 return_dict=not config.use_return_dict,                 outpu...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `return_tensors`

Occurrences: 15

Context: ...re_img()         inputs = processor(images=image, return_tensors="pt").to(torch_device, dtype=torch.float16)      ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `rnd_start_indices`

Occurrences: 2

Context: ...h_size, seq_length = input_mask.shape             rnd_start_indices = np.random.randint(1, seq_length - 1, size=(batc...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `run_common_tests`

Occurrences: 3

Context: ...def test_config(self):         self.config_tester.run_common_tests()      @unittest.skip(reason="BLIP-2's vision enc...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `save_pretrained`

Occurrences: 8

Context: ...yDirectory() as tmpdirname:                 model.save_pretrained(tmpdirname)                 model_sdpa = model_cl...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...ention implementation through torch.nn.functional.scaled_dot_product_attention yet."     )     def test_eager_matches_sdpa_gener...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `seq_length`

Occurrences: 25

Context: ...es = (image_size // patch_size) ** 2         self.seq_length = num_patches + 1      def prepare_config_and_inp...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `setUp`

Occurrences: 7

Context: ...e ()      test_resize_embeddings = False      def setUp(self):         self.model_tester = Blip2VisionMod...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `set_attn_implementation`

Occurrences: 2

Context: ...tModelWithProjection(config=config)         model.set_attn_implementation("eager")         model.to(torch_device)         m...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `skip_special_tokens`

Occurrences: 9

Context: ...erated_text = processor.batch_decode(predictions, skip_special_tokens=True)[0].strip()          # Test output         e...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `start_index`

Occurrences: 3

Context: ...1, size=(batch_size,))             for batch_idx, start_index in enumerate(rnd_start_indices):                 ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...e PyTorch BLIP-2 model."""  import inspect import tempfile import unittest  import numpy as np import reques...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_attention_outputs`

Occurrences: 4

Context: ...put_ids"]      test_resize_embeddings = False     test_attention_outputs = False     _is_composite = True      def setUp(s...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_config`

Occurrences: 3

Context: ...modality=False, hidden_size=37         )      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ny model as we keep hitting edge cases.")     def test_cpu_offload(self):         pass      def test_sdpa_can_dispat...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 2

Context: ....scaled_dot_product_attention yet."     )     def test_eager_matches_sdpa_generate(self):         pass      @unittest.skip(reason="H...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ... custom input preparation for this test")     def test_eager_matches_sdpa_inference(self, *args):         pass   class Blip2TextModel...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_for_conditional_generation`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_for_conditional_generation(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_forward_signature`

Occurrences: 6

Context: ...e(x is None or isinstance(x, nn.Linear))      def test_forward_signature(self):         for model_class in self.all_model_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_get_image_features`

Occurrences: 1

Context: ...pe, (10, config.text_config.vocab_size))      def test_get_image_features(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_get_qformer_features`

Occurrences: 1

Context: ...g.vision_config.hidden_size,),         )      def test_get_qformer_features(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_get_text_features`

Occurrences: 1

Context: ...ame)         self.assertIsNotNone(model)      def test_get_text_features(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_hidden_states_output`

Occurrences: 4

Context: ...tes is tested in individual model tests")     def test_hidden_states_output(self):         pass      @unittest.skip(reason="I...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_interpolate_pos_encoding`

Occurrences: 1

Context: ... Answer: it's not a city, it's a beach")      def test_inference_interpolate_pos_encoding(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_itm`

Occurrences: 1

Context: ..._text[1])      @require_torch_accelerator     def test_inference_itm(self):         model_name = "Salesforce/blip2-itm...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_itm_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_itm_fp16(self):         model_name = "Salesforce/blip2-itm...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_opt`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_inference_opt(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_opt_batched_beam_search`

Occurrences: 1

Context: ...ed_text, "a woman and dog on the beach")      def test_inference_opt_batched_beam_search(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_opt_multi_accelerator`

Occurrences: 1

Context: ...1])      @require_torch_multi_accelerator     def test_inference_opt_multi_accelerator(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_t5`

Occurrences: 1

Context: ...l(predictions[1].tolist(), expected_ids)      def test_inference_t5(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_t5_batched_beam_search`

Occurrences: 1

Context: ...ual(generated_text, expected_outputs[1])      def test_inference_t5_batched_beam_search(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_t5_multi_accelerator`

Occurrences: 1

Context: ...h")      @require_torch_multi_accelerator     def test_inference_t5_multi_accelerator(self):         processor = Blip2Processor.from_pr...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_text_with_projection_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_text_with_projection_fp16(self):         model_name = "Salesforce/blip2-itm...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inference_vision_with_projection_fp16`

Occurrences: 1

Context: ...torch_accelerator     @require_torch_fp16     def test_inference_vision_with_projection_fp16(self):         model_name = "Salesforce/blip2-itm...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_inputs_embeds`

Occurrences: 6

Context: ...sion encoder does not use inputs_embeds")     def test_inputs_embeds(self):         pass      def test_model_get_set_e...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_internal_model_config_and_subconfig_are_same`

Occurrences: 1

Context: ...s, and fixing it would be more involved")     def test_internal_model_config_and_subconfig_are_same(self):         pass      @parameterized.expand(TE...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_load_vision_qformer_text_config`

Occurrences: 3

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_load_vision_qformer_text_config(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_model`

Occurrences: 4

Context: ...Equal(arg_names[:1], expected_arg_names)      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_model_common_attributes`

Occurrences: 3

Context: ...n does not have input/output embeddings")     def test_model_common_attributes(self):         pass      def test_forward_signatu...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 6

Context: ...rant_false(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "Salesforce/blip2-opt...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_model_get_set_embeddings`

Occurrences: 6

Context: ...f test_inputs_embeds(self):         pass      def test_model_get_set_embeddings(self):         config, _ = self.model_tester.prep...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_modeling_common`

Occurrences: 2

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_modeling_opt`

Occurrences: 1

Context: ...sed on `OPTModelTester` found in tests/models/opt/test_modeling_opt.py class Blip2TextModelDecoderOnlyTester:     def...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_resize_embeddings`

Occurrences: 6

Context: ...isionModel,) if is_torch_available() else ()      test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 5

Context: ...rad is tested in individual model tests")     def test_retain_grad_hidden_states_attentions(self):         pass      @unittest.skip(reason="B...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_sdpa_can_dispatch_composite_models`

Occurrences: 2

Context: ...l_get_set_embeddings(self):         pass      def test_sdpa_can_dispatch_composite_models(self):         """         Tests if composite mod...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_training`

Occurrences: 4

Context: ...l(*config_and_inputs)      @unittest.skip     def test_training(self):         pass      @unittest.skip     def t...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_training_gradient_checkpointing`

Occurrences: 4

Context: ...g(self):         pass      @unittest.skip     def test_training_gradient_checkpointing(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_training_gradient_checkpointing_use_reentrant_false`

Occurrences: 3

Context: ...uggingface/transformers/pull/27124"     )     def test_training_gradient_checkpointing_use_reentrant_false(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...vailable, is_vision_available  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...FormerConfig, Blip2VisionConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...lf.qformer_model_tester.get_config(),             text_config=self.text_model_tester.get_config(),             ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_embeds`

Occurrences: 4

Context: ...      self.parent.assertEqual(             result.text_embeds.shape,             (                 self.vision_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_features`

Occurrences: 2

Context: ...ig).to(torch_device)         model.eval()         text_features = model.get_text_features(**inputs_dict)         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_kwargs`

Occurrences: 8

Context: ...kwargs=None,         qformer_kwargs=None,         text_kwargs=None,         is_training=True,         num_query...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_model_tester`

Occurrences: 16

Context: ...odelTester(parent, **qformer_kwargs)         self.text_model_tester = Blip2TextModelDecoderOnlyTester(parent, **text_...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "text_projection"))          _, input_ids, attention_mask = self.m...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `tmp_dir_name`

Occurrences: 18

Context: ... it         with tempfile.TemporaryDirectory() as tmp_dir_name:             config.save_pretrained(tmp_dir_name)...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `to_dict`

Occurrences: 12

Context: ...        self.assertDictEqual(config.vision_config.to_dict(), vision_config.to_dict())          # Save Blip2...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `torch`

Occurrences: 68

Context: ...TesterMixin   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `torch_device`

Occurrences: 45

Context: ...ti_accelerator,     require_vision,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...sts from parameterized import parameterized  from transformers import CONFIG_MAPPING, Blip2Config, Blip2QFormerC...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...onfig, Blip2QFormerConfig, Blip2VisionConfig from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...equire_vision,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available  f...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):         self.parent = parent         se...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `unittest`

Occurrences: 49

Context: ... model."""  import inspect import tempfile import unittest  import numpy as np import requests from paramete...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...or common tests         is_training=True,         use_attention_mask=True,         use_labels=True,         hidden_siz...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...def _check_generate_outputs(self, output, config, use_cache=False, num_return_sequences=1, num_beams=1):     ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_image_text_matching_head`

Occurrences: 6

Context: ... = model(pixel_values, input_ids, attention_mask, use_image_text_matching_head=True)          self.parent.assertEqual(          ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_labels`

Occurrences: 10

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_qformer_text_input`

Occurrences: 8

Context: ...      bos_token_id=0,         scope=None,         use_qformer_text_input=False,     ):         self.parent = parent       ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ...tion_mask,                 return_dict=not config.use_return_dict,                 output_attentions=True,         ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_attention_mask`

Occurrences: 2

Context: ...h.cat([vision_tokens, input_ids], dim=-1)         vision_attention_mask = torch.ones_like(vision_tokens)         attentio...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ...ig(self):         return Blip2Config(             vision_config=self.vision_model_tester.get_config(),           ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_kwargs`

Occurrences: 20

Context: ...f __init__(         self,         parent,         vision_kwargs=None,         qformer_kwargs=None,         text_k...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_model`

Occurrences: 5

Context: ... == "sdpa")                 self.assertTrue(model.vision_model.config._attn_implementation == "sdpa")           ...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_model_tester`

Occurrences: 33

Context: ...s = {}          self.parent = parent         self.vision_model_tester = Blip2VisionModelTester(parent, **vision_kwargs)...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_projection`

Occurrences: 1

Context: ...ne(model)         self.assertTrue(hasattr(model, "vision_projection"))          _, pixel_values = self.model_tester.p...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...model_tester.prepare_config_and_inputs()          vision_tokens = (             torch.ones((input_ids.shape[0], s...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `vocab_size`

Occurrences: 25

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         hidden_size=32,         projection_di...

[View in documentation](test_modeling_blip_2.py_docs.md)

### `word_embed_proj_dim`

Occurrences: 5

Context: ...      embed_dim=16,         num_labels=3,         word_embed_proj_dim=16,         type_sequence_label_size=2,     ):   ...

[View in documentation](test_modeling_blip_2.py_docs.md)

