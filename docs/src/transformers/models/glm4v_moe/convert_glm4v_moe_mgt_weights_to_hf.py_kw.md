# Keywords: convert_glm4v_moe_mgt_weights_to_hf.py

**File**: `src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...path}")   def parse_args():     parser = argparse.ArgumentParser(description="Convert Megatron model to HuggingFac...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `DummyClass`

Occurrences: 2

Context: ...f find_class(self, mod_name, name):         class DummyClass:             def __init__(self, *args, **kwargs):...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 5

Context: ...rt os import pickle import re from pathlib import Path  import torch from safetensors.torch import save_...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `UnpicklerWrapper`

Occurrences: 2

Context: ...port save_file   # Avoid Using Megatron Lib class UnpicklerWrapper(pickle.Unpickler):     def find_class(self, mod_n...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... name):         class DummyClass:             def __init__(self, *args, **kwargs):                 pass     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `a_dict`

Occurrences: 3

Context: ...ickler = UnpicklerWrapper   def dict_access_multi(a_dict, keys):     if len(keys) == 0:         return a_d...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...Megatron model to HuggingFace format")     parser.add_argument(         "--model_path",         type=str,       ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `add_qkv_bias`

Occurrences: 1

Context: ...ext",         "attention_bias": model_config.get("add_qkv_bias", True),         "use_qk_norm": model_config.get(...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import json import os import pickle import re fro...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ...         "model_type": "glm4v_moe_text",         "attention_bias": model_config.get("add_qkv_bias", True),        ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `attention_dim`

Occurrences: 16

Context: ...m_attention_heads,     multi_query_group_num,     attention_dim,     interleaved_qkv, ):     group_size = (num_at...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ... model_config.get("use_qk_norm", False),         "attention_dropout": 0.0,         "pad_token_id": model_config.get("...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `change_pp_to_ep`

Occurrences: 3

Context: ...r_names_by_file[(tp, pp, ep)] = tensor_names      change_pp_to_ep = False     if check_ep_or_pp_later:         pref...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `check_ep_or_pp_later`

Occurrences: 3

Context: ...origin_tp, origin_ep, origin_pp = -1, -1, -1      check_ep_or_pp_later = False     for item in Path(model_path).iterdir(...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `complete_state_dict`

Occurrences: 47

Context: ...m = num_kv_heads     attention_dim = head_dim     complete_state_dict = {}      # LLM     layer_i = 0     while f"decod...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 4

Context: ...  hf_config["vision_config"] = vision_config      config_path = os.path.join(output_path, "config.json")     wi...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `current_shard`

Occurrences: 7

Context: ...by layer     param_sizes = {}     shards = []     current_shard = {}     current_shard_size = 0     max_shard_siz...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `current_shard_size`

Occurrences: 4

Context: ...s = {}     shards = []     current_shard = {}     current_shard_size = 0     max_shard_size_bytes = max_shard_size_gb ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `current_tp`

Occurrences: 2

Context: ...sd,     keys,     original_tp,     target_tp,     current_tp,     slice_dim=None,     merge_fn=None, ):     cn...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `dict_access_multi`

Occurrences: 3

Context: ...name)   pickle.Unpickler = UnpicklerWrapper   def dict_access_multi(a_dict, keys):     if len(keys) == 0:         ret...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 7

Context: ...language_model.layers.{layer_i}.mlp.experts.{idx}.down_proj.weight"] = (                     weight.clone()  ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `down_proj_weight`

Occurrences: 2

Context: ...p_proj.weight"] = up_proj_weight.clone()          down_proj_weight = torch.cat(             full_weights[f"vision_mo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `downsample_ratio`

Occurrences: 1

Context: ...l_merge_size": model_config["vision_config"].get("downsample_ratio", 2),             "temporal_patch_size": model_co...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `dummy_parameter`

Occurrences: 2

Context: ...):                     if "_extra_state" in k or "dummy_parameter" in k:                         file_sd.pop(k)    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `e_score_correction_bias`

Occurrences: 1

Context: ...[f"model.language_model.layers.{layer_i}.mlp.gate.e_score_correction_bias"] = (                 full_weights[f"decoder.laye...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `element_size`

Occurrences: 4

Context: ...y]         layer_size = sum(param.numel() * param.element_size() for param in layer_weights.values())         if...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...i += 1      # Embedd Model, LM Head, and Norm     embed_tokens = torch.cat(full_weights["embedding.word_embeddin...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...odel_config.get("pad_token_id", 151329),         "eos_token_id": model_config.get("eos_token_id", [151329, 15133...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `ep_map`

Occurrences: 4

Context: ... next_vit_layer_offset = vit_layer_offset         ep_map = {}         tp_map = {}         tp_seen = set() ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...sion_num_layers=24):     os.makedirs(output_path, exist_ok=True)      layered_dict = {}     for layer_idx in...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `expert_bias`

Occurrences: 1

Context: ...ull_weights[f"decoder.layers.{layer_i}.mlp.router.expert_bias"]             )              complete_state_dict[...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `ffn_hidden_size`

Occurrences: 1

Context: ...           "intermediate_size": model_config.get("ffn_hidden_size", 13696),             "hidden_act": model_config[...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `file_path`

Occurrences: 3

Context: ... if groups[2] is not None else 0                  file_path = item / "model_optim_rng.pt"                 ass...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `file_sd`

Occurrences: 13

Context: ...ptim_rng.pt not found in {item}"                  file_sd = torch.load(file_path, map_location="cpu", weigh...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...guage_model.norm.weight"] = full_weights["decoder.final_layernorm.weight"].clone()      # VLM     for layer_i in ra...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `find_class`

Occurrences: 2

Context: ...class UnpicklerWrapper(pickle.Unpickler):     def find_class(self, mod_name, name):         class DummyClass: ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `find_expert_weight`

Occurrences: 3

Context: ...x].clone(),         ),         dim=0,     )   def find_expert_weight(input_dict, layer_num, fc1=True):     if fc1:    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `find_vpp`

Occurrences: 2

Context: ...     organized_sd[pp][(ep, tp)] = file_sd         find_vpp = "model0" in file_sd      # support VPP, if each...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `full_name`

Occurrences: 24

Context: ...s()):             sd = tp_map[tp]             for full_name, tensor in sd["model"].items():                 i...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `full_weights`

Occurrences: 55

Context: ....bias",         "position_embeddings",     ]      full_weights = {}      vit_layer_offset = 0     llm_layer_offs...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 9

Context: ...e(sd_list, list):         sd_list = [sd_list]     gate_proj = torch.cat([sd.chunk(dim=0, chunks=2)[0].clone()...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `gate_proj_weight`

Occurrences: 8

Context: ...erate(routed_expert_fc1_weights):                 gate_proj_weight, up_proj_weight = merge_glu_vit([weight])        ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...         )          else:             # MLP - Use gate_up_proj             gate_proj_weight, up_proj_weight = me...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `group_size`

Occurrences: 2

Context: ...m,     attention_dim,     interleaved_qkv, ):     group_size = (num_attention_heads // multi_query_group_num +...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ..._config.get("llm_attn_query_size", 12288)         head_dim = text_config.get("attention_dim", llm_attn_query...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `hf_config`

Occurrences: 4

Context: ...  vision_num_layers=vision_num_layers,     )      hf_config = {         "architectures": ["Glm4vMoeForConditi...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...el_config.get("video_token_id", 151364),         "hidden_act": text_config.get("hidden_act", "silu"),         ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ..._config"].get("hidden_act", "silu"),             "hidden_dropout_prob": model_config["vision_config"].get("hidden_dropo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...: text_config.get("hidden_act", "silu"),         "hidden_size": text_config.get("hidden_size", 4096),         "...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `ignore_list`

Occurrences: 3

Context: ...ocks         organized_sd = organized_sd_vpp      ignore_list = ["_extra_state", "dummy_parameter"]     layer_s...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `image_end_token_id`

Occurrences: 2

Context: ...fig.get("image_start_token_id", 151339),         "image_end_token_id": model_config.get("image_end_token_id", 151340),...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...          "initializer_range": 0.02,             "image_size": model_config["vision_config"].get("image_size",...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `image_start_token_id`

Occurrences: 2

Context: ...on"],         "model_type": "glm4v_moe",         "image_start_token_id": model_config.get("image_start_token_id", 151339...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...os_token_id", [151329, 151336, 151338]),         "image_token_id": model_config.get("image_token_id", 151363),    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 3

Context: ...t_shard:         shards.append(current_shard)     index_dict = {"metadata": {"total_size": sum(param_sizes.val...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `index_path`

Occurrences: 2

Context: ...     print(f"  Keys in shard: {len(shard)}")      index_path = os.path.join(output_path, "model.safetensors.in...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...": text_config.get("hidden_size", 4096),         "initializer_range": 0.02,         "intermediate_size": text_config....

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `input_dict`

Occurrences: 4

Context: ... ),         dim=0,     )   def find_expert_weight(input_dict, layer_num, fc1=True):     if fc1:         patter...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...tate_dict[f"model.language_model.layers.{layer_i}.input_layernorm.weight"] = full_weights[                 f"decode...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `interleaved_qkv`

Occurrences: 9

Context: ...    multi_query_group_num,     attention_dim,     interleaved_qkv, ):     group_size = (num_attention_heads // mult...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...096),         "initializer_range": 0.02,         "intermediate_size": text_config.get("intermediate_size", 10944),   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ...em in Path(model_path).iterdir():         if item.is_dir():             match = re.match(r"mp_rank_(\d{2})...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `json`

Occurrences: 6

Context: ...ations under the License.  import argparse import json import os import pickle import re from pathlib im...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `k_bias`

Occurrences: 2

Context: ...ar_qkv.bias" in full_weights:             q_bias, k_bias, v_bias = merge_qkv(                 sd_list=full...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...f"model.language_model.layers.{layer_i}.self_attn.k_proj.weight"] = k.clone()         complete_state_dict[...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 25

Context: ...lue in state_dict.items():             if f"model.language_model.layers.{layer_idx}." in key:                 if i...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 57

Context: ...d_dim     complete_state_dict = {}      # LLM     layer_i = 0     while f"decoder.layers.{layer_i}.self_att...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...th, exist_ok=True)      layered_dict = {}     for layer_idx in range(num_layers):         layer_key = f"layer...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_key`

Occurrences: 8

Context: ...}     for layer_idx in range(num_layers):         layer_key = f"layer_{layer_idx}"         layered_dict[layer...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...j.clone().contiguous()      if "vision_projection.layer_norm.weight" in full_weights:         complete_state_d...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_norm_weight`

Occurrences: 7

Context: ...ecoder.layers.{layer_i}.self_attention.linear_qkv.layer_norm_weight" in full_weights:         if f"decoder.layers.{la...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...dim=0,     )   def find_expert_weight(input_dict, layer_num, fc1=True):     if fc1:         pattern = re.comp...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_order`

Occurrences: 5

Context: ...[key] = value      # Determine layer ordering     layer_order = []     for i in range(num_layers):         laye...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_share_list`

Occurrences: 3

Context: ...re_list = ["_extra_state", "dummy_parameter"]     layer_share_list = [         "norm",         "conv3d",         "do...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_size`

Occurrences: 2

Context: ...  layer_weights = layered_dict[layer_key]         layer_size = sum(param.numel() * param.element_size() for pa...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layer_weights`

Occurrences: 3

Context: ...* 1024      for layer_key in layer_order:         layer_weights = layered_dict[layer_key]         layer_size = su...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layered_dict`

Occurrences: 8

Context: ...     os.makedirs(output_path, exist_ok=True)      layered_dict = {}     for layer_idx in range(num_layers):     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `layernorm_epsilon`

Occurrences: 2

Context: ...um", 2),         "rms_norm_eps": text_config.get("layernorm_epsilon", 1e-05),         "dtype": text_config.get("torch...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `linear_fc_extra`

Occurrences: 1

Context: ... proj = torch.cat(full_weights["vision_projection.linear_fc_extra.weight"], dim=0)      complete_state_dict["model....

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `linear_proj`

Occurrences: 3

Context: ...   "mlp.linear_fc2.bias",         "self_attention.linear_proj.bias",         "position_embeddings",     ]      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `linear_qkv`

Occurrences: 8

Context: ...  while f"decoder.layers.{layer_i}.self_attention.linear_qkv.layer_norm_weight" in full_weights:         if f"...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `llm_attn_query_size`

Occurrences: 5

Context: ...text_config.get("num_key_value_heads", 8)         llm_attn_query_size = text_config.get("llm_attn_query_size", 12288)  ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `llm_layer_offset`

Occurrences: 5

Context: ...  full_weights = {}      vit_layer_offset = 0     llm_layer_offset = 0     llm_layer_pattern = re.compile(r"^(decode...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `llm_layer_pattern`

Occurrences: 5

Context: ...vit_layer_offset = 0     llm_layer_offset = 0     llm_layer_pattern = re.compile(r"^(decoder\.layers\.)(\d+)(\..*)$")...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `llm_name_match`

Occurrences: 2

Context: ...st):                     continue                 llm_name_match = llm_layer_pattern.match(full_name)             ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `llm_num_heads`

Occurrences: 4

Context: ... text_config.get("num_hidden_layers", 46)         llm_num_heads = text_config.get("num_attention_heads", 96)     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...embed_tokens.weight"] = embed_tokens.clone()      lm_head = torch.cat(full_weights["output_layer.weight"], ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...                  file_sd = torch.load(file_path, map_location="cpu", weights_only=False)                  for k...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..._config.get("intermediate_size", 10944),         "max_position_embeddings": text_config.get("seq_length", 131072),         ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `max_shard_size_bytes`

Occurrences: 2

Context: ...current_shard = {}     current_shard_size = 0     max_shard_size_bytes = max_shard_size_gb * 1024 * 1024 * 1024      for...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `max_shard_size_gb`

Occurrences: 3

Context: ...  def save_sharded_model(state_dict, output_path, max_shard_size_gb=5, num_layers=46, vision_num_layers=24):     os.m...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_fn`

Occurrences: 3

Context: ...arget_tp,     current_tp,     slice_dim=None,     merge_fn=None, ):     cnt = original_tp // target_tp     o...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_glu`

Occurrences: 1

Context: ...v = torch.cat(v, dim=0)      return q, k, v   def merge_glu(sd_list):     return torch.cat(         [sd.chunk...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_glu_vit`

Occurrences: 6

Context: ...() for sd in sd_list],         dim=0,     )   def merge_glu_vit(sd_list, original_tp=None):     if not isinstance...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_qkv`

Occurrences: 4

Context: ...ict_access_multi(a_dict[keys[0]], keys[1:])   def merge_qkv(     sd_list,     original_tp,     num_attention_...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_tensors`

Occurrences: 1

Context: ...atched) + idx] = weight      return weights   def merge_tensors(     tp_sd,     keys,     original_tp,     target...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `merge_tp_weights`

Occurrences: 2

Context: ..._dict, f, indent=2)      return len(shards)   def merge_tp_weights(model_path, output_path, vllm_config_path=None): ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `mgt_sd`

Occurrences: 3

Context: ... origin_pp = 1      tensor_names_by_file = {}     mgt_sd = {}     for item in Path(model_path).iterdir(): ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `mod_name`

Occurrences: 5

Context: ...apper(pickle.Unpickler):     def find_class(self, mod_name, name):         class DummyClass:             def...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `model_config`

Occurrences: 28

Context: ...   with open(vllm_config_path, "r") as f:         model_config = json.load(f)         print(model_config)       ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `model_keys`

Occurrences: 3

Context: ...le_sd in organized_sd[i].items():                 model_keys = sorted(                     [key for key in fil...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `model_optim_rng`

Occurrences: 2

Context: ... None else 0                  file_path = item / "model_optim_rng.pt"                 assert file_path.exists(), f"...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 5

Context: ...2)      return len(shards)   def merge_tp_weights(model_path, output_path, vllm_config_path=None):     origin_...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...": ["Glm4vMoeForConditionalGeneration"],         "model_type": "glm4v_moe",         "image_start_token_id": mo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `moe_intermediate_size`

Occurrences: 2

Context: ...5,         "tie_word_embeddings": False,         "moe_intermediate_size": text_config.get("moe_intermediate_size", 1408),...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `mp_rank_`

Occurrences: 2

Context: ... if item.is_dir():             match = re.match(r"mp_rank_(\d{2})(?:_(\d{3}))?(?:_(\d{3}))?", item.name)    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ... {"rope_type": "default", "rope_theta": 10000.0, "mrope_section": [8, 12, 12]},     }     hf_config["text_config"...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `multi_query_group_num`

Occurrences: 14

Context: ...st,     original_tp,     num_attention_heads,     multi_query_group_num,     attention_dim,     interleaved_qkv, ):     g...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `n_group`

Occurrences: 2

Context: ...nfig.get("moe_intermediate_size", 1408),         "n_group": text_config.get("n_group", 1),         "n_route...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `n_routed_experts`

Occurrences: 2

Context: ...n_group": text_config.get("n_group", 1),         "n_routed_experts": text_config.get("n_routed_experts", 128),      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `n_shared_experts`

Occurrences: 2

Context: ...ext_config.get("n_routed_experts", 128),         "n_shared_experts": text_config.get("n_shared_experts", 1),        ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `name_match`

Occurrences: 2

Context: ...st):                     continue                 name_match = llm_layer_pattern.match(full_name)             ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `next_llm_layer_offset`

Occurrences: 8

Context: ...ys()):         pp_dict = organized_sd[pp]         next_llm_layer_offset = llm_layer_offset         next_vit_layer_offset ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `next_vit_layer_offset`

Occurrences: 5

Context: ... next_llm_layer_offset = llm_layer_offset         next_vit_layer_offset = vit_layer_offset         ep_map = {}         tp...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `norm_topk_prob`

Occurrences: 2

Context: ... text_config.get("n_shared_experts", 1),         "norm_topk_prob": text_config.get("norm_topk_prob", True),       ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 14

Context: ... def merge_qkv(     sd_list,     original_tp,     num_attention_heads,     multi_query_group_num,     attention_dim,   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ...text_config.get("norm_topk_prob", True),         "num_experts_per_tok": text_config.get("num_experts_per_tok", 8),     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...pth", 24)         vit_n_head = vision_config.get("num_heads", 12)      print(         f"Model parameters: num...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...nfig", {})          num_layers = text_config.get("num_hidden_layers", 46)         llm_num_heads = text_config.get("nu...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...ads", 96)         num_kv_heads = text_config.get("num_key_value_heads", 8)         llm_attn_query_size = text_config.ge...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_kv_heads`

Occurrences: 3

Context: ...ext_config.get("num_attention_heads", 96)         num_kv_heads = text_config.get("num_key_value_heads", 8)      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `num_layers`

Occurrences: 11

Context: ...del(state_dict, output_path, max_shard_size_gb=5, num_layers=46, vision_num_layers=24):     os.makedirs(output...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...self_attn.v_proj.bias"] = v_bias.clone()          o_proj = torch.cat(full_weights[f"decoder.layers.{layer_...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `offset_layer`

Occurrences: 6

Context: ...id global variable issues                     def offset_layer(x, offset=llm_layer_offset):                     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `organized_sd`

Occurrences: 7

Context: ...file), "maybe some problem in origin weight"      organized_sd = {}     for (tp, pp, ep), file_sd in mgt_sd.item...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `organized_sd_vpp`

Occurrences: 4

Context: ...llel as pp n * origin_pp     if find_vpp:         organized_sd_vpp = {}         for i in range(origin_pp):          ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `origin_ep`

Occurrences: 10

Context: ...tput_path, vllm_config_path=None):     origin_tp, origin_ep, origin_pp = -1, -1, -1      check_ep_or_pp_later...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `origin_pp`

Occurrences: 17

Context: ...vllm_config_path=None):     origin_tp, origin_ep, origin_pp = -1, -1, -1      check_ep_or_pp_later = False   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `origin_tp`

Occurrences: 10

Context: ...el_path, output_path, vllm_config_path=None):     origin_tp, origin_ep, origin_pp = -1, -1, -1      check_ep_...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `original_tp`

Occurrences: 11

Context: ...[0]], keys[1:])   def merge_qkv(     sd_list,     original_tp,     num_attention_heads,     multi_query_group_n...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...sion_config"].get("patch_size", 14),             "out_hidden_size": model_config.get("hidden_size", 4096),         ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `output_layer`

Occurrences: 1

Context: ...ns.clone()      lm_head = torch.cat(full_weights["output_layer.weight"], dim=0)     complete_state_dict["lm_head...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `output_path`

Occurrences: 11

Context: ..._fn(sd_list)   def save_sharded_model(state_dict, output_path, max_shard_size_gb=5, num_layers=46, vision_num_l...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...alse),         "attention_dropout": 0.0,         "pad_token_id": model_config.get("pad_token_id", 151329),      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `param_name`

Occurrences: 5

Context: ...{}             current_shard_size = 0         for param_name, param in layer_weights.items():             curr...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `param_sizes`

Occurrences: 3

Context: ... # Calculate sizes and create shards by layer     param_sizes = {}     shards = []     current_shard = {}     c...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...on complete! Model saved to {output_path}")   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...: text_config.get("vocab_size", 151424),         "partial_rotary_factor": 0.5,         "tie_word_embeddings": False,     ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ous()     )     complete_state_dict["model.visual.patch_embed.proj.weight"] = (         full_weights["vision_mo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...ion_config"].get("image_size", 336),             "patch_size": model_config["vision_config"].get("patch_size",...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport json import os import pickle import re from pathlib import Path  import torch from safetensors.torch ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pickle`

Occurrences: 3

Context: ...se.  import argparse import json import os import pickle import re from pathlib import Path  import torch ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...     complete_state_dict["model.visual.embeddings.position_embedding.weight"] = (         full_weights["vision_model.p...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...      "self_attention.linear_proj.bias",         "position_embeddings",     ]      full_weights = {}      vit_layer_off...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...tate_dict[f"model.language_model.layers.{layer_i}.post_attention_layernorm.weight"] = (                 full_weights[f"decod...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `post_conv_layernorm`

Occurrences: 3

Context: ...ioned in the expected output     if "vision_model.post_conv_layernorm.weight" in full_weights:         complete_state_d...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 3

Context: ...ne().contiguous()         )      if "vision_model.post_layernorm.weight" in full_weights:         complete_state_d...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `post_projection_norm`

Occurrences: 2

Context: ...         complete_state_dict["model.visual.merger.post_projection_norm.weight"] = full_weights[             "vision_proj...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pp_dict`

Occurrences: 2

Context: ...   for pp in sorted(organized_sd.keys()):         pp_dict = organized_sd[pp]         next_llm_layer_offset ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pp_values`

Occurrences: 3

Context: ...           if len(locations) > 1:                 pp_values = {loc[1] for loc in locations}                 i...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `pre_mlp_layernorm`

Occurrences: 2

Context: ...         ]          if f"decoder.layers.{layer_i}.pre_mlp_layernorm.weight" in full_weights:             complete_sta...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `prefix_distribution`

Occurrences: 5

Context: ...o_ep = False     if check_ep_or_pp_later:         prefix_distribution = {}          for (tp, pp, ep), prefixes in tenso...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `proj_weight`

Occurrences: 2

Context: ...v.weight"] = torch.cat((q, k, v), dim=0)          proj_weight = torch.cat(             full_weights[f"vision_mo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `q_bias`

Occurrences: 2

Context: ...ion.linear_qkv.bias" in full_weights:             q_bias, k_bias, v_bias = merge_qkv(                 sd_l...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...f"model.language_model.layers.{layer_i}.self_attn.q_proj.weight"] = q.clone()         complete_state_dict[...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ..._config.get("multi_query_group_num", 2),         "rms_norm_eps": text_config.get("layernorm_epsilon", 1e-05),   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...xt_config.get("num_experts_per_tok", 8),         "rope_parameters": {"rope_type": "default", "rope_theta": 10000.0,...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...     "rope_parameters": {"rope_type": "default", "rope_theta": 10000.0, "mrope_section": [8, 12, 12]},     }  ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...xperts_per_tok", 8),         "rope_parameters": {"rope_type": "default", "rope_theta": 10000.0, "mrope_sectio...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...rt re from pathlib import Path  import torch from safetensors.torch import save_file   # Avoid Using Megatron Lib cla...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `save_file`

Occurrences: 2

Context: ... Path  import torch from safetensors.torch import save_file   # Avoid Using Megatron Lib class UnpicklerWrapp...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `save_sharded_model`

Occurrences: 2

Context: ...fn is not None     return merge_fn(sd_list)   def save_sharded_model(state_dict, output_path, max_shard_size_gb=5, num...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `sd_list`

Occurrences: 17

Context: ...i(a_dict[keys[0]], keys[1:])   def merge_qkv(     sd_list,     original_tp,     num_attention_heads,     mu...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `self_attention`

Occurrences: 11

Context: ..."router",         "mlp.linear_fc2.bias",         "self_attention.linear_proj.bias",         "position_embeddings",...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...tate_dict[f"model.language_model.layers.{layer_i}.self_attn.q_proj.weight"] = q.clone()         complete_stat...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...      "max_position_embeddings": text_config.get("seq_length", 131072),         "num_attention_heads": text_co...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `shard_filename`

Occurrences: 4

Context: ...}      for i, shard in enumerate(shards):         shard_filename = f"model-{i + 1:05d}-of-{len(shards):05d}.safete...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `shard_path`

Occurrences: 2

Context: ... 1:05d}-of-{len(shards):05d}.safetensors"         shard_path = os.path.join(output_path, shard_filename)      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `shared_experts`

Occurrences: 6

Context: ...lone()          if f"decoder.layers.{layer_i}.mlp.shared_experts.linear_fc1.weight" in full_weights:             r...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `slice_dim`

Occurrences: 3

Context: ...  original_tp,     target_tp,     current_tp,     slice_dim=None,     merge_fn=None, ):     cnt = original_tp...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `spatial_merge_size`

Occurrences: 1

Context: ...g"].get("layernorm_epsilon", 1e-05),             "spatial_merge_size": model_config["vision_config"].get("downsample_r...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `split_glu`

Occurrences: 1

Context: ...list], dim=0)     return gate_proj, up_proj   def split_glu(sd, cnt, idx):     return torch.cat(         (   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...return merge_fn(sd_list)   def save_sharded_model(state_dict, output_path, max_shard_size_gb=5, num_layers=46,...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `t_patch`

Occurrences: 1

Context: ...l_patch_size": model_config["vision_config"].get("t_patch", 2),         }         hf_config["vision_config"...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `target_tp`

Occurrences: 2

Context: ...ensors(     tp_sd,     keys,     original_tp,     target_tp,     current_tp,     slice_dim=None,     merge_fn...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `temporal_patch_size`

Occurrences: 1

Context: ...config"].get("downsample_ratio", 2),             "temporal_patch_size": model_config["vision_config"].get("t_patch", 2)...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tensor_names`

Occurrences: 3

Context: ...  mgt_sd[(tp, pp, ep)] = file_sd                  tensor_names = set()                 if "model" in file_sd:   ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tensor_names_by_file`

Occurrences: 4

Context: ...gin_ep = 1                     origin_pp = 1      tensor_names_by_file = {}     mgt_sd = {}     for item in Path(model_p...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 25

Context: ... json.load(f)         print(model_config)         text_config = model_config.get("text_config", {})         vis...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...),         "partial_rotary_factor": 0.5,         "tie_word_embeddings": False,         "moe_intermediate_size": text_co...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 21

Context: ...pickle import re from pathlib import Path  import torch from safetensors.torch import save_file   # Avoid...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `torch_dtype`

Occurrences: 1

Context: ...silon", 1e-05),         "dtype": text_config.get("torch_dtype", "bfloat16"),         "use_cache": text_config.g...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ...nd(current_shard)     index_dict = {"metadata": {"total_size": sum(param_sizes.values())}, "weight_map": {}}  ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tp_map`

Occurrences: 4

Context: ...et = vit_layer_offset         ep_map = {}         tp_map = {}         tp_seen = set()         for (ep, tp)...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tp_sd`

Occurrences: 2

Context: ...ight      return weights   def merge_tensors(     tp_sd,     keys,     original_tp,     target_tp,     cu...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `tp_seen`

Occurrences: 3

Context: ...t         ep_map = {}         tp_map = {}         tp_seen = set()         for (ep, tp), item in pp_dict.ite...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `transformers_version`

Occurrences: 1

Context: ...onfig.get("video_end_token_id", 151342),         "transformers_version": "4.57.0.dev0",     }     txt_config = {        ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `txt_config`

Occurrences: 2

Context: ... "transformers_version": "4.57.0.dev0",     }     txt_config = {         "model_type": "glm4v_moe_text",      ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 9

Context: ...unks=2)[0].clone() for sd in sd_list], dim=0)     up_proj = torch.cat([sd.chunk(dim=0, chunks=2)[1].clone()...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `up_proj_weight`

Occurrences: 8

Context: ...t_fc1_weights):                 gate_proj_weight, up_proj_weight = merge_glu_vit([weight])                 complet...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...t_config.get("torch_dtype", "bfloat16"),         "use_cache": text_config.get("use_cache", True),         "vo...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `use_qk_norm`

Occurrences: 2

Context: ... model_config.get("add_qkv_bias", True),         "use_qk_norm": model_config.get("use_qk_norm", False),        ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `v_bias`

Occurrences: 2

Context: ...ias" in full_weights:             q_bias, k_bias, v_bias = merge_qkv(                 sd_list=full_weights...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...f"model.language_model.layers.{layer_i}.self_attn.v_proj.weight"] = v.clone()          if f"decoder.layers...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `video_end_token_id`

Occurrences: 2

Context: ...fig.get("video_start_token_id", 151341),         "video_end_token_id": model_config.get("video_end_token_id", 151342),...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `video_start_token_id`

Occurrences: 2

Context: ...onfig.get("image_end_token_id", 151340),         "video_start_token_id": model_config.get("video_start_token_id", 151341...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...el_config.get("image_token_id", 151363),         "video_token_id": model_config.get("video_token_id", 151364),    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 19

Context: ...fig = model_config.get("text_config", {})         vision_config = model_config.get("vision_config", {})          ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 16

Context: ...)(\..*)$")     vit_layer_pattern = re.compile(r"^(vision_model\.transformer\.layers\.)(\d+)(\..*)$")     for pp ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vision_num_layers`

Occurrences: 10

Context: ... output_path, max_shard_size_gb=5, num_layers=46, vision_num_layers=24):     os.makedirs(output_path, exist_ok=True) ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vision_projection`

Occurrences: 7

Context: ... gate_proj, up_proj = merge_glu_vit(full_weights["vision_projection.encoder.linear_fc1.weight"])      down_proj = tor...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `visual_layer_`

Occurrences: 2

Context: ...n range(vision_num_layers):         layer_key = f"visual_layer_{layer_idx}"         layered_dict[layer_key] = {} ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vit_layer_offset`

Occurrences: 4

Context: ...on_embeddings",     ]      full_weights = {}      vit_layer_offset = 0     llm_layer_offset = 0     llm_layer_patter...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vit_layer_pattern`

Occurrences: 3

Context: ....compile(r"^(decoder\.layers\.)(\d+)(\..*)$")     vit_layer_pattern = re.compile(r"^(vision_model\.transformer\.layer...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vit_n_head`

Occurrences: 3

Context: ...m_layers = vision_config.get("depth", 24)         vit_n_head = vision_config.get("num_heads", 12)      print( ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vit_name_match`

Occurrences: 2

Context: ...tern.sub(offset_layer, full_name)                 vit_name_match = vit_layer_pattern.match(full_name)             ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vllm_config_path`

Occurrences: 3

Context: ...)   def merge_tp_weights(model_path, output_path, vllm_config_path=None):     origin_tp, origin_ep, origin_pp = -1, ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...he": text_config.get("use_cache", True),         "vocab_size": text_config.get("vocab_size", 151424),         ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `vp_blocks`

Occurrences: 2

Context: ... x: int(x[5:]),                 )                 vp_blocks = len(model_keys)                 for idx, key in...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 2

Context: ...ata": {"total_size": sum(param_sizes.values())}, "weight_map": {}}      for i, shard in enumerate(shards):    ...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `weight_num`

Occurrences: 2

Context: ... pattern.match(key)         if match:             weight_num = int(match.group(1))             matched.append(...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...le_sd = torch.load(file_path, map_location="cpu", weights_only=False)                  for k in list(file_sd.key...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ... embed_tokens = torch.cat(full_weights["embedding.word_embeddings.weight"], dim=0)     complete_state_dict["model.l...

[View in documentation](convert_glm4v_moe_mgt_weights_to_hf.py_docs.md)

