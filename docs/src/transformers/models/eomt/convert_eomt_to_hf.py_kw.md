# Keywords: convert_eomt_to_hf.py

**File**: `src/transformers/models/eomt/convert_eomt_to_hf.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id"...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `EomtConfig`

Occurrences: 2

Context: ...mport snapshot_download  from transformers import EomtConfig, EomtForUniversalSegmentation, EomtImageProcessor...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `EomtForUniversalSegmentation`

Occurrences: 3

Context: ...ot_download  from transformers import EomtConfig, EomtForUniversalSegmentation, EomtImageProcessorFast   # fmt: off MAPPINGS = {...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `EomtImageProcessorFast`

Occurrences: 2

Context: ... import EomtConfig, EomtForUniversalSegmentation, EomtImageProcessorFast   # fmt: off MAPPINGS = {     # Embeddings     r"...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...mport json import os import re from typing import Optional  import torch from accelerate import init_empty_w...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...cal_dir}")      if repo_id is None:         raise ValueError("Either repo_id or local_dir must be provided")  ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...re from typing import Optional  import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id",         help="HuggingFac...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import json import os import re from ty...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `attn_mask_probs`

Occurrences: 2

Context: ...                    : r"layernorm",     r"network.attn_mask_probs"                           : r"attn_mask_probs", ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `class_head`

Occurrences: 1

Context: ...                 : r"query.weight",     r"network.class_head"                                : r"class_predict...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `class_predictor`

Occurrences: 1

Context: ...rk.class_head"                                : r"class_predictor",     r"network.upscale.(\d+).conv1"             ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...{     # Embeddings     r"network.encoder.backbone.cls_token"                : r"embeddings.cls_token",     r"...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `config_data`

Occurrences: 3

Context: ...in(input_path, "config.json"), "r") as f:         config_data = json.load(f)     # Pop off unwanted keys     _ ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `conversion_dict`

Occurrences: 2

Context: ...  """Convert state dict keys to HF format."""     conversion_dict = convert_old_keys_to_new_keys(state_dict)     co...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...or(f"No model files found in {input_path}")   def convert_model(     repo_id=None,     local_dir=None,     output...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...ocks.(\d+).mlp": r"layers.\1.mlp",     }, }   def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_d...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...s[i] for i, new_key in enumerate(new_keys)}   def convert_state_dict_to_hf(state_dict):     """Convert state dict keys to HF...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 7

Context: ...ct = convert_old_keys_to_new_keys(state_dict)     converted_state_dict = {}      for old_key, new_key in conversion_dict...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...UniversalSegmentation.from_pretrained(output_dir, device_map="auto")         print("Local model reloaded succe...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...dge": None}         do_split_image = True         do_pad = False     else:         size = {"shortest_edge"...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `do_split_image`

Occurrences: 4

Context: ... config.image_size, "longest_edge": None}         do_split_image = True         do_pad = False     else:         s...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `download_dir`

Occurrences: 6

Context: ...        # First try to find files locally         download_dir = snapshot_download(repo_id, revision=revision, l...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `ensure_model_downloaded`

Occurrences: 2

Context: ...squeeze(0)      return converted_state_dict   def ensure_model_downloaded(     repo_id: Optional[str] = None, revision: Opt...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ... doesn't exist             os.makedirs(local_dir, exist_ok=True)             print(f"Created local directory...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rrectly...")         EomtForUniversalSegmentation.from_pretrained(output_dir, device_map="auto")         print("Loc...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `hf_repo_id`

Occurrences: 4

Context: ...umentParser()     parser.add_argument(         "--hf_repo_id",         help="HuggingFace Hub repo ID for the m...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...      config.use_swiglu_ffn = True         config.hidden_size = 1536         config.num_hidden_layers = 40     ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import snapshot_download  from transformers impor...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...lit("_"):         size = {"shortest_edge": config.image_size, "longest_edge": None}         do_split_image = T...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `index_path`

Occurrences: 3

Context: ...ndling both single and sharded files.     """     index_path = os.path.join(input_path, "pytorch_model.bin.ind...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...ort Optional  import torch from accelerate import init_empty_weights from huggingface_hub import snapshot_download  fr...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `input_path`

Occurrences: 8

Context: ...  return download_dir   def load_model_state_dict(input_path: str) -> dict:     """     Load model state dict,...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `json`

Occurrences: 5

Context: ...er the License.  import argparse import gc import json import os import re from typing import Optional  ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...e key accordingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.shape[0] // 3...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `keys_as_text`

Occurrences: 3

Context: ...def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_dict.keys())     new_keys_as_te...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `layerscale_value`

Occurrences: 1

Context: ...      **{             **config_data,             "layerscale_value": 1e-5,         }     )      if "semantic" in rep...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `load_model_state_dict`

Occurrences: 2

Context: ...download_dir}")         return download_dir   def load_model_state_dict(input_path: str) -> dict:     """     Load model ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ading converted weights into model...")     model.load_state_dict(state_dict, strict=True, assign=True)      # Save...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `local_dir`

Occurrences: 23

Context: ...onal[str] = None, revision: Optional[str] = None, local_dir: Optional[str] = None ) -> str:     """     Ensur...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `local_files_only`

Occurrences: 2

Context: ...r = snapshot_download(repo_id, revision=revision, local_files_only=True, local_dir=local_dir)         print(f"Found ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...     size = {"shortest_edge": config.image_size, "longest_edge": None}         do_split_image = True         do_...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...)             shard_dict = torch.load(shard_path, map_location="cpu")             state_dict.update(shard_dict) ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `mask_head`

Occurrences: 6

Context: ...pscale_block.block.\1.layernorm2d",     r"network.mask_head.0"                               : r"mask_head.fc...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `new_key`

Occurrences: 7

Context: ...plit_size, dim=0)      return {key.replace("qkv", new_key): split_tensors[i] for i, new_key in enumerate(ne...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ... tensors and updates the key accordingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size =...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `new_keys_as_text`

Occurrences: 6

Context: ...  keys_as_text = "\n".join(state_dict.keys())     new_keys_as_text = keys_as_text     for old, repl in MAPPINGS.item...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 40         config.num_attention_heads = 24         # Update MAPPINGS for ckpts dependin...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...         config.hidden_size = 1536         config.num_hidden_layers = 40         config.num_attention_heads = 24     ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...tate_dict)     converted_state_dict = {}      for old_key, new_key in conversion_dict.items():         if n...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...blocks.(\d+).attn.proj"   : r"layers.\1.attention.out_proj",     r"network.encoder.backbone.blocks.(\d+).ls1...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `output_dict`

Occurrences: 2

Context: ...as_text = re.sub(old, repl, new_keys_as_text)     output_dict = dict(zip(keys_as_text.split("\n"), new_keys_as_...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `output_dir`

Occurrences: 19

Context: ..._model(     repo_id=None,     local_dir=None,     output_dir=None,     output_hub_path=None,     safe_serializ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 14

Context: ...one,     local_dir=None,     output_dir=None,     output_hub_path=None,     safe_serialization=True,     revision=N...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... save using safetensors",     )     args = parser.parse_args()      if args.output_dir is None and args.output...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...mbeddings.weight",     r"network.encoder.backbone.patch_embed.proj"         : r"embeddings.patch_embeddings.pro...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...backbone.patch_embed.proj"         : r"embeddings.patch_embeddings.projection",      # Encoder Block     r"network.e...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `pixel_mean`

Occurrences: 1

Context: ...old_key]      for i in [         "network.encoder.pixel_mean",         "network.encoder.pixel_std",     ]:    ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `pixel_std`

Occurrences: 1

Context: ...ork.encoder.pixel_mean",         "network.encoder.pixel_std",     ]:         converted_state_dict.pop(i)     ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ....register_tokens",     r"network.encoder.backbone.pos_embed"                : r"embeddings.position_embedding...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `pos_embed_key`

Occurrences: 3

Context: ... # Embeddings will not have initial dimension     pos_embed_key = "embeddings.position_embeddings.weight"     con...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...backbone.pos_embed"                : r"embeddings.position_embeddings.weight",     r"network.encoder.backbone.patch_emb...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...utput_dir)     if output_hub_path:         config.push_to_hub(output_hub_path)         processor.push_to_hub(ou...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ...   """     index_path = os.path.join(input_path, "pytorch_model.bin.index.json")     single_file_path = os.path.j...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...updates the key accordingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.sha...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `qkv_split_dict`

Occurrences: 2

Context: ...ed attention keys and split them.                 qkv_split_dict = split_qkv_tensor(new_key, state_dict[old_key]) ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `reg_token`

Occurrences: 1

Context: ...ddings.cls_token",     r"network.encoder.backbone.reg_token"                : r"embeddings.register_tokens", ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `register_tokens`

Occurrences: 1

Context: ...backbone.reg_token"                : r"embeddings.register_tokens",     r"network.encoder.backbone.pos_embed"      ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `repo_id`

Occurrences: 16

Context: ...ted_state_dict   def ensure_model_downloaded(     repo_id: Optional[str] = None, revision: Optional[str] = ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 8

Context: ...   output_dir=None,     output_hub_path=None,     safe_serialization=True,     revision=None, ):     """Convert and sa...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...g and processor     if output_dir:         config.save_pretrained(output_dir)         processor.save_pretrained(out...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...ified output directory: {output_dir}")      torch.set_default_dtype(torch.float16)      # Download or locate model fi...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `shard_dict`

Occurrences: 2

Context: ... os.path.join(input_path, shard_file)             shard_dict = torch.load(shard_path, map_location="cpu")     ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `shard_file`

Occurrences: 3

Context: ...ed(set(index["weight_map"].values()))         for shard_file in unique_shard_files:             print(f"Loadin...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `shard_path`

Occurrences: 2

Context: ...int(f"Loading shard {shard_file}...")             shard_path = os.path.join(input_path, shard_file)           ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...semantic" in repo_id.split("_"):         size = {"shortest_edge": config.image_size, "longest_edge": None}       ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `single_file_path`

Occurrences: 3

Context: ...n(input_path, "pytorch_model.bin.index.json")     single_file_path = os.path.join(input_path, "pytorch_model.bin")  ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 3

Context: ...rt init_empty_weights from huggingface_hub import snapshot_download  from transformers import EomtConfig, EomtForUniv...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `split_qkv_tensor`

Occurrences: 2

Context: ...s_text.split("\n")))     return output_dict   def split_qkv_tensor(key, tensor):     """Splits a qkv tensor into sep...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `split_size`

Occurrences: 2

Context: ...    new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.shape[0] // 3     split_tensors = torch....

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `split_tensors`

Occurrences: 2

Context: ..._proj"]     split_size = tensor.shape[0] // 3     split_tensors = torch.split(tensor, split_size, dim=0)      ret...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...mlp",     }, }   def convert_old_keys_to_new_keys(state_dict):     keys_as_text = "\n".join(state_dict.keys())...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...(         "--safe_serialization",         action="store_true",         help="Whether to save using safetensors...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `swiglu_ffn`

Occurrences: 2

Context: ... type of MLP used in ckpts. MLP_MAPPINGS = {     "swiglu_ffn": {         r"network.encoder.backbone.blocks.(\d...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ... os import re from typing import Optional  import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...om huggingface_hub import snapshot_download  from transformers import EomtConfig, EomtForUniversalSegmentation, ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se import gc import json import os import re from typing import Optional  import torch from accelerate imp...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `unique_shard_files`

Occurrences: 2

Context: ...e shard files and load each one only once         unique_shard_files = sorted(set(index["weight_map"].values()))      ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `upscale_block`

Occurrences: 3

Context: ...rk.upscale.(\d+).conv1"                       : r"upscale_block.block.\1.conv1",     r"network.upscale.(\d+).conv...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 1

Context: ... if "giant" in repo_id.split("_"):         config.use_swiglu_ffn = True         config.hidden_size = 1536         ...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...rdingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.shape[0] // 3     split...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `vanilla_mlp`

Occurrences: 2

Context: ...p.fc2": r"layers.\1.mlp.weights_out",     },     "vanilla_mlp": {         r"network.encoder.backbone.blocks.(\d...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...ce         unique_shard_files = sorted(set(index["weight_map"].values()))         for shard_file in unique_sha...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `weights_in`

Occurrences: 1

Context: ...r.backbone.blocks.(\d+).mlp.fc1": r"layers.\1.mlp.weights_in",         r"network.encoder.backbone.blocks.(\d+)...

[View in documentation](convert_eomt_to_hf.py_docs.md)

### `weights_out`

Occurrences: 1

Context: ...r.backbone.blocks.(\d+).mlp.fc2": r"layers.\1.mlp.weights_out",     },     "vanilla_mlp": {         r"network.e...

[View in documentation](convert_eomt_to_hf.py_docs.md)

