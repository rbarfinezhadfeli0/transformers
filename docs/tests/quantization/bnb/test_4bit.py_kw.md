# Keywords: test_4bit.py

**File**: `tests/quantization/bnb/test_4bit.py`
**Keywords extracted**: 160

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...return model.decoder.layers[0].fc1         except AttributeError:             # for AutoModelforCausalLM          ...

[View in documentation](test_4bit.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...st  import pytest  from transformers import (     AutoConfig,     AutoModel,     AutoModelForCausalLM,     Aut...

[View in documentation](test_4bit.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...t  from transformers import (     AutoConfig,     AutoModel,     AutoModelForCausalLM,     AutoModelForSeq2Se...

[View in documentation](test_4bit.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...oModelForCausalLM,     AutoModelForSeq2SeqLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     p...

[View in documentation](test_4bit.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...eqLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     pipeline,     set_se...

[View in documentation](test_4bit.py_docs.md)

### `Base4bitTest`

Occurrences: 6

Context: ...es @require_accelerate @require_torch @slow class Base4bitTest(unittest.TestCase):     # We keep the constants i...

[View in documentation](test_4bit.py_docs.md)

### `BaseSerializationTest`

Occurrences: 8

Context: ..._torch @slow @apply_skip_if_not_implemented class BaseSerializationTest(unittest.TestCase):     model_name = "facebook/op...

[View in documentation](test_4bit.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 23

Context: ...ForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     pipeline,     set_seed, ) from transformers....

[View in documentation](test_4bit.py_docs.md)

### `BloomSerializationTest`

Occurrences: 1

Context: ...uble_quant=True, safe_serialization=True)   class BloomSerializationTest(BaseSerializationTest):     """     default BaseS...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitGPT2Test`

Occurrences: 1

Context: ...d is None)   @apply_skip_if_not_implemented class Bnb4BitGPT2Test(Bnb4BitTest):     model_name = "openai-community/...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitLlamaTest`

Occurrences: 1

Context: ...4854152187   @apply_skip_if_not_implemented class Bnb4BitLlamaTest(Bnb4BitTest):     model_name = "TinyLlama/TinyLla...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitT5Test`

Occurrences: 1

Context: ..._torch @slow @apply_skip_if_not_implemented class Bnb4BitT5Test(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitTest`

Occurrences: 3

Context: ...odel_name)   @apply_skip_if_not_implemented class Bnb4BitTest(Base4bitTest):     def setUp(self):         super...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitTestBasicConfigTest`

Occurrences: 1

Context: ...lerate @slow @apply_skip_if_not_implemented class Bnb4BitTestBasicConfigTest(unittest.TestCase):     def test_set_load_in_8_bi...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4BitTestTraining`

Occurrences: 1

Context: ...D_OUTPUTS)   @apply_skip_if_not_implemented class Bnb4BitTestTraining(Base4bitTest):     def setUp(self):         self....

[View in documentation](test_4bit.py_docs.md)

### `Bnb4bitCompile`

Occurrences: 1

Context: ...lerate @slow @apply_skip_if_not_implemented class Bnb4bitCompile(unittest.TestCase):     model_name = "hf-internal...

[View in documentation](test_4bit.py_docs.md)

### `Bnb4bitTestMultiAccelerator`

Occurrences: 1

Context: ..._accelerator @apply_skip_if_not_implemented class Bnb4bitTestMultiAccelerator(Base4bitTest):     def setUp(self):         super...

[View in documentation](test_4bit.py_docs.md)

### `Classes4BitModelTest`

Occurrences: 1

Context: ...ded_input)   @apply_skip_if_not_implemented class Classes4BitModelTest(Base4bitTest):     def setUp(self):         super...

[View in documentation](test_4bit.py_docs.md)

### `DenseReluDense`

Occurrences: 1

Context: ...  self.assertTrue(model.decoder.block[0].layer[2].DenseReluDense.wo.weight.dtype == torch.float32)      def test_b...

[View in documentation](test_4bit.py_docs.md)

### `ExtendedSerializationTest`

Occurrences: 2

Context: ... Uses most typical params as default.         See ExtendedSerializationTest class for more params combinations.         """  ...

[View in documentation](test_4bit.py_docs.md)

### `GPTSerializationTest`

Occurrences: 1

Context: ...     model_name = "bigscience/bloom-560m"   class GPTSerializationTest(BaseSerializationTest):     """     default BaseS...

[View in documentation](test_4bit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_4bit.py_docs.md)

### `LlamaSerializationTest`

Occurrences: 1

Context: ...  model_name = "openai-community/gpt2-xl"   class LlamaSerializationTest(BaseSerializationTest):     """     default BaseS...

[View in documentation](test_4bit.py_docs.md)

### `LoRALayer`

Occurrences: 5

Context: ...import torch     import torch.nn as nn      class LoRALayer(nn.Module):         """Wraps a linear layer with ...

[View in documentation](test_4bit.py_docs.md)

### `OPTAttention`

Occurrences: 2

Context: ... from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_utils import (     appl...

[View in documentation](test_4bit.py_docs.md)

### `Params4bit`

Occurrences: 6

Context: ...s         """         from bitsandbytes.nn import Params4bit          mem_fp16 = self.model_fp16.get_memory_fo...

[View in documentation](test_4bit.py_docs.md)

### `Pipeline4BitTest`

Occurrences: 1

Context: ...Parameter)   @apply_skip_if_not_implemented class Pipeline4BitTest(Base4bitTest):     def setUp(self):         super...

[View in documentation](test_4bit.py_docs.md)

### `QuantState`

Occurrences: 1

Context: ...ar.weight.quant_state.__class__ == bnb.functional.QuantState)          # checking memory footpring         sel...

[View in documentation](test_4bit.py_docs.md)

### `SelfAttention`

Occurrences: 1

Context: ...rtTrue(isinstance(model.decoder.block[0].layer[0].SelfAttention.q, bnb.nn.Linear4bit))          encoded_input = s...

[View in documentation](test_4bit.py_docs.md)

### `SequenceClassification`

Occurrences: 1

Context: ...modules for some classes (AutoModelForCausalLM or SequenceClassification)         are kept in their native class.         ...

[View in documentation](test_4bit.py_docs.md)

### `T5ForConditionalGeneration`

Occurrences: 9

Context: ...ses.         """         from transformers import T5ForConditionalGeneration          modules = T5ForConditionalGeneration._ke...

[View in documentation](test_4bit.py_docs.md)

### `T5PreTrainedModel`

Occurrences: 2

Context: ...dels         """         from transformers import T5PreTrainedModel          self.model_fp16.get_memory_footprint()  ...

[View in documentation](test_4bit.py_docs.md)

### `TearDown`

Occurrences: 4

Context: ...  )      def tearDown(self):         r"""         TearDown function needs to be called at the end of each te...

[View in documentation](test_4bit.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...ap=torch_device,         )          with tempfile.TemporaryDirectory() as tmpdirname:             model_0.save_pretrai...

[View in documentation](test_4bit.py_docs.md)

### `TestCase`

Occurrences: 5

Context: ... @require_torch @slow class Base4bitTest(unittest.TestCase):     # We keep the constants inside the init fun...

[View in documentation](test_4bit.py_docs.md)

### `TinyLlama`

Occurrences: 4

Context: ... Bnb4BitLlamaTest(Bnb4BitTest):     model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"     EXPECTED_RELATIVE_D...

[View in documentation](test_4bit.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ions.         """          with self.assertRaises(ValueError):             # Tries with a `dtype`             ...

[View in documentation](test_4bit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... - Used for testing purposes only"""          def __init__(self, module: nn.Module, rank: int):             ...

[View in documentation](test_4bit.py_docs.md)

### `_decode`

Occurrences: 3

Context: ...(**encoded_input, max_new_tokens=10)          def _decode(token):             return tokenizer.decode(token...

[View in documentation](test_4bit.py_docs.md)

### `apply_skip_if_not_implemented`

Occurrences: 13

Context: ...tion from transformers.testing_utils import (     apply_skip_if_not_implemented,     backend_empty_cache,     backend_torch_accel...

[View in documentation](test_4bit.py_docs.md)

### `as_dict`

Occurrences: 2

Context: ... v1 in zip(                     d0[k].quant_state.as_dict().values(),                     d1[k].quant_state...

[View in documentation](test_4bit.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ... = model_1(**encoded_input)         torch.testing.assert_close(out_0["logits"], out_1["logits"], rtol=0.05, atol...

[View in documentation](test_4bit.py_docs.md)

### `backend_empty_cache`

Occurrences: 6

Context: ...s import (     apply_skip_if_not_implemented,     backend_empty_cache,     backend_torch_accelerator_module,     is_bit...

[View in documentation](test_4bit.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 2

Context: ..._if_not_implemented,     backend_empty_cache,     backend_torch_accelerator_module,     is_bitsandbytes_available,     is_torch_avai...

[View in documentation](test_4bit.py_docs.md)

### `base_model`

Occurrences: 3

Context: ...         # Different types of model          self.base_model = AutoModel.from_pretrained(             self.mod...

[View in documentation](test_4bit.py_docs.md)

### `bitsandbytes`

Occurrences: 3

Context: ...put)   if is_bitsandbytes_available():     import bitsandbytes as bnb   @require_bitsandbytes @require_accelerat...

[View in documentation](test_4bit.py_docs.md)

### `bitsandbytes.nn`

Occurrences: 2

Context: ... of the converted models         """         from bitsandbytes.nn import Params4bit          mem_fp16 = self.model_...

[View in documentation](test_4bit.py_docs.md)

### `bnb_config`

Occurrences: 9

Context: ...with the config is equivalent         """         bnb_config = BitsAndBytesConfig()         bnb_config.load_in...

[View in documentation](test_4bit.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ..."gpt2":         return model.transformer.h[0].mlp.c_fc     elif model.config.model_type == "opt":       ...

[View in documentation](test_4bit.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...vice),             max_new_tokens=10,             cache_implementation="static",         )         with self.assertRaise...

[View in documentation](test_4bit.py_docs.md)

### `current_device`

Occurrences: 1

Context: ..., {backend_torch_accelerator_module(torch_device).current_device()}             )         else:             self.a...

[View in documentation](test_4bit.py_docs.md)

### `dense_act_model_name`

Occurrences: 3

Context: ...cls.model_name = "google-t5/t5-small"         cls.dense_act_model_name = "google/flan-t5-small"  # flan-t5 uses dense-ac...

[View in documentation](test_4bit.py_docs.md)

### `device_map`

Occurrences: 21

Context: ..._pretrained(self.model_name, dtype=torch.float16, device_map="auto")         self.model_4bit = AutoModelForCau...

[View in documentation](test_4bit.py_docs.md)

### `double_quant`

Occurrences: 9

Context: ...   def test_serialization(self, quant_type="nf4", double_quant=True, safe_serialization=True):         r"""     ...

[View in documentation](test_4bit.py_docs.md)

### `encoded_input`

Occurrences: 27

Context: ...5-10) and check their output.         """         encoded_input = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_4bit.py_docs.md)

### `forward`

Occurrences: 4

Context: ...elf.adapter.to(module.weight.device)          def forward(self, input, *args, **kwargs):             return...

[View in documentation](test_4bit.py_docs.md)

### `from_pretrained`

Occurrences: 27

Context: ... tokenizer         self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)   @apply_skip_if_not_implemented...

[View in documentation](test_4bit.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ..."llama":         return model.model.layers[0].mlp.gate_proj     else:         return model.transformer.h[0].m...

[View in documentation](test_4bit.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...t_text)         self.assertIn(pipeline_output[0]["generated_text"], self.EXPECTED_OUTPUTS)   @require_torch_multi_...

[View in documentation](test_4bit.py_docs.md)

### `get_memory_footprint`

Occurrences: 9

Context: ...rt Params4bit          mem_fp16 = self.model_fp16.get_memory_footprint()         mem_4bit = self.model_4bit.get_memory_f...

[View in documentation](test_4bit.py_docs.md)

### `get_some_linear_layer`

Occurrences: 3

Context: ..._accelerator,     slow,     torch_device, )   def get_some_linear_layer(model):     if model.config.model_type == "gpt2":...

[View in documentation](test_4bit.py_docs.md)

### `hf_device_map`

Occurrences: 2

Context: ...e map         self.assertEqual(set(model_parallel.hf_device_map.values()), {0, 1})          # Check that inferenc...

[View in documentation](test_4bit.py_docs.md)

### `hf_quantizer`

Occurrences: 2

Context: ...()          self.assertFalse(hasattr(model_4bit, "hf_quantizer"))         self.assertFalse(hasattr(model_4bit.co...

[View in documentation](test_4bit.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...= nn.Sequential(                 nn.Linear(module.in_features, rank, bias=False),                 nn.Linear(ran...

[View in documentation](test_4bit.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...el_id)          text = "Hello my name is"         input_ids = tok.encode(text, return_tensors="pt").to(torch_...

[View in documentation](test_4bit.py_docs.md)

### `input_text`

Occurrences: 17

Context: ...an so the number might slightly change     )      input_text = "Hello my name is"     EXPECTED_OUTPUTS = set()...

[View in documentation](test_4bit.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ..._cache,     backend_torch_accelerator_module,     is_bitsandbytes_available,     is_torch_available,     require_accelerate, ...

[View in documentation](test_4bit.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...object.__setattr__(self.model_4bit.hf_quantizer, "is_compileable", True)             self.model_4bit.generate(    ...

[View in documentation](test_4bit.py_docs.md)

### `is_quantized`

Occurrences: 1

Context: ...ion_method"))         self.assertFalse(model_4bit.is_quantized)      def test_to_device_dequantized(self):      ...

[View in documentation](test_4bit.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...erator_module,     is_bitsandbytes_available,     is_torch_available,     require_accelerate,     require_bitsandbytes...

[View in documentation](test_4bit.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...er(module.q_proj, rank=16)                 module.k_proj = LoRALayer(module.k_proj, rank=16)              ...

[View in documentation](test_4bit.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...orch.nn.Linear):                 if name not in ["lm_head"] + T5PreTrainedModel._keep_in_fp32_modules:     ...

[View in documentation](test_4bit.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...  "transformer.h.23": 1,             "transformer.ln_f": 0,         }          model_parallel = AutoMode...

[View in documentation](test_4bit.py_docs.md)

### `max_new_tokens`

Occurrences: 11

Context: ...ch_device)          _ = model.generate(input_ids, max_new_tokens=30)      def test_generate_quality(self):        ...

[View in documentation](test_4bit.py_docs.md)

### `mem_before`

Occurrences: 3

Context: ...6)      def test_device_assignment(self):         mem_before = self.model_4bit.get_memory_footprint()         ...

[View in documentation](test_4bit.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... inference works as expected.         """         model_id = "RWKV/rwkv-4-169m-pile"          quantization_c...

[View in documentation](test_4bit.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...",             model=self.model_name,             model_kwargs={                 "device_map": "auto",          ...

[View in documentation](test_4bit.py_docs.md)

### `model_name`

Occurrences: 32

Context: ...here we use only bloom-1b3 to test our module     model_name = "bigscience/bloom-1b7"      # Constant values  ...

[View in documentation](test_4bit.py_docs.md)

### `model_parallel`

Occurrences: 3

Context: ...        "transformer.ln_f": 0,         }          model_parallel = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_4bit.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...get_some_linear_layer(model):     if model.config.model_type == "gpt2":         return model.transformer.h[0]....

[View in documentation](test_4bit.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...ine,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_uti...

[View in documentation](test_4bit.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...nt()          for name, module in self.model_4bit.named_modules():             if isinstance(module, torch.nn.Lin...

[View in documentation](test_4bit.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...heir quant_state items:         d0 = dict(model_0.named_parameters())         d1 = dict(model_1.named_parameters()) ...

[View in documentation](test_4bit.py_docs.md)

### `num_parameters`

Occurrences: 2

Context: ...    """         num_params_4bit = self.model_4bit.num_parameters()         num_params_fp16 = self.model_fp16.num_p...

[View in documentation](test_4bit.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...as=False),                 nn.Linear(rank, module.out_features, bias=False),             )             small_std...

[View in documentation](test_4bit.py_docs.md)

### `output_parallel`

Occurrences: 2

Context: ...ensors="pt")          # Second real batch         output_parallel = model_parallel.generate(             input_ids=...

[View in documentation](test_4bit.py_docs.md)

### `output_sequences`

Occurrences: 6

Context: ...zer(self.input_text, return_tensors="pt")         output_sequences = self.model_4bit.generate(             input_ids...

[View in documentation](test_4bit.py_docs.md)

### `pipeline_output`

Occurrences: 2

Context: ...ed(42)         # Real second forward pass         pipeline_output = self.pipe(self.input_text)         self.assertI...

[View in documentation](test_4bit.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...import gc import tempfile import unittest  import pytest  from transformers import (     AutoConfig,     A...

[View in documentation](test_4bit.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...nce(module, OPTAttention):                 module.q_proj = LoRALayer(module.q_proj, rank=16)              ...

[View in documentation](test_4bit.py_docs.md)

### `quant_state`

Occurrences: 6

Context: ...)         self.assertTrue(hasattr(linear.weight, "quant_state"))         self.assertTrue(linear.weight.quant_st...

[View in documentation](test_4bit.py_docs.md)

### `quant_type`

Occurrences: 9

Context: ...e(torch_device)      def test_serialization(self, quant_type="nf4", double_quant=True, safe_serialization=True...

[View in documentation](test_4bit.py_docs.md)

### `quantization_config`

Occurrences: 29

Context: ...lLM.from_pretrained(             self.model_name, quantization_config=BitsAndBytesConfig(load_in_4bit=True), device_map...

[View in documentation](test_4bit.py_docs.md)

### `quantization_method`

Occurrences: 1

Context: ..."))         self.assertFalse(hasattr(model_4bit, "quantization_method"))         self.assertFalse(model_4bit.is_quantiz...

[View in documentation](test_4bit.py_docs.md)

### `require_accelerate`

Occurrences: 6

Context: ...tsandbytes_available,     is_torch_available,     require_accelerate,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_4bit.py_docs.md)

### `require_bitsandbytes`

Occurrences: 6

Context: ...  is_torch_available,     require_accelerate,     require_bitsandbytes,     require_torch,     require_torch_multi_accel...

[View in documentation](test_4bit.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...require_accelerate,     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_4bit.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,     torch_device, )   def get_some_lin...

[View in documentation](test_4bit.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...or param in model.parameters():             param.requires_grad = False  # freeze the model - train adapters late...

[View in documentation](test_4bit.py_docs.md)

### `return_tensors`

Occurrences: 14

Context: ... my name is"         input_ids = tok.encode(text, return_tensors="pt").to(torch_device)          _ = model.generat...

[View in documentation](test_4bit.py_docs.md)

### `safe_serialization`

Occurrences: 10

Context: ...zation(self, quant_type="nf4", double_quant=True, safe_serialization=True):         r"""         Test whether it is po...

[View in documentation](test_4bit.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...aryDirectory() as tmpdirname:             model_0.save_pretrained(tmpdirname, safe_serialization=safe_serialization...

[View in documentation](test_4bit.py_docs.md)

### `seq_to_seq_model`

Occurrences: 3

Context: ...o"         )         # Seq2seq model         self.seq_to_seq_model = AutoModelForSeq2SeqLM.from_pretrained(         ...

[View in documentation](test_4bit.py_docs.md)

### `seq_to_seq_name`

Occurrences: 2

Context: ...model_name = "bigscience/bloom-560m"         self.seq_to_seq_name = "google-t5/t5-small"          # Different types...

[View in documentation](test_4bit.py_docs.md)

### `sequence_model`

Occurrences: 3

Context: ...     # Sequence classification model         self.sequence_model = AutoModelForSequenceClassification.from_pretrai...

[View in documentation](test_4bit.py_docs.md)

### `setUp`

Occurrences: 13

Context: ...inside the init function and model loading inside setUp function      # We need to test on relatively lar...

[View in documentation](test_4bit.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model_name = "google-t5/t5-smal...

[View in documentation](test_4bit.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...enizer,     BitsAndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt impo...

[View in documentation](test_4bit.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...sertIn(self.tokenizer.decode(output_sequences[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def test_gener...

[View in documentation](test_4bit.py_docs.md)

### `small_std`

Occurrences: 2

Context: ..._features, bias=False),             )             small_std = (2.0 / (5 * min(module.in_features, module.out_...

[View in documentation](test_4bit.py_docs.md)

### `tearDown`

Occurrences: 5

Context: ..._4bit=True), device_map="auto"         )      def tearDown(self):         r"""         TearDown function nee...

[View in documentation](test_4bit.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...# limitations under the License. import gc import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_4bit.py_docs.md)

### `test_bnb_4bit_wrong_config`

Occurrences: 1

Context: ...uDense.wo.weight.dtype == torch.float32)      def test_bnb_4bit_wrong_config(self):         r"""         Test whether creating...

[View in documentation](test_4bit.py_docs.md)

### `test_clear_quantization_trace`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_clear_quantization_trace(self):         r"""         Test that dequantizin...

[View in documentation](test_4bit.py_docs.md)

### `test_correct_head_class`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_correct_head_class(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_device_and_dtype_assignment`

Occurrences: 1

Context: ...4bit.get_memory_footprint(), mem_before)      def test_device_and_dtype_assignment(self):         r"""         Test whether attempti...

[View in documentation](test_4bit.py_docs.md)

### `test_device_assignment`

Occurrences: 1

Context: ...      model_4bit.to(dtype=torch.float16)      def test_device_assignment(self):         mem_before = self.model_4bit.get_m...

[View in documentation](test_4bit.py_docs.md)

### `test_fp32_4bit_conversion`

Occurrences: 1

Context: ...rror         _ = self.model_fp16.float()      def test_fp32_4bit_conversion(self):         r"""         Test whether it is po...

[View in documentation](test_4bit.py_docs.md)

### `test_fp4_double_safe`

Occurrences: 1

Context: ...le_quant=True, safe_serialization=False)      def test_fp4_double_safe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_fp4_double_unsafe`

Occurrences: 1

Context: ...le_quant=False, safe_serialization=True)      def test_fp4_double_unsafe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_fp4_single_safe`

Occurrences: 1

Context: ...e_quant=False, safe_serialization=False)      def test_fp4_single_safe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_fp4_single_unsafe`

Occurrences: 1

Context: ...alization() method from the parent class      def test_fp4_single_unsafe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_generate_compile`

Occurrences: 1

Context: ...   )      @pytest.mark.torch_compile_test     def test_generate_compile(self):         encoded_input = self.tokenizer(sel...

[View in documentation](test_4bit.py_docs.md)

### `test_generate_quality`

Occurrences: 1

Context: ...l.generate(input_ids, max_new_tokens=30)      def test_generate_quality(self):         r"""         Test the generation q...

[View in documentation](test_4bit.py_docs.md)

### `test_generate_quality_config`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality_config(self):         r"""         Test that loading the...

[View in documentation](test_4bit.py_docs.md)

### `test_generate_quality_dequantize`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality_dequantize(self):         r"""         Test that loading the...

[View in documentation](test_4bit.py_docs.md)

### `test_inference_with_keep_in_fp32`

Occurrences: 1

Context: ...neration._keep_in_fp32_modules = modules      def test_inference_with_keep_in_fp32(self):         r"""         Test whether it is po...

[View in documentation](test_4bit.py_docs.md)

### `test_inference_without_keep_in_fp32`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_inference_without_keep_in_fp32(self):         r"""         Test whether it is po...

[View in documentation](test_4bit.py_docs.md)

### `test_linear_are_4bit`

Occurrences: 1

Context: ...pre_quantization_dtype == torch.float16)      def test_linear_are_4bit(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_memory_footprint`

Occurrences: 1

Context: ...t()          _ = config.to_json_string()      def test_memory_footprint(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_multi_accelerator_loading`

Occurrences: 1

Context: ...def setUp(self):         super().setUp()      def test_multi_accelerator_loading(self):         r"""         This tests that the m...

[View in documentation](test_4bit.py_docs.md)

### `test_nf4_double_unsafe`

Occurrences: 1

Context: ...le_quant=False, safe_serialization=True)      def test_nf4_double_unsafe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_nf4_single_safe`

Occurrences: 1

Context: ...e_quant=False, safe_serialization=False)      def test_nf4_single_safe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_nf4_single_unsafe`

Occurrences: 1

Context: ... more combinations of parameters     """      def test_nf4_single_unsafe(self):         self.test_serialization(quant_type...

[View in documentation](test_4bit.py_docs.md)

### `test_original_dtype`

Occurrences: 1

Context: ...e(linear.weight.__class__ == Params4bit)      def test_original_dtype(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_pipeline`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_pipeline(self):         r"""         The aim of this test ...

[View in documentation](test_4bit.py_docs.md)

### `test_quantization_config_json_serialization`

Occurrences: 1

Context: ...tEqual(num_params_4bit, num_params_fp16)      def test_quantization_config_json_serialization(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_quantization_num_parameters`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_quantization_num_parameters(self):         r"""         Test if the number of...

[View in documentation](test_4bit.py_docs.md)

### `test_rwkv_4bit`

Occurrences: 1

Context: ...True(module.weight.dtype == torch.uint8)      def test_rwkv_4bit(self):         r"""         A simple test to chec...

[View in documentation](test_4bit.py_docs.md)

### `test_serialization`

Occurrences: 9

Context: ...       backend_empty_cache(torch_device)      def test_serialization(self, quant_type="nf4", double_quant=True, safe_s...

[View in documentation](test_4bit.py_docs.md)

### `test_set_load_in_8_bit`

Occurrences: 1

Context: ...itTestBasicConfigTest(unittest.TestCase):     def test_set_load_in_8_bit(self):         quantization_config = BitsAndBytes...

[View in documentation](test_4bit.py_docs.md)

### `test_to_device_dequantized`

Occurrences: 1

Context: ...elf.assertFalse(model_4bit.is_quantized)      def test_to_device_dequantized(self):         r"""         Test that dequantizin...

[View in documentation](test_4bit.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...cebook/opt-350m"         super().setUp()      def test_training(self):         # Step 1: freeze all parameters   ...

[View in documentation](test_4bit.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odeling_opt import OPTAttention from transformers.testing_utils import (     apply_skip_if_not_implemented,     b...

[View in documentation](test_4bit.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...nfig, "quantization_config"))          _ = config.to_dict()         _ = config.to_diff_dict()          _ = ...

[View in documentation](test_4bit.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...          _ = config.to_dict()         _ = config.to_diff_dict()          _ = config.to_json_string()      def t...

[View in documentation](test_4bit.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...    _ = config.to_diff_dict()          _ = config.to_json_string()      def test_memory_footprint(self):         r...

[View in documentation](test_4bit.py_docs.md)

### `torch`

Occurrences: 23

Context: ...nse_4h_to_h   if is_torch_available():     import torch     import torch.nn as nn      class LoRALayer(nn...

[View in documentation](test_4bit.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...is_torch_available():     import torch     import torch.nn as nn      class LoRALayer(nn.Module):         ""...

[View in documentation](test_4bit.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ig(load_in_4bit=True)         )      @pytest.mark.torch_compile_test     def test_generate_compile(self):         enco...

[View in documentation](test_4bit.py_docs.md)

### `torch_device`

Occurrences: 23

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )   def get_some_linear_layer(model):     if mod...

[View in documentation](test_4bit.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...ort tempfile import unittest  import pytest  from transformers import (     AutoConfig,     AutoModel,     AutoM...

[View in documentation](test_4bit.py_docs.md)

### `transformers.`

Occurrences: 2

Context: ...ndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from t...

[View in documentation](test_4bit.py_docs.md)

### `transformers.models.opt.modeling_opt`

Occurrences: 1

Context: ...ndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_uti...

[View in documentation](test_4bit.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....models.opt.modeling_opt import OPTAttention from transformers.testing_utils import (     apply_skip_if_not_implemented,     b...

[View in documentation](test_4bit.py_docs.md)

### `type`

Occurrences: 7

Context: ...ry footprint of the converted model and the class type of the linear layers of the converted models     ...

[View in documentation](test_4bit.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...der the License. import gc import tempfile import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_4bit.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...er(module.k_proj, rank=16)                 module.v_proj = LoRALayer(module.v_proj, rank=16)          # St...

[View in documentation](test_4bit.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ..."         device_map = {             "transformer.word_embeddings": 0,             "transformer.word_embeddings_lay...

[View in documentation](test_4bit.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 1

Context: ...mer.word_embeddings": 0,             "transformer.word_embeddings_layernorm": 0,             "lm_head": 0,             "trans...

[View in documentation](test_4bit.py_docs.md)

