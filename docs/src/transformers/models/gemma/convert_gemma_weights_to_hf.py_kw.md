# Keywords: convert_gemma_weights_to_hf.py

**File**: `src/transformers/models/gemma/convert_gemma_weights_to_hf.py`
**Keywords extracted**: 58

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ed(save_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_check...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `GemmaConfig`

Occurrences: 3

Context: ...port init_empty_weights  from transformers import GemmaConfig, GemmaForCausalLM, GemmaTokenizer   try:     from...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `GemmaForCausalLM`

Occurrences: 4

Context: ...ty_weights  from transformers import GemmaConfig, GemmaForCausalLM, GemmaTokenizer   try:     from transformers impo...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `GemmaTokenizer`

Occurrences: 2

Context: ...ransformers import GemmaConfig, GemmaForCausalLM, GemmaTokenizer   try:     from transformers import GemmaTokenize...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 6

Context: ...emmaTokenizer   try:     from transformers import GemmaTokenizerFast except ImportError as e:     warnings.warn(e)    ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rom transformers import GemmaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s.tokenizer_checkpoint is None:             raise ValueError("Path to the tokenizer is required when passing -...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...arse import os import warnings  import torch from accelerate import init_empty_weights  from transformers impo...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 8

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_checkpoint",         help="Abso...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os import warnings  import torch from acce...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `convert_gemma_weights_to_hf`

Occurrences: 1

Context: ... usage:  ``` python src/transformers/models/gemma/convert_gemma_weights_to_hf.py \     --input_dir /path/to/downloaded/gemma/we...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `convert_tokenizer`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--convert_tokenizer",         help="Whether or not to convert the tok...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...} LAYER_NAME_MAPPING = {"embedder.weight": "model.embed_tokens.weight"}   def write_model(save_path, input_base_...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `freqs_cis`

Occurrences: 1

Context: ...ue)["model_state_dict"]     model_state_dict.pop("freqs_cis")      state_dict = {}     for k, v in model_stat...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lLM, GemmaTokenizerFast  model = GemmaForCausalLM.from_pretrained("/output/path") tokenizer = GemmaTokenizerFast.fr...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...    num_kv_heads = config.num_key_value_heads     head_dim = config.head_dim      print(f"Fetching all param...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...attention_heads=8,     num_key_value_heads=1,     hidden_size=2048,     intermediate_size=16384, )  gemma_7b_co...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ort warnings  import torch from accelerate import init_empty_weights  from transformers import GemmaConfig, GemmaForCa...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 4

Context: ...mbed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serialization=True, push_to_hub=Fal...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `input_checkpoint`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--input_checkpoint",         help="Absolute path to the target Gemma...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 1

Context: ...dels/gemma/convert_gemma_weights_to_hf.py \     --input_dir /path/to/downloaded/gemma/weights --model_size 7B...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 2

Context: ...ization=safe_serialization)   def write_tokenizer(input_tokenizer_path, save_path, push_to_hub=False):     # Initialize ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ... num_key_value_heads=1,     hidden_size=2048,     intermediate_size=16384, )  gemma_7b_config = GemmaConfig()  CONFIG...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ... q_proj = v[:num_attn_heads, ...]                 k_proj = v[num_attn_heads : num_attn_heads + num_kv_head...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...AYER_NAME_MAPPING[k]] = v             state_dict["lm_head.weight"] = v         else:             state_dict...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...       model = GemmaForCausalLM(config)     model.load_state_dict(state_dict, assign=True, strict=False)      model...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...   model_state_dict = torch.load(input_base_path, map_location="cpu", weights_only=True)["model_state_dict"]    ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 3

Context: ...  --input_dir /path/to/downloaded/gemma/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 4

Context: ... from the checkpoint at '{input_base_path}'")     model_state_dict = torch.load(input_base_path, map_location="cpu",...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...nfig = GemmaConfig(     num_hidden_layers=18,     num_attention_heads=8,     num_key_value_heads=1,     hidden_size=204...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `num_attn_heads`

Occurrences: 7

Context: ...rue, push_to_hub=False, dtype=torch.float32):     num_attn_heads = config.num_attention_heads     hidden_size = co...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... in RAM). """  gemma_2b_config = GemmaConfig(     num_hidden_layers=18,     num_attention_heads=8,     num_key_value_...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ..._hidden_layers=18,     num_attention_heads=8,     num_key_value_heads=1,     hidden_size=2048,     intermediate_size=16...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `num_kv_heads`

Occurrences: 9

Context: ...on_heads     hidden_size = config.hidden_size     num_kv_heads = config.num_key_value_heads     head_dim = confi...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ath/to/downloaded/gemma/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... of the converted model",     )     args = parser.parse_args()      if args.convert_tokenizer:         if args...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `pickle_serialization`

Occurrences: 2

Context: ...nizer",     )     parser.add_argument(         "--pickle_serialization",         help="Whether or not to save using `saf...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...input_base_path, config, safe_serialization=True, push_to_hub=False, dtype=torch.float32):     num_attn_heads =...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...heads * 2, head_dim, hidden_size)                 q_proj = v[:num_attn_heads, ...]                 k_proj ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `qkv_proj`

Occurrences: 7

Context: ...for k, v in model_state_dict.items():         if "qkv_proj" in k:             if num_kv_heads == 1:         ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...f write_model(save_path, input_base_path, config, safe_serialization=True, push_to_hub=False, dtype=torch.float32):   ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `save_path`

Occurrences: 9

Context: ...": "model.embed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serialization=True...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ialization, private=True)     else:         model.save_pretrained(save_path, safe_serialization=safe_serialization)...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...   else:             state_dict[k] = v      torch.set_default_dtype(dtype)      print("Loading the checkpoint in a Ge...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...uired when passing --convert_tokenizer")          spm_path = os.path.join(args.tokenizer_checkpoint)        ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...dict"]     model_state_dict.pop("freqs_cis")      state_dict = {}     for k, v in model_state_dict.items():   ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...ot to save using `safetensors`.",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `tokenizer_checkpoint`

Occurrences: 3

Context: ...d=True,     )     parser.add_argument(         "--tokenizer_checkpoint",         help="Location of Gemma tokenizer model...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...ialize the tokenizer based on the `spm` model     tokenizer_class = GemmaTokenizer if GemmaTokenizerFast is None el...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `tokenizer_only`

Occurrences: 1

Context: ...      default="7B",         choices=["2B", "7B", "tokenizer_only"],         help="'f' models correspond to the fin...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 7

Context: ...import argparse import os import warnings  import torch from accelerate import init_empty_weights  from t...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...h from accelerate import init_empty_weights  from transformers import GemmaConfig, GemmaForCausalLM, GemmaTokeni...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ..., ...].repeat(num_kv_heads, 1, 1)                 v_proj = v[-num_kv_heads:, ...].repeat(num_kv_heads, 1, ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...der the License. import argparse import os import warnings  import torch from accelerate import init_empty_w...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(input_base_path, map_location="cpu", weights_only=True)["model_state_dict"]     model_state_dict.po...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...edder.weight": "model.embed_tokens.weight"}   def write_model(save_path, input_base_path, config, safe_serializ...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...ath, safe_serialization=safe_serialization)   def write_tokenizer(input_tokenizer_path, save_path, push_to_hub=Fals...

[View in documentation](convert_gemma_weights_to_hf.py_docs.md)

