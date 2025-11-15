# Keywords: convert_mamba_ssm_checkpoint.py

**File**: `src/transformers/models/bamba/convert_mamba_ssm_checkpoint.py`
**Keywords extracted**: 112

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ....torch import save_file  from transformers import AutoTokenizer from transformers.utils import SAFE_WEIGHTS_INDEX...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `BambaConfig`

Occurrences: 5

Context: ...FE_WEIGHTS_NAME  from .configuration_bamba import BambaConfig   def convert_state_dict_from_mamba_ssm(original_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `Optional`

Occurrences: 2

Context: ... import re from os import path from typing import Optional, Union  import torch from huggingface_hub import ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `SAFE_WEIGHTS_INDEX_NAME`

Occurrences: 2

Context: ...port AutoTokenizer from transformers.utils import SAFE_WEIGHTS_INDEX_NAME, SAFE_WEIGHTS_NAME  from .configuration_bamba imp...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ssm_cfg"].get("layer") != "Mamba2":         raise ValueError("Conversion script only supports Mamba2")      # ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         "--mamba_ssm_checkpoint_di...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... `mamba2_ssm` package to be installed."""  import argparse import json import os import re from os import pa...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attention_layer_indices`

Occurrences: 3

Context: ...m_key_value_heads = attn_cfg["num_heads_kv"]      attention_layer_indices = config_ssm.get("attn_layer_idx")     if attenti...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_cfg`

Occurrences: 9

Context: ...supports Mamba2")      # Set attention values     attn_cfg = config_ssm.get("attn_cfg")     if attn_cfg:    ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_layer_idx`

Occurrences: 1

Context: ..."]      attention_layer_indices = config_ssm.get("attn_layer_idx")     if attention_layer_indices:         hf_conf...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_layer_indices`

Occurrences: 1

Context: ...    if attention_layer_indices:         hf_config.attn_layer_indices = attention_layer_indices      # Padded vocab siz...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_rotary_emb`

Occurrences: 1

Context: ..."], "Only support no out bias."         hf_config.attn_rotary_emb = attn_cfg["rotary_emb_dim"]         hf_config.nu...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...tokenizer_path)         for key in [             "bos_token_id",             "eos_token_id",             "pad_to...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `config`

Occurrences: 9

Context: ...     **kwargs, ) -> BambaConfig:     """Convert a config from mamba_ssm to a BambaConfig from here."""    ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...  }      # Load and save config based on name     config_path = path.join(mamba_ssm_checkpoint_path, "config.js...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `config_ssm`

Occurrences: 12

Context: ...torch.py def convert_ssm_config_to_hf_config(     config_ssm: dict,     **kwargs, ) -> BambaConfig:     """Con...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `configuration_bamba`

Occurrences: 1

Context: ...SAFE_WEIGHTS_INDEX_NAME, SAFE_WEIGHTS_NAME  from .configuration_bamba import BambaConfig   def convert_state_dict_from_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `convert_mamba_ssm_checkpoint_file_to_huggingface_model_file`

Occurrences: 2

Context: ...ba.convert_mamba_ssm_checkpoint_to_pytorch.py def convert_mamba_ssm_checkpoint_file_to_huggingface_model_file(     mamba_ssm_checkpoint_path: str,     precisio...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `convert_mamba_ssm_checkpoint_to_pytorch`

Occurrences: 2

Context: ...e_dict   # Adapted from transformers.models.mamba.convert_mamba_ssm_checkpoint_to_pytorch.py def convert_ssm_config_to_hf_config(     confi...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `convert_ssm_config_to_hf_config`

Occurrences: 2

Context: ...ba.convert_mamba_ssm_checkpoint_to_pytorch.py def convert_ssm_config_to_hf_config(     config_ssm: dict,     **kwargs, ) -> BambaCo...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `convert_state_dict_from_mamba_ssm`

Occurrences: 2

Context: ...rom .configuration_bamba import BambaConfig   def convert_state_dict_from_mamba_ssm(original_sd: dict) -> dict[str, torch.Tensor]:   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `d_intermediate`

Occurrences: 1

Context: ...l"]     hf_config.intermediate_size = config_ssm["d_intermediate"]     hf_config.mamba_n_heads = (hf_config.hidden...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...g entries     hf_config.hidden_size = config_ssm["d_model"]     hf_config.intermediate_size = config_ssm["d...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...lp         k = k.replace("mlp.fc2", "feed_forward.down_proj")          if "mlp.fc1" in k:             param, ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...or embeddings         k = k.replace("embedding", "embed_tokens")          # for mixer         k = k.replace("mix...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...key in [             "bos_token_id",             "eos_token_id",             "pad_token_id",         ]:         ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...      # for mlp         k = k.replace("mlp.fc2", "feed_forward.down_proj")          if "mlp.fc1" in k:          ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `filename_pattern`

Occurrences: 3

Context: ...  max_shard_size: Union[int, str] = "5GB", ):     filename_pattern = SAFE_WEIGHTS_NAME.replace(".bin", "{suffix}.bin...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `filename_to_tensors`

Occurrences: 3

Context: ...t_keys=True) + "\n"         f.write(content)      filename_to_tensors = state_dict_split.filename_to_tensors.items()   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ... final layernorm         k = k.replace("norm_f", "final_layernorm")          # for block layernorm         k = re.s...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `fp32`

Occurrences: 3

Context: ...p_path     dtype = torch.float32 if precision == "fp32" else (torch.bfloat16 if precision == "bf16" else...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...tokenizer_path:         tokenizer = AutoTokenizer.from_pretrained(tokenizer_path)         for key in [             ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...          k2 = k.replace("mlp.fc1", "feed_forward.gate_proj")             state_dict[k2] = param2            ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `hf_config`

Occurrences: 18

Context: ...from mamba_ssm to a BambaConfig from here."""     hf_config: BambaConfig = BambaConfig(**kwargs)      hf_conf...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...recalculate other resulting entries     hf_config.hidden_size = config_ssm["d_model"]     hf_config.intermediat...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from huggingface_hub import split_torch_state_dict_into_shards from sa...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `in_proj`

Occurrences: 6

Context: ...("mlp.fc1", "feed_forward.up_proj")          if ("in_proj" in k and orig_k.replace("in_proj", "conv1d") in ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...yernorm         k = re.sub(r"(\d+)\.norm\.", r"\1.input_layernorm.", k)         k = re.sub(r"(\d+)\.norm2\.", r"\1....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...hidden_size = config_ssm["d_model"]     hf_config.intermediate_size = config_ssm["d_intermediate"]     hf_config.mamb...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `json`

Occurrences: 4

Context: ...ckage to be installed."""  import argparse import json import os import re from os import path from typi...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `json_file`

Occurrences: 2

Context: ... with open(config_path, "r", encoding="utf-8") as json_file:         config = json.load(json_file)      # con...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...       k2 = k.replace("mamba.in_proj", "self_attn.k_proj")                 state_dict[k2] = param2        ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_d_head`

Occurrences: 2

Context: ...idden_size * hf_config.mamba_expand) // hf_config.mamba_d_head     hf_config.num_hidden_layers = config_ssm["n_l...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_d_state`

Occurrences: 1

Context: ...ettables = {         "mamba_d_head": 64,         "mamba_d_state": 128,         "mamba_n_groups": 1,         "rms_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_expand`

Occurrences: 1

Context: ...amba_n_heads = (hf_config.hidden_size * hf_config.mamba_expand) // hf_config.mamba_d_head     hf_config.num_hidd...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_n_groups`

Occurrences: 1

Context: ...head": 64,         "mamba_d_state": 128,         "mamba_n_groups": 1,         "rms_norm_eps": 1e-5,     }      # L...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_n_heads`

Occurrences: 1

Context: ...size = config_ssm["d_intermediate"]     hf_config.mamba_n_heads = (hf_config.hidden_size * hf_config.mamba_expand...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssm`

Occurrences: 3

Context: ...n be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssm_checkpoint_directory`

Occurrences: 2

Context: ...    parser.add_argument(         "-i",         "--mamba_ssm_checkpoint_directory",         type=str,         required=True,       ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssm_checkpoint_path`

Occurrences: 3

Context: ...sm_checkpoint_file_to_huggingface_model_file(     mamba_ssm_checkpoint_path: str,     precision: str,     output_dir: str,   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssn`

Occurrences: 1

Context: ... = id      # there are some configs unsettable by mamba_ssn config, so     # if there are changes from the de...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...sm_checkpoint_path, "pytorch_model.bin"),         map_location="cpu",         weights_only=True,     )     # FIX...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `max_shard_size`

Occurrences: 3

Context: ...     save_directory: str,     metadata: dict,     max_shard_size: Union[int, str] = "5GB", ):     filename_pattern...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...ead     hf_config.num_hidden_layers = config_ssm["n_layer"]     hf_config.tie_word_embeddings = config_ssm[...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `norm_f`

Occurrences: 1

Context: ...     # for final layernorm         k = k.replace("norm_f", "final_layernorm")          # for block layerno...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...mb = attn_cfg["rotary_emb_dim"]         hf_config.num_attention_heads = attn_cfg["num_heads"]         hf_config.num_key...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...        hf_config.num_attention_heads = attn_cfg["num_heads"]         hf_config.num_key_value_heads = attn_cf...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_heads_kv`

Occurrences: 1

Context: ...        hf_config.num_key_value_heads = attn_cfg["num_heads_kv"]      attention_layer_indices = config_ssm.get("...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...a_expand) // hf_config.mamba_d_head     hf_config.num_hidden_layers = config_ssm["n_layer"]     hf_config.tie_word_em...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...n_heads = attn_cfg["num_heads"]         hf_config.num_key_value_heads = attn_cfg["num_heads_kv"]      attention_layer_i...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...       k = k.replace("mamba.out_proj", "self_attn.o_proj")             if "mamba.in_proj" in k:           ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `orig_k`

Occurrences: 4

Context: ...[str, torch.Tensor]:     state_dict = {}      for orig_k, param in original_sd.items():         k = orig_k...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `original_sd`

Occurrences: 4

Context: ...mbaConfig   def convert_state_dict_from_mamba_ssm(original_sd: dict) -> dict[str, torch.Tensor]:     state_dict...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...roj", "conv1d") in original_sd) or (             "out_proj" in k and orig_k.replace("out_proj", "conv1d") in...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `out_proj_bias`

Occurrences: 1

Context: ...upport no qkv bias."         assert not attn_cfg["out_proj_bias"], "Only support no out bias."         hf_config....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ssm_checkpoint_path: str,     precision: str,     output_dir: str,     tokenizer_path: Optional[str] = None,  ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ken_id",             "eos_token_id",             "pad_token_id",         ]:             id = getattr(tokenizer, ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pad_vocab_size_multiple`

Occurrences: 5

Context: ...els     vocab_size = config_ssm["vocab_size"]     pad_vocab_size_multiple = config_ssm["pad_vocab_size_multiple"]     if (v...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o a the tokenizer file.",     )     args = parser.parse_args()      convert_mamba_ssm_checkpoint_file_to_huggi...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `path`

Occurrences: 6

Context: ...se import json import os import re from os import path from typing import Optional, Union  import torch ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 1

Context: ....", k)         k = re.sub(r"(\d+)\.norm2\.", r"\1.pre_ff_layernorm.", k)          # for mlp         k = k.replace("m...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pytorch_dump_path`

Occurrences: 1

Context: ...om_mamba_ssm(state_dict)      # Save new model to pytorch_dump_path     dtype = torch.float32 if precision == "fp32" ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ...ad(         path.join(mamba_ssm_checkpoint_path, "pytorch_model.bin"),         map_location="cpu",         weight...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...        k = k.replace("mamba.in_proj", "self_attn.q_proj")          state_dict[k] = param      return stat...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `qkv_proj_bias`

Occurrences: 1

Context: ...n-causal attention."         assert not attn_cfg["qkv_proj_bias"], "Only support no qkv bias."         assert not...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...tate": 128,         "mamba_n_groups": 1,         "rms_norm_eps": 1e-5,     }      # Load and save config based o...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `rotary_emb_dim`

Occurrences: 1

Context: ...s."         hf_config.attn_rotary_emb = attn_cfg["rotary_emb_dim"]         hf_config.num_attention_heads = attn_cf...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...ub import split_torch_state_dict_into_shards from safetensors.torch import save_file  from transformers import AutoTo...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_directory`

Occurrences: 5

Context: ...save_single_safetensor(     state_dict: dict,     save_directory: str,     metadata: dict, ):     save_file(      ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_file`

Occurrences: 3

Context: ...te_dict_into_shards from safetensors.torch import save_file  from transformers import AutoTokenizer from tran...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_file_fn`

Occurrences: 5

Context: ...6 if precision == "bf16" else torch.float16)      save_file_fn = None     if isinstance(save_model, bool) and sa...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_model`

Occurrences: 6

Context: ...tr,     tokenizer_path: Optional[str] = None,     save_model: Union[bool, str] = True, ) -> None:     # load t...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...n_ids,         **unsettables,     )     hf_config.save_pretrained(output_dir)      # Load state dict of the origina...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_sharded_safetensors`

Occurrences: 2

Context: ...SAFE_WEIGHTS_NAME),         metadata,     )   def save_sharded_safetensors(     state_dict: dict,     save_directory: str,  ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_single_safetensor`

Occurrences: 2

Context: ...cab_size = vocab_size      return hf_config   def save_single_safetensor(     state_dict: dict,     save_directory: str,  ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...bove             k = k.replace("mamba.out_proj", "self_attn.o_proj")             if "mamba.in_proj" in k:    ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ...te_dict_split.filename_to_tensors.items()     for shard_file, tensors in filename_to_tensors:         shard = ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ... f:         content = json.dumps(index, indent=2, sort_keys=True) + "\n"         f.write(content)      filena...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `split_torch_state_dict_into_shards`

Occurrences: 2

Context: ..., Union  import torch from huggingface_hub import split_torch_state_dict_into_shards from safetensors.torch import save_file  from tra...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_cfg`

Occurrences: 1

Context: ...sumes config_ssm belongs to v2     if config_ssm["ssm_cfg"].get("layer") != "Mamba2":         raise ValueEr...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 15

Context: ...riginal_sd: dict) -> dict[str, torch.Tensor]:     state_dict = {}      for orig_k, param in original_sd.items(...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `state_dict_split`

Occurrences: 4

Context: ... ".safetensors", "{suffix}.safetensors"     )     state_dict_split = split_torch_state_dict_into_shards(         sta...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tensor_to_filename`

Occurrences: 1

Context: ....metadata,         "weight_map": state_dict_split.tensor_to_filename,     }     # Save the index     with open(os.path...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tie_embeddings`

Occurrences: 1

Context: ...]     hf_config.tie_word_embeddings = config_ssm["tie_embeddings"]      # currently this script assumes config_ssm...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...dden_layers = config_ssm["n_layer"]     hf_config.tie_word_embeddings = config_ssm["tie_embeddings"]      # currently t...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...r if provided, this will be used to set the     # token_ids in the config file     token_ids = {}     if toke...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tokenizer_model_path`

Occurrences: 1

Context: ...    parser.add_argument(         "-t",         "--tokenizer_model_path",         type=str,         default=None,        ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ...str,     precision: str,     output_dir: str,     tokenizer_path: Optional[str] = None,     save_model: Union[bool...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `torch`

Occurrences: 9

Context: ...t path from typing import Optional, Union  import torch from huggingface_hub import split_torch_state_dic...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be in...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `transformers.models.mamba.convert_mamba_ssm_checkpoint_to_pytorch.py`

Occurrences: 2

Context: ...] = param      return state_dict   # Adapted from transformers.models.mamba.convert_mamba_ssm_checkpoint_to_pytorch.py def convert_ssm_config_to_hf_config(     config_s...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...file  from transformers import AutoTokenizer from transformers.utils import SAFE_WEIGHTS_INDEX_NAME, SAFE_WEIGHTS_NAME...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `typing`

Occurrences: 1

Context: ...json import os import re from os import path from typing import Optional, Union  import torch from hugging...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...           k = k.replace("mlp.fc1", "feed_forward.up_proj")          if ("in_proj" in k and orig_k.replace(...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...       k2 = k.replace("mamba.in_proj", "self_attn.v_proj")                 state_dict[k2] = param3        ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ut 32 is also very common in different models     vocab_size = config_ssm["vocab_size"]     pad_vocab_size_mul...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...  "metadata": state_dict_split.metadata,         "weight_map": state_dict_split.tensor_to_filename,     }     ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ..._model.bin"),         map_location="cpu",         weights_only=True,     )     # FIXME: allow other parameters t...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

