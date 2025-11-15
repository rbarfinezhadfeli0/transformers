# Keywords: test_modeling_trocr.py

**File**: `tests/models/trocr/test_modeling_trocr.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ConfigTester`

Occurrences: 2

Context: ...terMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMi...

[View in documentation](test_modeling_trocr.py_docs.md)

### `GenerationTesterMixin`

Occurrences: 2

Context: ...orch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTe...

[View in documentation](test_modeling_trocr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_trocr.py_docs.md)

### `ModelTesterMixin`

Occurrences: 2

Context: ... ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import Pi...

[View in documentation](test_modeling_trocr.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 2

Context: ...in, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch TrOCR model."""  import unittest  from transforme...

[View in documentation](test_modeling_trocr.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...erationTesterMixin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TrOCRDecoder, TrOCRFor...

[View in documentation](test_modeling_trocr.py_docs.md)

### `TrOCRConfig`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import TrOCRConfig from transformers.testing_utils import is_torch_a...

[View in documentation](test_modeling_trocr.py_docs.md)

### `TrOCRDecoder`

Occurrences: 3

Context: ...m transformers.models.trocr.modeling_trocr import TrOCRDecoder, TrOCRForCausalLM   @require_torch class TrOCRSta...

[View in documentation](test_modeling_trocr.py_docs.md)

### `TrOCRStandaloneDecoderModelTest`

Occurrences: 1

Context: ...return config, inputs_dict   @require_torch class TrOCRStandaloneDecoderModelTest(ModelTesterMixin, GenerationTesterMixin, Pipeline...

[View in documentation](test_modeling_trocr.py_docs.md)

### `TrOCRStandaloneDecoderModelTester`

Occurrences: 2

Context: ...RDecoder, TrOCRForCausalLM   @require_torch class TrOCRStandaloneDecoderModelTester:     def __init__(         self,         parent, ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... class TrOCRStandaloneDecoderModelTester:     def __init__(         self,         parent,         vocab_size...

[View in documentation](test_modeling_trocr.py_docs.md)

### `all_model_classes`

Occurrences: 1

Context: ...xin, PipelineTesterMixin, unittest.TestCase):     all_model_classes = (TrOCRDecoder, TrOCRForCausalLM) if is_torch_av...

[View in documentation](test_modeling_trocr.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...lf.decoder_seq_length], self.vocab_size)          attention_mask = None         if self.use_attention_mask:       ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `base_model_out_len`

Occurrences: 1

Context: ...oder_key_length = decoder_seq_length         self.base_model_out_len = 2         self.decoder_attention_idx = 1      d...

[View in documentation](test_modeling_trocr.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...f,         parent,         vocab_size=99,         batch_size=13,         d_model=16,         decoder_seq_lengt...

[View in documentation](test_modeling_trocr.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...on_embeddings=30,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         scope=None,   ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `config_and_inputs`

Occurrences: 4

Context: ...epare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_config_and_inputs()         config...

[View in documentation](test_modeling_trocr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...)         self.config_tester = ConfigTester(self, config_class=TrOCRConfig)      @unittest.skip(reason="Not yet ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `config_tester`

Occurrences: 2

Context: ...ModelTester(self, is_training=False)         self.config_tester = ConfigTester(self, config_class=TrOCRConfig)   ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `create_and_check_decoder_model_past`

Occurrences: 2

Context: ...g, input_ids, attention_mask, lm_labels)      def create_and_check_decoder_model_past(         self,         config,         input_ids,...

[View in documentation](test_modeling_trocr.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...    vocab_size=99,         batch_size=13,         d_model=16,         decoder_seq_length=7,         is_trai...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 6

Context: ...der_ffn_dim=32,         decoder_layers=2,         decoder_attention_heads=4,         max_position_embeddings=30,         pa...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_attention_idx`

Occurrences: 1

Context: ...         self.base_model_out_len = 2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):    ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 5

Context: ...s=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_layers=2,         decoder_att...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_key_length`

Occurrences: 1

Context: ...mbeddings          self.scope = None         self.decoder_key_length = decoder_seq_length         self.base_model_out_...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...t_token_id=2,         decoder_ffn_dim=32,         decoder_layers=2,         decoder_attention_heads=4,         max...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_seq_length`

Occurrences: 8

Context: ...       batch_size=13,         d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=T...

[View in documentation](test_modeling_trocr.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...use_cache=False,         use_labels=True,         decoder_start_token_id=2,         decoder_ffn_dim=32,         decoder_la...

[View in documentation](test_modeling_trocr.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         scope=None,     ):         self.parent...

[View in documentation](test_modeling_trocr.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..._size         self.d_model = d_model         self.hidden_size = d_model         self.num_hidden_layers = decode...

[View in documentation](test_modeling_trocr.py_docs.md)

### `ids_tensor`

Occurrences: 6

Context: ... ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTester...

[View in documentation](test_modeling_trocr.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...     def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch_size, self.decoder_seq_l...

[View in documentation](test_modeling_trocr.py_docs.md)

### `inputs_dict`

Occurrences: 2

Context: ...tion_mask, lm_labels = config_and_inputs          inputs_dict = {"input_ids": input_ids, "attention_mask": atte...

[View in documentation](test_modeling_trocr.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...r_seq_length=7,         is_training=True,         is_decoder=True,         use_attention_mask=True,         us...

[View in documentation](test_modeling_trocr.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...rOCRConfig from transformers.testing_utils import is_torch_available, require_torch, torch_device  from ...generation....

[View in documentation](test_modeling_trocr.py_docs.md)

### `is_training`

Occurrences: 4

Context: ...d_model=16,         decoder_seq_length=7,         is_training=True,         is_decoder=True,         use_attent...

[View in documentation](test_modeling_trocr.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...     output_from_no_past = model(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, p...

[View in documentation](test_modeling_trocr.py_docs.md)

### `lm_labels`

Occurrences: 5

Context: ... self.decoder_seq_length], vocab_size=2)          lm_labels = None         if self.use_labels:             lm...

[View in documentation](test_modeling_trocr.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...ers=2,         decoder_attention_heads=4,         max_position_embeddings=30,         pad_token_id=0,         bos_token_id=...

[View in documentation](test_modeling_trocr.py_docs.md)

### `model_tester`

Occurrences: 3

Context: ...able() else {}      def setUp(self):         self.model_tester = TrOCRStandaloneDecoderModelTester(self, is_trai...

[View in documentation](test_modeling_trocr.py_docs.md)

### `modeling_trocr`

Occurrences: 1

Context: ... import torch      from transformers.models.trocr.modeling_trocr import TrOCRDecoder, TrOCRForCausalLM   @require_...

[View in documentation](test_modeling_trocr.py_docs.md)

### `next_input_ids`

Occurrences: 4

Context: ...   # create hypothetical next token and extent to next_input_ids         next_tokens = ids_tensor((2, 1), config.v...

[View in documentation](test_modeling_trocr.py_docs.md)

### `next_tokens`

Occurrences: 3

Context: ...l next token and extent to next_input_ids         next_tokens = ids_tensor((2, 1), config.vocab_size - 1) + 1  ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tion_heads = decoder_attention_heads         self.num_attention_heads = decoder_attention_heads         self.eos_token_...

[View in documentation](test_modeling_trocr.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...l         self.hidden_size = d_model         self.num_hidden_layers = decoder_layers         self.decoder_layers = de...

[View in documentation](test_modeling_trocr.py_docs.md)

### `output_from_no_past`

Occurrences: 2

Context: ...ch.cat([input_ids, next_tokens], dim=-1)          output_from_no_past = model(next_input_ids)["last_hidden_state"]     ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `output_from_no_past_slice`

Occurrences: 2

Context: ...((1,), output_from_past.shape[-1]).item()         output_from_no_past_slice = output_from_no_past[:, next_input_ids.shape[-1]...

[View in documentation](test_modeling_trocr.py_docs.md)

### `output_from_past`

Occurrences: 3

Context: ...odel(next_input_ids)["last_hidden_state"]         output_from_past = model(next_tokens, past_key_values=past_key_val...

[View in documentation](test_modeling_trocr.py_docs.md)

### `output_from_past_slice`

Occurrences: 2

Context: ...shape[-1] - 1, random_slice_idx].detach()         output_from_past_slice = output_from_past[:, 0, random_slice_idx].detach...

[View in documentation](test_modeling_trocr.py_docs.md)

### `outputs_no_past`

Occurrences: 2

Context: ...outputs_use_cache_conf = model(input_ids)         outputs_no_past = model(input_ids, use_cache=False)          self...

[View in documentation](test_modeling_trocr.py_docs.md)

### `outputs_use_cache_conf`

Occurrences: 2

Context: ...utputs = model(input_ids, use_cache=True)         outputs_use_cache_conf = model(input_ids)         outputs_no_past = mode...

[View in documentation](test_modeling_trocr.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...ds=4,         max_position_embeddings=30,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](test_modeling_trocr.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...en(outputs) == len(outputs_no_past) + 1)          past_key_values = outputs["past_key_values"]          # create hy...

[View in documentation](test_modeling_trocr.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...RForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = {"text-generation": TrOCRForCausalLM} if is_tor...

[View in documentation](test_modeling_trocr.py_docs.md)

### `prepare_config_and_inputs`

Occurrences: 3

Context: ...2         self.decoder_attention_idx = 1      def prepare_config_and_inputs(self):         input_ids = ids_tensor([self.batch...

[View in documentation](test_modeling_trocr.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...e, output_from_no_past_slice, atol=1e-3)      def prepare_config_and_inputs_for_common(self):         config_and_inputs = self.prepare_c...

[View in documentation](test_modeling_trocr.py_docs.md)

### `random_slice_idx`

Occurrences: 3

Context: ...en_state"]          # select random slice         random_slice_idx = ids_tensor((1,), output_from_past.shape[-1]).it...

[View in documentation](test_modeling_trocr.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...sformers.testing_utils import is_torch_available, require_torch, torch_device  from ...generation.test_utils impo...

[View in documentation](test_modeling_trocr.py_docs.md)

### `run_common_tests`

Occurrences: 1

Context: ...def test_config(self):         self.config_tester.run_common_tests()      def test_decoder_model_past(self):        ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...eq_length         # For common tests         self.seq_length = self.decoder_seq_length         self.is_trainin...

[View in documentation](test_modeling_trocr.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ausalLM} if is_torch_available() else {}      def setUp(self):         self.model_tester = TrOCRStandalon...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...f test_inputs_embeds(self):         pass      def test_config(self):         self.config_tester.run_common_test...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_configuration_common`

Occurrences: 1

Context: ...n.test_utils import GenerationTesterMixin from ...test_configuration_common import ConfigTester from ...test_modeling_common ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_decoder_model_past`

Occurrences: 1

Context: ...   self.config_tester.run_common_tests()      def test_decoder_model_past(self):         config_and_inputs = self.model_tes...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_inputs_embeds`

Occurrences: 1

Context: ...ittest.skip(reason="Not yet implemented")     def test_inputs_embeds(self):         pass      def test_config(self):  ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_left_padding_compatibility`

Occurrences: 1

Context: ...t's not used enough to be worth fixing :)     def test_left_padding_compatibility(self):         pass ...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ..._configuration_common import ConfigTester from ...test_modeling_common import ModelTesterMixin, ids_tensor from ...test_...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...ommon import ModelTesterMixin, ids_tensor from ...test_pipeline_mixin import PipelineTesterMixin   if is_torch_availabl...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_retain_grad_hidden_states_attentions`

Occurrences: 1

Context: ...p(reason="Decoder cannot keep gradients")     def test_retain_grad_hidden_states_attentions(self):         return      @unittest.skip(reason=...

[View in documentation](test_modeling_trocr.py_docs.md)

### `test_utils`

Occurrences: 1

Context: ..., require_torch, torch_device  from ...generation.test_utils import GenerationTesterMixin from ...test_configu...

[View in documentation](test_modeling_trocr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...transformers import TrOCRConfig from transformers.testing_utils import is_torch_available, require_torch, torch_d...

[View in documentation](test_modeling_trocr.py_docs.md)

### `torch`

Occurrences: 3

Context: ...TesterMixin   if is_torch_available():     import torch      from transformers.models.trocr.modeling_troc...

[View in documentation](test_modeling_trocr.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...g_utils import is_torch_available, require_torch, torch_device  from ...generation.test_utils import GenerationT...

[View in documentation](test_modeling_trocr.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...he PyTorch TrOCR model."""  import unittest  from transformers import TrOCRConfig from transformers.testing_util...

[View in documentation](test_modeling_trocr.py_docs.md)

### `transformers.models.trocr.modeling_trocr`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.models.trocr.modeling_trocr import TrOCRDecoder, TrOCRForCausalLM   @require_...

[View in documentation](test_modeling_trocr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ittest  from transformers import TrOCRConfig from transformers.testing_utils import is_torch_available, require_torch, torch_d...

[View in documentation](test_modeling_trocr.py_docs.md)

### `unittest`

Occurrences: 5

Context: ...ing suite for the PyTorch TrOCR model."""  import unittest  from transformers import TrOCRConfig from transf...

[View in documentation](test_modeling_trocr.py_docs.md)

### `use_attention_mask`

Occurrences: 4

Context: ...s_training=True,         is_decoder=True,         use_attention_mask=True,         use_cache=False,         use_labels...

[View in documentation](test_modeling_trocr.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...er=True,         use_attention_mask=True,         use_cache=False,         use_labels=True,         decoder_s...

[View in documentation](test_modeling_trocr.py_docs.md)

### `use_labels`

Occurrences: 4

Context: ...ntion_mask=True,         use_cache=False,         use_labels=True,         decoder_start_token_id=2,         d...

[View in documentation](test_modeling_trocr.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...f __init__(         self,         parent,         vocab_size=99,         batch_size=13,         d_model=16,   ...

[View in documentation](test_modeling_trocr.py_docs.md)

