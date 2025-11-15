# Keywords: test_modeling_evolla.py

**File**: `tests/models/evolla/test_modeling_evolla.py`
**Keywords extracted**: 127

---

## Keyword Index

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...ed import parameterized  from transformers import BitsAndBytesConfig, EvollaConfig, is_torch_available from transforme...

[View in documentation](test_modeling_evolla.py_docs.md)

### `ConfigTester`

Occurrences: 2

Context: ...vice, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EA...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaConfig`

Occurrences: 3

Context: ...zed  from transformers import BitsAndBytesConfig, EvollaConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaForProteinText2Text`

Occurrences: 7

Context: ...):     import torch      from transformers import EvollaForProteinText2Text, EvollaModel, EvollaProcessor   class EvollaModel...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaModel`

Occurrences: 7

Context: ...om transformers import EvollaForProteinText2Text, EvollaModel, EvollaProcessor   class EvollaModelTester:     d...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaModelIntegrationTest`

Occurrences: 1

Context: ..._grads(self):         pass   @require_torch class EvollaModelIntegrationTest(TestCasePlus):     def _prepare_for_inputs(self):...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class EvollaModelTest(ModelTesterMixin, PipelineTesterMixin, unittest.T...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaModelTester`

Occurrences: 2

Context: ...inText2Text, EvollaModel, EvollaProcessor   class EvollaModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `EvollaProcessor`

Occurrences: 2

Context: ...rs import EvollaForProteinText2Text, EvollaModel, EvollaProcessor   class EvollaModelTester:     def __init__(     ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_evolla.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ...AGER_MATCHES_SDPA_INFERENCE_PARAMETERIZATION,     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) fro...

[View in documentation](test_modeling_evolla.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...ention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Evolla model."""  import unittest from functools ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...t(ModelTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EvollaModel, EvollaFor...

[View in documentation](test_modeling_evolla.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     TestCasePlus,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...vollaProcessor   class EvollaModelTester:     def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_evolla.py_docs.md)

### `_prepare_for_class`

Occurrences: 3

Context: ...urn self.model_tester.is_encoder_decoder      def _prepare_for_class(self, inputs_dict, model_class, return_labels=Fal...

[View in documentation](test_modeling_evolla.py_docs.md)

### `_prepare_for_inputs`

Occurrences: 2

Context: ...EvollaModelIntegrationTest(TestCasePlus):     def _prepare_for_inputs(self):         aa_seq = "MLLEETLKSCPIVKRGKYHYFIHP...

[View in documentation](test_modeling_evolla.py_docs.md)

### `aa_seq`

Occurrences: 3

Context: ...Plus):     def _prepare_for_inputs(self):         aa_seq = "MLLEETLKSCPIVKRGKYHYFIHPISDGVPLVEPKLLREVATRIIK...

[View in documentation](test_modeling_evolla.py_docs.md)

### `aligner_ffn_mult`

Occurrences: 5

Context: ...ers=1,  # sequence aligner num add layers         aligner_ffn_mult=1,  # sequence aligner ffn mult         use_input...

[View in documentation](test_modeling_evolla.py_docs.md)

### `aligner_num_add_layers`

Occurrences: 5

Context: ...ler_heads=2,  # sequence compressor heads         aligner_num_add_layers=1,  # sequence aligner num add layers         ali...

[View in documentation](test_modeling_evolla.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (EvollaModel, EvollaForProteinText2Text) if is_...

[View in documentation](test_modeling_evolla.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...esult = model(             input_ids,             attention_mask=input_mask,             protein_input_ids=protein...

[View in documentation](test_modeling_evolla.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._sample=False)         generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...f __init__(         self,         parent,         batch_size=1,         is_training=False,         text_seq_le...

[View in documentation](test_modeling_evolla.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ... model."""  import unittest from functools import cached_property  from parameterized import parameterized  from tr...

[View in documentation](test_modeling_evolla.py_docs.md)

### `config_and_inputs`

Occurrences: 10

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         (confi...

[View in documentation](test_modeling_evolla.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=EvollaConfig, hidden_size=37)      @property     ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...del_tester = EvollaModelTester(self)         self.config_tester = ConfigTester(self, config_class=EvollaConfig, h...

[View in documentation](test_modeling_evolla.py_docs.md)

### `create_and_check_model`

Occurrences: 3

Context: ...f_mult=self.resampler_ff_mult,         )      def create_and_check_model(         self,         config,         input_ids,...

[View in documentation](test_modeling_evolla.py_docs.md)

### `create_and_check_model_gen`

Occurrences: 3

Context: ..., input_ids.shape[1], self.hidden_size))      def create_and_check_model_gen(         self,         config,         input_ids,...

[View in documentation](test_modeling_evolla.py_docs.md)

### `default_processor`

Occurrences: 2

Context: ...formation, messages      @cached_property     def default_processor(self):         return EvollaProcessor.from_pretra...

[View in documentation](test_modeling_evolla.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ntization_config=quantization_config,             device_map=torch_device,         )         generated_ids = m...

[View in documentation](test_modeling_evolla.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds = model.generate(**inputs, max_new_tokens=100, do_sample=False)         generated_text = processor.batch_d...

[View in documentation](test_modeling_evolla.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...t_processor(self):         return EvollaProcessor.from_pretrained("westlake-repl/Evolla-10B-hf")      @require_bits...

[View in documentation](test_modeling_evolla.py_docs.md)

### `functools`

Occurrences: 1

Context: ...he PyTorch Evolla model."""  import unittest from functools import cached_property  from parameterized import...

[View in documentation](test_modeling_evolla.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...       device_map=torch_device,         )         generated_ids = model.generate(**inputs, max_new_tokens=100, do...

[View in documentation](test_modeling_evolla.py_docs.md)

### `generated_text`

Occurrences: 3

Context: ...uts, max_new_tokens=100, do_sample=False)         generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_evolla.py_docs.md)

### `get_config`

Occurrences: 2

Context: ... self.protein_seq_length])          config = self.get_config()         return (config, text_input_ids, text_in...

[View in documentation](test_modeling_evolla.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...length=10,         protein_vocab_size=20,         hidden_size=4,  # llama hidden size         intermediate_size...

[View in documentation](test_modeling_evolla.py_docs.md)

### `ids_tensor`

Occurrences: 3

Context: ...RENCE_PARAMETERIZATION,     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) from ...test_pipeli...

[View in documentation](test_modeling_evolla.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...heck_model(         self,         config,         input_ids,         input_mask,         protein_input_ids,  ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `input_mask`

Occurrences: 4

Context: ... self,         config,         input_ids,         input_mask,         protein_input_ids,         protein_input...

[View in documentation](test_modeling_evolla.py_docs.md)

### `inputs_dict`

Occurrences: 17

Context: ..., protein_input_mask) = config_and_inputs         inputs_dict = {             "input_ids": text_input_ids,     ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...      hidden_size=4,  # llama hidden size         intermediate_size=7,  # llama intermediate size         num_hidden_...

[View in documentation](test_modeling_evolla.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ....is_training = is_training      @property     def is_encoder_decoder(self):         return False      def prepare_conf...

[View in documentation](test_modeling_evolla.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...sformers import BitsAndBytesConfig, EvollaConfig, is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_modeling_evolla.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...lf,         parent,         batch_size=1,         is_training=False,         text_seq_length=20,         text_v...

[View in documentation](test_modeling_evolla.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...         )         self.parent.assertEqual(result.last_hidden_state.shape, (batch_size, input_ids.shape[1], self.hidd...

[View in documentation](test_modeling_evolla.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...in_attention_mask=protein_input_mask,             max_length=self.seq_length + 2,         )      def prepare_c...

[View in documentation](test_modeling_evolla.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=100, do_sample=False)         generated_text = pr...

[View in documentation](test_modeling_evolla.py_docs.md)

### `messages_list`

Occurrences: 1

Context: ...processor         inputs = processor(             messages_list=[messages], proteins=[protein_information], retur...

[View in documentation](test_modeling_evolla.py_docs.md)

### `model_class`

Occurrences: 13

Context: ...er      def _prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = supe...

[View in documentation](test_modeling_evolla.py_docs.md)

### `model_tester`

Occurrences: 15

Context: ...maxDiff = None      def setUp(self):         self.model_tester = EvollaModelTester(self)         self.config_tes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...)             model.eval()             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_evolla.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...m_hidden_layers=1,  # llama hidden layers         num_attention_heads=2,  # llama attention heads         num_key_value...

[View in documentation](test_modeling_evolla.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...ediate_size=7,  # llama intermediate size         num_hidden_layers=1,  # llama hidden layers         num_attention_h...

[View in documentation](test_modeling_evolla.py_docs.md)

### `num_key_value_heads`

Occurrences: 5

Context: ...tention_heads=2,  # llama attention heads         num_key_value_heads=2,  # llama key value heads         protein_hidde...

[View in documentation](test_modeling_evolla.py_docs.md)

### `num_proteins`

Occurrences: 7

Context: ...rn False      def prepare_config_and_inputs(self, num_proteins=None):         batch_size = num_proteins if num_p...

[View in documentation](test_modeling_evolla.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_evolla.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...ttest from functools import cached_property  from parameterized import parameterized  from transformers import Bi...

[View in documentation](test_modeling_evolla.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...einText2Text) if is_torch_available() else ()     pipeline_model_mapping = {"feature-extraction": EvollaModel} if is_torch...

[View in documentation](test_modeling_evolla.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 6

Context: ...oder_decoder(self):         return False      def prepare_config_and_inputs(self, num_proteins=None):         batch_size = nu...

[View in documentation](test_modeling_evolla.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 4

Context: ...ax_length=self.seq_length + 2,         )      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_attention_mask`

Occurrences: 5

Context: ... protein_input_ids=protein_input_ids,             protein_attention_mask=protein_input_mask,         )         self.parent...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_encoder`

Occurrences: 2

Context: ...val()             protein_encoder_outputs = model.protein_encoder.model(**protein_information, return_dict=True)   ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_encoder_config`

Occurrences: 1

Context: ...g(self):         return EvollaConfig(             protein_encoder_config={                 "vocab_size": self.protein_voca...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_encoder_outputs`

Occurrences: 4

Context: ...orch_device)             model.eval()             protein_encoder_outputs = model.protein_encoder.model(**protein_informati...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_hidden_size`

Occurrences: 4

Context: ...y_value_heads=2,  # llama key value heads         protein_hidden_size=8,  # protein encoder hidden size         protein...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_information`

Occurrences: 8

Context: ...ommon()         config.return_dict = True         protein_information = {             "input_ids": inputs_dict["protein...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_input_ids`

Occurrences: 13

Context: ....text_seq_length], self.text_vocab_size)          protein_input_ids = ids_tensor([batch_size, self.protein_seq_length...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_input_mask`

Occurrences: 8

Context: ...k([batch_size, self.text_seq_length])             protein_input_mask = random_attention_mask([batch_size, self.protein...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_intermediate_size`

Occurrences: 4

Context: ...ads=4,  # protein encoder attention heads         protein_intermediate_size=11,  # protein encoder intermediate size         ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_num_attention_heads`

Occurrences: 4

Context: ...ayers=1,  # protein encoder hidden layers         protein_num_attention_heads=4,  # protein encoder attention heads         pro...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_num_hidden_layers`

Occurrences: 4

Context: ...en_size=8,  # protein encoder hidden size         protein_num_hidden_layers=1,  # protein encoder hidden layers         prote...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_seq_length`

Occurrences: 5

Context: ...q_length=20,         text_vocab_size=100,         protein_seq_length=10,         protein_vocab_size=20,         hidden...

[View in documentation](test_modeling_evolla.py_docs.md)

### `protein_vocab_size`

Occurrences: 5

Context: ..._size=100,         protein_seq_length=10,         protein_vocab_size=20,         hidden_size=4,  # llama hidden size  ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `quantization_config`

Occurrences: 3

Context: ...gpu is small so using quantization to fit         quantization_config = BitsAndBytesConfig(             load_in_4bit=Tr...

[View in documentation](test_modeling_evolla.py_docs.md)

### `random_attention_mask`

Occurrences: 3

Context: ...ZATION,     ModelTesterMixin,     ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...mers.testing_utils import (     TestCasePlus,     require_bitsandbytes,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_evolla.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...(     TestCasePlus,     require_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...test_conf...

[View in documentation](test_modeling_evolla.py_docs.md)

### `resampler_depth`

Occurrences: 5

Context: ...ff_mult=1,  # sequence compressor ff mult         resampler_depth=2,  # sequence compressor depth         resampler...

[View in documentation](test_modeling_evolla.py_docs.md)

### `resampler_dim_head`

Occurrences: 5

Context: ...ler_depth=2,  # sequence compressor depth         resampler_dim_head=4,  # sequence compressor dim head         resamp...

[View in documentation](test_modeling_evolla.py_docs.md)

### `resampler_ff_mult`

Occurrences: 5

Context: ...nts=7,  # sequence compressor num latents         resampler_ff_mult=1,  # sequence compressor ff mult         resampl...

[View in documentation](test_modeling_evolla.py_docs.md)

### `resampler_heads`

Occurrences: 5

Context: ...m_head=4,  # sequence compressor dim head         resampler_heads=2,  # sequence compressor heads         aligner_n...

[View in documentation](test_modeling_evolla.py_docs.md)

### `resampler_num_latents`

Occurrences: 5

Context: ...=11,  # protein encoder intermediate size         resampler_num_latents=7,  # sequence compressor num latents         res...

[View in documentation](test_modeling_evolla.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...are_config_and_inputs_for_common()         config.return_dict = True         protein_information = {           ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `return_labels`

Occurrences: 4

Context: ...prepare_for_class(self, inputs_dict, model_class, return_labels=False):         inputs_dict = super()._prepare_fo...

[View in documentation](test_modeling_evolla.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._list=[messages], proteins=[protein_information], return_tensors="pt", padding="longest"         ).to(torch_device...

[View in documentation](test_modeling_evolla.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_model_single_protein(self):      ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...lf.text_vocab_size = text_vocab_size         self.seq_length = text_seq_length          self.hidden_size = hid...

[View in documentation](test_modeling_evolla.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ze_embeddings = False     maxDiff = None      def setUp(self):         self.model_tester = EvollaModelTes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)          self.assertIn("This protein", gene...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...           self.all_model_classes = orig      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_eager_matches_sdpa_inference`

Occurrences: 1

Context: ...ich is currently not done in this test.")     def test_eager_matches_sdpa_inference(self):         pass      @unittest.skip("Evolla d...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...support eager attention implementation.")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip(         ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_flex_attention_with_grads`

Occurrences: 1

Context: ...ich is currently not done in this test.")     def test_flex_attention_with_grads(self):         pass   @require_torch class Evolla...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_generate_multiple_proteins`

Occurrences: 1

Context: ..._and_check_model_gen(*config_and_inputs)      def test_generate_multiple_proteins(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_generate_single_protein`

Occurrences: 1

Context: ..._model(*config_and_inputs, batch_size=2)      def test_generate_single_protein(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_generation_tester_mixin_inheritance`

Occurrences: 1

Context: ...tance, causing this check to fail."     )     def test_generation_tester_mixin_inheritance(self):         pass      @unittest.skip("Evolla r...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_inference_natural_language_protein_reasoning`

Occurrences: 1

Context: ...hf")      @require_bitsandbytes     @slow     def test_inference_natural_language_protein_reasoning(self):         protein_information, messages = se...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_model_multiple_proteins`

Occurrences: 1

Context: ..._model(*config_and_inputs, batch_size=1)      def test_model_multiple_proteins(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 2

Context: ...           )          return inputs_dict      def test_model_outputs_equivalence(self):         try:             orig = self.all_m...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_model_single_protein`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_model_single_protein(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import (     TEST_EAGER_MATCHES_SDPA_INFERENCE_PA...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ... ids_tensor,     random_attention_mask, ) from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_protein_encoder_output`

Occurrences: 1

Context: ...nt(model_class, protein_encoder_outputs)      def test_protein_encoder_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_resize_embeddings`

Occurrences: 1

Context: ...EvollaModel} if is_torch_available() else {}      test_resize_embeddings = False     maxDiff = None      def setUp(self): ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_saprot_output`

Occurrences: 1

Context: ..._and_check_model_gen(*config_and_inputs)      def test_saprot_output(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_evolla.py_docs.md)

### `test_single_forward`

Occurrences: 1

Context: ...nt(model_class, protein_encoder_outputs)      def test_single_forward(self):         config, inputs_dict = self.model_t...

[View in documentation](test_modeling_evolla.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...vollaConfig, is_torch_available from transformers.testing_utils import (     TestCasePlus,     require_bitsandbyt...

[View in documentation](test_modeling_evolla.py_docs.md)

### `text_input_ids`

Occurrences: 4

Context: ...proteins is not None else self.batch_size         text_input_ids = ids_tensor([batch_size, self.text_seq_length], ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `text_input_mask`

Occurrences: 4

Context: ...ize)          if self.use_input_mask:             text_input_mask = random_attention_mask([batch_size, self.text_se...

[View in documentation](test_modeling_evolla.py_docs.md)

### `text_seq_length`

Occurrences: 6

Context: ... batch_size=1,         is_training=False,         text_seq_length=20,         text_vocab_size=100,         protein_...

[View in documentation](test_modeling_evolla.py_docs.md)

### `text_vocab_size`

Occurrences: 5

Context: ...aining=False,         text_seq_length=20,         text_vocab_size=100,         protein_seq_length=10,         prote...

[View in documentation](test_modeling_evolla.py_docs.md)

### `torch`

Occurrences: 4

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers import EvollaForProteinTex...

[View in documentation](test_modeling_evolla.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...re_bitsandbytes,     require_torch,     slow,     torch_device, )  from ...test_configuration_common import Conf...

[View in documentation](test_modeling_evolla.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ty  from parameterized import parameterized  from transformers import BitsAndBytesConfig, EvollaConfig, is_torch...

[View in documentation](test_modeling_evolla.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ytesConfig, EvollaConfig, is_torch_available from transformers.testing_utils import (     TestCasePlus,     require_bitsandbyt...

[View in documentation](test_modeling_evolla.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ng suite for the PyTorch Evolla model."""  import unittest from functools import cached_property  from param...

[View in documentation](test_modeling_evolla.py_docs.md)

### `use_input_mask`

Occurrences: 4

Context: ..._ffn_mult=1,  # sequence aligner ffn mult         use_input_mask=True,     ):         self.parent = parent        ...

[View in documentation](test_modeling_evolla.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...        protein_encoder_config={                 "vocab_size": self.protein_vocab_size,                 "hidde...

[View in documentation](test_modeling_evolla.py_docs.md)

