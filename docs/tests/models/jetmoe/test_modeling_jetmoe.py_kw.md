# Keywords: test_modeling_jetmoe.py

**File**: `tests/models/jetmoe/test_modeling_jetmoe.py`
**Keywords extracted**: 74

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...unittest  import pytest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 JetMoe AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `JetMoe`

Occurrences: 3

Context: ...# Copyright 2024 JetMoe AI and The HuggingFace Inc. team. All rights rese...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `JetMoeIntegrationTest`

Occurrences: 1

Context: ...ot support right padding")   @require_torch class JetMoeIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `JetMoeModel`

Occurrences: 2

Context: ...rmers import (         JetMoeForCausalLM,         JetMoeModel,     )   class JetMoeModelTester(CausalLMModelTes...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `JetMoeModelTest`

Occurrences: 1

Context: ...        self.scope = scope   @require_torch class JetMoeModelTest(CausalLMModelTest, unittest.TestCase):     test_m...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `JetMoeModelTester`

Occurrences: 2

Context: ...oeForCausalLM,         JetMoeModel,     )   class JetMoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch JetMoe model."""  import unittest  import pytest ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class JetMoeModelTest(CausalLMModelTest, unittest.TestCase):     test_mismatched_shapes = False     test_cpu...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...:         base_model_class = JetMoeModel      def __init__(         self,         parent,         batch_size...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...1.7472, -1.8647, -1.8547]])         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = JetMoeModel      def __init__(         self,   ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=10, temperature=0)         text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...f __init__(         self,         parent,         batch_size=13,         seq_length=7,         is_training=Tru...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...oeForCausalLM.from_pretrained("jetmoe/jetmoe-8b", device_map="auto", torch_dtype=torch.bfloat16)         input...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...lash_attn     @require_torch_gpu     @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...310, 2834, 338]         model = JetMoeForCausalLM.from_pretrained("jetmoe/jetmoe-8b", device_map="auto", torch_dtyp...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=10, te...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...channels=8,         intermediate_size=37,         hidden_act="silu",         num_local_experts=4,         num_...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...  use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_key_...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...e=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...@slow     def test_model_8b_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...key_value_heads=2,         kv_channels=8,         intermediate_size=37,         hidden_act="silu",         num_local_...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...t pytest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...     batch_size=13,         seq_length=7,         is_training=True,         use_input_mask=True,         use_to...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `kv_channels`

Occurrences: 3

Context: ..._layers=2,         num_key_value_heads=2,         kv_channels=8,         intermediate_size=37,         hidden_a...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=10, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...experts=4,         num_experts_per_tok=2,         max_position_embeddings=512,         type_vocab_size=16,         type_seq...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...lse     test_disk_offload_safetensors = False     model_tester_class = JetMoeModelTester      @require_flash_attn     ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...el.embed_tokens.weight.device)         with torch.no_grad():             out = model(input_ids).logits.floa...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...      self.kv_channels = kv_channels         self.num_attention_heads = num_key_value_heads * num_experts_per_tok      ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_choices`

Occurrences: 3

Context: ...ializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,   ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 4

Context: ..._act="silu",         num_local_experts=4,         num_experts_per_tok=2,         max_position_embeddings=512,         t...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...   vocab_size=99,         hidden_size=32,         num_hidden_layers=2,         num_key_value_heads=2,         kv_chan...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...den_size=32,         num_hidden_layers=2,         num_key_value_heads=2,         kv_channels=8,         intermediate_si...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...l_size=2,         initializer_range=0.02,         num_labels=3,         num_choices=4,         pad_token_id=0,...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...diate_size=37,         hidden_act="silu",         num_local_experts=4,         num_experts_per_tok=2,         max_pos...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...     num_labels=3,         num_choices=4,         pad_token_id=0,         scope=None,     ):         super().__i...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...PyTorch JetMoe model."""  import unittest  import pytest  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     sl...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_devic...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `require_torch_gpu`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...t16)         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...f,         parent,         batch_size=13,         seq_length=7,         is_training=True,         use_input_ma...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...JetMoeIntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...TestCase):     test_mismatched_shapes = False     test_cpu_offload = False     test_disk_offload_bin = False     tes...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_disk_offload_bin`

Occurrences: 1

Context: ...d_shapes = False     test_cpu_offload = False     test_disk_offload_bin = False     test_disk_offload_safetensors = False...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_disk_offload_safetensors`

Occurrences: 1

Context: ...oad = False     test_disk_offload_bin = False     test_disk_offload_safetensors = False     model_tester_class = JetMoeModelTeste...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_flash_attn_2_inference_equivalence_right_padding`

Occurrences: 1

Context: ...   @pytest.mark.flash_attn_test     @slow     def test_flash_attn_2_inference_equivalence_right_padding(self):         self.skipTest(reason="JetMoe flash...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_mismatched_shapes`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_mismatched_shapes = False     test_cpu_offload = False     test_dis...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_model_8b_batched_generation`

Occurrences: 1

Context: ...XPECTED_TEXT_COMPLETION, text)      @slow     def test_model_8b_batched_generation(self):         EXPECTED_TEXT_COMPLETION = [      ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_model_8b_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_8b_generation(self):         EXPECTED_TEXT_COMPLETION = """My f...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `test_model_8b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_8b_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         JetMoeFor...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...quire_torch,     require_torch_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...pretrained("jetmoe/jetmoe-8b", device_map="auto", torch_dtype=torch.bfloat16)         input_ids = torch.tensor(...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e model."""  import unittest  import pytest  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `type_sequence_label_size`

Occurrences: 3

Context: ...beddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         initializer_range=0.02,         num_la...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `type_vocab_size`

Occurrences: 3

Context: ...k=2,         max_position_embeddings=512,         type_vocab_size=16,         type_sequence_label_size=2,         i...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ng suite for the PyTorch JetMoe model."""  import unittest  import pytest  from transformers import AutoToke...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...AutoTokenizer.from_pretrained("jetmoe/jetmoe-8b", use_fast=False)         model = JetMoeForCausalLM.from_pre...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `use_input_mask`

Occurrences: 3

Context: ...  seq_length=7,         is_training=True,         use_input_mask=True,         use_token_type_ids=False,         u...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `use_labels`

Occurrences: 3

Context: ...k=True,         use_token_type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `use_token_type_ids`

Occurrences: 3

Context: ...aining=True,         use_input_mask=True,         use_token_type_ids=False,         use_labels=True,         vocab_siz...

[View in documentation](test_modeling_jetmoe.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ..._type_ids=False,         use_labels=True,         vocab_size=99,         hidden_size=32,         num_hidden_la...

[View in documentation](test_modeling_jetmoe.py_docs.md)

