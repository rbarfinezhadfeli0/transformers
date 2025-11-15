# Keywords: convert_mistral_weights_to_hf.py

**File**: `src/transformers/models/mistral/convert_mistral_weights_to_hf.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...d(output_dir)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",  ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ....torch import load_file  from transformers import AutoTokenizer, LlamaTokenizerFast, MistralConfig, MistralForCau...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Mistral AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...oad_file  from transformers import AutoTokenizer, LlamaTokenizerFast, MistralConfig, MistralForCausalLM from transform...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `MistralConfig`

Occurrences: 4

Context: ...formers import AutoTokenizer, LlamaTokenizerFast, MistralConfig, MistralForCausalLM from transformers.integration...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...eplace > 0:             return new_key      raise ValueError(f"Key: {old_key} could not be mapped (check the m...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",         help="Location of M...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `another`

Occurrences: 1

Context: ...tokenizer_file))      # Load a chat template from another model     if tokenizer_template_name != "":      ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os import re  import torch fro...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 1

Context: ...s.weight",      # Layers keys     r"^layers.(\d+).attention_norm.weight":       r"model.layers.\1.input_layernorm....

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `cat_dim`

Occurrences: 5

Context: ...    new_key = map_old_key_to_new(old_key)         cat_dim = get_concat_dim(new_key)          if "q_proj" in...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...rained(tokenizer_template_name)         tokenizer.chat_template = template_tok.chat_template      # Finally save ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_and_write_model`

Occurrences: 2

Context: ...(**new_config_kwargs)     return new_config   def convert_and_write_model(input_dir: str, output_dir: str, max_position_emb...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_and_write_tokenizer`

Occurrences: 2

Context: ...True)     model.save_pretrained(output_dir)   def convert_and_write_tokenizer(input_dir: str, output_dir: str, tokenizer_templa...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...dict[new_key] = tensor      return new_dict   def convert_config(original_config: dict, max_position_embeddings: i...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...ensor.reshape(dim1, dim2)     return tensor   def convert_state_dict(original_state_dict: dict, config: MistralConfig)...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_state_dict_sharded`

Occurrences: 2

Context: ...oncat_dim_1):         return 1     return 0   def convert_state_dict_sharded(loaded_shards: list[dict], config: MistralConfig)...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `convert_tekken_tokenizer`

Occurrences: 2

Context: ...lLM from transformers.integrations.mistral import convert_tekken_tokenizer   # fmt: off STATE_DICT_MAPPING = {     # CausalL...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 5

Context: ..._attention_heads     dim = config.hidden_size     dims_per_head = dim // n_heads     num_key_value_heads = config...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...ed_forward.w2.weight":      r"model.layers.\1.mlp.down_proj.weight",     r"^layers.(\d+).feed_forward.w3.weig...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ok_embeddings.weight":                    r"model.embed_tokens.weight",      # Layers keys     r"^layers.(\d+).a...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...roj.weight",       # MLP keys     r"^layers.(\d+).feed_forward.w1.weight":      r"model.layers.\1.mlp.gate_proj....

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 1

Context: ...s.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":             r"model.layers.\1.post_atten...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._name != "":         template_tok = AutoTokenizer.from_pretrained(tokenizer_template_name)         tokenizer.chat_t...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `full_state_dict`

Occurrences: 4

Context: ...vert_config(params, max_position_embeddings)      full_state_dict = {}     # The model may be split between differe...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...ed_forward.w1.weight":      r"model.layers.\1.mlp.gate_proj.weight",     r"^layers.(\d+).feed_forward.w2.weig...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `get_concat_dim`

Occurrences: 2

Context: ..._dict[new_key] = tensor     return new_dict   def get_concat_dim(key):     """Return the dimension to concatenate ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...on_heads     hidden_size = config.hidden_size     head_dim = config.head_dim     num_key_value_heads = confi...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...ayers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n_heads",      ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ..._attention_heads = config.num_attention_heads     hidden_size = config.hidden_size     head_dim = config.head_d...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 14

Context: ...  return new_config   def convert_and_write_model(input_dir: str, output_dir: str, max_position_embeddings: i...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...).attention_norm.weight":       r"model.layers.\1.input_layernorm.weight",     r"^layers.(\d+).ffn_norm.weight":   ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...        "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",         "num_attention_heads": "n...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `json`

Occurrences: 7

Context: ...tations under the License. import argparse import json import os import re  import torch from safetensor...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...tion_heads, query_dim, hidden_size)         elif "k_proj" in new_key:             tensor = tensor.view(num...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 2

Context: ... dict, max_position_embeddings: int = 32768):     key_mapping = {         "hidden_size": "dim",         "num_hi...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 8

Context: ..._key_value_heads = config.num_key_value_heads     key_value_dim = head_dim * num_key_value_heads     query_dim = ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...  r"^output.weight":                            r"lm_head.weight",      # Model keys     r"^norm.weight":  ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...rt re  import torch from safetensors.torch import load_file  from transformers import AutoTokenizer, LlamaTok...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...     model = MistralForCausalLM(config)     model.load_state_dict(full_state_dict, strict=True, assign=True)     mo...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `loaded_shards`

Occurrences: 11

Context: ...n 1     return 0   def convert_state_dict_sharded(loaded_shards: list[dict], config: MistralConfig):     """Conve...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...        torch.load(os.path.join(input_dir, file), map_location="cpu", weights_only=True) for file in shards     ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 3

Context: ....layers.\1.mlp.up_proj.weight", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original sta...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 8

Context: ..._dict   def convert_config(original_config: dict, max_position_embeddings: int = 32768):     key_mapping = {         "hidde...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ..."max_position_embeddings"] = original_config.get("max_seq_len", max_position_embeddings)      # This may someti...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `modules_are_split`

Occurrences: 4

Context: ...r, output_dir: str, max_position_embeddings: int, modules_are_split: bool):     """Convert the model and save it (thi...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 9

Context: ...eturn json.load(f)   def permute_for_rope(tensor, n_heads, dim1, dim2):     """Permute the weights for the ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `n_heads_per_shard`

Occurrences: 2

Context: ..._key_value_heads = config.num_key_value_heads     n_heads_per_shard = n_heads // num_shards     num_local_key_value_h...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 1

Context: ...key_value_heads"] = original_config.get(         "n_kv_heads", new_config_kwargs["num_attention_heads"]     ) ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...idden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidden_dim",     ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...t in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...] = int(new_config_kwargs["sliding_window"])      new_config = MistralConfig(**new_config_kwargs)     return n...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `new_config_kwargs`

Occurrences: 11

Context: ...     "head_dim",         "vocab_size",     ]      new_config_kwargs = {k: original_config[v] for k, v in key_mapping....

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 8

Context: ...r sharded in different files (usual case)."""     new_dict = {}      num_attention_heads = config.num_attent...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 16

Context: ...eplacement in STATE_DICT_MAPPING.items():         new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ntion_heads": "n_heads",         "rms_norm_eps": "norm_eps",     }     similar_keys_to_keep = [         "hea...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...ent files (usual case)."""     new_dict = {}      num_attention_heads = config.num_attention_heads     hidden_size = co...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...apping = {         "hidden_size": "dim",         "num_hidden_layers": "n_layers",         "intermediate_size": "hidde...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 12

Context: ...ig.hidden_size     head_dim = config.head_dim     num_key_value_heads = config.num_key_value_heads     key_value_dim = ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `num_local_key_value_heads`

Occurrences: 4

Context: ...    n_heads_per_shard = n_heads // num_shards     num_local_key_value_heads = num_key_value_heads // num_shards     key_value...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 3

Context: ...across different files."""     new_dict = {}      num_shards = len(loaded_shards)      n_heads = config.num_at...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...s.weight",         r"model.layers.(\d+).self_attn.o_proj.weight",         r"model.layers.(\d+).mlp.down_pr...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 13

Context: ...roj.weight", } # fmt: on   def map_old_key_to_new(old_key):     """Map of a key of the original state dict ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 7

Context: ... tensor      return new_dict   def convert_config(original_config: dict, max_position_embeddings: int = 32768):    ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `original_keys`

Occurrences: 2

Context: ...se dims_per_head * num_local_key_value_heads      original_keys = loaded_shards[0].keys()     for old_key in orig...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ... dim2)     return tensor   def convert_state_dict(original_state_dict: dict, config: MistralConfig):     """Convert a s...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 7

Context: ...fig   def convert_and_write_model(input_dir: str, output_dir: str, max_position_embeddings: int, modules_are_s...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...convert the tokenizer.",     )      args = parser.parse_args()      if not args.tokenizer_only:         conver...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `permute_for_rope`

Occurrences: 5

Context: ...ath, "r") as f:         return json.load(f)   def permute_for_rope(tensor, n_heads, dim1, dim2):     """Permute the ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...).ffn_norm.weight":             r"model.layers.\1.post_attention_layernorm.weight",      # Attention keys     r"^layers.(\d+...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ew_key = map_old_key_to_new(old_key)          if "q_proj" in new_key:             tensor = tensor.view(num...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `query_dim`

Occurrences: 3

Context: ...ey_value_dim = head_dim * num_key_value_heads     query_dim = head_dim * num_attention_heads      for old_key...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 2

Context: ... could not be mapped (check the mapping).")   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...       "num_attention_heads": "n_heads",         "rms_norm_eps": "norm_eps",     }     similar_keys_to_keep = [ ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...um_attention_heads"]     )     new_config_kwargs["rope_theta"] = original_config.get("rope_theta", 10000.0)   ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...mport json import os import re  import torch from safetensors.torch import load_file  from transformers import AutoTo...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_state_dict, strict=True, assign=True)     model.save_pretrained(output_dir)   def convert_and_write_tokenizer(inp...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...).attention.w(q|k|v|o).weight": r"model.layers.\1.self_attn.\2_proj.weight",       # MLP keys     r"^layers.(...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ...ir) if file.endswith(".safetensors")]         for shard_file in shards:             original_state_dict = load...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `similar_keys_to_keep`

Occurrences: 2

Context: ...s",         "rms_norm_eps": "norm_eps",     }     similar_keys_to_keep = [         "head_dim",         "vocab_size",    ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...depending on `params.json`     new_config_kwargs["sliding_window"] = original_config.get("sliding_window")     new...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...t(         "--modules_are_split",         action="store_true",         help="If passed, then the weights of a ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `template_name`

Occurrences: 2

Context: ...nizer",     )     parser.add_argument(         "--template_name",         type=str,         default="",         h...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `template_tok`

Occurrences: 2

Context: ...del     if tokenizer_template_name != "":         template_tok = AutoTokenizer.from_pretrained(tokenizer_templat...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...                     r"model.norm.weight",     r"^tok_embeddings.weight":                    r"model.embed_tokens....

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 4

Context: ...f "tekken.json" in os.listdir(input_dir):         tokenizer_file = os.path.join(input_dir, "tekken.json")         ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `tokenizer_only`

Occurrences: 2

Context: ...iles.",     )     parser.add_argument(         "--tokenizer_only",         action="store_true",         help="If p...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `tokenizer_template_name`

Occurrences: 3

Context: ..._write_tokenizer(input_dir: str, output_dir: str, tokenizer_template_name: str = ""):     """Convert the tokenizer and save...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ... argparse import json import os import re  import torch from safetensors.torch import load_file  from tra...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rch from safetensors.torch import load_file  from transformers import AutoTokenizer, LlamaTokenizerFast, Mistral...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `transformers.integrations.mistral`

Occurrences: 1

Context: ...nizerFast, MistralConfig, MistralForCausalLM from transformers.integrations.mistral import convert_tekken_tokenizer   # fmt: off STAT...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...ed_forward.w3.weight":      r"model.layers.\1.mlp.up_proj.weight", } # fmt: on   def map_old_key_to_new(old...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ..._heads, key_value_dim, hidden_size)         elif "v_proj" in new_key:             tensor = tensor.view(num...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...lar_keys_to_keep = [         "head_dim",         "vocab_size",     ]      new_config_kwargs = {k: original_con...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...s.path.join(input_dir, file), map_location="cpu", weights_only=True) for file in shards         ]         full_s...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

### `which`

Occurrences: 2

Context: ..._dir",         help="Location of Mistral weights, which contains tokenizer.model and model folders",     ...

[View in documentation](convert_mistral_weights_to_hf.py_docs.md)

