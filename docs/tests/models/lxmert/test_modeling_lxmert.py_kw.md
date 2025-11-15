# Keywords: test_modeling_lxmert.py

**File**: `tests/models/lxmert/test_modeling_lxmert.py`
**Keywords extracted**: 161

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ..._device  from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertConfig`

Occurrences: 3

Context: ...est  import numpy as np  from transformers import LxmertConfig, is_torch_available from transformers.models.auto...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertForPreTraining`

Occurrences: 4

Context: ...    MODEL_FOR_QUESTION_ANSWERING_MAPPING,         LxmertForPreTraining,         LxmertForQuestionAnswering,         Lxme...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertForQuestionAnswering`

Occurrences: 5

Context: ...NG_MAPPING,         LxmertForPreTraining,         LxmertForQuestionAnswering,         LxmertModel,     )   class LxmertModelTe...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertModel`

Occurrences: 6

Context: ...ning,         LxmertForQuestionAnswering,         LxmertModel,     )   class LxmertModelTester:     def __init_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertModelIntegrationTest`

Occurrences: 1

Context: ...eights(self):         pass   @require_torch class LxmertModelIntegrationTest(unittest.TestCase):     @slow     def test_infere...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class LxmertModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `LxmertModelTester`

Occurrences: 2

Context: ...tionAnswering,         LxmertModel,     )   class LxmertModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `PreTraining`

Occurrences: 1

Context: ...models like BERT that use multi-loss training for PreTraining                 inputs_dict["labels"] = torch.zer...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (LxmertModel, LxmertFor...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...rtModel,     )   class LxmertModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `_prepare_for_class`

Occurrences: 6

Context: ... models takes different input label shape     def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `all_model_classes`

Occurrences: 4

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (LxmertModel, LxmertForPreTraining, LxmertForQu...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ..._visual_features, 4)         visual_feats = torch.as_tensor(visual_feats, dtype=torch.float32)         visual...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ....1052, 0.6990]]]         )          torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...       token_type_ids=token_type_ids,             attention_mask=input_mask,             output_attentions=output_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 5

Context: ...="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,         max_position_embeddings=512,        ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attention_shape`

Occurrences: 4

Context: ...tures],             ]              for attention, attention_shape in zip(attentions, attention_shapes):            ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attention_shapes`

Occurrences: 4

Context: ...attentions, cross_encoder_attentions]             attention_shapes = [                 [self.model_tester.num_attent...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attentions_lang`

Occurrences: 2

Context: ..._lang = outputs.language_hidden_states[0]         attentions_lang = outputs.language_attentions[0]          hidden_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `attentions_vision`

Occurrences: 4

Context: ..._vision = outputs.vision_hidden_states[0]         attentions_vision = outputs.vision_attentions[0]          hidden_st...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...s_normalizer=6.67,         seq_length=20,         batch_size=4,         is_training=True,         task_matched...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `bounding_boxes`

Occurrences: 29

Context: ...elf.visual_feat_dim, device=torch_device)         bounding_boxes = torch.rand(self.batch_size, self.num_visual_fea...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `check_hidden_states_output`

Occurrences: 3

Context: ... def test_hidden_states_output(self):         def check_hidden_states_output(inputs_dict, config, model_class):             mo...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `chunk_length`

Occurrences: 3

Context: ...tester, "key_length", encoder_seq_length)         chunk_length = getattr(self.model_tester, "chunk_length", None...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...or_common(self, return_obj_labels=False):         config_and_inputs = self.prepare_config_and_inputs()         (     ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=LxmertConfig, hidden_size=37)      def test_confi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = LxmertModelTester(self)         self.config_tester = ConfigTester(self, config_class=LxmertConfig, h...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `create_and_check_lxmert_for_pretraining`

Occurrences: 2

Context: ..., (self.batch_size, self.num_qa_labels))      def create_and_check_lxmert_for_pretraining(         self,         config,         input_ids,...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `create_and_check_lxmert_for_question_answering`

Occurrences: 2

Context: ...pe, (self.batch_size, self.hidden_size))      def create_and_check_lxmert_for_question_answering(         self,         config,         input_ids,...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `create_and_check_lxmert_model`

Occurrences: 2

Context: ...tes=self.output_hidden_states,         )      def create_and_check_lxmert_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `cross_encoder`

Occurrences: 4

Context: ...   self.num_hidden_layers = {"vision": r_layers, "cross_encoder": x_layers, "language": l_layers}      def prepar...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `cross_encoder_attentions`

Occurrences: 8

Context: ...          language_attentions, vision_attentions, cross_encoder_attentions = (outputs[-3], outputs[-2], outputs[-1])        ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `encoder_key_length`

Occurrences: 5

Context: ...el_tester, "encoder_seq_length", seq_len)         encoder_key_length = getattr(self.model_tester, "key_length", encode...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `encoder_seq_length`

Occurrences: 7

Context: ...tr(self.model_tester, "seq_length", None)         encoder_seq_length = getattr(self.model_tester, "encoder_seq_length"...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `end_labels`

Occurrences: 2

Context: ...     config.num_labels = num_small_labels         end_labels = config.num_labels          result_pretrain = mo...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...s=visual_feats, visual_pos=visual_pos)[0]         expected_shape = torch.Size([1, 11, 768])         self.assertEqu...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...assertEqual(expected_shape, output.shape)         expected_slice = torch.tensor(             [[[0.2417, -0.9807, 0...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: .../lxmert-base-uncased"         model = LxmertModel.from_pretrained(model_name)         model.to(torch_device)       ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ch_size], self.num_labels)          config = self.get_config()          return (             config,          ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `get_values`

Occurrences: 3

Context: ...ch_available from transformers.models.auto import get_values from transformers.testing_utils import require_to...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...m_labels=2,         intermediate_size=64,         hidden_act="gelu",         hidden_dropout_prob=0.1,         ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...diate_size=64,         hidden_act="gelu",         hidden_dropout_prob=0.1,         attention_probs_dropout_prob=0.1,   ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...,         parent,         vocab_size=300,         hidden_size=28,         num_attention_heads=2,         num_la...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `hidden_states_lang`

Occurrences: 3

Context: ...lass)          outputs = model(**inputs)          hidden_states_lang = outputs.language_hidden_states[0]         atten...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `hidden_states_vision`

Occurrences: 3

Context: ...ns_lang = outputs.language_attentions[0]          hidden_states_vision = outputs.vision_hidden_states[0]         attenti...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `ids_tensor`

Occurrences: 15

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...mbeddings=512,         type_vocab_size=2,         initializer_range=0.02,         pad_token_id=0,         num_qa_labe...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...utput_attentions = self.output_attentions         input_ids = ids_tensor([self.batch_size, self.seq_length], ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `input_mask`

Occurrences: 27

Context: ...visual_features, 4, device=torch_device)          input_mask = None         if self.use_lang_mask:            ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `inputs_dict`

Occurrences: 27

Context: ...ttentions,         ) = config_and_inputs          inputs_dict = {             "input_ids": input_ids,          ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ..._attention_heads=2,         num_labels=2,         intermediate_size=64,         hidden_act="gelu",         hidden_dro...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...mpy as np  from transformers import LxmertConfig, is_torch_available from transformers.models.auto import get_values f...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     seq_length=20,         batch_size=4,         is_training=True,         task_matched=True,         task_mas...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `key_length`

Occurrences: 1

Context: ... encoder_key_length = getattr(self.model_tester, "key_length", encoder_seq_length)         chunk_length = geta...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `l_layers`

Occurrences: 6

Context: ...labels=4,         num_visual_features=10,         l_layers=1,         x_layers=1,         r_layers=1,       ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `language_attentions`

Occurrences: 9

Context: ...for_class(inputs_dict, model_class))              language_attentions, vision_attentions, cross_encoder_attentions = (o...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `language_hidden_states`

Occurrences: 4

Context: ..._for_class(inputs_dict, model_class))             language_hidden_states, vision_hidden_states = outputs[-2], outputs[-1] ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `language_output`

Occurrences: 2

Context: ...ict=True)          self.parent.assertEqual(result.language_output.shape, (self.batch_size, self.seq_length, self.hi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `less_labels_ans`

Occurrences: 3

Context: ...ll_labels = int(config.num_qa_labels * 2)         less_labels_ans = ids_tensor([self.batch_size], num_small_labels)...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `masked_lm_labels`

Occurrences: 16

Context: ...or([self.batch_size], self.num_qa_labels)         masked_lm_labels = None         if self.task_mask_lm:             ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `matched_label`

Occurrences: 14

Context: ..._size, self.seq_length], self.vocab_size)         matched_label = None         if self.task_matched:             ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...        attention_probs_dropout_prob=0.1,         max_position_embeddings=512,         type_vocab_size=2,         initializ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_class`

Occurrences: 19

Context: ...ape     def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "unc-nlp/lxmert-base-uncased"         model = L...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_pretrain`

Occurrences: 6

Context: ...nsor([self.batch_size], num_large_labels)         model_pretrain = LxmertForPreTraining(config=config).to(torch_de...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_qa`

Occurrences: 7

Context: ...eTraining(config=config).to(torch_device)         model_qa = LxmertForQuestionAnswering(config=config).to(to...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_qa_labels`

Occurrences: 2

Context: ...    attention_mask=input_mask,         )          model_qa_labels = model_qa.num_qa_labels          self.parent.ass...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `model_tester`

Occurrences: 48

Context: ..."labels"] = torch.zeros(                     self.model_tester.batch_size, dtype=torch.long, device=torch_device...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `more_labels_ans`

Occurrences: 3

Context: ...nsor([self.batch_size], num_small_labels)         more_labels_ans = ids_tensor([self.batch_size], num_large_labels)...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ...  vocab_size=300,         hidden_size=28,         num_attention_heads=2,         num_labels=2,         intermediate_siz...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_attr_labels`

Occurrences: 7

Context: ..._labels=30,         num_object_labels=16,         num_attr_labels=4,         num_visual_features=10,         l_laye...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_hashes`

Occurrences: 2

Context: ...ength is not None and hasattr(self.model_tester, "num_hashes"):             encoder_seq_length = encoder_seq_l...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ...en_states         self.scope = scope         self.num_hidden_layers = {"vision": r_layers, "cross_encoder": x_layers,...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...n_size=28,         num_attention_heads=2,         num_labels=2,         intermediate_size=64,         hidden_a...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_large_labels`

Occurrences: 6

Context: ...      start_labels = config.num_qa_labels         num_large_labels = config.num_qa_labels * 2         num_small_labe...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_object_labels`

Occurrences: 7

Context: ...pad_token_id=0,         num_qa_labels=30,         num_object_labels=16,         num_attr_labels=4,         num_visual...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_qa_labels`

Occurrences: 11

Context: ...lizer_range=0.02,         pad_token_id=0,         num_qa_labels=30,         num_object_labels=16,         num_att...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_small_labels`

Occurrences: 7

Context: ...m_large_labels = config.num_qa_labels * 2         num_small_labels = int(config.num_qa_labels * 2)         less_labe...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `num_visual_features`

Occurrences: 26

Context: ...ect_labels=16,         num_attr_labels=4,         num_visual_features=10,         l_layers=1,         x_layers=1,      ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...he License.   import copy import unittest  import numpy as np  from transformers import LxmertConfig, is_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `obj_labels`

Occurrences: 19

Context: ..., self.seq_length], self.type_vocab_size)         obj_labels = None         if self.task_obj_predict:         ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...tion[0].shape[-3:]), attention_shape)             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...ype_ids=True,         use_lang_mask=True,         output_attentions=False,         output_hidden_states=False,       ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `output_hidden_states`

Occurrences: 12

Context: ...sk=True,         output_attentions=False,         output_hidden_states=False,         scope=None,     ):         self.pa...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...b_size=2,         initializer_range=0.02,         pad_token_id=0,         num_qa_labels=30,         num_object_l...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...ionAnswering) if is_torch_available() else ()     pipeline_model_mapping = (         {"feature-extraction": LxmertModel, "...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `pooled_output`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.pooled_output.shape, (self.batch_size, self.hidden_size))      ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...        )          self.parent.assertEqual(result.prediction_logits.shape, (self.batch_size, self.seq_length, self.vo...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...ncoder": x_layers, "language": l_layers}      def prepare_config_and_inputs(self):         output_attentions = self.output_at...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ....batch_size, num_large_labels)         )      def prepare_config_and_inputs_for_common(self, return_obj_labels=False):         config_an...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `question_answering_score`

Occurrences: 7

Context: ...        )          self.parent.assertEqual(result.question_answering_score.shape, (self.batch_size, self.num_qa_labels))    ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `r_layers`

Occurrences: 6

Context: ...,         l_layers=1,         x_layers=1,         r_layers=1,         visual_feat_dim=128,         visual_po...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...get_values from transformers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_c...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `resize_lxmert_num_qa_labels`

Occurrences: 2

Context: ...size, self.seq_length, self.vocab_size))      def resize_lxmert_num_qa_labels(         self,         config,         input_ids,...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `resize_num_qa_labels`

Occurrences: 4

Context: ...ask=input_mask,         )          model_pretrain.resize_num_qa_labels(num_small_labels)         model_qa.resize_num_qa_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_pretrain`

Occurrences: 2

Context: ...s         end_labels = config.num_labels          result_pretrain = model_pretrain(             input_ids,         ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_pretrain_less`

Occurrences: 2

Context: ...a.resize_num_qa_labels(num_small_labels)          result_pretrain_less = model_pretrain(             input_ids,         ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_pretrain_more`

Occurrences: 2

Context: ...a.resize_num_qa_labels(num_large_labels)          result_pretrain_more = model_pretrain(             input_ids,         ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_qa`

Occurrences: 2

Context: ...put_mask,             ans=ans,         )          result_qa = model_qa(             input_ids,             vi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_qa_less`

Occurrences: 2

Context: ...          ans=less_labels_ans,         )          result_qa_less = model_qa(             input_ids,             vi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `result_qa_more`

Occurrences: 2

Context: ...          ans=more_labels_ans,         )          result_qa_more = model_qa(             input_ids,             vi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `retain_grad`

Occurrences: 4

Context: ....vision_attentions[0]          hidden_states_lang.retain_grad()         attentions_lang.retain_grad()         h...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...    outputs.language_output.flatten()[0].backward(retain_graph=True)         outputs.vision_output.flatten()[0]....

[View in documentation](test_modeling_lxmert.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ... = model(input_ids, visual_feats, bounding_boxes, return_dict=False)         result = model(input_ids, visual_f...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `return_labels`

Occurrences: 2

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = copy.deepcopy(input...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `return_obj_labels`

Occurrences: 2

Context: ...   def prepare_config_and_inputs_for_common(self, return_obj_labels=False):         config_and_inputs = self.prepare_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_lxmert_model(self):         confi...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...er.prepare_config_and_inputs_for_common()         seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ...m=4,         visual_loss_normalizer=6.67,         seq_length=20,         batch_size=4,         is_training=Tru...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...            )         return inputs_dict      def setUp(self):         self.model_tester = LxmertModelTes...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `start_labels`

Occurrences: 5

Context: ...   ans,         output_attentions,     ):         start_labels = config.num_qa_labels         num_large_labels =...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `task_mask_lm`

Occurrences: 6

Context: ...training=True,         task_matched=True,         task_mask_lm=True,         task_obj_predict=True,         task...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `task_matched`

Occurrences: 6

Context: ...  batch_size=4,         is_training=True,         task_matched=True,         task_mask_lm=True,         task_obj...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `task_obj_predict`

Occurrences: 10

Context: ..._matched=True,         task_mask_lm=True,         task_obj_predict=True,         task_qa=True,         visual_obj_lo...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `task_qa`

Occurrences: 6

Context: ...k_lm=True,         task_obj_predict=True,         task_qa=True,         visual_obj_loss=True,         visua...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...ice)         self.assertIsNotNone(model)      def test_attention_outputs(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...nfig_class=LxmertConfig, hidden_size=37)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...import require_torch, slow, torch_device  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_hidden_states_output`

Occurrences: 1

Context: ...tention[0].shape[-3:]), attention_shape)      def test_hidden_states_output(self):         def check_hidden_states_output(inp...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_inference_no_head_absolute_embedding`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_inference_no_head_absolute_embedding(self):         model = LxmertModel.from_pretraine...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_load_save_without_tied_weights`

Occurrences: 1

Context: ...pull/31771#issuecomment-2210915245"     )     def test_load_save_without_tied_weights(self):         pass   @require_torch class Lxmert...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_lxmert_model`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_lxmert_model(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_lxmert_pretraining`

Occurrences: 1

Context: ...r_question_answering(*config_and_inputs)      def test_lxmert_pretraining(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_lxmert_question_answering`

Occurrences: 1

Context: ...d_check_lxmert_model(*config_and_inputs)      def test_lxmert_question_answering(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_lxmert_question_answering_labels_resize`

Occurrences: 1

Context: ...mert_for_pretraining(*config_and_inputs)      def test_lxmert_question_answering_labels_resize(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ..._qa_labels(*config_and_inputs)      @slow     def test_model_from_pretrained(self):         model_name = "unc-nlp/lxmert-base-...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...output(inputs_dict, config, model_class)      def test_retain_grad_hidden_states_attentions(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...s.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_lxmert.py_docs.md)

### `token_type_ids`

Occurrences: 46

Context: ...tch_size, self.seq_length], vocab_size=2)         token_type_ids = None         if self.use_token_type_ids:       ...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `torch`

Occurrences: 19

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         MODEL_FOR...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...formers.testing_utils import require_torch, slow, torch_device  from ...test_configuration_common import ConfigT...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...rt copy import unittest  import numpy as np  from transformers import LxmertConfig, is_torch_available from tran...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `transformers.models.auto`

Occurrences: 1

Context: ...mers import LxmertConfig, is_torch_available from transformers.models.auto import get_values from transformers.testing_utils...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...m transformers.models.auto import get_values from transformers.testing_utils import require_torch, slow, torch_device  from .....

[View in documentation](test_modeling_lxmert.py_docs.md)

### `type_vocab_size`

Occurrences: 6

Context: ...0.1,         max_position_embeddings=512,         type_vocab_size=2,         initializer_range=0.02,         pad_to...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...mitations under the License.   import copy import unittest  import numpy as np  from transformers import Lxm...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `use_lang_mask`

Occurrences: 4

Context: ...ss=True,         use_token_type_ids=True,         use_lang_mask=True,         output_attentions=False,         ou...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `use_token_type_ids`

Occurrences: 4

Context: ...loss=True,         visual_feat_loss=True,         use_token_type_ids=True,         use_lang_mask=True,         output_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `vision_attentions`

Occurrences: 9

Context: ..., model_class))              language_attentions, vision_attentions, cross_encoder_attentions = (outputs[-3], outputs...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `vision_hidden_states`

Occurrences: 4

Context: ...model_class))             language_hidden_states, vision_hidden_states = outputs[-2], outputs[-1]              self.asse...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `vision_output`

Occurrences: 2

Context: ...      self.parent.assertEqual(             result.vision_output.shape, (self.batch_size, self.num_visual_features...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_attr_loss`

Occurrences: 6

Context: ...sk_qa=True,         visual_obj_loss=True,         visual_attr_loss=True,         visual_feat_loss=True,         use_...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_feat_dim`

Occurrences: 8

Context: ...,         x_layers=1,         r_layers=1,         visual_feat_dim=128,         visual_pos_dim=4,         visual_los...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_feat_loss`

Occurrences: 6

Context: ...loss=True,         visual_attr_loss=True,         visual_feat_loss=True,         use_token_type_ids=True,         us...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_feats`

Occurrences: 35

Context: ....seq_length], vocab_size=self.vocab_size)         visual_feats = torch.rand(self.batch_size, self.num_visual_fea...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_loss_normalizer`

Occurrences: 5

Context: ...l_feat_dim=128,         visual_pos_dim=4,         visual_loss_normalizer=6.67,         seq_length=20,         batch_size=4...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_obj_loss`

Occurrences: 6

Context: ...k_obj_predict=True,         task_qa=True,         visual_obj_loss=True,         visual_attr_loss=True,         visu...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_pos`

Occurrences: 6

Context: ...       "visual_feats": visual_feats,             "visual_pos": bounding_boxes,             "token_type_ids": t...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `visual_pos_dim`

Occurrences: 5

Context: ... r_layers=1,         visual_feat_dim=128,         visual_pos_dim=4,         visual_loss_normalizer=6.67,         s...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...f __init__(         self,         parent,         vocab_size=300,         hidden_size=28,         num_attentio...

[View in documentation](test_modeling_lxmert.py_docs.md)

### `x_layers`

Occurrences: 6

Context: ...m_visual_features=10,         l_layers=1,         x_layers=1,         r_layers=1,         visual_feat_dim=12...

[View in documentation](test_modeling_lxmert.py_docs.md)

