# Keywords: convert_dino_to_pytorch.py

**File**: `src/transformers/models/vit/convert_dino_to_pytorch.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import ViTConfig, ViTForImageC...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `ViTConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import ViTConfig, ViTForImageClassification, ViTImageProcessor, Vi...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="dino_vi...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...  if base_model:         model = ViTModel(config, add_pooling_layer=False).eval()     else:         model = ViTForIma...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ckpoints trained with the DINO method."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 15

Context: ...name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(c...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("cls_token", "vit.embeddings.cls_token"),             ("patc...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `convert_vit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(model_name, pytorch_dump_folder_path, base_model=...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []  ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-3)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {model_name} to {p...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `final_hidden_state_cls_token`

Occurrences: 2

Context: ...= model(pixel_values)      if base_model:         final_hidden_state_cls_token = original_model(pixel_values)         assert tor...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import V...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "head.bias"]     for k in ignor...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ts on an image, prepared by ViTImageProcessor     image_processor = ViTImageProcessor()     encoding = image_proces...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...:         config.hidden_size = 384         config.intermediate_size = 1536         config.num_hidden_layers = 12     ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ... with the DINO method."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...ch.allclose(final_hidden_state_cls_token, outputs.last_hidden_state[:, 0, :], atol=1e-1)     else:         logits = o...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...blocks.{i}.norm2.weight", f"vit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...blocks.{i}.norm1.weight", f"vit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...iTForImageClassification(config).eval()     model.load_state_dict(state_dict)      # Check outputs on an image, pre...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rocessor, ViTModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 7

Context: ... im   @torch.no_grad() def convert_vit_checkpoint(model_name, pytorch_dump_folder_path, base_model=True):     ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(model_name, pytorch_...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 12         config.num_attention_heads = 6      # load original model from torch hub    ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...):     rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...if required     if not base_model:         config.num_labels = 1000         repo_id = "huggingface/label-files...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 5

Context: ...= 6      # load original model from torch hub     original_model = torch.hub.load("facebookresearch/dino:main", mo...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...r.set_defaults(base_model=True)     args = parser.parse_args()     convert_vit_checkpoint(args.model_name, arg...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...oken", "vit.embeddings.cls_token"),             ("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.pr...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...      ("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.projection.weight"),             ("patch_embed.pr...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ... ViT configuration     config = ViTConfig()     # patch_size     if model_name[-1] == "8":         config.patc...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...DINO method."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...or(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]     outputs = model(pi...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...patch_embeddings.projection.bias"),             ("pos_embed", "vit.embeddings.position_embeddings"),         ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...bias"),             ("pos_embed", "vit.embeddings.position_embeddings"),         ]     )      if base_model:         # ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_vit_checkpoint(model_name, pytorch_dump_folder_path, base_model=True):     """     Copy/paste/tweak m...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `remove_classification_head_`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "h...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 19

Context: ...create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...e_model:         config.num_labels = 1000         repo_id = "huggingface/label-files"         filename = "i...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `set_defaults`

Occurrences: 1

Context: ...(no projection head weights).",     )      parser.set_defaults(base_model=True)     args = parser.parse_args()  ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i in range(co...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--base_model",         action="store_true",         help="Whether to only convert the base ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import ViTConfig, ViTForImageClassification, ViTI...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...eClassification, ViTImageProcessor, ViTModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dino_to_pytorch.py_docs.md)

