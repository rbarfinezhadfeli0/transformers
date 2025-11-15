# Keywords: test_ggml.py

**File**: `tests/quantization/ggml/test_ggml.py`
**Keywords extracted**: 186

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...ort parameterized  from transformers import (     AddedToken,     AutoModelForCausalLM,     AutoModelForSeq2Se...

[View in documentation](test_ggml.py_docs.md)

### `AutoTokenizer`

Occurrences: 37

Context: ...oModelForCausalLM,     AutoModelForSeq2SeqLM,     AutoTokenizer,     UMT5Config,     UMT5EncoderModel, ) from tra...

[View in documentation](test_ggml.py_docs.md)

### `GGMLQuantizationType`

Occurrences: 2

Context: ...rch  if is_gguf_available():     from gguf import GGMLQuantizationType as QuantType   @require_gguf @require_torch_accel...

[View in documentation](test_ggml.py_docs.md)

### `GGUF_CONFIG_MAPPING`

Occurrences: 3

Context: ...       from transformers.integrations.ggml import GGUF_CONFIG_MAPPING          self.assertIn("deci", GGUF_CONFIG_MAPPIN...

[View in documentation](test_ggml.py_docs.md)

### `GGUF_TO_FAST_CONVERTERS`

Occurrences: 5

Context: ...       from transformers.integrations.ggml import GGUF_TO_FAST_CONVERTERS, GGUFLlamaConverter          self.assertIn("deci"...

[View in documentation](test_ggml.py_docs.md)

### `GgufIntegrationTests`

Occurrences: 1

Context: ...quire_gguf @require_torch_accelerator @slow class GgufIntegrationTests(unittest.TestCase):     """     Test cases for ba...

[View in documentation](test_ggml.py_docs.md)

### `GgufModelTests`

Occurrences: 1

Context: ...quire_gguf @require_torch_accelerator @slow class GgufModelTests(unittest.TestCase):     mistral_model_id = "TheBl...

[View in documentation](test_ggml.py_docs.md)

### `GgufQuantizationTests`

Occurrences: 1

Context: ...quire_gguf @require_torch_accelerator @slow class GgufQuantizationTests(unittest.TestCase):     """     Test cases for we...

[View in documentation](test_ggml.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_ggml.py_docs.md)

### `NousResearch`

Occurrences: 1

Context: ...= "Qwen/Qwen1.5-MoE-A2.7B"     llama3_model_id = "NousResearch/Meta-Llama-3-8B-GGUF"     tinyllama_model_id = "P...

[View in documentation](test_ggml.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...sk_offload(self):         from collections import OrderedDict          q2_k_gguf_model_id = self.gguf_filename....

[View in documentation](test_ggml.py_docs.md)

### `OutOfMemoryError`

Occurrences: 1

Context: ...EXT)      @unittest.skip("The test causes a torch.OutOfMemoryError on the CI but it passes with enough memory")     ...

[View in documentation](test_ggml.py_docs.md)

### `PenutChen`

Occurrences: 1

Context: ...h/Meta-Llama-3-8B-GGUF"     tinyllama_model_id = "PenutChen/TinyLlama-1.1B-Chat-v1.0-GGUF"     phi3_model_id ...

[View in documentation](test_ggml.py_docs.md)

### `QuantFactory`

Occurrences: 1

Context: ...munity_-_gpt2-xl-gguf"     starcoder2_model_id = "QuantFactory/starcoder2-3b-GGUF"     starcoder2_fp16_model_id ...

[View in documentation](test_ggml.py_docs.md)

### `QuantType`

Occurrences: 5

Context: ...e():     from gguf import GGMLQuantizationType as QuantType   @require_gguf @require_torch_accelerator @slow ...

[View in documentation](test_ggml.py_docs.md)

### `RichardErkhov`

Occurrences: 1

Context: ...= "openai-community/gpt2"     gpt2_xl_model_id = "RichardErkhov/openai-community_-_gpt2-xl-gguf"     starcoder2_m...

[View in documentation](test_ggml.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...antType.Q2_K.name)         with self.assertRaises(RuntimeError):             AutoModelForCausalLM.from_pretraine...

[View in documentation](test_ggml.py_docs.md)

### `TemporaryDirectory`

Occurrences: 2

Context: ...kens=True), EXPECTED_TEXT)          with tempfile.TemporaryDirectory() as tmpdirname:             model.save_pretraine...

[View in documentation](test_ggml.py_docs.md)

### `TestCase`

Occurrences: 3

Context: ...erator @slow class GgufQuantizationTests(unittest.TestCase):     """     Test cases for weights dequantizati...

[View in documentation](test_ggml.py_docs.md)

### `TheBloke`

Occurrences: 3

Context: ...tr, expected_text: str):         gguf_model_id = "TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF"         filename_f...

[View in documentation](test_ggml.py_docs.md)

### `TinyLlama`

Occurrences: 8

Context: ...ted_text: str):         gguf_model_id = "TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF"         filename_format = "t...

[View in documentation](test_ggml.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...er_name])             else:                 raise ValueError(f"Layer {layer_name} is not presented in GGUF mod...

[View in documentation](test_ggml.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...d(self.original_model_id)          gguf_tokenizer.add_special_tokens(             {"additional_special_tokens": [Added...

[View in documentation](test_ggml.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ... gguf_tokenizer.add_special_tokens(             {"additional_special_tokens": [AddedToken("<token>", rstrip=False, lstrip=Fal...

[View in documentation](test_ggml.py_docs.md)

### `all_languages`

Occurrences: 1

Context: ...         dataset = load_dataset("facebook/xnli", "all_languages")          for i, item in enumerate(tqdm.tqdm(dat...

[View in documentation](test_ggml.py_docs.md)

### `assert_close`

Occurrences: 15

Context: ...[layer_name].shape)                 torch.testing.assert_close(original_params, quantized_state_dict[layer_name]...

[View in documentation](test_ggml.py_docs.md)

### `begin_of_text`

Occurrences: 1

Context: ...)             self.assertEqual(predicted_text, "<|begin_of_text|>" + special_sentence)      def test_llama3_q4_0(...

[View in documentation](test_ggml.py_docs.md)

### `block_count`

Occurrences: 1

Context: ..._length": "max_position_embeddings",             "block_count": "num_hidden_layers",             "feed_forward_...

[View in documentation](test_ggml.py_docs.md)

### `bloom_model_id`

Occurrences: 6

Context: ..._id = "microsoft/Phi-3-mini-4k-instruct-gguf"     bloom_model_id = "afrideva/bloom-560m-GGUF"     original_bloom_m...

[View in documentation](test_ggml.py_docs.md)

### `code_x_glue_ct_code_to_text`

Occurrences: 1

Context: ...model_id)          dataset = load_dataset("google/code_x_glue_ct_code_to_text", "go")         for item in tqdm.tqdm(dataset["va...

[View in documentation](test_ggml.py_docs.md)

### `collections`

Occurrences: 1

Context: ...test_gguf_errors_disk_offload(self):         from collections import OrderedDict          q2_k_gguf_model_id = ...

[View in documentation](test_ggml.py_docs.md)

### `context_length`

Occurrences: 1

Context: ...eci"]          expected_mappings = {             "context_length": "max_position_embeddings",             "block_c...

[View in documentation](test_ggml.py_docs.md)

### `converted_model`

Occurrences: 18

Context: ...          dtype=torch.float16,         )          converted_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_ggml.py_docs.md)

### `converted_out`

Occurrences: 3

Context: ...model.generate(**text, max_new_tokens=10)         converted_out = converted_model.generate(**text, max_new_tokens...

[View in documentation](test_ggml.py_docs.md)

### `converted_state_dict`

Occurrences: 33

Context: ...          dtype=torch.float16,         )          converted_state_dict = converted_model.state_dict()         original_s...

[View in documentation](test_ggml.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tion_xnli(self):         import tqdm         from datasets import load_dataset          q8_0_gguf_model_id =...

[View in documentation](test_ggml.py_docs.md)

### `deci_mapping`

Occurrences: 3

Context: ...lf.assertIn("deci", GGUF_CONFIG_MAPPING)          deci_mapping = GGUF_CONFIG_MAPPING["deci"]          expected_m...

[View in documentation](test_ggml.py_docs.md)

### `deci_model_id`

Occurrences: 4

Context: ...    deci_original_model_id = "Deci/DeciLM-7B"     deci_model_id = "Deci/DeciLM-7B-instruct-GGUF"     q8_0_deci_mo...

[View in documentation](test_ggml.py_docs.md)

### `deci_original_model_id`

Occurrences: 1

Context: ...3_vision_model_id = "gemma-3-4b-it-BF16.gguf"     deci_original_model_id = "Deci/DeciLM-7B"     deci_model_id = "Deci/Deci...

[View in documentation](test_ggml.py_docs.md)

### `device_map`

Occurrences: 27

Context: ...              self.gguf_model_id,                 device_map=OrderedDict(                     [               ...

[View in documentation](test_ggml.py_docs.md)

### `dimension_count`

Occurrences: 1

Context: ...ey)          self.assertIsNone(deci_mapping["rope.dimension_count"])      def test_deci_architecture_mapping(self):...

[View in documentation](test_ggml.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...                [                         ("model.embed_tokens", "cpu"),                         ("lm_head", "cp...

[View in documentation](test_ggml.py_docs.md)

### `embedding_length`

Occurrences: 1

Context: ...orward_length": "intermediate_size",             "embedding_length": "hidden_size",             "rope.freq_base": "r...

[View in documentation](test_ggml.py_docs.md)

### `example_function_text`

Occurrences: 2

Context: ...el")      def test_starcoder2_q6_k(self):         example_function_text = "def print_hello_world():"         model = Auto...

[View in documentation](test_ggml.py_docs.md)

### `example_text`

Occurrences: 30

Context: ..._S shouldn't be added to this tests.     """      example_text = "Hello"      def run_gguf_model(self, gguf_mode...

[View in documentation](test_ggml.py_docs.md)

### `expected_mappings`

Occurrences: 2

Context: ...ci_mapping = GGUF_CONFIG_MAPPING["deci"]          expected_mappings = {             "context_length": "max_position_e...

[View in documentation](test_ggml.py_docs.md)

### `expected_text`

Occurrences: 8

Context: ...del(self, gguf_model_id: str, gguf_filename: str, expected_text: str):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `feed_forward_length`

Occurrences: 1

Context: ... "block_count": "num_hidden_layers",             "feed_forward_length": "intermediate_size",             "embedding_len...

[View in documentation](test_ggml.py_docs.md)

### `filename_format`

Occurrences: 6

Context: ... "TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF"         filename_format = "tinyllama-1.1b-chat-v1.0.{quant_type}.gguf"   ...

[View in documentation](test_ggml.py_docs.md)

### `freq_base`

Occurrences: 1

Context: ...bedding_length": "hidden_size",             "rope.freq_base": "rope_theta",             "attention.head_count...

[View in documentation](test_ggml.py_docs.md)

### `from_pretrained`

Occurrences: 96

Context: ...ted_text: str):         tokenizer = AutoTokenizer.from_pretrained(gguf_model_id, gguf_file=gguf_filename)         m...

[View in documentation](test_ggml.py_docs.md)

### `gguf`

Occurrences: 60

Context: ...   import torch  if is_gguf_available():     from gguf import GGMLQuantizationType as QuantType   @requi...

[View in documentation](test_ggml.py_docs.md)

### `gguf_file`

Occurrences: 74

Context: ...er = AutoTokenizer.from_pretrained(gguf_model_id, gguf_file=gguf_filename)         model = AutoModelForCausal...

[View in documentation](test_ggml.py_docs.md)

### `gguf_filename`

Occurrences: 14

Context: ...     def run_gguf_model(self, gguf_model_id: str, gguf_filename: str, expected_text: str):         tokenizer = Au...

[View in documentation](test_ggml.py_docs.md)

### `gguf_key`

Occurrences: 2

Context: ...vocab_size": "vocab_size",         }          for gguf_key, transformers_key in expected_mappings.items():  ...

[View in documentation](test_ggml.py_docs.md)

### `gguf_model_id`

Occurrences: 17

Context: ...mple_text = "Hello"      def run_gguf_model(self, gguf_model_id: str, gguf_filename: str, expected_text: str):   ...

[View in documentation](test_ggml.py_docs.md)

### `gguf_tokenizer`

Occurrences: 9

Context: ...me.format(quant_type=QuantType.Q8_0.name)         gguf_tokenizer = AutoTokenizer.from_pretrained(self.gguf_model_i...

[View in documentation](test_ggml.py_docs.md)

### `head_count`

Occurrences: 1

Context: ....freq_base": "rope_theta",             "attention.head_count": "num_attention_heads",             "attention.h...

[View in documentation](test_ggml.py_docs.md)

### `head_count_kv`

Occurrences: 1

Context: ...t": "num_attention_heads",             "attention.head_count_kv": "num_key_value_heads",             "attention.l...

[View in documentation](test_ggml.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ermediate_size",             "embedding_length": "hidden_size",             "rope.freq_base": "rope_theta",    ...

[View in documentation](test_ggml.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...okenizer(self.example_text, return_tensors="pt")["input_ids"].to(torch_device)         out = model.generate(t...

[View in documentation](test_ggml.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...dden_layers",             "feed_forward_length": "intermediate_size",             "embedding_length": "hidden_size", ...

[View in documentation](test_ggml.py_docs.md)

### `is_gguf_available`

Occurrences: 7

Context: ...   torch_device, ) from transformers.utils import is_gguf_available, is_torch_available   if is_torch_available():   ...

[View in documentation](test_ggml.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from transformers.utils import is_gguf_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](test_ggml.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...el_id,             dtype=torch.float16,         ).language_model          converted_model = AutoModelForCausalLM.f...

[View in documentation](test_ggml.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...t_ids)          self.assertTrue(hasattr(outputs, "last_hidden_state"))         self.assertEqual(outputs.last_hidden_s...

[View in documentation](test_ggml.py_docs.md)

### `layer_name`

Occurrences: 56

Context: ...e_dict = original_model.state_dict()          for layer_name, original_params in original_state_dict.items(): ...

[View in documentation](test_ggml.py_docs.md)

### `layer_norm_rms_epsilon`

Occurrences: 1

Context: ...v": "num_key_value_heads",             "attention.layer_norm_rms_epsilon": "rms_norm_eps",             "vocab_size": "voca...

[View in documentation](test_ggml.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...).to(torch_device)          self.assertTrue(model.lm_head.weight.dtype == torch.float16)          text = to...

[View in documentation](test_ggml.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...         import tqdm         from datasets import load_dataset          q8_0_gguf_model_id = self.gguf_filename....

[View in documentation](test_ggml.py_docs.md)

### `mamba_model_id`

Occurrences: 4

Context: ...ginal_model_id = "state-spaces/mamba-2.8b-hf"     mamba_model_id = "jpodivin/mamba-2.8b-hf-GGUF"     nemotron_orig...

[View in documentation](test_ggml.py_docs.md)

### `mamba_original_model_id`

Occurrences: 2

Context: ...2_original_model_id = "bigcode/starcoder2-3b"     mamba_original_model_id = "state-spaces/mamba-2.8b-hf"     mamba_model_id...

[View in documentation](test_ggml.py_docs.md)

### `max_new_tokens`

Occurrences: 31

Context: ...orch_device)         out = model.generate(**text, max_new_tokens=10)         self.assertEqual(tokenizer.decode(out...

[View in documentation](test_ggml.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ected_mappings = {             "context_length": "max_position_embeddings",             "block_count": "num_hidden_layers",...

[View in documentation](test_ggml.py_docs.md)

### `mistral_model_id`

Occurrences: 3

Context: ...slow class GgufModelTests(unittest.TestCase):     mistral_model_id = "TheBloke/Mistral-7B-Instruct-v0.2-GGUF"     qw...

[View in documentation](test_ggml.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...UMT5Config)         self.assertEqual(model.config.model_type, "umt5")         self.assertIn("UMT5EncoderModel"...

[View in documentation](test_ggml.py_docs.md)

### `nemotron_model_id`

Occurrences: 3

Context: ...model_id = "nvidia/Nemotron-Mini-4B-Instruct"     nemotron_model_id = "bartowski/Nemotron-Mini-4B-Instruct-GGUF"     ...

[View in documentation](test_ggml.py_docs.md)

### `nemotron_original_model_id`

Occurrences: 2

Context: ...amba_model_id = "jpodivin/mamba-2.8b-hf-GGUF"     nemotron_original_model_id = "nvidia/Nemotron-Mini-4B-Instruct"     nemotron...

[View in documentation](test_ggml.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...e=torch.long).to(torch_device)         with torch.no_grad():             outputs = model(input_ids=input_id...

[View in documentation](test_ggml.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...rope_theta",             "attention.head_count": "num_attention_heads",             "attention.head_count_kv": "num_key...

[View in documentation](test_ggml.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...position_embeddings",             "block_count": "num_hidden_layers",             "feed_forward_length": "intermediat...

[View in documentation](test_ggml.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...n_heads",             "attention.head_count_kv": "num_key_value_heads",             "attention.layer_norm_rms_epsilon":...

[View in documentation](test_ggml.py_docs.md)

### `nvidia`

Occurrences: 3

Context: ...a-2.8b-hf-GGUF"     nemotron_original_model_id = "nvidia/Nemotron-Mini-4B-Instruct"     nemotron_model_id ...

[View in documentation](test_ggml.py_docs.md)

### `offload_folder`

Occurrences: 1

Context: ...    gguf_file=q2_k_gguf_model_id,                 offload_folder="offload",                 offload_state_dict=Tru...

[View in documentation](test_ggml.py_docs.md)

### `offload_state_dict`

Occurrences: 1

Context: ...        offload_folder="offload",                 offload_state_dict=True,             )   @require_gguf @require_torc...

[View in documentation](test_ggml.py_docs.md)

### `orig_out`

Occurrences: 2

Context: ...xt, return_tensors="pt").to(torch_device)         orig_out = model.generate(**orig_text, max_new_tokens=10) ...

[View in documentation](test_ggml.py_docs.md)

### `orig_text`

Occurrences: 2

Context: ...ile=q2_k_gguf_model_id).to(torch_device)          orig_text = tokenizer(self.example_text, return_tensors="pt...

[View in documentation](test_ggml.py_docs.md)

### `original_bloom_model_id`

Occurrences: 2

Context: ...  bloom_model_id = "afrideva/bloom-560m-GGUF"     original_bloom_model_id = "bigscience/bloom-560m"     falcon7b_model_id_q...

[View in documentation](test_ggml.py_docs.md)

### `original_model`

Occurrences: 28

Context: ...           dtype=torch.float16,         )         original_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_ggml.py_docs.md)

### `original_model_id`

Occurrences: 5

Context: ...alization     """      example_text = "Hello"     original_model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"     gguf_m...

[View in documentation](test_ggml.py_docs.md)

### `original_name`

Occurrences: 3

Context: ...          for (quantized_name, quantized_param), (original_name, original_param) in zip(             quantized_st...

[View in documentation](test_ggml.py_docs.md)

### `original_out`

Occurrences: 2

Context: ...r(self.example_text, return_tensors="pt")         original_out = original_model.generate(**text, max_new_tokens=...

[View in documentation](test_ggml.py_docs.md)

### `original_param`

Occurrences: 6

Context: ...quantized_name, quantized_param), (original_name, original_param) in zip(             quantized_state_dict.items()...

[View in documentation](test_ggml.py_docs.md)

### `original_params`

Occurrences: 34

Context: ...ginal_model.state_dict()          for layer_name, original_params in original_state_dict.items():             if la...

[View in documentation](test_ggml.py_docs.md)

### `original_state_dict`

Occurrences: 26

Context: ...state_dict = quantized_model.state_dict()         original_state_dict = original_model.state_dict()          for layer_...

[View in documentation](test_ggml.py_docs.md)

### `original_tokenizer`

Occurrences: 9

Context: ...f_model_id, gguf_file=q8_0_gguf_model_id)         original_tokenizer = AutoTokenizer.from_pretrained(self.original_mod...

[View in documentation](test_ggml.py_docs.md)

### `parameterized`

Occurrences: 5

Context: ...he License. import tempfile import unittest  from parameterized import parameterized  from transformers import ( ...

[View in documentation](test_ggml.py_docs.md)

### `predicted_text`

Occurrences: 2

Context: ...          special_sentence = "สวัสดี"             predicted_text = tokenizer.decode(tokenizer.encode(special_sente...

[View in documentation](test_ggml.py_docs.md)

### `print`

Occurrences: 2

Context: ...   EXPECTED_TEXT = 'def print_hello_world():\n    print("Hello World")\n\ndef print'         self.assertE...

[View in documentation](test_ggml.py_docs.md)

### `print_hello_world`

Occurrences: 2

Context: ..._q6_k(self):         example_function_text = "def print_hello_world():"         model = AutoModelForCausalLM.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `quant_type`

Occurrences: 17

Context: ...      ],     )     def test_standard_quants(self, quant_type: str, expected_text: str):         gguf_model_id ...

[View in documentation](test_ggml.py_docs.md)

### `quantized_model`

Occurrences: 10

Context: ...t_qwen2moe_weights_conversion_fp16(self):         quantized_model = AutoModelForCausalLM.from_pretrained(          ...

[View in documentation](test_ggml.py_docs.md)

### `quantized_name`

Occurrences: 3

Context: ..._dict = original_model.state_dict()          for (quantized_name, quantized_param), (original_name, original_param...

[View in documentation](test_ggml.py_docs.md)

### `quantized_param`

Occurrences: 6

Context: ..._model.state_dict()          for (quantized_name, quantized_param), (original_name, original_param) in zip(        ...

[View in documentation](test_ggml.py_docs.md)

### `quantized_state_dict`

Occurrences: 16

Context: ...          dtype=torch.float16,         )          quantized_state_dict = quantized_model.state_dict()         original_s...

[View in documentation](test_ggml.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ...             if (                 "self_attention.query_key_value" in quantized_name                 and "self_atte...

[View in documentation](test_ggml.py_docs.md)

### `require_gguf`

Occurrences: 4

Context: ...l, ) from transformers.testing_utils import (     require_gguf,     require_read_token,     require_torch_accele...

[View in documentation](test_ggml.py_docs.md)

### `require_read_token`

Occurrences: 7

Context: ...mers.testing_utils import (     require_gguf,     require_read_token,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_ggml.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...t (     require_gguf,     require_read_token,     require_torch_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_ggml.py_docs.md)

### `return_tensors`

Occurrences: 31

Context: ...ice)          text = tokenizer(self.example_text, return_tensors="pt").to(torch_device)         out = model.genera...

[View in documentation](test_ggml.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...             "attention.layer_norm_rms_epsilon": "rms_norm_eps",             "vocab_size": "vocab_size",        ...

[View in documentation](test_ggml.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...h": "hidden_size",             "rope.freq_base": "rope_theta",             "attention.head_count": "num_attent...

[View in documentation](test_ggml.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...l.norm", "disk"),                         ("model.rotary_emb", "disk"),                     ]                 ...

[View in documentation](test_ggml.py_docs.md)

### `run_gguf_model`

Occurrences: 4

Context: ...sts.     """      example_text = "Hello"      def run_gguf_model(self, gguf_model_id: str, gguf_filename: str, exp...

[View in documentation](test_ggml.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...oraryDirectory() as tmpdirname:             model.save_pretrained(tmpdirname)             tokenizer.save_pretrained...

[View in documentation](test_ggml.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...ms()         ):             if (                 "self_attention.query_key_value" in quantized_name               ...

[View in documentation](test_ggml.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...al(outputs.last_hidden_state.dim(), 3)  # (batch, seq_len, hidden)          EXPECTED_OUTPUT = torch.tensor(...

[View in documentation](test_ggml.py_docs.md)

### `skip_special_tokens`

Occurrences: 38

Context: ...        self.assertEqual(tokenizer.decode(out[0], skip_special_tokens=True), expected_text)      @parameterized.expand(...

[View in documentation](test_ggml.py_docs.md)

### `special_sentence`

Occurrences: 3

Context: ...Tokenizer.from_pretrained(tmpdirname)             special_sentence = "สวัสดี"             predicted_text = tokenizer...

[View in documentation](test_ggml.py_docs.md)

### `stablelm_model_id`

Occurrences: 3

Context: ...original_t5_model_id = "google/flan-t5-small"     stablelm_model_id = "afrideva/stablelm-3b-4e1t-GGUF"     stablelm2_...

[View in documentation](test_ggml.py_docs.md)

### `state_dict`

Occurrences: 26

Context: ...)          quantized_state_dict = quantized_model.state_dict()         original_state_dict = original_model.st...

[View in documentation](test_ggml.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...sions and # limitations under the License. import tempfile import unittest  from parameterized import parame...

[View in documentation](test_ggml.py_docs.md)

### `test_bloom_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_bloom_fp16(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_bloom_q8_0`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_bloom_q8_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_bloom_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_bloom_weights_conversion_fp16(self):         quantized_model = AutoModelForCaus...

[View in documentation](test_ggml.py_docs.md)

### `test_deci_architecture_mapping`

Occurrences: 1

Context: ...ne(deci_mapping["rope.dimension_count"])      def test_deci_architecture_mapping(self):         """Test that Deci architectures ar...

[View in documentation](test_ggml.py_docs.md)

### `test_deci_config_mapping`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_deci_config_mapping(self):         """Test that Deci GGUF config mapp...

[View in documentation](test_ggml.py_docs.md)

### `test_deci_q8_0`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_deci_q8_0(self):         """Test Deci model loading and inf...

[View in documentation](test_ggml.py_docs.md)

### `test_deci_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_deci_weights_conversion_fp16(self):         """Test that GGUF Deci model weigh...

[View in documentation](test_ggml.py_docs.md)

### `test_falcon40b_q2_k`

Occurrences: 1

Context: ...    @unittest.skip(reason="Heavy memory")     def test_falcon40b_q2_k(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_falcon7b_q2_k`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_falcon7b_q2_k(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_falcon7b_weights_conversion_fp16`

Occurrences: 1

Context: ...the CI but it passes with enough memory")     def test_falcon7b_weights_conversion_fp16(self):         quantized_model = AutoModelForCaus...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma2_fp32`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_gemma2_fp32(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma2_q3_k`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_gemma2_q3_k(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma2_q8_0`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_gemma2_q8_0(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma2_weights_conversion_fp32`

Occurrences: 1

Context: ..., EXPECTED_TEXT)      @require_read_token     def test_gemma2_weights_conversion_fp32(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma3_qat_q4_0`

Occurrences: 1

Context: ..., "test requires gguf version >= 0.16.0")     def test_gemma3_qat_q4_0(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma3_text_weights_conversion_bf16`

Occurrences: 1

Context: ..., "test requires gguf version >= 0.16.0")     def test_gemma3_text_weights_conversion_bf16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_gemma3_vision_weights_conversion_bf16`

Occurrences: 1

Context: ..., "test requires gguf version >= 0.16.0")     def test_gemma3_vision_weights_conversion_bf16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_gguf_errors_disk_offload`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_gguf_errors_disk_offload(self):         from collections import OrderedDic...

[View in documentation](test_ggml.py_docs.md)

### `test_gpt2_q8`

Occurrences: 1

Context: ... original_param, rtol=5e-04, atol=5e-04)      def test_gpt2_q8(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_gpt2_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_gpt2_weights_conversion_fp16(self):         quantized_model = AutoModelForCaus...

[View in documentation](test_ggml.py_docs.md)

### `test_gpt2_xl_Q6_K`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_gpt2_xl_Q6_K(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_imatrix_quants`

Occurrences: 1

Context: ...d!\n\n5. Using a loop"),         ],     )     def test_imatrix_quants(self, quant_type: str, expected_text: str):      ...

[View in documentation](test_ggml.py_docs.md)

### `test_k_quants`

Occurrences: 1

Context: ...a simple program that"),         ],     )     def test_k_quants(self, quant_type: str, expected_text: str):      ...

[View in documentation](test_ggml.py_docs.md)

### `test_lfm2_q4_k_m`

Occurrences: 1

Context: ..., "test requires gguf version >= 0.17.0")     def test_lfm2_q4_k_m(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_llama3_q4_0`

Occurrences: 1

Context: ... "<|begin_of_text|>" + special_sentence)      def test_llama3_q4_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_llama3_q4_0_tokenizer`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_llama3_q4_0_tokenizer(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_mamba_q6_k`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_mamba_q6_k(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_mamba_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_mamba_weights_conversion_fp16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_mistral_q4_0`

Occurrences: 1

Context: ...Q4_K_M.gguf"      example_text = "Hello"      def test_mistral_q4_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_nemotron_q6_k`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_nemotron_q6_k(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_nemotron_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_nemotron_weights_conversion_fp16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_phi3_q4_0`

Occurrences: 1

Context: ...arams, quantized_state_dict[layer_name])      def test_phi3_q4_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_q2_k_serialization`

Occurrences: 1

Context: ...    self.assertEqual(decoded1, decoded2)      def test_q2_k_serialization(self):         q2_k_gguf_model_id = self.gguf_fil...

[View in documentation](test_ggml.py_docs.md)

### `test_q6_k_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_q6_k_fp16(self):         q6_k_gguf_model_id = self.gguf_fil...

[View in documentation](test_ggml.py_docs.md)

### `test_qwen2_q4_0`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_qwen2_q4_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_qwen2moe_q8`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_qwen2moe_q8(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_qwen2moe_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_qwen2moe_weights_conversion_fp16(self):         quantized_model = AutoModelForCaus...

[View in documentation](test_ggml.py_docs.md)

### `test_qwen3_q8_0`

Occurrences: 1

Context: ..., "test requires gguf version >= 0.16.0")     def test_qwen3_q8_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_qwen3moe_q4_k_m`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_qwen3moe_q4_k_m(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_stablelm_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_stablelm_fp16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_stablelm_q4_k_m`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_stablelm_q4_k_m(self):         model = AutoModelForCausalLM.from_...

[View in documentation](test_ggml.py_docs.md)

### `test_stablelm_weights_conversion_fp16`

Occurrences: 1

Context: ...0], skip_special_tokens=True),         )      def test_stablelm_weights_conversion_fp16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_standard_quants`

Occurrences: 1

Context: ...!\n\n5. Use a library"),         ],     )     def test_standard_quants(self, quant_type: str, expected_text: str):      ...

[View in documentation](test_ggml.py_docs.md)

### `test_starcoder2_q6_k`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_starcoder2_q6_k(self):         example_function_text = "def print...

[View in documentation](test_ggml.py_docs.md)

### `test_starcoder2_weights_conversion_fp16`

Occurrences: 1

Context: ...r_name} is not presented in GGUF model")      def test_starcoder2_weights_conversion_fp16(self):         original_model = AutoModelForCausa...

[View in documentation](test_ggml.py_docs.md)

### `test_t5_f16`

Occurrences: 1

Context: ...t_close(quantized_param, original_param)      def test_t5_f16(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_t5_q8_0`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_t5_q8_0(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_ggml.py_docs.md)

### `test_t5_weights_conversion_fp16`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_t5_weights_conversion_fp16(self):         quantized_model = AutoModelForSeq2...

[View in documentation](test_ggml.py_docs.md)

### `test_tokenization_xnli`

Occurrences: 1

Context: ...yllama-1.1b-chat-v1.0.{quant_type}.gguf"      def test_tokenization_xnli(self):         import tqdm         from datasets ...

[View in documentation](test_ggml.py_docs.md)

### `test_umt5_encoder_q8_0`

Occurrences: 1

Context: ...kip_special_tokens=True), EXPECTED_TEXT)      def test_umt5_encoder_q8_0(self):         """         Verifies that a UMT5 e...

[View in documentation](test_ggml.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...Config,     UMT5EncoderModel, ) from transformers.testing_utils import (     require_gguf,     require_read_token...

[View in documentation](test_ggml.py_docs.md)

### `tinyllama_model_id`

Occurrences: 1

Context: ...odel_id = "NousResearch/Meta-Llama-3-8B-GGUF"     tinyllama_model_id = "PenutChen/TinyLlama-1.1B-Chat-v1.0-GGUF"     p...

[View in documentation](test_ggml.py_docs.md)

### `torch`

Occurrences: 77

Context: ...h_available   if is_torch_available():     import torch  if is_gguf_available():     from gguf import GGM...

[View in documentation](test_ggml.py_docs.md)

### `torch_device`

Occurrences: 24

Context: ...ken,     require_torch_accelerator,     slow,     torch_device, ) from transformers.utils import is_gguf_availab...

[View in documentation](test_ggml.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...el_id,             device_map="auto",             torch_dtype=torch.float16,         )          text = tokenize...

[View in documentation](test_ggml.py_docs.md)

### `tqdm`

Occurrences: 5

Context: ... def test_tokenization_xnli(self):         import tqdm         from datasets import load_dataset        ...

[View in documentation](test_ggml.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...st  from parameterized import parameterized  from transformers import (     AddedToken,     AutoModelForCausalLM...

[View in documentation](test_ggml.py_docs.md)

### `transformers.integrations.ggml`

Occurrences: 2

Context: ...fig mapping is correctly applied."""         from transformers.integrations.ggml import GGUF_CONFIG_MAPPING          self.assertIn...

[View in documentation](test_ggml.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...zer,     UMT5Config,     UMT5EncoderModel, ) from transformers.testing_utils import (     require_gguf,     require_read_token...

[View in documentation](test_ggml.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...h_accelerator,     slow,     torch_device, ) from transformers.utils import is_gguf_available, is_torch_available   if...

[View in documentation](test_ggml.py_docs.md)

### `transformers_key`

Occurrences: 2

Context: ...": "vocab_size",         }          for gguf_key, transformers_key in expected_mappings.items():             self.as...

[View in documentation](test_ggml.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...           torch_dtype=torch.float16,             trust_remote_code=True,             device_map="auto",         )   ...

[View in documentation](test_ggml.py_docs.md)

### `unittest`

Occurrences: 11

Context: ...tations under the License. import tempfile import unittest  from parameterized import parameterized  from tr...

[View in documentation](test_ggml.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...r_norm_rms_epsilon": "rms_norm_eps",             "vocab_size": "vocab_size",         }          for gguf_key, ...

[View in documentation](test_ggml.py_docs.md)

