# Keywords: convert_recurrent_gemma_to_hf.py

**File**: `src/transformers/models/recurrent_gemma/convert_recurrent_gemma_to_hf.py`
**Keywords extracted**: 77

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ed(save_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_check...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `GemmaForCausalLM`

Occurrences: 2

Context: ...an be loaded via:  ```py from transformers import GemmaForCausalLM, GemmaTokenizerFast  model = GemmaForCausalLM.fro...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...port init_empty_weights  from transformers import GemmaTokenizer, RecurrentGemmaConfig, RecurrentGemmaForCausalLM ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 6

Context: ...maForCausalLM   try:     from transformers import GemmaTokenizerFast except ImportError as e:     warnings.warn(e)    ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rom transformers import GemmaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `RecurrentGemmaConfig`

Occurrences: 3

Context: ...weights  from transformers import GemmaTokenizer, RecurrentGemmaConfig, RecurrentGemmaForCausalLM   try:     from transf...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `ToBeDeleted`

Occurrences: 1

Context: ...rmers_recurrentgemma/google/recurrent-gemma-2b-it/ToBeDeleted/2b-it.pt",     )     parser.add_argument(        ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s.tokenizer_checkpoint is None:             raise ValueError("Path to the tokenizer is required when passing -...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `a_gate`

Occurrences: 2

Context: ...",         "a_param": "recurrent_param",         "a_gate.b": "recurrent_gate.bias",         "a_gate.w": "r...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `a_param`

Occurrences: 1

Context: ...      "input_gate.b": "input_gate.bias",         "a_param": "recurrent_param",         "a_gate.b": "recurre...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...arse import os import warnings  import torch from accelerate import init_empty_weights  from transformers impo...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `add_argument`

Occurrences: 8

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_checkpoint",         help="Abso...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os import warnings  import torch from acce...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `attention_block`

Occurrences: 1

Context: ...    "recurrent_block": "temporal_block",         "attention_block": "temporal_block",         "temporal_block.proj_...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `convert_gemma_weights_to_hf`

Occurrences: 1

Context: ... usage:  ``` python src/transformers/models/gemma/convert_gemma_weights_to_hf.py \     --input_dir /path/to/downloaded/gemma/we...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `convert_tokenizer`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--convert_tokenizer",         help="Whether or not to convert the tok...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...   "blocks.": "layers.",         ".ffw_down.b": ".down_proj.b",         ".ffw_down.w": ".down_proj.w",       ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...} LAYER_NAME_MAPPING = {"embedder.weight": "model.embed_tokens.weight"}   def write_model(save_path, input_base_...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `ffw_down`

Occurrences: 2

Context: ...EMENT = {         "blocks.": "layers.",         ".ffw_down.b": ".down_proj.b",         ".ffw_down.w": ".down...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `ffw_up`

Occurrences: 2

Context: ...         ".ffw_down.w": ".down_proj.w",         ".ffw_up.b": ".up_proj.bias",         ".ffw_up.w": ".up_pr...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lLM, GemmaTokenizerFast  model = GemmaForCausalLM.from_pretrained("/output/path") tokenizer = GemmaTokenizerFast.fr...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...y:             state_dict[key.replace("up_proj", "gate_proj")] = v[0].T.contiguous()             v = v[1].T.c...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ttention_heads=10,     num_key_value_heads=1,     hidden_size=2560,     intermediate_size=15360,     vocab_size...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ort warnings  import torch from accelerate import init_empty_weights  from transformers import GemmaTokenizer, Recurre...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 4

Context: ...mbed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serialization=True, push_to_hub=Fal...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_checkpoint`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--input_checkpoint",         help="Absolute path to the target Gemma...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_dir`

Occurrences: 1

Context: ...dels/gemma/convert_gemma_weights_to_hf.py \     --input_dir /path/to/downloaded/gemma/weights --model_size 7B...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_embedding`

Occurrences: 1

Context: ...      ".proj_final": ".o_proj",         "embedder.input_embedding": "embed_tokens.weight",         "conv_1d.w": "co...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_gate`

Occurrences: 6

Context: ...t",         "conv_1d.b": "conv_1d.bias",         "input_gate.w": "input_gate.weight",         "input_gate.b": ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 2

Context: ...ization=safe_serialization)   def write_tokenizer(input_tokenizer_path, save_path, push_to_hub=False):     # Initialize ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... num_key_value_heads=1,     hidden_size=2560,     intermediate_size=15360,     vocab_size=256000,     num_hidden_laye...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..."norm.scale": "norm.weight",         ".proj_k": ".k_proj",         ".proj_q": ".q_proj",         ".proj_v"...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ..., :].contiguous().clone()             state_dict["lm_head.weight"] = v[: config.vocab_size, :].contiguous()...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...del = RecurrentGemmaForCausalLM(config)     model.load_state_dict(state_dict, assign=True, strict=True)      model....

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...   model_state_dict = torch.load(input_base_path, map_location="cpu", weights_only=True)      REPLACEMENT = {   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `model_size`

Occurrences: 3

Context: ...  --input_dir /path/to/downloaded/gemma/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 2

Context: ... from the checkpoint at '{input_base_path}'")     model_state_dict = torch.load(input_base_path, map_location="cpu",...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ... """  gemma_2b_config = RecurrentGemmaConfig(     num_attention_heads=10,     num_key_value_heads=1,     hidden_size=25...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...termediate_size=15360,     vocab_size=256000,     num_hidden_layers=26, )  gemma_7b_config = RecurrentGemmaConfig()  ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...rrentGemmaConfig(     num_attention_heads=10,     num_key_value_heads=1,     hidden_size=2560,     intermediate_size=15...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...   ".proj_v": ".v_proj",         ".proj_final": ".o_proj",         "embedder.input_embedding": "embed_toke...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...     "temporal_block.proj_final": "temporal_block.out_proj",         "norm.scale": "norm.weight",         "....

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ath/to/downloaded/gemma/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... of the converted model",     )     args = parser.parse_args()      if args.convert_tokenizer:         if args...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `pickle_serialization`

Occurrences: 2

Context: ...nizer",     )     parser.add_argument(         "--pickle_serialization",         help="Whether or not to save using `saf...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `proj_final`

Occurrences: 2

Context: ...block": "temporal_block",         "temporal_block.proj_final": "temporal_block.out_proj",         "norm.scale"...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `proj_k`

Occurrences: 1

Context: ...",         "norm.scale": "norm.weight",         ".proj_k": ".k_proj",         ".proj_q": ".q_proj",       ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `proj_q`

Occurrences: 1

Context: ....weight",         ".proj_k": ".k_proj",         ".proj_q": ".q_proj",         ".proj_v": ".v_proj",       ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `proj_v`

Occurrences: 1

Context: ....k_proj",         ".proj_q": ".q_proj",         ".proj_v": ".v_proj",         ".proj_final": ".o_proj",   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...input_base_path, config, safe_serialization=True, push_to_hub=False, dtype=torch.float32):     print(f"Fetching...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...       ".proj_k": ".k_proj",         ".proj_q": ".q_proj",         ".proj_v": ".v_proj",         ".proj_fi...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `recurrent_block`

Occurrences: 1

Context: ...         ".ffw_up.w": ".up_proj.weight",         "recurrent_block": "temporal_block",         "attention_block": "t...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `recurrent_gate`

Occurrences: 4

Context: ...a_param": "recurrent_param",         "a_gate.b": "recurrent_gate.bias",         "a_gate.w": "recurrent_gate.weight...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `recurrent_param`

Occurrences: 1

Context: ...t_gate.b": "input_gate.bias",         "a_param": "recurrent_param",         "a_gate.b": "recurrent_gate.bias",     ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...sion"     )     GemmaTokenizerFast = None  import regex as re   """ Sample usage:  ``` python src/transfo...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ...f write_model(save_path, input_base_path, config, safe_serialization=True, push_to_hub=False, dtype=torch.float32):   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `save_path`

Occurrences: 8

Context: ...": "model.embed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serialization=True...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...he model to {save_path}")     else:         model.save_pretrained(save_path, safe_serialization=safe_serialization)...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...      state_dict[key] = v.contiguous()      torch.set_default_dtype(dtype)      print("Loading the checkpoint in a Ge...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...uired when passing --convert_tokenizer")          spm_path = os.path.join(args.tokenizer_checkpoint)        ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...  "a_gate.w": "recurrent_gate.weight",     }      state_dict = {}     for k, v in model_state_dict.items():   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...ot to save using `safetensors`.",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `temporal_block`

Occurrences: 4

Context: ...": ".up_proj.weight",         "recurrent_block": "temporal_block",         "attention_block": "temporal_block",   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `tokenizer_checkpoint`

Occurrences: 3

Context: ...it.pt",     )     parser.add_argument(         "--tokenizer_checkpoint",         help="Location of Gemma tokenizer model...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...ialize the tokenizer based on the `spm` model     tokenizer_class = GemmaTokenizer if GemmaTokenizerFast is None el...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `tokenizer_only`

Occurrences: 1

Context: ...      default="2B",         choices=["2B", "7B", "tokenizer_only"],         help="'f' models correspond to the fin...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...import argparse import os import warnings  import torch from accelerate import init_empty_weights  from t...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...h from accelerate import init_empty_weights  from transformers import GemmaTokenizer, RecurrentGemmaConfig, Recu...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `transformers_recurrentgemma`

Occurrences: 1

Context: ...et Gemma weights.",         default="/home/arthur/transformers_recurrentgemma/google/recurrent-gemma-2b-it/ToBeDeleted/2b-it.pt...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `up_proj`

Occurrences: 6

Context: ...w_down.w": ".down_proj.w",         ".ffw_up.b": ".up_proj.bias",         ".ffw_up.w": ".up_proj.weight",   ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...       ".proj_q": ".q_proj",         ".proj_v": ".v_proj",         ".proj_final": ".o_proj",         "embe...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...idden_size=2560,     intermediate_size=15360,     vocab_size=256000,     num_hidden_layers=26, )  gemma_7b_con...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...der the License. import argparse import os import warnings  import torch from accelerate import init_empty_w...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(input_base_path, map_location="cpu", weights_only=True)      REPLACEMENT = {         "blocks.": "la...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...edder.weight": "model.embed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serializ...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...ath, safe_serialization=safe_serialization)   def write_tokenizer(input_tokenizer_path, save_path, push_to_hub=Fals...

[View in documentation](convert_recurrent_gemma_to_hf.py_docs.md)

