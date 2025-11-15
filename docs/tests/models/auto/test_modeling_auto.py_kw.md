# Keywords: test_modeling_auto.py

**File**: `tests/models/auto/test_modeling_auto.py`
**Keywords extracted**: 139

---

## Keyword Index

### `AutoBackbone`

Occurrences: 9

Context: ...stomModel      from transformers import (         AutoBackbone,         AutoConfig,         AutoModel,         A...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoConfig`

Occurrences: 14

Context: ...ansformers import (         AutoBackbone,         AutoConfig,         AutoModel,         AutoModelForCausalLM,...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModel`

Occurrences: 39

Context: ...        AutoBackbone,         AutoConfig,         AutoModel,         AutoModelForCausalLM,         AutoModelF...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelForPreTraining`

Occurrences: 4

Context: ...orCausalLM,         AutoModelForMaskedLM,         AutoModelForPreTraining,         AutoModelForQuestionAnswering,         A...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelForQuestionAnswering`

Occurrences: 4

Context: ...askedLM,         AutoModelForPreTraining,         AutoModelForQuestionAnswering,         AutoModelForSeq2SeqLM,         AutoModel...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 4

Context: ...Answering,         AutoModelForSeq2SeqLM,         AutoModelForSequenceClassification,         AutoModelForTableQuestionAnswering,     ...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelForTableQuestionAnswering`

Occurrences: 3

Context: ...      AutoModelForSequenceClassification,         AutoModelForTableQuestionAnswering,         AutoModelForTokenClassification,        ...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 4

Context: ...      AutoModelForTableQuestionAnswering,         AutoModelForTokenClassification,         AutoModelWithLMHead,         BertForMask...

[View in documentation](test_modeling_auto.py_docs.md)

### `AutoModelTest`

Occurrences: 1

Context: ...      MODEL_MAPPING,     )   @require_torch class AutoModelTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertConfig`

Occurrences: 15

Context: ...est  import transformers from transformers import BertConfig, GPT2Model, is_torch_available from transformers....

[View in documentation](test_modeling_auto.py_docs.md)

### `BertForPreTraining`

Occurrences: 2

Context: ...ModelWithLMHead,         BertForMaskedLM,         BertForPreTraining,         BertForQuestionAnswering,         BertFo...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 2

Context: ...tForMaskedLM,         BertForPreTraining,         BertForQuestionAnswering,         BertForSequenceClassification,         B...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 2

Context: ...aining,         BertForQuestionAnswering,         BertForSequenceClassification,         BertForTokenClassification,         Bert...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertForTokenClassification`

Occurrences: 2

Context: ...g,         BertForSequenceClassification,         BertForTokenClassification,         BertModel,         FunnelBaseModel,     ...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertModel`

Occurrences: 6

Context: ...tion,         BertForTokenClassification,         BertModel,         FunnelBaseModel,         FunnelModel,   ...

[View in documentation](test_modeling_auto.py_docs.md)

### `BertModelTester`

Occurrences: 2

Context: ...   slow, )  from ..bert.test_modeling_bert import BertModelTester   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_modeling_auto.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 7

Context: ...ransformers.models.auto.configuration_auto import CONFIG_MAPPING from transformers.testing_utils import (     DUMM...

[View in documentation](test_modeling_auto.py_docs.md)

### `CustomConfig`

Occurrences: 11

Context: ..."))  from test_module.custom_configuration import CustomConfig  # noqa E402   if is_torch_available():     impor...

[View in documentation](test_modeling_auto.py_docs.md)

### `CustomModel`

Occurrences: 8

Context: ...torch     from test_module.custom_modeling import CustomModel      from transformers import (         AutoBackb...

[View in documentation](test_modeling_auto.py_docs.md)

### `EnvironmentError`

Occurrences: 2

Context: ...         with self.assertRaisesRegex(             EnvironmentError, "bert-base is not a local folder and is not a va...

[View in documentation](test_modeling_auto.py_docs.md)

### `FunnelBaseModel`

Occurrences: 5

Context: ...orTokenClassification,         BertModel,         FunnelBaseModel,         FunnelModel,         GenerationMixin,   ...

[View in documentation](test_modeling_auto.py_docs.md)

### `FunnelConfig`

Occurrences: 1

Context: ...lues(self):         # For the auto model mapping, FunnelConfig has two models: FunnelModel and FunnelBaseModel  ...

[View in documentation](test_modeling_auto.py_docs.md)

### `FunnelModel`

Occurrences: 3

Context: ...      BertModel,         FunnelBaseModel,         FunnelModel,         GenerationMixin,         GPT2Config,    ...

[View in documentation](test_modeling_auto.py_docs.md)

### `GenerationMixin`

Occurrences: 6

Context: ...    FunnelBaseModel,         FunnelModel,         GenerationMixin,         GPT2Config,         GPT2LMHeadModel,    ...

[View in documentation](test_modeling_auto.py_docs.md)

### `GhostModel`

Occurrences: 2

Context: ...    _MODEL_MAPPING_NAMES = OrderedDict([("bert", "GhostModel")])         _MODEL_MAPPING = _LazyAutoMapping(_CO...

[View in documentation](test_modeling_auto.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_auto.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...ve import.          Without the fix, this raises: ModuleNotFoundError:         No module named 'transformers_modules.hf...

[View in documentation](test_modeling_auto.py_docs.md)

### `NewModel`

Occurrences: 12

Context: ...      self.assertEqual(model.__class__.__name__, "NewModel")          # Test the dynamic module is loaded on...

[View in documentation](test_modeling_auto.py_docs.md)

### `NewModelConfig`

Occurrences: 1

Context: ...elf.assertEqual(model.config.__class__.__name__, "NewModelConfig")          finally:             if "new-model" in...

[View in documentation](test_modeling_auto.py_docs.md)

### `NewModelConfigLocal`

Occurrences: 8

Context: ...ained_dynamic_model_conflict(self):         class NewModelConfigLocal(BertConfig):             model_type = "new-model"...

[View in documentation](test_modeling_auto.py_docs.md)

### `OrderedDict`

Occurrences: 5

Context: ... tempfile import unittest from collections import OrderedDict from pathlib import Path  import pytest  import t...

[View in documentation](test_modeling_auto.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ollections import OrderedDict from pathlib import Path  import pytest  import transformers from transfor...

[View in documentation](test_modeling_auto.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ...tionMixin. This means it can `generate`. Because `PreTrainedModel` is scheduled to         # stop inheriting from `...

[View in documentation](test_modeling_auto.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ng_info["missing_keys"]), 0)         # When using PyTorch checkpoint, the expected value is `8`. With `safe...

[View in documentation](test_modeling_auto.py_docs.md)

### `RequestCounter`

Occurrences: 3

Context: ...KNOWN_IDENTIFIER,     SMALL_MODEL_IDENTIFIER,     RequestCounter,     require_torch,     slow, )  from ..bert.test...

[View in documentation](test_modeling_auto.py_docs.md)

### `ResNetBackbone`

Occurrences: 2

Context: ...     GPT2Config,         GPT2LMHeadModel,         ResNetBackbone,         RobertaForMaskedLM,         T5Config,   ...

[View in documentation](test_modeling_auto.py_docs.md)

### `TapasConfig`

Occurrences: 2

Context: ...nfig,         T5ForConditionalGeneration,         TapasConfig,         TapasForQuestionAnswering,         TimmB...

[View in documentation](test_modeling_auto.py_docs.md)

### `TapasForQuestionAnswering`

Occurrences: 2

Context: ...nditionalGeneration,         TapasConfig,         TapasForQuestionAnswering,         TimmBackbone,     )     from transformer...

[View in documentation](test_modeling_auto.py_docs.md)

### `TemporaryDirectory`

Occurrences: 8

Context: ...ce(model, FunnelBaseModel)          with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(t...

[View in documentation](test_modeling_auto.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...  )   @require_torch class AutoModelTest(unittest.TestCase):     def setUp(self):         transformers.dynam...

[View in documentation](test_modeling_auto.py_docs.md)

### `TimmBackbone`

Occurrences: 2

Context: ...onfig,         TapasForQuestionAnswering,         TimmBackbone,     )     from transformers.models.auto.modeling...

[View in documentation](test_modeling_auto.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...e_timm_backbone=True)          with pytest.raises(ValueError):             # We can't pass output_loading_info...

[View in documentation](test_modeling_auto.py_docs.md)

### `_LazyAutoMapping`

Occurrences: 4

Context: ...from transformers.models.auto.auto_factory import _LazyAutoMapping          _CONFIG_MAPPING_NAMES = OrderedDict([("b...

[View in documentation](test_modeling_auto.py_docs.md)

### `auto_class`

Occurrences: 7

Context: ...fication,         ]          try:             for auto_class in auto_classes:                 with self.subTes...

[View in documentation](test_modeling_auto.py_docs.md)

### `auto_classes`

Occurrences: 2

Context: ...oConfig.register("custom", CustomConfig)          auto_classes = [             AutoModel,             AutoModelF...

[View in documentation](test_modeling_auto.py_docs.md)

### `auto_factory`

Occurrences: 1

Context: ...ting(self):         from transformers.models.auto.auto_factory import _LazyAutoMapping          _CONFIG_MAPPING_...

[View in documentation](test_modeling_auto.py_docs.md)

### `cache_dir`

Occurrences: 1

Context: ...test_dynamic_model_v1.0", trust_remote_code=True, cache_dir=tmp_dir             )             self.assertEqua...

[View in documentation](test_modeling_auto.py_docs.md)

### `collections`

Occurrences: 1

Context: ...y import sys import tempfile import unittest from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](test_modeling_auto.py_docs.md)

### `config_class`

Occurrences: 1

Context: ..."          class NewModel(BertModel):             config_class = NewModelConfigLocal          try:             A...

[View in documentation](test_modeling_auto.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ... is_torch_available from transformers.models.auto.configuration_auto import CONFIG_MAPPING from transformers.testing_u...

[View in documentation](test_modeling_auto.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](test_modeling_auto.py_docs.md)

### `custom_configuration`

Occurrences: 1

Context: ...arent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   if is_torch_av...

[View in documentation](test_modeling_auto.py_docs.md)

### `custom_modeling`

Occurrences: 1

Context: ...vailable():     import torch     from test_module.custom_modeling import CustomModel      from transformers import ...

[View in documentation](test_modeling_auto.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...tCase):     def setUp(self):         transformers.dynamic_module_utils.TIME_OUT_REMOTE_CODE = 0      @slow     def test_...

[View in documentation](test_modeling_auto.py_docs.md)

### `error_msgs`

Occurrences: 1

Context: ...]), 0)         self.assertEqual(len(loading_info["error_msgs"]), 0)      @slow     def test_model_for_pretrain...

[View in documentation](test_modeling_auto.py_docs.md)

### `force_download`

Occurrences: 2

Context: ...ting/test_dynamic_model", trust_remote_code=True, force_download=True         )         self.assertIsNot(model.__c...

[View in documentation](test_modeling_auto.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...s = ["FunnelBaseModel"]         model = AutoModel.from_config(config)         self.assertIsInstance(model, Funn...

[View in documentation](test_modeling_auto.py_docs.md)

### `from_pretrained`

Occurrences: 74

Context: ...rt/bert-base-uncased"         config = AutoConfig.from_pretrained(model_name)         self.assertIsNotNone(config) ...

[View in documentation](test_modeling_auto.py_docs.md)

### `get_config`

Occurrences: 1

Context: ...              tiny_config = BertModelTester(self).get_config()                     config = CustomConfig(**tin...

[View in documentation](test_modeling_auto.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..., CustomModel)              config = CustomConfig(hidden_size=32)             model = CustomModel(config)      ...

[View in documentation](test_modeling_auto.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...s from transformers import BertConfig, GPT2Model, is_torch_available from transformers.models.auto.configuration_auto ...

[View in documentation](test_modeling_auto.py_docs.md)

### `loading_info`

Occurrences: 16

Context: ...oModel.from_pretrained(model_name)         model, loading_info = AutoModel.from_pretrained(model_name, output_lo...

[View in documentation](test_modeling_auto.py_docs.md)

### `machinery`

Occurrences: 1

Context: ... cause issues because the Python         # import machinery would treat that as a directory separator, so we ...

[View in documentation](test_modeling_auto.py_docs.md)

### `mismatched_keys`

Occurrences: 1

Context: ..._KEYS)         self.assertEqual(len(loading_info["mismatched_keys"]), 0)         self.assertEqual(len(loading_info[...

[View in documentation](test_modeling_auto.py_docs.md)

### `missing_keys`

Occurrences: 1

Context: ...odel)          self.assertEqual(len(loading_info["missing_keys"]), 0)         # When using PyTorch checkpoint, t...

[View in documentation](test_modeling_auto.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...mote_code_model_with_dots_v1'         """         model_id = "hf-internal-testing/remote_code_model_with_dot...

[View in documentation](test_modeling_auto.py_docs.md)

### `model_name`

Occurrences: 40

Context: ...    def test_model_from_pretrained(self):         model_name = "google-bert/bert-base-uncased"         config ...

[View in documentation](test_modeling_auto.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...lass NewModelConfigLocal(BertConfig):             model_type = "new-model"          class NewModel(BertModel):...

[View in documentation](test_modeling_auto.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...Backbone,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_CAUSAL_LM_MAPPING,    ...

[View in documentation](test_modeling_auto.py_docs.md)

### `new_model`

Occurrences: 4

Context: ...  model.save_pretrained(tmp_dir)                  new_model = AutoModel.from_pretrained(tmp_dir, trust_remote...

[View in documentation](test_modeling_auto.py_docs.md)

### `num_parameters`

Occurrences: 4

Context: ..., BertForMaskedLM)         self.assertEqual(model.num_parameters(), 14410)         self.assertEqual(model.num_para...

[View in documentation](test_modeling_auto.py_docs.md)

### `only_trainable`

Occurrences: 2

Context: ...10)         self.assertEqual(model.num_parameters(only_trainable=True), 14410)      def test_from_identifier_from_...

[View in documentation](test_modeling_auto.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...ual(model.out_indices, [-2, -1])          # Check out_features cannot be passed to Timm backbones         with s...

[View in documentation](test_modeling_auto.py_docs.md)

### `out_indices`

Occurrences: 5

Context: ...om_pretrained("resnet18", use_timm_backbone=True, out_indices=(-2, -1))         self.assertEqual(model.out_indi...

[View in documentation](test_modeling_auto.py_docs.md)

### `output_loading_info`

Occurrences: 13

Context: ...ding_info = AutoModel.from_pretrained(model_name, output_loading_info=True)         self.assertIsNotNone(model)        ...

[View in documentation](test_modeling_auto.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...unittest from collections import OrderedDict from pathlib import Path  import pytest  import transformers f...

[View in documentation](test_modeling_auto.py_docs.md)

### `post_init`

Occurrences: 1

Context: ....__bases__))      @unittest.skip("@Cyril: add the post_init() on the hub repo")     def test_model_with_dotte...

[View in documentation](test_modeling_auto.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...port OrderedDict from pathlib import Path  import pytest  import transformers from transformers import Ber...

[View in documentation](test_modeling_auto.py_docs.md)

### `ref_to_test_dynamic_model`

Occurrences: 1

Context: ... = AutoModel.from_pretrained("hf-internal-testing/ref_to_test_dynamic_model", trust_remote_code=True)         self.assertEqua...

[View in documentation](test_modeling_auto.py_docs.md)

### `ref_to_test_dynamic_model_with_util`

Occurrences: 1

Context: ...from_pretrained(             "hf-internal-testing/ref_to_test_dynamic_model_with_util", trust_remote_code=True         )         self.a...

[View in documentation](test_modeling_auto.py_docs.md)

### `reloaded_model`

Occurrences: 20

Context: ...t the dynamic module is loaded only once.         reloaded_model = AutoModel.from_pretrained("hf-internal-testing/...

[View in documentation](test_modeling_auto.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...  SMALL_MODEL_IDENTIFIER,     RequestCounter,     require_torch,     slow, )  from ..bert.test_modeling_bert impo...

[View in documentation](test_modeling_auto.py_docs.md)

### `save_pretrained`

Occurrences: 7

Context: ...emporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)             model = AutoModel.from_pretr...

[View in documentation](test_modeling_auto.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...h class AutoModelTest(unittest.TestCase):     def setUp(self):         transformers.dynamic_module_utils....

[View in documentation](test_modeling_auto.py_docs.md)

### `tempfile`

Occurrences: 9

Context: ...under the License.  import copy import sys import tempfile import unittest from collections import OrderedDi...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_attr_not_existing`

Occurrences: 1

Context: ...self.assertEqual(counter.total_calls, 1)      def test_attr_not_existing(self):         from transformers.models.auto.auto...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_auto_backbone_from_pretrained`

Occurrences: 1

Context: ...True, out_features=["stage1"])      @slow     def test_auto_backbone_from_pretrained(self):         model = AutoBackbone.from_pretrain...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_auto_backbone_timm_model_from_pretrained`

Occurrences: 1

Context: ...l, BertForTokenClassification)      @slow     def test_auto_backbone_timm_model_from_pretrained(self):         # Configs can't be loaded for timm...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_cached_model_has_minimum_calls_to_head`

Occurrences: 1

Context: ...")      @unittest.skip("Failing on main")     def test_cached_model_has_minimum_calls_to_head(self):         # Make sure we have cached the mod...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_custom_model_patched_generation_inheritance`

Occurrences: 1

Context: ...l(_MODEL_MAPPING[BertConfig], GPT2Model)      def test_custom_model_patched_generation_inheritance(self):         """         Tests that our inherit...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_dynamic_model`

Occurrences: 8

Context: ... = AutoModel.from_pretrained("hf-internal-testing/test_dynamic_model")         # If remote code is disabled, we can't ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_dynamic_model_generation`

Occurrences: 1

Context: ...from_pretrained(             "hf-internal-testing/test_dynamic_model_generation", trust_remote_code=True         )         self.a...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_dynamic_model_with_util`

Occurrences: 3

Context: ... = AutoModel.from_pretrained("hf-internal-testing/test_dynamic_model_with_util", trust_remote_code=True)         self.assertEqua...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_identifier_from_model_type`

Occurrences: 1

Context: ..._parameters(only_trainable=True), 14410)      def test_from_identifier_from_model_type(self):         model = AutoModelWithLMHead.from_p...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_dynamic_model_conflict`

Occurrences: 1

Context: ...del mapping._extra_content[CustomConfig]      def test_from_pretrained_dynamic_model_conflict(self):         class NewModelConfigLocal(BertConf...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_dynamic_model_distant`

Occurrences: 1

Context: ...DEL_MAPPING._extra_content[CustomConfig]      def test_from_pretrained_dynamic_model_distant(self):         # If remote code is not set, we wi...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_dynamic_model_distant_with_ref`

Occurrences: 1

Context: ...del.__class__, reloaded_model.__class__)      def test_from_pretrained_dynamic_model_distant_with_ref(self):         model = AutoModel.from_pretrained(...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_dynamic_model_local`

Occurrences: 1

Context: ...assertIsInstance(model, FunnelBaseModel)      def test_from_pretrained_dynamic_model_local(self):         try:             AutoConfig.regist...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_dynamic_model_with_period`

Occurrences: 1

Context: ...    self.assertTrue(torch.equal(p1, p2))      def test_from_pretrained_dynamic_model_with_period(self):         # We used to have issues where rep...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_identifier`

Occurrences: 1

Context: ...odel.out_features, ["stage2", "stage4"])      def test_from_pretrained_identifier(self):         model = AutoModelWithLMHead.from_p...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_from_pretrained_with_tuple_values`

Occurrences: 1

Context: ..._parameters(only_trainable=True), 14410)      def test_from_pretrained_with_tuple_values(self):         # For the auto model mapping, Funn...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_lmhead_model_from_pretrained`

Occurrences: 1

Context: ...elf.assertEqual(len(value), 0)      @slow     def test_lmhead_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_for_causal_lm`

Occurrences: 1

Context: ...stance(model, BertForMaskedLM)      @slow     def test_model_for_causal_lm(self):         model_name = "openai-community/gpt...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_for_encoder_decoder_lm`

Occurrences: 1

Context: ...stance(model, BertForMaskedLM)      @slow     def test_model_for_encoder_decoder_lm(self):         model_name = "google-t5/t5-base"  ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_for_masked_lm`

Occurrences: 1

Context: ...stance(model, GPT2LMHeadModel)      @slow     def test_model_for_masked_lm(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_for_pretraining_from_pretrained`

Occurrences: 1

Context: ...oading_info["error_msgs"]), 0)      @slow     def test_model_for_pretraining_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...utils.TIME_OUT_REMOTE_CODE = 0      @slow     def test_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_model_with_dotted_name_and_relative_imports`

Occurrences: 1

Context: ...il: add the post_init() on the hub repo")     def test_model_with_dotted_name_and_relative_imports(self):         """         Test for issue #40496:...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_modeling_bert`

Occurrences: 1

Context: ...nter,     require_torch,     slow, )  from ..bert.test_modeling_bert import BertModelTester   sys.path.append(str(Path...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_module`

Occurrences: 2

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_module.custom_configuration`

Occurrences: 1

Context: ...__).parent.parent.parent.parent / "utils"))  from test_module.custom_configuration import CustomConfig  # noqa E402   if is_torch_av...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_module.custom_modeling`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from test_module.custom_modeling import CustomModel      from transformers import ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_new_model_registration`

Occurrences: 1

Context: ...al(model.__class__.__name__, "NewModel")      def test_new_model_registration(self):         AutoConfig.register("custom", Cust...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_question_answering_model_from_pretrained`

Occurrences: 1

Context: ...BertForSequenceClassification)      @slow     def test_question_answering_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_repo_not_found`

Occurrences: 1

Context: ...PING._extra_content[NewModelConfigLocal]      def test_repo_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_revision_not_found`

Occurrences: 1

Context: ...= AutoModel.from_pretrained("bert-base")      def test_revision_not_found(self):         with self.assertRaisesRegex(      ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_sequence_classification_model_from_pretrained`

Occurrences: 1

Context: ...l, T5ForConditionalGeneration)      @slow     def test_sequence_classification_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_table_question_answering_model_from_pretrained`

Occurrences: 1

Context: ...del, BertForQuestionAnswering)      @slow     def test_table_question_answering_model_from_pretrained(self):         model_name = "google/tapas-base"  ...

[View in documentation](test_modeling_auto.py_docs.md)

### `test_token_classification_model_from_pretrained`

Occurrences: 1

Context: ...el, TapasForQuestionAnswering)      @slow     def test_token_classification_model_from_pretrained(self):         model_name = "google-bert/bert-bas...

[View in documentation](test_modeling_auto.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...tion_auto import CONFIG_MAPPING from transformers.testing_utils import (     DUMMY_UNKNOWN_IDENTIFIER,     SMALL_...

[View in documentation](test_modeling_auto.py_docs.md)

### `timm`

Occurrences: 2

Context: ...ined(self):         # Configs can't be loaded for timm models         model = AutoBackbone.from_pretrain...

[View in documentation](test_modeling_auto.py_docs.md)

### `tiny_config`

Occurrences: 2

Context: ...ther config with the auto-API                     tiny_config = BertModelTester(self).get_config()             ...

[View in documentation](test_modeling_auto.py_docs.md)

### `tmp_dir`

Occurrences: 23

Context: ...l)          with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)      ...

[View in documentation](test_modeling_auto.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...              config = CustomConfig(**tiny_config.to_dict())                     model = auto_class.from_co...

[View in documentation](test_modeling_auto.py_docs.md)

### `torch`

Occurrences: 6

Context: ...# noqa E402   if is_torch_available():     import torch     from test_module.custom_modeling import Custo...

[View in documentation](test_modeling_auto.py_docs.md)

### `total_calls`

Occurrences: 2

Context: ...nter["HEAD"], 1)         self.assertEqual(counter.total_calls, 1)          # With a sharded checkpoint         ...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...t from pathlib import Path  import pytest  import transformers from transformers import BertConfig, GPT2Model, i...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers.models.auto.auto_factory`

Occurrences: 1

Context: ...   def test_attr_not_existing(self):         from transformers.models.auto.auto_factory import _LazyAutoMapping          _CONFIG_MAPPING_...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers.models.auto.configuration_auto`

Occurrences: 1

Context: ...rt BertConfig, GPT2Model, is_torch_available from transformers.models.auto.configuration_auto import CONFIG_MAPPING from transformers.testing_u...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers.models.auto.modeling_auto`

Occurrences: 1

Context: ...onAnswering,         TimmBackbone,     )     from transformers.models.auto.modeling_auto import (         MODEL_FOR_CAUSAL_LM_MAPPING,    ...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...uto.configuration_auto import CONFIG_MAPPING from transformers.testing_utils import (     DUMMY_UNKNOWN_IDENTIFIER,     SMALL_...

[View in documentation](test_modeling_auto.py_docs.md)

### `transformers_modules`

Occurrences: 1

Context: ...es: ModuleNotFoundError:         No module named 'transformers_modules.hf-internal-testing.remote_code_model_with_dots_v...

[View in documentation](test_modeling_auto.py_docs.md)

### `trust_remote_code`

Occurrences: 21

Context: ...   new_model = AutoModel.from_pretrained(tmp_dir, trust_remote_code=True)                 for p1, p2 in zip(model.par...

[View in documentation](test_modeling_auto.py_docs.md)

### `unexpected_keys`

Occurrences: 1

Context: ...YS = 7         self.assertEqual(len(loading_info["unexpected_keys"]), EXPECTED_NUM_OF_UNEXPECTED_KEYS)         self...

[View in documentation](test_modeling_auto.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...e.  import copy import sys import tempfile import unittest from collections import OrderedDict from pathlib ...

[View in documentation](test_modeling_auto.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ... model = AutoBackbone.from_pretrained("resnet18", use_timm_backbone=True)          with pytest.raises(ValueError):   ...

[View in documentation](test_modeling_auto.py_docs.md)

### `will`

Occurrences: 5

Context: ...nt(self):         # If remote code is not set, we will time out when asking whether to load the model.  ...

[View in documentation](test_modeling_auto.py_docs.md)

