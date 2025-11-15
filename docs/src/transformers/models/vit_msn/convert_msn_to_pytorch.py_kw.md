# Keywords: convert_msn_to_pytorch.py

**File**: `src/transformers/models/vit_msn/convert_msn_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ... ViTMSNModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD   torch.set_grad_enabled(Fa...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import ViTImageProcessor, ViTM...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `ViTImageProcessor`

Occurrences: 3

Context: ...d from PIL import Image  from transformers import ViTImageProcessor, ViTMSNConfig, ViTMSNModel from transformers.imag...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ttps://github.com/facebookresearch/msn"""  import argparse import json  import requests import torch from hu...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 6

Context: ...name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(c...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 12

Context: ...  dct[new] = val   def convert_vit_msn_checkpoint(checkpoint_url, pytorch_dump_folder_path):     config = ViTMSNCo...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ename_keys.extend(         [             ("module.cls_token", "vit.embeddings.cls_token"),             ("modu...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `convert_vit_msn_checkpoint`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def convert_vit_msn_checkpoint(checkpoint_url, pytorch_dump_folder_path):     co...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []  ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...pad.ipynb     if "s16" in checkpoint_url:         expected_slice = torch.tensor([[-1.0915, -1.4876, -1.1809]])    ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import V...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...   config.num_attention_heads = 16         config.hidden_dropout_prob = 0.1     elif "b4" in checkpoint_url:         co...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...se import json  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 4

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "head.bias"]     for k in ignor...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...iTImageProcessor(         size=config.image_size, image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...t_url, map_location="cpu")["target_encoder"]      image_processor = ViTImageProcessor(size=config.image_size)      ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...  image_processor = ViTImageProcessor(size=config.image_size)      remove_projection_head(state_dict)     rena...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...fig.image_size, image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT_STD     )     inputs = image_pro...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ssor, ViTMSNConfig, ViTMSNModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...pop(f"module.blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"module.blocks.{i}.attn.qkv.bia...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"module.blocks.{i}.attn.qkv.wei...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...:         config.hidden_size = 384         config.intermediate_size = 1536         config.num_attention_heads = 6    ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...m/facebookresearch/msn"""  import argparse import json  import requests import torch from huggingface_hu...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ....manual_seed(2)     outputs = model(**inputs)     last_hidden_state = outputs.last_hidden_state      # The following ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...blocks.{i}.norm2.weight", f"vit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"module.bl...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...blocks.{i}.norm1.weight", f"vit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"module.bl...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...v(state_dict, config, base_model=True)      model.load_state_dict(state_dict)     model.eval()      url = "http://i...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...= ViTMSNModel(config)      state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["target_encod...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...eturn_tensors="pt")      # forward pass     torch.manual_seed(2)     outputs = model(**inputs)     last_hidden_...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["target_encoder"]      image_processor = V...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...   config.intermediate_size = 1536         config.num_attention_heads = 6     elif "l16" in checkpoint_url:         con...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 2

Context: ...odule.fc.bn1.running_var",         "module.fc.bn1.num_batches_tracked",         "module.fc.fc2.weight",         "module...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...):     rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...der_path):     config = ViTMSNConfig()     config.num_labels = 1000      repo_id = "datasets/huggingface/label...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_vit_msn_checkpoint(args.checkpoint_...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ..."vit.embeddings.cls_token"),             ("module.patch_embed.proj.weight", "vit.embeddings.patch_embeddings.pr...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ..."module.patch_embed.proj.weight", "vit.embeddings.patch_embeddings.projection.weight"),             ("module.patch_e...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...1     elif "b4" in checkpoint_url:         config.patch_size = 4     elif "l7" in checkpoint_url:         conf...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...mbeddings.projection.bias"),             ("module.pos_embed", "vit.embeddings.position_embeddings"),         ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...             ("module.pos_embed", "vit.embeddings.position_embeddings"),         ]     )      if base_model:         # ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...   def convert_vit_msn_checkpoint(checkpoint_url, pytorch_dump_folder_path):     config = ViTMSNConfig()     config.num_labe...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `remove_classification_head_`

Occurrences: 1

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "h...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `remove_projection_head`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def remove_projection_head(state_dict):     # projection head is used in the...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 19

Context: ...create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... ViTMSNConfig()     config.num_labels = 1000      repo_id = "datasets/huggingface/label-files"     filename...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...earch/msn"""  import argparse import json  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     )     inputs = image_processor(images=image, return_tensors="pt")      # forward pass     torch.manual_seed(2...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 2

Context: ...     "module.fc.bn1.bias",         "module.fc.bn1.running_mean",         "module.fc.bn1.running_var",         "m...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 2

Context: ...dule.fc.bn1.running_mean",         "module.fc.bn1.running_var",         "module.fc.bn1.num_batches_tracked",   ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)      print(f"Saving ima...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `set_grad_enabled`

Occurrences: 1

Context: ...AGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD   torch.set_grad_enabled(False)   # here we list all keys to be renamed (o...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i in range(co...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `target_encoder`

Occurrences: 1

Context: ...ict_from_url(checkpoint_url, map_location="cpu")["target_encoder"]      image_processor = ViTImageProcessor(size=c...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ...port argparse import json  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import ViTImageProcessor, ViTMSNConfig, ViTMSNMod...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ViTImageProcessor, ViTMSNConfig, ViTMSNModel from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_msn_to_pytorch.py_docs.md)

