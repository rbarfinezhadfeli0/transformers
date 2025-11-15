# Keywords: convert_doge_weights_to_hf.py

**File**: `src/transformers/models/doge/convert_doge_weights_to_hf.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",  ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `DogeConfig`

Occurrences: 3

Context: ....torch import load_file  from transformers import DogeConfig, DogeForCausalLM   # fmt: off # `None` means we d...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...      return all_weights      else:         raise ValueError("No .safetensors or .bin files found in the speci...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",         type=str,         h...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `all_weights`

Occurrences: 5

Context: ...ir(input_dir) if x.endswith(".safetensors")]      all_weights = {}      if safetensor_files:         if len(saf...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import os import re  import torch fro...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `convert_doge_model`

Occurrences: 2

Context: ...w_dict[new_key] = value     return new_dict   def convert_doge_model(input_dir, output_dir):     # Load and convert co...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ... could not be mapped (check the mapping).")   def convert_state_dict(original_state_dict: dict, config: DogeConfig):  ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `down_embed`

Occurrences: 2

Context: ...as": None,     r"^model.layers.(\d+).feed_forward.down_embed.weight": r"model.layers.\1.mlp.down_embed.weight"...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...j.weight",     r"^model.layers.(\d+).feed_forward.down_proj.weight": r"model.layers.\1.mlp.down_proj.weight",...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `dt_proj`

Occurrences: 2

Context: ...self_attn.A",     r"^model.layers.(\d+).self_attn.dt_proj.weight": r"model.layers.\1.self_attn.dt_proj.weig...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...del keys     r"^model.word_embed.weight": r"model.embed_tokens.weight",     r"^model.rotary_emb.rotary_emb": r"m...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 7

Context: ...     # Feedforward keys     r"^model.layers.(\d+).feed_forward.gate_proj.weight": r"model.layers.\1.mlp.gate_pro...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...mb": r"model.rotary_emb.rotary_emb",     r"^model.final_layernorm.weight": r"model.norm.weight",      # Layers keys...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...rward keys     r"^model.layers.(\d+).feed_forward.gate_proj.weight": r"model.layers.\1.mlp.gate_proj.weight",...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 8

Context: ....up_embed.weight", } # fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path.join(input...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...rs.(\d+).pre_layernorm.weight": r"model.layers.\1.input_layernorm.weight",     r"^model.layers.(\d+).pre_residual.w...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `input_residual`

Occurrences: 1

Context: ...ers.(\d+).pre_residual.weight": r"model.layers.\1.input_residual",     r"^model.layers.(\d+).post_layernorm.weight...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...import argparse import json import os import re  import torch from safetensor...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...proj.weight",     r"^model.layers.(\d+).self_attn.k_proj.weight": r"model.layers.\1.self_attn.k_proj.weigh...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...STATE_DICT_MAPPING = {     # CausalLM keys     r"^lm_head.weight": r"lm_head.weight",      # Model keys    ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 3

Context: ...rt re  import torch from safetensors.torch import load_file  from transformers import DogeConfig, DogeForCaus...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= new_dict["model.embed_tokens.weight"]     model.load_state_dict(new_dict, strict=True, assign=True)     model.sav...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `load_weights`

Occurrences: 2

Context: ...layers.\1.mlp.up_embed.weight", } # fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path....

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 2

Context: ...n files found in the specified directory.")   def map_old_key_to_new(old_key):     for pattern, replacement in STATE_D...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...   return None         else:             new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 7

Context: ...iginal_state_dict: dict, config: DogeConfig):     new_dict = {}      for old_key, value in original_state_di...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...            return None         else:             new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...proj.weight",     r"^model.layers.(\d+).self_attn.o_proj.weight": r"model.layers.\1.self_attn.o_proj.weigh...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...e specified directory.")   def map_old_key_to_new(old_key):     for pattern, replacement in STATE_DICT_MAPP...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ...d (check the mapping).")   def convert_state_dict(original_state_dict: dict, config: DogeConfig):     new_dict = {}    ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...turn new_dict   def convert_doge_model(input_dir, output_dir):     # Load and convert config     with open(os....

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ion to write HF model.",     )      args = parser.parse_args()     convert_doge_model(args.input_dir, args.out...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...s.(\d+).post_layernorm.weight": r"model.layers.\1.post_attention_layernorm.weight",     r"^model.layers.(\d+).post_residual....

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `post_attention_residual`

Occurrences: 1

Context: ...rs.(\d+).post_residual.weight": r"model.layers.\1.post_attention_residual",      # Attention keys     r"^model.layers.(\d+)...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...ers.\1.input_residual",     r"^model.layers.(\d+).post_layernorm.weight": r"model.layers.\1.post_attention_layerno...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `post_residual`

Occurrences: 1

Context: ...tion_layernorm.weight",     r"^model.layers.(\d+).post_residual.weight": r"model.layers.\1.post_attention_residua...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `pre_layernorm`

Occurrences: 1

Context: ...ht",      # Layers keys     r"^model.layers.(\d+).pre_layernorm.weight": r"model.layers.\1.input_layernorm.weight...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `pre_residual`

Occurrences: 1

Context: ...nput_layernorm.weight",     r"^model.layers.(\d+).pre_residual.weight": r"model.layers.\1.input_residual",     r...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ttention keys     r"^model.layers.(\d+).self_attn.q_proj.weight": r"model.layers.\1.self_attn.q_proj.weigh...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ...ight": r"model.embed_tokens.weight",     r"^model.rotary_emb.rotary_emb": r"model.rotary_emb.rotary_emb",     ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `router_gate`

Occurrences: 3

Context: ...j.weight",     r"^model.layers.(\d+).feed_forward.router_gate.weight": r"model.layers.\1.mlp.router_gate.weight...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `safetensor_files`

Occurrences: 7

Context: ...# fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path.join(input_dir, x) for x in os.listdir...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...mport json import os import re  import torch from safetensors.torch import load_file  from transformers import DogeCo...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...d(f)     config = DogeConfig(**config)     config.save_pretrained(output_dir)      # Load and convert weights     o...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...,      # Attention keys     r"^model.layers.(\d+).self_attn.q_proj.weight": r"model.layers.\1.self_attn.q_pro...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...    model = DogeForCausalLM(config)     if config.tie_word_embeddings:         new_dict["lm_head.weight"] = new_dict["m...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ... argparse import json import os import re  import torch from safetensors.torch import load_file  from tra...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rch from safetensors.torch import load_file  from transformers import DogeConfig, DogeForCausalLM   # fmt: off #...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `up_embed`

Occurrences: 2

Context: ...d.weight",     r"^model.layers.(\d+).feed_forward.up_embed.weight": r"model.layers.\1.mlp.up_embed.weight", ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...j.weight",     r"^model.layers.(\d+).feed_forward.up_proj.weight": r"model.layers.\1.mlp.up_proj.weight",  ...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...proj.weight",     r"^model.layers.(\d+).self_attn.v_proj.weight": r"model.layers.\1.self_attn.v_proj.weigh...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

### `word_embed`

Occurrences: 1

Context: ...r"lm_head.weight",      # Model keys     r"^model.word_embed.weight": r"model.embed_tokens.weight",     r"^mod...

[View in documentation](convert_doge_weights_to_hf.py_docs.md)

