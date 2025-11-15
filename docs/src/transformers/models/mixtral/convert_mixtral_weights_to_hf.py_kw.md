# Keywords: convert_mixtral_weights_to_hf.py

**File**: `src/transformers/models/mixtral/convert_mixtral_weights_to_hf.py`
**Keywords extracted**: 73

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...erialization)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Mistral AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `MixtralConfig`

Occurrences: 2

Context: ... os  import torch  from transformers import (     MixtralConfig,     MixtralForCausalLM, )   """ Sample usage:  `...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `MixtralForCausalLM`

Occurrences: 4

Context: ...from transformers import (     MixtralConfig,     MixtralForCausalLM, )   """ Sample usage:  ``` python src/transforme...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os  import torch  from transfo...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `attention_norm`

Occurrences: 3

Context: ...hat attention.w{q,k,v,o}, feed_fordward.w[1,2,3], attention_norm.weight and ffn_norm.weight share         # the sa...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `block_sparse_moe`

Occurrences: 8

Context: ...        w1 = merged_state_dict[f"layers.{layer_i}.block_sparse_moe.w1"]         w2 = merged_state_dict[f"layers.{lay...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 1

Context: ...l, so we need to load them all in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `contiguous_format`

Occurrences: 4

Context: ... * (expert_idx + 1), :].clone(memory_format=torch.contiguous_format)             for expert_idx in range(num_local_ex...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `convert_mixtral_weights_to_hf`

Occurrences: 1

Context: ...sage:  ``` python src/transformers/models/mixtral/convert_mixtral_weights_to_hf.py \     --input_dir /path/to/downloaded/mixtral/...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 5

Context: ...// num_shards     dim = params["hidden_size"]     dims_per_head = dim // n_heads     base = params.get("rope_thet...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ged_state_dict["norm.weight"],             "model.embed_tokens.weight": merged_state_dict["tok_embeddings.weight...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..._serialization=True):     os.makedirs(model_path, exist_ok=True)      params = read_json(os.path.join(input_...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `expert_block`

Occurrences: 6

Context: ...ge(num_local_experts)         ]          for idx, expert_block in enumerate(experts_w1):             expert_key ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `expert_idx`

Occurrences: 9

Context: ...          experts_w1 = [             w1[ffn_dim * expert_idx : ffn_dim * (expert_idx + 1), :].clone(memory_for...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `expert_key`

Occurrences: 6

Context: ...xpert_block in enumerate(experts_w1):             expert_key = f"model.layers.{layer_i}.block_sparse_moe.exper...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `feed_fordward`

Occurrences: 1

Context: ...Sharded         # Note that attention.w{q,k,v,o}, feed_fordward.w[1,2,3], attention_norm.weight and ffn_norm.weig...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `ffn_dim`

Occurrences: 8

Context: ...m_local_experts = params["num_local_experts"]     ffn_dim = params["intermediate_size"]      vocab_size = p...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 2

Context: ...l in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `ffn_norm`

Occurrences: 3

Context: ...feed_fordward.w[1,2,3], attention_norm.weight and ffn_norm.weight share         # the same storage object, s...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rt MixtralForCausalLM  model = MixtralForCausalLM.from_pretrained("/output/path") ```  Important note: you need to ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...r_shard = n_heads // num_shards     dim = params["hidden_size"]     dims_per_head = dim // n_heads     base = p...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 5

Context: ... json.dump(text, f)   def write_model(model_path, input_base_path, model_size, safe_serialization=True):     os.mak...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: .../mixtral/convert_mixtral_weights_to_hf.py \     --input_dir /path/to/downloaded/mixtral/weights --model_size ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...       {                 f"model.layers.{layer_i}.input_layernorm.weight": merged_state_dict[                     f...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...params["num_local_experts"]     ffn_dim = params["intermediate_size"]      vocab_size = params["vocab_size"]      if ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `json`

Occurrences: 5

Context: ...tations under the License. import argparse import json import os  import torch  from transformers import...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.k_proj.weight"] = permute(             merged_state_dict...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `key_value_dim`

Occurrences: 5

Context: ...heads = num_key_value_heads // num_shards         key_value_dim = dims_per_head * num_local_key_value_heads     e...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 21

Context: ....update(state_dict)      state_dict = {}      for layer_i in range(n_layers):         # Sharded         # N...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...state_dict["tok_embeddings.weight"],             "lm_head.weight": merged_state_dict["output.weight"],     ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...("Saving in the Transformers format.")      model.load_state_dict(state_dict, strict=True, assign=True)      for n,...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...oin(input_base_path, f"consolidated.{i:02d}.pt"), map_location="cpu", weights_only=True)         for i in range(...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...     base = params.get("rope_theta", 10000.0)     max_position_embeddings = 4096 * 8     num_local_experts = params["num_lo...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `memory_format`

Occurrences: 4

Context: ...expert_idx : ffn_dim * (expert_idx + 1), :].clone(memory_format=torch.contiguous_format)             for expert_i...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `merged_state_dict`

Occurrences: 15

Context: ...s_only=True)         for i in range(8)     ]      merged_state_dict = {}     for state_dict in loaded:         merged...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 4

Context: ...s f:         json.dump(text, f)   def write_model(model_path, input_base_path, model_size, safe_serialization=...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 5

Context: ...--input_dir /path/to/downloaded/mixtral/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `multiple`

Occurrences: 1

Context: ... redundant as other weights will be stitched from multiple shards. To avoid that, they are cloned.          ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 4

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 8

Context: ...ne     n_layers = params["num_hidden_layers"]     n_heads = params["num_attention_heads"]     n_heads_per_s...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `n_heads_per_shard`

Occurrences: 3

Context: ...]     n_heads = params["num_attention_heads"]     n_heads_per_shard = n_heads // num_shards     dim = params["hidden_...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...ow"]) if "sliding_window" in params else None     n_layers = params["num_hidden_layers"]     n_heads = param...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ... strict=True, assign=True)      for n, p in model.named_parameters():         assert p.device.type != "meta", f"{n} ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...params["num_hidden_layers"]     n_heads = params["num_attention_heads"]     n_heads_per_shard = n_heads // num_shards  ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...indow" in params else None     n_layers = params["num_hidden_layers"]     n_heads = params["num_attention_heads"]    ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...]      vocab_size = params["vocab_size"]      if "num_key_value_heads" in params:         num_key_value_heads = params[...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_local_experts`

Occurrences: 7

Context: ...000.0)     max_position_embeddings = 4096 * 8     num_local_experts = params["num_local_experts"]     ffn_dim = param...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_local_key_value_heads`

Occurrences: 5

Context: ...s["num_key_value_heads"]  # for GQA / MQA         num_local_key_value_heads = num_key_value_heads // num_shards         key_v...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 3

Context: ...os.path.join(input_base_path, "params.json"))     num_shards = 1      # For some reason this is a string in th...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.o_proj.weight"] = merged_state_dict[             f"layer...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...h/to/downloaded/mixtral/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to save using `safetensors`.")     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `permute`

Occurrences: 4

Context: ...eads_per_shard         key_value_dim = dim      # permute for sliced rotary     def permute(w, n_heads=n_he...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...clone(),                 f"model.layers.{layer_i}.post_attention_layernorm.weight": merged_state_dict[                     f...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.q_proj.weight"] = permute(             merged_state_dict...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 2

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...idden_layers=params["num_hidden_layers"],         rms_norm_eps=params["rms_norm_eps"],         num_key_value_hea...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ..._per_head = dim // n_heads     base = params.get("rope_theta", 10000.0)     max_position_embeddings = 4096 * 8...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...te_model(model_path, input_base_path, model_size, safe_serialization=True):     os.makedirs(model_path, exist_ok=True)...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...!= "meta", f"{n} has not been loaded!"      model.save_pretrained(model_path, safe_serialization=safe_serialization...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...   )          state_dict[f"model.layers.{layer_i}.self_attn.q_proj.weight"] = permute(             merged_sta...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...me reason this is a string in the params.json     sliding_window = int(params["sliding_window"]) if "sliding_windo...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...ange(8)     ]      merged_state_dict = {}     for state_dict in loaded:         merged_state_dict.update(state...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `tok_embeddings`

Occurrences: 1

Context: ...  "model.embed_tokens.weight": merged_state_dict["tok_embeddings.weight"],             "lm_head.weight": merged_st...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...se. import argparse import json import os  import torch  from transformers import (     MixtralConfig,   ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rgparse import json import os  import torch  from transformers import (     MixtralConfig,     MixtralForCausalL...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.v_proj.weight"] = (             merged_state_dict[f"laye...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ..."]     ffn_dim = params["intermediate_size"]      vocab_size = params["vocab_size"]      if "num_key_value_hea...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... f"consolidated.{i:02d}.pt"), map_location="cpu", weights_only=True)         for i in range(8)     ]      merged...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 1

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...path, "w") as f:         json.dump(text, f)   def write_model(model_path, input_base_path, model_size, safe_ser...

[View in documentation](convert_mixtral_weights_to_hf.py_docs.md)

