# Keywords: test_modeling_dbrx.py

**File**: `tests/models/dbrx/test_modeling_dbrx.py`
**Keywords extracted**: 56

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ...uire_torch, slow  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxExperts`

Occurrences: 1

Context: ...t work with Dbrx models because of the forward of DbrxExperts where we chunk the experts.     # The issue is th...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxForCausalLM`

Occurrences: 2

Context: ...):     import torch      from transformers import DbrxForCausalLM, DbrxModel   class DbrxModelTester(CausalLMModelT...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxModel`

Occurrences: 3

Context: ...ch      from transformers import DbrxForCausalLM, DbrxModel   class DbrxModelTester(CausalLMModelTester):    ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxModelIntegrationTest`

Occurrences: 1

Context: ...ad_bin(self):         pass   @require_torch class DbrxModelIntegrationTest(unittest.TestCase):     @slow     def test_tiny_m...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxModelTest`

Occurrences: 1

Context: ...fn_config", "attn_config"]   @require_torch class DbrxModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `DbrxModelTester`

Occurrences: 2

Context: ...formers import DbrxForCausalLM, DbrxModel   class DbrxModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch DBRX model."""  import unittest  from transformer...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...h class DbrxModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = DbrxModelTester      @...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...():         base_model_class = DbrxModel      def __init__(         self,         parent,         clip_qkv=8...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...  ]             ]         )         torch.testing.assert_close(output[:, :3, :3], expected_slice, rtol=1e-4, ato...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...     hidden_dropout_prob=resid_pdrop,             attention_probs_dropout_prob=resid_pdrop,             initializer_range=initia...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `attn_config`

Occurrences: 2

Context: ...{"name": self.hidden_act},         }         self.attn_config = {             "clip_qkv": clip_qkv,            ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `attn_config_model_type`

Occurrences: 2

Context: ...   clip_qkv=8,         rope_theta=500000,         attn_config_model_type="",         moe_jitter_eps=0,         moe_loss_we...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = DbrxModel      def __init__(         self,     ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...testing_utils import require_torch, slow  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `clip_qkv`

Occurrences: 5

Context: ...f __init__(         self,         parent,         clip_qkv=8,         rope_theta=500000,         attn_config...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `config_args`

Occurrences: 2

Context: ...ta": rope_theta,         }      @property     def config_args(self):         return super().config_args + ["ffn...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...0]         vocab_size = model.vocab_size          expected_shape = torch.Size((1, 6, vocab_size))         self.ass...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ssertEqual(output.shape, expected_shape)          expected_slice = torch.tensor(             [                 [  ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `ffn_act_fn`

Occurrences: 1

Context: ..."model_type": ffn_config_model_type,             "ffn_act_fn": {"name": self.hidden_act},         }         se...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `ffn_config`

Occurrences: 2

Context: ...o we need to set that correctly here         self.ffn_config = {             "ffn_hidden_size": self.hidden_si...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `ffn_config_model_type`

Occurrences: 2

Context: ...  moe_num_experts=8,         moe_top_k=4,         ffn_config_model_type="",         initializer_range=0.02,         resid...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `ffn_hidden_size`

Occurrences: 1

Context: ...tly here         self.ffn_config = {             "ffn_hidden_size": self.hidden_size,             "hidden_size": 2 ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... "eitanturok/dbrx-tiny"         model = DbrxModel.from_pretrained(model_name)         self.assertIsNotNone(model)  ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...del_type,             "ffn_act_fn": {"name": self.hidden_act},         }         self.attn_config = {         ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ....__init__(             parent=parent,             hidden_dropout_prob=resid_pdrop,             attention_probs_dropout_...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...fn_config = {             "ffn_hidden_size": self.hidden_size,             "hidden_size": 2 * self.hidden_size,...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...op_k=4,         ffn_config_model_type="",         initializer_range=0.02,         resid_pdrop=0.0,         is_decoder...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...trained("Rocketknight1/dbrx-tiny-random")         input_ids = torch.tensor([[0, 1, 2, 3, 4, 5]])         outp...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...izer_range=0.02,         resid_pdrop=0.0,         is_decoder=True,         pad_token_id=0,     ):         # Ca...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...    def test_model_from_pretrained(self):         model_name = "eitanturok/dbrx-tiny"         model = DbrxMode...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = DbrxModelTester      @slow     def test_model_f...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...             "moe_top_k": moe_top_k,             "model_type": ffn_config_model_type,             "ffn_act_fn"...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `moe_jitter_eps`

Occurrences: 3

Context: ...00000,         attn_config_model_type="",         moe_jitter_eps=0,         moe_loss_weight=0.05,         moe_num_...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `moe_loss_weight`

Occurrences: 3

Context: ..._model_type="",         moe_jitter_eps=0,         moe_loss_weight=0.05,         moe_num_experts=8,         moe_top_...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `moe_num_experts`

Occurrences: 3

Context: ...tter_eps=0,         moe_loss_weight=0.05,         moe_num_experts=8,         moe_top_k=4,         ffn_config_model_...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `moe_top_k`

Occurrences: 3

Context: ...s_weight=0.05,         moe_num_experts=8,         moe_top_k=4,         ffn_config_model_type="",         init...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...resid_pdrop=0.0,         is_decoder=True,         pad_token_id=0,     ):         # Call parent init         supe...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch, slow  from ...causal_lm_tester import CausalLMMo...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `resid_pdrop`

Occurrences: 3

Context: ..._type="",         initializer_range=0.02,         resid_pdrop=0.0,         is_decoder=True,         pad_token_i...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...self,         parent,         clip_qkv=8,         rope_theta=500000,         attn_config_model_type="",       ...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...n="Dbrx models do not work with offload")     def test_cpu_offload(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...n="Dbrx models do not work with offload")     def test_disk_offload_bin(self):         pass   @require_torch class DbrxMo...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...n="Dbrx models do not work with offload")     def test_disk_offload_safetensors(self):         pass      @unittest.skip(reason="D...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...tester_class = DbrxModelTester      @slow     def test_model_from_pretrained(self):         model_name = "eitanturok/dbrx-tiny...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `test_tiny_model_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_tiny_model_logits(self):         model = DbrxForCausalLM.from_pretr...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch, slow  from ...causal_lm_tes...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import DbrxForCausalLM, Db...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...the PyTorch DBRX model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch, slow  from ...causal_lm_tes...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...ting suite for the PyTorch DBRX model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_dbrx.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...5]])         output = model(input_ids)[0]         vocab_size = model.vocab_size          expected_shape = torc...

[View in documentation](test_modeling_dbrx.py_docs.md)

