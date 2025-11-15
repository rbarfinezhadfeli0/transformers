# Keywords: test_modeling_modernbert.py

**File**: `tests/models/modernbert/test_modeling_modernbert.py`
**Keywords extracted**: 173

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 7

Context: ...ackaging import version  from transformers import AutoTokenizer, ModernBertConfig, PreTrainedModel, is_torch_avai...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `BarkFine`

Occurrences: 1

Context: ...ent from input_ids, but require input_ids... e.g. BarkFine                 if model.main_input_name != "inpu...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `CaptureLogger`

Occurrences: 2

Context: ...lues from transformers.testing_utils import (     CaptureLogger,     require_flash_attn,     require_torch,     r...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ForPreTraining`

Occurrences: 1

Context: ...ercents = [0.5, 0.8, 0.9]      # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dic...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_p...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBert`

Occurrences: 4

Context: ...n `attention_mask`", cl.out)      @unittest.skip("ModernBert doesn't use separate classes for SDPA, but a func...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertConfig`

Occurrences: 4

Context: ... version  from transformers import AutoTokenizer, ModernBertConfig, PreTrainedModel, is_torch_available from transfo...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertForMultipleChoice`

Occurrences: 7

Context: ...G_MAPPING,         ModernBertForMaskedLM,         ModernBertForMultipleChoice,         ModernBertForQuestionAnswering,         ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertForQuestionAnswering`

Occurrences: 3

Context: ...dLM,         ModernBertForMultipleChoice,         ModernBertForQuestionAnswering,         ModernBertForSequenceClassification,    ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertForSequenceClassification`

Occurrences: 8

Context: ...,         ModernBertForQuestionAnswering,         ModernBertForSequenceClassification,         ModernBertForTokenClassification,       ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertForTokenClassification`

Occurrences: 7

Context: ...     ModernBertForSequenceClassification,         ModernBertForTokenClassification,         ModernBertModel,         logging,     ) ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertModel`

Occurrences: 7

Context: ...        ModernBertForTokenClassification,         ModernBertModel,         logging,     )   class ModernBertModelTe...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertModelIntegrationTest`

Occurrences: 1

Context: ...dynamically"             )   @require_torch class ModernBertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class ModernBertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ModernBertModelTester`

Occurrences: 2

Context: ...  ModernBertModel,         logging,     )   class ModernBertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nsformers import AutoTokenizer, ModernBertConfig, PreTrainedModel, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...fig(reference_compile=True)         with tempfile.TemporaryDirectory() as tmpdirname:             config.save_pretrain...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (            ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ing,     )   class ModernBertModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `_prepare_for_class`

Occurrences: 4

Context: ...  # special case for ForPreTraining model     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (         (             ModernBertModel,       ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `assert_close`

Occurrences: 7

Context: ...# Check the results                 torch.testing.assert_close(logits_1_eager, logits_1_fa, atol=atol, rtol=rtol...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...tivation="gelu",         mlp_dropout=0.0,         attention_dropout=0.0,         embedding_dropout=0.0,         class...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...   model.eval()         result = model(input_ids, attention_mask=input_mask)         result = model(input_ids)    ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `attn_implementation`

Occurrences: 14

Context: ...f flash_attn_inference_equivalence(         self, attn_implementation: str, padding_side: str, atol: float = 4e-2, rtol...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `bert_model`

Occurrences: 3

Context: ...his test requires torch >= 2.4 to run.")          bert_model = "answerdotai/ModernBERT-base"         device = ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `cache_clear`

Occurrences: 1

Context: ...from `warning_once`).         logger.warning_once.cache_clear()          with CaptureLogger(logger) as cl:     ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `choice_labels`

Occurrences: 11

Context: ...labels = None         token_labels = None         choice_labels = None         if self.use_labels:             se...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `classifier_dropout`

Occurrences: 5

Context: ...opout=0.0,         embedding_dropout=0.0,         classifier_dropout=0.0,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `config_and_inputs`

Occurrences: 12

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=ModernBertConfig, hidden_size=37)      def test_c...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `config_dict`

Occurrences: 2

Context: ...tmpdirname, "config.json")) as f:                 config_dict = json.load(f)             self.assertNotIn("refe...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...tester = ModernBertModelTester(self)         self.config_tester = ConfigTester(self, config_class=ModernBertConfi...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `create_and_check_for_masked_lm`

Occurrences: 2

Context: ...ize, self.seq_length, self.hidden_size))      def create_and_check_for_masked_lm(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `create_and_check_for_multiple_choice`

Occurrences: 2

Context: ...size, self.seq_length, self.num_labels))      def create_and_check_for_multiple_choice(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `create_and_check_for_sequence_classification`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def create_and_check_for_sequence_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `create_and_check_for_token_classification`

Occurrences: 2

Context: ...ape, (self.batch_size, self.num_labels))      def create_and_check_for_token_classification(         self, config, input_ids, input_mask, seq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `create_and_check_model`

Occurrences: 2

Context: ...entation = "eager"         return config      def create_and_check_model(self, config, input_ids, input_mask, sequence_lab...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `decoder_attention_mask`

Occurrences: 1

Context: ...r_decoder:                         second_inputs["decoder_attention_mask"] = dummy_attention_mask                  # Use p...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...el.config.is_encoder_decoder:                     decoder_input_ids = inputs_dict.get("decoder_input_ids", first_inpu...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...type=torch.bfloat16, attn_implementation="eager", device_map=torch_device                 )                  #...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `dummy_attention_mask`

Occurrences: 11

Context: ...reate attention mask with padding                 dummy_attention_mask = inputs_dict.get("attention_mask", None)        ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `eg_predicted_mask`

Occurrences: 3

Context: ...          logits = model(**inputs).logits         eg_predicted_mask = tokenizer.decode(logits[0, 6].topk(5).indices) ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `embedding_dropout`

Occurrences: 5

Context: ...opout=0.0,         attention_dropout=0.0,         embedding_dropout=0.0,         classifier_dropout=0.0,         max_...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ep_predicted_mask`

Occurrences: 2

Context: ...s["input_ids"], inputs["attention_mask"])         ep_predicted_mask = tokenizer.decode(result.logits[0, 6].topk(5).in...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ..., v in encoding.items()}, labels=labels)          expected_logits = torch.tensor([[0.1973, 0.2041, 0.1835, 0.1896]]...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `expected_shape`

Occurrences: 8

Context: ...:             output = model(**inputs)[0]         expected_shape = torch.Size((1, 5, 50368))         self.assertEq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ... # compare the actual values for a slice.         expected_slice = torch.tensor(             [[[3.8387, -0.2017, 1...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `exported_program`

Occurrences: 2

Context: ...chanic", "teacher", "doctor", "waiter"])          exported_program = torch.export.export(             model,        ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `first_inputs`

Occurrences: 12

Context: ...t = main_input.to(torch.bfloat16)                 first_inputs = {model.main_input_name: main_input, "output_hid...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ...n_backend and not attn_implementation.startswith("flash_attention"):                 continue              config, ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `flash_attn_inference_equivalence`

Occurrences: 1

Context: ...erent hidden states shape when using FA2.     def flash_attn_inference_equivalence(         self, attn_implementation: str, padding_...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `flash_attn_test`

Occurrences: 3

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `from_pretrained`

Occurrences: 15

Context: ...ert-base-uncased"         model = ModernBertModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...h_size], self.num_choices)          config = self.get_config()          return config, input_ids, input_mask, ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tention_mask is missing.         logger = logging.get_logger("transformers.modeling_utils")         # clear ca...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `get_values`

Occurrences: 2

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import (     Capt...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `has_attentions`

Occurrences: 1

Context: ...=torch.bfloat16`.         """         if not self.has_attentions:             self.skipTest(reason="Model architec...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `hidden_activation`

Occurrences: 5

Context: ...on_heads=4,         intermediate_size=37,         hidden_activation="gelu",         mlp_dropout=0.0,         attentio...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...   vocab_size=99,         pad_token_id=0,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ... = outputs.logits if retrieve_logits else outputs.hidden_states[-1]                 # Second run with attention m...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `ids_tensor`

Occurrences: 5

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixi...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `image_grid_thw`

Occurrences: 1

Context: ...est break w/ pixel values                     if "image_grid_thw" in inputs_dict:                         continue...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `input_mask`

Occurrences: 16

Context: ...size, self.seq_length], self.vocab_size)          input_mask = None         if self.use_input_mask:           ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `inputs_dict`

Occurrences: 20

Context: ...ice_labels,         ) = config_and_inputs         inputs_dict = {"input_ids": input_ids, "attention_mask": inpu...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...with compiled input embeddings will not match the inputs_embeds             # with atol=1e-8 and rtol=1e-5       ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_activation="gelu",         mlp...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...type_vocab_size=self.type_vocab_size,             is_decoder=False,             initializer_range=self.initial...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...o(torch.bfloat16)                 if model.config.is_encoder_decoder:                     decoder_input_ids = inputs_d...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...     # Fix the dtype                     if torch.is_floating_point(main_input):                         main_input =...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...AutoTokenizer, ModernBertConfig, PreTrainedModel, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_la...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `json`

Occurrences: 3

Context: ...limitations under the License. import copy import json import os import tempfile import unittest  import...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...input_ids)         self.parent.assertEqual(result.last_hidden_state.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `main_input`

Occurrences: 8

Context: ...rst inputs without attention mask                 main_input = inputs_dict[model.main_input_name]             ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `main_input_name`

Occurrences: 4

Context: ...sk                 main_input = inputs_dict[model.main_input_name]                 # Only keep first batch sequence...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...cpu"         attn_implementation = "sdpa"         max_length = 512          tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...pout=0.0,         classifier_dropout=0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `method`

Occurrences: 1

Context: ...t doesn't use the ModernBertFlashAttention2 class method.")      @pytest.mark.torch_compile_test     def t...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `mlp_dropout`

Occurrences: 5

Context: ...ize=37,         hidden_activation="gelu",         mlp_dropout=0.0,         attention_dropout=0.0,         embed...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `model_class`

Occurrences: 13

Context: ...del     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "google-bert/bert-base-uncased"         model =...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...f is_torch_available()         else {}     )      model_split_percents = [0.5, 0.8, 0.9]      # special case for ForPreT...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `model_tester`

Occurrences: 17

Context: ...labels"] = torch.zeros(                     (self.model_tester.batch_size, self.model_tester.seq_length), dtype=...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...        logger = logging.get_logger("transformers.modeling_utils")         # clear cache so we can test the warnin...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `multiple_choice_input_mask`

Occurrences: 2

Context: ...nd(-1, self.num_choices, -1).contiguous()         multiple_choice_input_mask = input_mask.unsqueeze(1).expand(-1, self.num_cho...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `multiple_choice_inputs_ids`

Occurrences: 2

Context: ...del.to(torch_device)         model.eval()         multiple_choice_inputs_ids = input_ids.unsqueeze(1).expand(-1, self.num_choi...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `next_sentence_label`

Occurrences: 1

Context: ...ce                 )                 inputs_dict["next_sentence_label"] = torch.zeros(                     self.model_t...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ... World!", return_tensors="pt")         with torch.no_grad():             output = model(**inputs)[0]       ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `num_choices`

Occurrences: 7

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...  pad_token_id=0,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         scope=None,    ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...abels=return_labels)          if inputs_dict.get("output_attentions", False):             inputs_dict["output_attenti...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...rst_inputs = {model.main_input_name: main_input, "output_hidden_states": True}                 # Some models have main i...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...port tempfile import unittest  import pytest from packaging import version  from transformers import AutoToke...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  use_labels=True,         vocab_size=99,         pad_token_id=0,         hidden_size=32,         num_hidden_lay...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...ivalence(         self, attn_implementation: str, padding_side: str, atol: float = 4e-2, rtol: float = 4e-2     ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...if is_torch_available()         else ()     )     pipeline_model_mapping = (         {             "feature-extraction": M...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...well                 if model.main_input_name != "pixel_values" and "pixel_values" in inputs_dict:              ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 8

Context: ...= num_choices         self.scope = scope      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 3

Context: ...pe, (self.batch_size, self.num_choices))      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `pytest`

Occurrences: 6

Context: ...import os import tempfile import unittest  import pytest from packaging import version  from transformers ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `random_attention_mask`

Occurrences: 2

Context: ...eling_common import ModelTesterMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `reference_compile`

Occurrences: 9

Context: ..._matches_input_ids`, then we'd like to test with `reference_compile`             # set to False, otherwise the input_...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `require_flash_attn`

Occurrences: 4

Context: ...ers.testing_utils import (     CaptureLogger,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ... (     CaptureLogger,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `require_torch_gpu`

Occurrences: 4

Context: ...r,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `retrieve_logits`

Occurrences: 5

Context: ...  outputs = model(**first_inputs)                 retrieve_logits = model_class == ModernBertForMultipleChoice     ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...ase")          inputs = tokenizer("Hello World!", return_tensors="pt")         with torch.no_grad():             o...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model(self):         config_and_i...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...raryDirectory() as tmpdirname:             config.save_pretrained(tmpdirname)             with open(os.path.join(tm...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `second_inputs`

Occurrences: 10

Context: ...s with attention mask and padding                 second_inputs = copy.deepcopy(first_inputs)                 if ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `sequence_labels`

Occurrences: 11

Context: ...mask([self.batch_size, self.seq_length])          sequence_labels = None         token_labels = None         choice...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = ModernBertMode...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `sliding_window`

Occurrences: 2

Context: ...r SWA correctness             if getattr(config, "sliding_window", None):                 config.sliding_window = ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...License. import copy import json import os import tempfile import unittest  import pytest from packaging imp...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ns             if test_name in (                 "test_attention_outputs",                 "test_hidden_states_output",   ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ..._class=ModernBertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_export`

Occurrences: 1

Context: ... @pytest.mark.torch_export_test     @slow     def test_export(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_flash_attention_dispatches_by_default`

Occurrences: 1

Context: ...orch_gpu     @pytest.mark.flash_attn_test     def test_flash_attention_dispatches_by_default(self):         "ModernBert should dispatch to FA2...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_flash_attn_2_conversion`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_conversion(self):         self.skipTest(reason="ModernBert d...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.skipTest(reason="ModernBert f...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_for_masked_lm`

Occurrences: 1

Context: ...eate_and_check_model(*config_and_inputs)      def test_for_masked_lm(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_for_multiple_choice`

Occurrences: 1

Context: ...token_classification(*config_and_inputs)      def test_for_multiple_choice(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_for_sequence_classification`

Occurrences: 1

Context: ..._check_for_masked_lm(*config_and_inputs)      def test_for_sequence_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_for_token_classification`

Occurrences: 1

Context: ...uence_classification(*config_and_inputs)      def test_for_token_classification(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_for_warning_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ..._for_multiple_choice(*config_and_inputs)      def test_for_warning_if_padding_and_no_attention_mask(self):         (             config,             ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...       "test_attention_outputs",                 "test_hidden_states_output",                 "test_retain_grad_hidden_states...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_masked_lm(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inference_multiple_choice`

Occurrences: 1

Context: ...icted_mask, ep_predicted_mask)      @slow     def test_inference_multiple_choice(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inference_no_head`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_no_head(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inference_sequence_classification`

Occurrences: 1

Context: ...xpected, rtol=1e-4, atol=1e-4)      @slow     def test_inference_sequence_classification(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inference_token_classification`

Occurrences: 1

Context: ...d_slice, rtol=1e-4, atol=1e-4)      @slow     def test_inference_token_classification(self):         if version.parse(torch.__version__...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_inputs_embeds_matches_input_ids`

Occurrences: 2

Context: ...ey've done that.              # If we're testing `test_inputs_embeds_matches_input_ids`, then we'd like to test with `reference_compile`...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...ite_models(self):         pass      @slow     def test_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor, random_atten...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_name`

Occurrences: 3

Context: ...ron.get("PYTEST_CURRENT_TEST", None):             test_name = test.split(":")[-1].split(" ")[0]              ...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...rMixin, ids_tensor, random_attention_mask from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 3

Context: ...1].split(" ")[0]              # If we're testing `test_retain_grad_hidden_states_attentions`, we normally get an error             # that com...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_saved_config_excludes_reference_compile`

Occurrences: 1

Context: ...d.")      @pytest.mark.torch_compile_test     def test_saved_config_excludes_reference_compile(self):         config = ModernBertConfig(referenc...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `test_sdpa_can_dispatch_non_composite_models`

Occurrences: 1

Context: ...asses for SDPA, but a function instead.")     def test_sdpa_can_dispatch_non_composite_models(self):         pass      @slow     def test_model...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import (     CaptureLogger,     require_flash_att...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `token_labels`

Occurrences: 12

Context: ..._length])          sequence_labels = None         token_labels = None         choice_labels = None         if se...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `torch`

Occurrences: 49

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...FlashAttention2 class method.")      @pytest.mark.torch_compile_test     def test_saved_config_excludes_reference_comp...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `torch_export_test`

Occurrences: 1

Context: ...expected, rtol=1e-4, atol=1e-4)      @pytest.mark.torch_export_test     @slow     def test_export(self):         if v...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...import pytest from packaging import version  from transformers import AutoTokenizer, ModernBertConfig, PreTraine...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...tConfig, PreTrainedModel, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import (     CaptureLogger,     require_flash_att...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `type_sequence_label_size`

Occurrences: 4

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `type_vocab_size`

Occurrences: 5

Context: ...0.0,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...copy import json import os import tempfile import unittest  import pytest from packaging import version  fro...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_labels=True,         vocab_size...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...aining=True,         use_input_mask=True,         use_labels=True,         vocab_size=99,         pad_token_id...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `version`

Occurrences: 13

Context: ...ort unittest  import pytest from packaging import version  from transformers import AutoTokenizer, ModernBe...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...input_mask=True,         use_labels=True,         vocab_size=99,         pad_token_id=0,         hidden_size=3...

[View in documentation](test_modeling_modernbert.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...ache so we can test the warning is emitted (from `warning_once`).         logger.warning_once.cache_clear()     ...

[View in documentation](test_modeling_modernbert.py_docs.md)

