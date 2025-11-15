# Keywords: convert_swin_simmim_to_pytorch.py

**File**: `src/transformers/models/swin/convert_swin_simmim_to_pytorch.py`
**Keywords extracted**: 46

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image  from transformers import SwinConfig, SwinForMask...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...     type=str,         help="Path to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import SwinConfig, SwinForMaskedImageModeling, ViTImageProcessor   ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `SwinForMaskedImageModeling`

Occurrences: 2

Context: ...mport Image  from transformers import SwinConfig, SwinForMaskedImageModeling, ViTImageProcessor   def get_swin_config(model_na...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...m_heads = (6, 12, 24, 48)     else:         raise ValueError("Model not supported, only supports base and larg...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="swin-ba...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...ayers[layer_num].blocks[block_num].attention.self.all_head_size              if "weight" in key:                 ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...UB.md#simmim-pretrained-swin-v1-models"""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...      val = orig_state_dict.pop(key)          if "attn_mask" in key:             pass         elif "qkv" in k...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `block_num`

Occurrences: 8

Context: ...        layer_num = int(key_split[2])             block_num = int(key_split[4])             dim = model.swin....

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...te_dict   def convert_swin_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     stat...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...     name = "swin." + name      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_stat...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `convert_swin_checkpoint`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def convert_swin_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...e" in model_name:         window_size = 6         embed_dim = 128         depths = (2, 2, 18, 2)         num_...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `get_swin_config`

Occurrences: 2

Context: ...inForMaskedImageModeling, ViTImageProcessor   def get_swin_config(model_name):     config = SwinConfig(image_size=1...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...es.cocodataset.org/val2017/000000039769.jpg"      image_processor = ViTImageProcessor(size={"height": 192, "width":...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ..._swin_config(model_name):     config = SwinConfig(image_size=192)      if "base" in model_name:         window...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...      pass         elif "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ...           key_split = key.split(".")             layer_num = int(key_split[2])             block_num = int(k...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      url = "http://images.cocodat...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...ub):     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      config = ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...rn config   def rename_key(name):     if "encoder.mask_token" in name:         name = name.replace("encoder.ma...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...Modeling, ViTImageProcessor   def get_swin_config(model_name):     config = SwinConfig(image_size=192)      if...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...MaskedImageModeling(config)     model.eval()      new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...mages=image, return_tensors="pt")      with torch.no_grad():         outputs = model(**inputs).logits      ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ..._dim = 128         depths = (2, 2, 18, 2)         num_heads = (4, 8, 16, 32)     elif "large" in model_name: ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ... + name      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_state_dict.copy():  ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_swin_checkpoint(args.model_name, ar...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ..._token", "embeddings.mask_token")     if "encoder.patch_embed.proj" in name:         name = name.replace("encod...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...e.replace("encoder.patch_embed.proj", "embeddings.patch_embeddings.projection")     if "encoder.patch_embed.norm" in...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     state_dict = torch.load(checkpoint_path, ma...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...vert_swin_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     state_dict = torch.load(checkp...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ig.num_heads = num_heads      return config   def rename_key(name):     if "encoder.mask_token" in name:      ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...rained-swin-v1-models"""  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...).raw)     inputs = image_processor(images=image, return_tensors="pt")      with torch.no_grad():         outputs ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)          print(f"Saving...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...path, pytorch_dump_folder_path, push_to_hub):     state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...odels"""  import argparse  import requests import torch from PIL import Image  from transformers import S...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import SwinConfig, SwinForMaskedImageModeling, Vi...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      config = get_swin_config(mode...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...e_size=192)      if "base" in model_name:         window_size = 6         embed_dim = 128         depths = (2, ...

[View in documentation](convert_swin_simmim_to_pytorch.py_docs.md)

