# Keywords: test_mixed_int8.py

**File**: `tests/quantization/bnb/test_mixed_int8.py`
**Keywords extracted**: 158

---

## Keyword Index

### `AutoConfig`

Occurrences: 8

Context: ...st  import pytest  from transformers import (     AutoConfig,     AutoModel,     AutoModelForCausalLM,     Aut...

[View in documentation](test_mixed_int8.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...t  from transformers import (     AutoConfig,     AutoModel,     AutoModelForCausalLM,     AutoModelForSeq2Se...

[View in documentation](test_mixed_int8.py_docs.md)

### `AutoModelForMaskedLM`

Occurrences: 2

Context: ...t_empty_weights          from transformers import AutoModelForMaskedLM, Blip2ForConditionalGeneration, MptForCausalLM, O...

[View in documentation](test_mixed_int8.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 3

Context: ...oModelForCausalLM,     AutoModelForSeq2SeqLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     p...

[View in documentation](test_mixed_int8.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...eqLM,     AutoModelForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     pipeline,     set_se...

[View in documentation](test_mixed_int8.py_docs.md)

### `BaseMixedInt8Test`

Occurrences: 7

Context: ...es @require_accelerate @require_torch @slow class BaseMixedInt8Test(unittest.TestCase):     # We keep the constants i...

[View in documentation](test_mixed_int8.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 26

Context: ...ForSequenceClassification,     AutoTokenizer,     BitsAndBytesConfig,     pipeline,     set_seed, ) from transformers....

[View in documentation](test_mixed_int8.py_docs.md)

### `Bnb8bitCompile`

Occurrences: 1

Context: ..._torch @slow @apply_skip_if_not_implemented class Bnb8bitCompile(unittest.TestCase):     model_name = "hf-internal...

[View in documentation](test_mixed_int8.py_docs.md)

### `DenseReluDense`

Occurrences: 1

Context: ...  self.assertTrue(model.decoder.block[0].layer[2].DenseReluDense.wo.weight.dtype == torch.float32)      def test_i...

[View in documentation](test_mixed_int8.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team Inc. # # Licensed under the Apache License, ...

[View in documentation](test_mixed_int8.py_docs.md)

### `Int8Params`

Occurrences: 16

Context: ...s         """         from bitsandbytes.nn import Int8Params          mem_fp16 = self.model_fp16.get_memory_fo...

[View in documentation](test_mixed_int8.py_docs.md)

### `LoRALayer`

Occurrences: 5

Context: ...import torch     import torch.nn as nn      class LoRALayer(nn.Module):         """Wraps a linear layer with ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8GPT2Test`

Occurrences: 1

Context: ...d is None)   @apply_skip_if_not_implemented class MixedInt8GPT2Test(MixedInt8Test):     model_name = "openai-communit...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8LlamaTest`

Occurrences: 1

Context: ...cial_tokens=True), self.EXPECTED_OUTPUTS)   class MixedInt8LlamaTest(MixedInt8Test):     model_name = "TinyLlama/TinyL...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8ModelClassesTest`

Occurrences: 1

Context: ...      _ = model.generate(**encoded_input)   class MixedInt8ModelClassesTest(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8T5Test`

Occurrences: 1

Context: ...es @require_accelerate @require_torch @slow class MixedInt8T5Test(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8Test`

Occurrences: 3

Context: ...odel_name)   @apply_skip_if_not_implemented class MixedInt8Test(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8TestCpuGpu`

Occurrences: 1

Context: ..._accelerator @apply_skip_if_not_implemented class MixedInt8TestCpuGpu(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8TestMultiGpu`

Occurrences: 1

Context: ..._accelerator @apply_skip_if_not_implemented class MixedInt8TestMultiGpu(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8TestPipeline`

Occurrences: 1

Context: ...Parameter)   @apply_skip_if_not_implemented class MixedInt8TestPipeline(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `MixedInt8TestTraining`

Occurrences: 1

Context: ...odel_8bit)   @apply_skip_if_not_implemented class MixedInt8TestTraining(BaseMixedInt8Test):     def setUp(self):         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `OPTAttention`

Occurrences: 2

Context: ... from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_utils import (     appl...

[View in documentation](test_mixed_int8.py_docs.md)

### `PartialState`

Occurrences: 2

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.logging import get_logger    ...

[View in documentation](test_mixed_int8.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ...rtTrue(isinstance(model.decoder.block[0].layer[0].SelfAttention.q, bnb.nn.Linear8bitLt))          encoded_input =...

[View in documentation](test_mixed_int8.py_docs.md)

### `SequenceClassification`

Occurrences: 1

Context: ...modules for some classes (AutoModelForCausalLM or SequenceClassification)         are kept in their native class.         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `T5ForConditionalGeneration`

Occurrences: 13

Context: ...ses.         """         from transformers import T5ForConditionalGeneration          modules = T5ForConditionalGeneration._ke...

[View in documentation](test_mixed_int8.py_docs.md)

### `T5PreTrainedModel`

Occurrences: 2

Context: ...dels         """         from transformers import T5PreTrainedModel          self.model_fp16.get_memory_footprint()  ...

[View in documentation](test_mixed_int8.py_docs.md)

### `TearDown`

Occurrences: 4

Context: ...  )      def tearDown(self):         r"""         TearDown function needs to be called at the end of each te...

[View in documentation](test_mixed_int8.py_docs.md)

### `TemporaryDirectory`

Occurrences: 6

Context: ...bytes.nn import Int8Params          with tempfile.TemporaryDirectory() as tmpdirname:             self.model_8bit.save...

[View in documentation](test_mixed_int8.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...uire_torch @slow class BaseMixedInt8Test(unittest.TestCase):     # We keep the constants inside the init fun...

[View in documentation](test_mixed_int8.py_docs.md)

### `TinyLlama`

Occurrences: 3

Context: ...edInt8LlamaTest(MixedInt8Test):     model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"     EXPECTED_RELATIVE_D...

[View in documentation](test_mixed_int8.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...sions.         """         with self.assertRaises(ValueError):             # Tries with `str`             self...

[View in documentation](test_mixed_int8.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... - Used for testing purposes only"""          def __init__(self, module: nn.Module, rank: int, dtype: torch....

[View in documentation](test_mixed_int8.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ..._4h_to_h   if is_accelerate_available():     from accelerate import PartialState     from accelerate.logging i...

[View in documentation](test_mixed_int8.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.logging import get_logger      logger = get_logger(__name...

[View in documentation](test_mixed_int8.py_docs.md)

### `apply_skip_if_not_implemented`

Occurrences: 8

Context: ...tion from transformers.testing_utils import (     apply_skip_if_not_implemented,     backend_empty_cache,     backend_torch_accel...

[View in documentation](test_mixed_int8.py_docs.md)

### `backend_empty_cache`

Occurrences: 5

Context: ...s import (     apply_skip_if_not_implemented,     backend_empty_cache,     backend_torch_accelerator_module,     is_acc...

[View in documentation](test_mixed_int8.py_docs.md)

### `backend_torch_accelerator_module`

Occurrences: 2

Context: ..._if_not_implemented,     backend_empty_cache,     backend_torch_accelerator_module,     is_accelerate_available,     is_bitsandbytes...

[View in documentation](test_mixed_int8.py_docs.md)

### `base_model`

Occurrences: 3

Context: ...         # Different types of model          self.base_model = AutoModel.from_pretrained(             self.mod...

[View in documentation](test_mixed_int8.py_docs.md)

### `bitsandbytes`

Occurrences: 10

Context: ...put)   if is_bitsandbytes_available():     import bitsandbytes as bnb   @require_bitsandbytes @require_accelerat...

[View in documentation](test_mixed_int8.py_docs.md)

### `bitsandbytes.nn`

Occurrences: 8

Context: ... of the converted models         """         from bitsandbytes.nn import Int8Params          mem_fp16 = self.model_...

[View in documentation](test_mixed_int8.py_docs.md)

### `bnb_config`

Occurrences: 11

Context: ...with the config is equivalent         """         bnb_config = BitsAndBytesConfig()         bnb_config.load_in...

[View in documentation](test_mixed_int8.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ..."gpt2":         return model.transformer.h[0].mlp.c_fc     elif model.config.model_type == "llama":     ...

[View in documentation](test_mixed_int8.py_docs.md)

### `cache_implementation`

Occurrences: 2

Context: ...vice),             max_new_tokens=10,             cache_implementation="static",         )          with self.assertRais...

[View in documentation](test_mixed_int8.py_docs.md)

### `check_inference_correctness`

Occurrences: 5

Context: ...def setUp(self):         super().setUp()      def check_inference_correctness(self, model):         # Check that inference pass...

[View in documentation](test_mixed_int8.py_docs.md)

### `current_device`

Occurrences: 1

Context: ..., {backend_torch_accelerator_module(torch_device).current_device()}             )         else:             self.a...

[View in documentation](test_mixed_int8.py_docs.md)

### `dense_act_model_name`

Occurrences: 4

Context: ...cls.model_name = "google-t5/t5-small"         cls.dense_act_model_name = "google/flan-t5-small"  # flan-t5 uses dense-ac...

[View in documentation](test_mixed_int8.py_docs.md)

### `device_map`

Occurrences: 39

Context: ..._pretrained(self.model_name, dtype=torch.float16, device_map="auto")         self.model_8bit = AutoModelForCau...

[View in documentation](test_mixed_int8.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...age_model.lm_head", "language_model.model.decoder.embed_tokens"].sort(),         )          model_id = "facebook...

[View in documentation](test_mixed_int8.py_docs.md)

### `encoded_input`

Occurrences: 39

Context: ...5-10) and check their output.         """         encoded_input = self.tokenizer(self.input_text, return_tensors=...

[View in documentation](test_mixed_int8.py_docs.md)

### `forward`

Occurrences: 3

Context: ...elf.adapter.to(module.weight.device)          def forward(self, input, *args, **kwargs):             return...

[View in documentation](test_mixed_int8.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...ights():             model = AutoModelForMaskedLM.from_config(config)         self.assertEqual(             get...

[View in documentation](test_mixed_int8.py_docs.md)

### `from_pretrained`

Occurrences: 40

Context: ... tokenizer         self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)   @apply_skip_if_not_implemented...

[View in documentation](test_mixed_int8.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ..."llama":         return model.model.layers[0].mlp.gate_proj     return model.transformer.h[0].mlp.dense_4h_to...

[View in documentation](test_mixed_int8.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...t_text)         self.assertIn(pipeline_output[0]["generated_text"], self.EXPECTED_OUTPUTS)   @require_torch_multi_...

[View in documentation](test_mixed_int8.py_docs.md)

### `get_keys_to_not_convert`

Occurrences: 6

Context: ...not_convert(self):         r"""         Test the `get_keys_to_not_convert` function.         """         from accelerate im...

[View in documentation](test_mixed_int8.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...t PartialState     from accelerate.logging import get_logger      logger = get_logger(__name__)     _ = Partia...

[View in documentation](test_mixed_int8.py_docs.md)

### `get_memory_footprint`

Occurrences: 4

Context: ...rt Int8Params          mem_fp16 = self.model_fp16.get_memory_footprint()         mem_8bit = self.model_8bit.get_memory_f...

[View in documentation](test_mixed_int8.py_docs.md)

### `get_some_linear_layer`

Occurrences: 8

Context: ..._accelerator,     slow,     torch_device, )   def get_some_linear_layer(model):     if model.config.model_type == "gpt2":...

[View in documentation](test_mixed_int8.py_docs.md)

### `hf_device_map`

Occurrences: 6

Context: ...e map         self.assertEqual(set(model_parallel.hf_device_map.values()), {0, 1})          # Check that inferenc...

[View in documentation](test_mixed_int8.py_docs.md)

### `hf_quantizer`

Occurrences: 1

Context: ...):             object.__setattr__(self.model_8bit.hf_quantizer, "is_compileable", True)             self.model_8...

[View in documentation](test_mixed_int8.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...= nn.Sequential(                 nn.Linear(module.in_features, rank, bias=False, dtype=dtype),                 ...

[View in documentation](test_mixed_int8.py_docs.md)

### `init_empty_weights`

Occurrences: 5

Context: ...ction.         """         from accelerate import init_empty_weights          from transformers import AutoModelForMas...

[View in documentation](test_mixed_int8.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...sequences = self.model_8bit.generate(             input_ids=encoded_input["input_ids"].to(self.model_8bit.dev...

[View in documentation](test_mixed_int8.py_docs.md)

### `input_text`

Occurrences: 23

Context: ...00 so the number might slightly change     )      input_text = "Hello my name is"     EXPECTED_OUTPUTS = set()...

[View in documentation](test_mixed_int8.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ..._cache,     backend_torch_accelerator_module,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_avai...

[View in documentation](test_mixed_int8.py_docs.md)

### `is_bitsandbytes_available`

Occurrences: 2

Context: ...elerator_module,     is_accelerate_available,     is_bitsandbytes_available,     is_torch_available,     require_accelerate, ...

[View in documentation](test_mixed_int8.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...object.__setattr__(self.model_8bit.hf_quantizer, "is_compileable", True)             self.model_8bit.generate(    ...

[View in documentation](test_mixed_int8.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ate_available,     is_bitsandbytes_available,     is_torch_available,     require_accelerate,     require_bitsandbytes...

[View in documentation](test_mixed_int8.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ank=16, dtype=model.dtype)                 module.k_proj = LoRALayer(module.k_proj, rank=16, dtype=model.d...

[View in documentation](test_mixed_int8.py_docs.md)

### `language_model`

Occurrences: 2

Context: ..._keys_to_not_convert(model).sort(),             ["language_model.lm_head", "language_model.model.decoder.embed_tok...

[View in documentation](test_mixed_int8.py_docs.md)

### `lm_head`

Occurrences: 13

Context: ...ertEqual(get_keys_to_not_convert(model).sort(), ["lm_head", "transformer.wte"].sort())          model_id = ...

[View in documentation](test_mixed_int8.py_docs.md)

### `ln_f`

Occurrences: 5

Context: ...  "transformer.h.23": 1,             "transformer.ln_f": 0,         }          model_parallel = AutoMode...

[View in documentation](test_mixed_int8.py_docs.md)

### `max_new_tokens`

Occurrences: 15

Context: ...ed_input["input_ids"].to(self.model_8bit.device), max_new_tokens=10         )          self.assertIn(self.tokenize...

[View in documentation](test_mixed_int8.py_docs.md)

### `max_shard_size`

Occurrences: 1

Context: ...      self.model_8bit.save_pretrained(tmpdirname, max_shard_size="200MB")              # check that the file `quan...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_from_saved`

Occurrences: 11

Context: ...attr(config, "quantization_config"))              model_from_saved = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_id`

Occurrences: 14

Context: ...sandbytes import get_keys_to_not_convert          model_id = "mosaicml/mpt-7b"         config = AutoConfig.f...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...",             model=self.model_name,             model_kwargs={"device_map": "auto", "quantization_config": Bit...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_name`

Occurrences: 29

Context: ...here we use only bloom-1b3 to test our module     model_name = "bigscience/bloom-1b7"      # Constant values  ...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_parallel`

Occurrences: 3

Context: ...        "transformer.ln_f": 0,         }          model_parallel = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_mixed_int8.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...get_some_linear_layer(model):     if model.config.model_type == "gpt2":         return model.transformer.h[0]....

[View in documentation](test_mixed_int8.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...ine,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_uti...

[View in documentation](test_mixed_int8.py_docs.md)

### `named_modules`

Occurrences: 2

Context: ...nt()          for name, module in self.model_8bit.named_modules():             if isinstance(module, torch.nn.Lin...

[View in documentation](test_mixed_int8.py_docs.md)

### `offload_folder`

Occurrences: 2

Context: ...  quantization_config=bnb_config,                 offload_folder=tmpdirname,             )              # Check th...

[View in documentation](test_mixed_int8.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...pe=dtype),                 nn.Linear(rank, module.out_features, bias=False, dtype=dtype),             )         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ue(isinstance(seq_classification_model.classifier.out_proj, nn.Linear))         self.assertTrue(seq_classifi...

[View in documentation](test_mixed_int8.py_docs.md)

### `output_parallel`

Occurrences: 4

Context: ...ensors="pt")          # Second real batch         output_parallel = model_parallel.generate(             input_ids=...

[View in documentation](test_mixed_int8.py_docs.md)

### `output_sequences`

Occurrences: 18

Context: ...zer(self.input_text, return_tensors="pt")         output_sequences = self.model_8bit.generate(             input_ids...

[View in documentation](test_mixed_int8.py_docs.md)

### `output_text`

Occurrences: 2

Context: ..._tokens=10)          # Get the generation         output_text = self.tokenizer.decode(output_parallel[0], skip_...

[View in documentation](test_mixed_int8.py_docs.md)

### `pipeline_output`

Occurrences: 2

Context: ...ed(42)         # Real second forward pass         pipeline_output = self.pipe(self.input_text)         self.assertI...

[View in documentation](test_mixed_int8.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...import gc import tempfile import unittest  import pytest  from transformers import (     AutoConfig,     A...

[View in documentation](test_mixed_int8.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...nce(module, OPTAttention):                 module.q_proj = LoRALayer(module.q_proj, rank=16, dtype=model.d...

[View in documentation](test_mixed_int8.py_docs.md)

### `quantization_config`

Occurrences: 34

Context: ...lLM.from_pretrained(             self.model_name, quantization_config=BitsAndBytesConfig(load_in_8bit=True), device_map...

[View in documentation](test_mixed_int8.py_docs.md)

### `require_accelerate`

Occurrences: 4

Context: ...tsandbytes_available,     is_torch_available,     require_accelerate,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_mixed_int8.py_docs.md)

### `require_bitsandbytes`

Occurrences: 4

Context: ...  is_torch_available,     require_accelerate,     require_bitsandbytes,     require_torch,     require_torch_multi_accel...

[View in documentation](test_mixed_int8.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...require_accelerate,     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_mixed_int8.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 3

Context: ...     require_bitsandbytes,     require_torch,     require_torch_multi_accelerator,     slow,     torch_device, )   def get_some_lin...

[View in documentation](test_mixed_int8.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...or param in model.parameters():             param.requires_grad = False  # freeze the model - train adapters late...

[View in documentation](test_mixed_int8.py_docs.md)

### `return_tensors`

Occurrences: 20

Context: ...  encoded_input = self.tokenizer(self.input_text, return_tensors="pt")         output_sequences = self.model_8bit....

[View in documentation](test_mixed_int8.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...      self.model_8bit.save_pretrained(tmpdirname, safe_serialization=False)              # check that the file `quanti...

[View in documentation](test_mixed_int8.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...tory() as tmpdirname:             self.model_8bit.save_pretrained(tmpdirname)              # check that the file `q...

[View in documentation](test_mixed_int8.py_docs.md)

### `seq_classification_model`

Occurrences: 7

Context: ...ue, llm_int8_skip_modules=["classifier"])         seq_classification_model = AutoModelForSequenceClassification.from_pretrai...

[View in documentation](test_mixed_int8.py_docs.md)

### `seq_to_seq_model`

Occurrences: 3

Context: ...o"         )         # Seq2seq model         self.seq_to_seq_model = AutoModelForSeq2SeqLM.from_pretrained(         ...

[View in documentation](test_mixed_int8.py_docs.md)

### `seq_to_seq_name`

Occurrences: 2

Context: ...model_name = "bigscience/bloom-560m"         self.seq_to_seq_name = "google-t5/t5-small"          # Different types...

[View in documentation](test_mixed_int8.py_docs.md)

### `sequence_model`

Occurrences: 3

Context: ...     # Sequence classification model         self.sequence_model = AutoModelForSequenceClassification.from_pretrai...

[View in documentation](test_mixed_int8.py_docs.md)

### `setUp`

Occurrences: 15

Context: ...inside the init function and model loading inside setUp function      # We need to test on relatively lar...

[View in documentation](test_mixed_int8.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model_name = "google-t5/t5-smal...

[View in documentation](test_mixed_int8.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...enizer,     BitsAndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt impo...

[View in documentation](test_mixed_int8.py_docs.md)

### `skip_special_tokens`

Occurrences: 11

Context: ...sertIn(self.tokenizer.decode(output_sequences[0], skip_special_tokens=True), self.EXPECTED_OUTPUTS)      def test_gener...

[View in documentation](test_mixed_int8.py_docs.md)

### `small_std`

Occurrences: 2

Context: ...as=False, dtype=dtype),             )             small_std = (2.0 / (5 * min(module.in_features, module.out_...

[View in documentation](test_mixed_int8.py_docs.md)

### `tearDown`

Occurrences: 4

Context: ..._8bit=True), device_map="auto"         )      def tearDown(self):         r"""         TearDown function nee...

[View in documentation](test_mixed_int8.py_docs.md)

### `tempfile`

Occurrences: 7

Context: ...# limitations under the License. import gc import tempfile import unittest  import pytest  from transformers...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_correct_head_class`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_correct_head_class(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_cpu_accelerator_disk_loading_custom_device_map`

Occurrences: 1

Context: ....check_inference_correctness(model_8bit)      def test_cpu_accelerator_disk_loading_custom_device_map(self):         r"""         A test to check is di...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_cpu_accelerator_disk_loading_custom_device_map_kwargs`

Occurrences: 1

Context: ....check_inference_correctness(model_8bit)      def test_cpu_accelerator_disk_loading_custom_device_map_kwargs(self):         r"""         A test to check is di...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_cpu_accelerator_loading_custom_device_map`

Occurrences: 1

Context: ....check_inference_correctness(model_8bit)      def test_cpu_accelerator_loading_custom_device_map(self):         r"""         A test to check is di...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_cpu_accelerator_loading_random_device_map`

Occurrences: 1

Context: ...rtIn(output_text, self.EXPECTED_OUTPUTS)      def test_cpu_accelerator_loading_random_device_map(self):         r"""         A test to check is di...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_device_and_dtype_assignment`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_device_and_dtype_assignment(self):         r"""         Test whether attempti...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_fp32_int8_conversion`

Occurrences: 1

Context: ...rror         _ = self.model_fp16.float()      def test_fp32_int8_conversion(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_generate_compile`

Occurrences: 1

Context: ...   )      @pytest.mark.torch_compile_test     def test_generate_compile(self):         encoded_input = self.tokenizer(sel...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_generate_quality`

Occurrences: 1

Context: ...model.classifier.out_proj != torch.int8)      def test_generate_quality(self):         r"""         Test the generation q...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_generate_quality_config`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality_config(self):         r"""         Test that loading the...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_generate_quality_dequantize`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_generate_quality_dequantize(self):         r"""         Test that loading the...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_get_keys_to_not_convert`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_get_keys_to_not_convert(self):         r"""         Test the `get_keys_to...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_inference_with_keep_in_fp32`

Occurrences: 1

Context: ...neration._keep_in_fp32_modules = modules      def test_inference_with_keep_in_fp32(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_inference_with_keep_in_fp32_serialized`

Occurrences: 1

Context: ...     _ = model.generate(**encoded_input)      def test_inference_with_keep_in_fp32_serialized(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_inference_without_keep_in_fp32`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_inference_without_keep_in_fp32(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_int8_from_pretrained`

Occurrences: 3

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_int8_from_pretrained(self):         r"""         Test whether loading ...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_int8_serialization`

Occurrences: 1

Context: ...uDense.wo.weight.dtype == torch.float32)      def test_int8_serialization(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_int8_serialization_regression`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_int8_serialization_regression(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_int8_serialization_sharded`

Occurrences: 1

Context: ...ial_tokens=True), self.EXPECTED_OUTPUTS)      def test_int8_serialization_sharded(self):         r"""         Test whether it is po...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_linear_are_8bit`

Occurrences: 1

Context: ...el_8bit).weight.__class__ == Int8Params)      def test_linear_are_8bit(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_llm_skip`

Occurrences: 1

Context: ...tTrue(module.weight.dtype == torch.int8)      def test_llm_skip(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_memory_footprint`

Occurrences: 1

Context: ...pre_quantization_dtype == torch.float16)      def test_memory_footprint(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_multi_gpu_loading`

Occurrences: 1

Context: ...def setUp(self):         super().setUp()      def test_multi_gpu_loading(self):         r"""         This tests that the m...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_original_dtype`

Occurrences: 1

Context: ...t()          _ = config.to_json_string()      def test_original_dtype(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_pipeline`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_pipeline(self):         r"""         The aim of this test ...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_quantization_config_json_serialization`

Occurrences: 1

Context: ...d', 'lm_head.decoder"].sort(),         )      def test_quantization_config_json_serialization(self):         r"""         A simple test to chec...

[View in documentation](test_mixed_int8.py_docs.md)

### `test_training`

Occurrences: 1

Context: ...cebook/opt-350m"         super().setUp()      def test_training(self):         # Step 1: freeze all parameters   ...

[View in documentation](test_mixed_int8.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...odeling_opt import OPTAttention from transformers.testing_utils import (     apply_skip_if_not_implemented,     b...

[View in documentation](test_mixed_int8.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ... )          with tempfile.TemporaryDirectory() as tmp_dir:             model.save_pretrained(tmp_dir)      ...

[View in documentation](test_mixed_int8.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...nfig, "quantization_config"))          _ = config.to_dict()         _ = config.to_diff_dict()          _ = ...

[View in documentation](test_mixed_int8.py_docs.md)

### `to_diff_dict`

Occurrences: 1

Context: ...          _ = config.to_dict()         _ = config.to_diff_dict()          _ = config.to_json_string()      def t...

[View in documentation](test_mixed_int8.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...    _ = config.to_diff_dict()          _ = config.to_json_string()      def test_original_dtype(self):         r""...

[View in documentation](test_mixed_int8.py_docs.md)

### `torch`

Occurrences: 21

Context: ...rtialState()  if is_torch_available():     import torch     import torch.nn as nn      class LoRALayer(nn...

[View in documentation](test_mixed_int8.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...is_torch_available():     import torch     import torch.nn as nn      class LoRALayer(nn.Module):         ""...

[View in documentation](test_mixed_int8.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ig(load_in_8bit=True)         )      @pytest.mark.torch_compile_test     def test_generate_compile(self):         enco...

[View in documentation](test_mixed_int8.py_docs.md)

### `torch_device`

Occurrences: 16

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, )   def get_some_linear_layer(model):     if mod...

[View in documentation](test_mixed_int8.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...ort tempfile import unittest  import pytest  from transformers import (     AutoConfig,     AutoModel,     AutoM...

[View in documentation](test_mixed_int8.py_docs.md)

### `transformers.`

Occurrences: 3

Context: ...ndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from t...

[View in documentation](test_mixed_int8.py_docs.md)

### `transformers.integrations.bitsandbytes`

Occurrences: 1

Context: ...tion, MptForCausalLM, OPTForCausalLM         from transformers.integrations.bitsandbytes import get_keys_to_not_convert          model_id ...

[View in documentation](test_mixed_int8.py_docs.md)

### `transformers.models.opt.modeling_opt`

Occurrences: 1

Context: ...ndBytesConfig,     pipeline,     set_seed, ) from transformers.models.opt.modeling_opt import OPTAttention from transformers.testing_uti...

[View in documentation](test_mixed_int8.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....models.opt.modeling_opt import OPTAttention from transformers.testing_utils import (     apply_skip_if_not_implemented,     b...

[View in documentation](test_mixed_int8.py_docs.md)

### `type`

Occurrences: 3

Context: ...ry footprint of the converted model and the class type of the linear layers of the converted models     ...

[View in documentation](test_mixed_int8.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...der the License. import gc import tempfile import unittest  import pytest  from transformers import (     Au...

[View in documentation](test_mixed_int8.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ank=16, dtype=model.dtype)                 module.v_proj = LoRALayer(module.v_proj, rank=16, dtype=model.d...

[View in documentation](test_mixed_int8.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ...(model).sort(),             ["'roberta.embeddings.word_embeddings', 'lm_head', 'lm_head.decoder"].sort(),         )...

[View in documentation](test_mixed_int8.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 5

Context: ...mer.word_embeddings": 0,             "transformer.word_embeddings_layernorm": 0,             "lm_head": 0,             "trans...

[View in documentation](test_mixed_int8.py_docs.md)

