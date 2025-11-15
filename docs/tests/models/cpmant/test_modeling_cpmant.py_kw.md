# Keywords: test_modeling_cpmant.py

**File**: `tests/models/cpmant/test_modeling_cpmant.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...h_device from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntConfig`

Occurrences: 3

Context: ...ort torch      from transformers import (         CpmAntConfig,         CpmAntForCausalLM,         CpmAntModel, ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntForCausalLMlIntegrationTest`

Occurrences: 1

Context: ...ice, rtol=1e-2, atol=1e-2)   @require_torch class CpmAntForCausalLMlIntegrationTest(unittest.TestCase):     @tooslow     def test_inf...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntModel`

Occurrences: 5

Context: ... CpmAntConfig,         CpmAntForCausalLM,         CpmAntModel,         CpmAntTokenizer,     )   @require_torch ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntModelIntegrationTest`

Occurrences: 1

Context: ...head_model(config, inputs)   @require_torch class CpmAntModelIntegrationTest(unittest.TestCase):     @tooslow     def test_inf...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class CpmAntModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntModelTester`

Occurrences: 2

Context: ...    CpmAntTokenizer,     )   @require_torch class CpmAntModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `CpmAntTokenizer`

Occurrences: 5

Context: ...  CpmAntForCausalLM,         CpmAntModel,         CpmAntTokenizer,     )   @require_torch class CpmAntModelTester: ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OpenBMB Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch CPMAnt model."""  import unittest  from transform...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CpmAntModel, CpmAntFor...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...  @require_torch class CpmAntModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `all_generative_model_classes`

Occurrences: 1

Context: ...smatches when using `generate` -- TODO @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {"fea...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (CpmAntModel, CpmAntForCausalLM) if is_torch_av...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...0576, -5.9577]]],         )         torch.testing.assert_close(hidden_states[:, :3, :3], expected_slice, rtol=1e...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...(**model_inputs)         output_texts = tokenizer.batch_decode(token_ids)         self.assertEqual(expected_outp...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f __init__(         self,         parent,         batch_size=2,         seq_length=8,         is_training=True...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=CpmAntConfig)      def test_config(self):        ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = CpmAntModelTester(self)         self.config_tester = ConfigTester(self, config_class=CpmAntConfig)  ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `create_and_check_cpmant_model`

Occurrences: 2

Context: ... return_dict=self.return_dict,         )      def create_and_check_cpmant_model(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `create_and_check_lm_head_model`

Occurrences: 2

Context: ...e, self.seq_length, config.hidden_size))      def create_and_check_lm_head_model(self, config, input_ids, *args):         model = ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `dim_ff`

Occurrences: 1

Context: ...ntion_heads=self.num_attention_heads,             dim_ff=self.intermediate_size,             position_bias...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `expected_output`

Occurrences: 4

Context: ...ned(model_path)         texts = "今天天气不错，"         expected_output = "今天天气不错，阳光明媚，我和妈妈一起去超市买东西。\n在超市里，我看到了一个很好玩的玩具，它...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ates = model(**inputs).last_hidden_state          expected_slice = torch.tensor(             [[[6.1708, 5.9244, 1....

[View in documentation](test_modeling_cpmant.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ..."openbmb/cpm-ant-10b"         model = CpmAntModel.from_pretrained(model_path)         tokenizer = CpmAntTokenizer.f...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...t_ids["use_cache"] = False          config = self.get_config()          return (config, input_ids)      def ge...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...c_token_ids=False,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_atte...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...el.to(torch_device)         model.eval()          hidden_states = model(**input_ids).last_hidden_state          s...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `ids_tensor`

Occurrences: 2

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `init_std`

Occurrences: 5

Context: ... prompt_types=8,         segment_types=8,         init_std=0.02,         return_dict=True,     ):         se...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...     unittest.skip(reason="CPMAnt doesn't support input_embeds.")(self.test_inputs_embeds)      def test_retain_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...     def prepare_config_and_inputs(self):         input_ids = {}         input_ids["input_ids"] = ids_tensor(...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...nfig_and_inputs_for_common(self):         config, inputs_dict = self.prepare_config_and_inputs()         return...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._layers=2,         num_attention_heads=4,         intermediate_size=37,         num_buckets=32,         max_distance=...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ... unittest  from transformers.testing_utils import is_torch_available, require_torch, tooslow  from ...generation.test_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...      batch_size=2,         seq_length=8,         is_training=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...val()          hidden_states = model(**input_ids).last_hidden_state          self.parent.assertEqual(hidden_states.sh...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `max_distance`

Occurrences: 4

Context: ...rmediate_size=37,         num_buckets=32,         max_distance=128,         prompt_length=8,         prompt_type...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...的玩具，它的名字叫“机器人”。它有一个圆圆的脑袋，两只圆圆的眼睛，还有一个圆圆的"         model_inputs = tokenizer(texts, return_tensors="pt")         t...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `model_output`

Occurrences: 2

Context: ..."].to(torch_device)         model.eval()          model_output = model(**input_ids)         self.parent.assertEq...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `model_path`

Occurrences: 12

Context: ...asked_lm(self):         texts = "今天天气真好！"         model_path = "openbmb/cpm-ant-10b"         model = CpmAntMod...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `model_tester`

Occurrences: 5

Context: ...ddings = False      def setUp(self):         self.model_tester = CpmAntModelTester(self)         self.config_tes...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...den_size=32,         num_hidden_layers=2,         num_attention_heads=4,         intermediate_size=37,         num_buck...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `num_buckets`

Occurrences: 4

Context: ...on_heads=4,         intermediate_size=37,         num_buckets=32,         max_distance=128,         prompt_leng...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_attention_heads=4,         interme...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `output_texts`

Occurrences: 4

Context: ...oken_ids = model.generate(**model_inputs)         output_texts = tokenizer.batch_decode(token_ids)         self....

[View in documentation](test_modeling_cpmant.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ... @gante     all_generative_model_classes = ()     pipeline_model_mapping = (         {"feature-extraction": CpmAntModel, "...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `position_bias_max_distance`

Occurrences: 1

Context: ...on_bias_num_buckets=self.num_buckets,             position_bias_max_distance=self.max_distance,             prompt_types=self....

[View in documentation](test_modeling_cpmant.py_docs.md)

### `position_bias_num_buckets`

Occurrences: 1

Context: ...       dim_ff=self.intermediate_size,             position_bias_num_buckets=self.num_buckets,             position_bias_max_d...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 4

Context: ...d         self.return_dict = return_dict      def prepare_config_and_inputs(self):         input_ids = {}         input_ids["...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...types * config.prompt_length),         )      def prepare_config_and_inputs_for_common(self):         config, inputs_dict = self.prepare...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `prompt_length`

Occurrences: 6

Context: ...num_buckets=32,         max_distance=128,         prompt_length=8,         prompt_types=8,         segment_types=...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `prompt_types`

Occurrences: 6

Context: ...ax_distance=128,         prompt_length=8,         prompt_types=8,         segment_types=8,         init_std=0.02...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `require_torch`

Occurrences: 5

Context: ...sformers.testing_utils import is_torch_available, require_torch, tooslow  from ...generation.test_utils import to...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...  segment_types=8,         init_std=0.02,         return_dict=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...ned(model_path)         inputs = tokenizer(texts, return_tensors="pt")         hidden_states = model(**inputs).las...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_inputs_embeds(self):         unit...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `segment_types`

Occurrences: 5

Context: ... prompt_length=8,         prompt_types=8,         segment_types=8,         init_std=0.02,         return_dict=Tru...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...lf,         parent,         batch_size=2,         seq_length=8,         is_training=True,         use_token_ty...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...False     test_resize_embeddings = False      def setUp(self):         self.model_tester = CpmAntModelTes...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_batch_generation`

Occurrences: 1

Context: ...ected_output, output_texts)      @tooslow     def test_batch_generation(self):         model_path = "openbmb/cpm-ant-10b"...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...gTester(self, config_class=CpmAntConfig)      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...generation.test_utils import torch_device from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_cpmant_lm_head_model`

Occurrences: 1

Context: ...e_and_check_cpmant_model(config, inputs)      def test_cpmant_lm_head_model(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_cpmant_model`

Occurrences: 1

Context: ...st_retain_grad_hidden_states_attentions)      def test_cpmant_model(self):         config, inputs = self.model_tester...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_inference_causal`

Occurrences: 1

Context: ...tionTest(unittest.TestCase):     @tooslow     def test_inference_causal(self):         texts = "今天天气真好！"         model_pa...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_inference_masked_lm`

Occurrences: 1

Context: ...tionTest(unittest.TestCase):     @tooslow     def test_inference_masked_lm(self):         texts = "今天天气真好！"         model_pa...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_inputs_embeds`

Occurrences: 2

Context: ...   self.config_tester.run_common_tests()      def test_inputs_embeds(self):         unittest.skip(reason="CPMAnt doesn...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ... else {}     )      test_missing_keys = False     test_mismatched_shapes = False     test_resize_embeddings = False      d...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_missing_keys`

Occurrences: 1

Context: ...salLM} if is_torch_available() else {}     )      test_missing_keys = False     test_mismatched_shapes = False     te...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...ys = False     test_mismatched_shapes = False     test_resize_embeddings = False      def setUp(self):         self.model_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 2

Context: ...input_embeds.")(self.test_inputs_embeds)      def test_retain_grad_hidden_states_attentions(self):         unittest.skip(             "CPMAnt...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_simple_generation`

Occurrences: 1

Context: ...lice, rtol=1e-2, atol=1e-2)      @tooslow     def test_simple_generation(self):         model_path = "openbmb/cpm-ant-10b"...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ...lable, require_torch, tooslow  from ...generation.test_utils import torch_device from ...test_configuration_co...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Ant model."""  import unittest  from transformers.testing_utils import is_torch_available, require_torch, tooslow...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...s = tokenizer(texts, return_tensors="pt")         token_ids = model.generate(**model_inputs)         output_t...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import (         CpmAntCon...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...ch, tooslow  from ...generation.test_utils import torch_device from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...e PyTorch CPMAnt model."""  import unittest  from transformers.testing_utils import is_torch_available, require_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...e PyTorch CPMAnt model."""  import unittest  from transformers.testing_utils import is_torch_available, require_torch, tooslow...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ng suite for the PyTorch CPMAnt model."""  import unittest  from transformers.testing_utils import is_torch_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ....vocab_size).type(torch.int32)         input_ids["use_cache"] = False          config = self.get_config()    ...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `use_input_mask`

Occurrences: 3

Context: ...g=True,         use_token_type_ids=False,         use_input_mask=False,         use_labels=False,         use_mc_t...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ..._ids=False,         use_input_mask=False,         use_labels=False,         use_mc_token_ids=False,         vo...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `use_mc_token_ids`

Occurrences: 3

Context: ...put_mask=False,         use_labels=False,         use_mc_token_ids=False,         vocab_size=99,         hidden_size...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...  seq_length=8,         is_training=True,         use_token_type_ids=False,         use_input_mask=False,         use_...

[View in documentation](test_modeling_cpmant.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ls=False,         use_mc_token_ids=False,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_cpmant.py_docs.md)

