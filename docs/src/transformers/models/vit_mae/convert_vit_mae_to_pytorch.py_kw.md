# Keywords: convert_vit_mae_to_pytorch.py

**File**: `src/transformers/models/vit_mae/convert_vit_mae_to_pytorch.py`
**Keywords extracted**: 51

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image  from transformers import ViTMAEConfig, ViTMAEFor...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `ViTMAEConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import ViTMAEConfig, ViTMAEForPreTraining, ViTMAEImageProcessor   def...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ttps://github.com/facebookresearch/mae"""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 8

Context: ... orig_state_dict   def convert_vit_mae_checkpoint(checkpoint_url, pytorch_dump_folder_path):     config = ViTMAECo...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...MAEImageProcessor   def rename_key(name):     if "cls_token" in name:         name = name.replace("cls_token"...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...as", "vit.layernorm.bias")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `convert_vit_mae_checkpoint`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def convert_vit_mae_checkpoint(checkpoint_url, pytorch_dump_folder_path):     co...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_blocks`

Occurrences: 3

Context: ...patch_embed.norm", "vit.embeddings.norm")     if "decoder_blocks" in name:         name = name.replace("decoder_bl...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_embed`

Occurrences: 3

Context: ...= name.replace("mlp.fc2", "output.dense")     if "decoder_embed" in name:         name = name.replace("decoder_em...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...oder_blocks" in key:                 dim = config.decoder_hidden_size                 prefix = "decoder.decoder_layers....

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...   name = name.replace("decoder_blocks", "decoder.decoder_layers")     if "blocks" in name:         name = name.re...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_norm`

Occurrences: 3

Context: ..."decoder_embed", "decoder.decoder_embed")     if "decoder_norm" in name:         name = name.replace("decoder_no...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_pos_embed`

Occurrences: 3

Context: ...place("mask_token", "decoder.mask_token")     if "decoder_pos_embed" in name:         name = name.replace("decoder_po...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `decoder_pred`

Occurrences: 3

Context: ...e("decoder_norm", "decoder.decoder_norm")     if "decoder_pred" in name:         name = name.replace("decoder_pr...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...logits      if "large" in checkpoint_url:         expected_slice = torch.tensor(             [[-0.7309, -0.7128, -...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...:]             else:                 dim = config.hidden_size                 prefix = "vit.encoder.layer."    ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...checkpoint_url, map_location="cpu")["model"]      image_processor = ViTMAEImageProcessor(size=config.image_size)   ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...mage_processor = ViTMAEImageProcessor(size=config.image_size)      new_state_dict = convert_state_dict(state_d...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...         config.hidden_size = 1024         config.intermediate_size = 4096         config.num_hidden_layers = 24     ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 2

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 13

Context: ...           key_split = key.split(".")             layer_num = int(key_split[1])             if "decoder_block...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...convert_state_dict(state_dict, config)      model.load_state_dict(new_state_dict)     model.eval()      url = "http...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...orPreTraining(config)      state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `mae_visualize_vit_base`

Occurrences: 1

Context: ...ult="https://dl.fbaipublicfiles.com/mae/visualize/mae_visualize_vit_base.pth",         type=str,         help="URL of the ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...eturn_tensors="pt")      # forward pass     torch.manual_seed(2)     outputs = model(**inputs)     logits = out...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]      image_processor = ViTMAEImag...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...("cls_token", "vit.embeddings.cls_token")     if "mask_token" in name:         name = name.replace("mask_token...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...ViTMAEImageProcessor(size=config.image_size)      new_state_dict = convert_state_dict(state_dict, config)      mod...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...     config.num_hidden_layers = 24         config.num_attention_heads = 16     elif "huge" in checkpoint_url:         c...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...   config.intermediate_size = 4096         config.num_hidden_layers = 24         config.num_attention_heads = 16     ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 17

Context: ....bias")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_vit_mae_checkpoint(args.checkpoint_...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...d", "vit.embeddings.position_embeddings")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ... name.replace("patch_embed.proj", "vit.embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...    elif "huge" in checkpoint_url:         config.patch_size = 14         config.hidden_size = 1280         co...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ..._pos_embed", "decoder.decoder_pos_embed")     if "pos_embed" in name and "decoder" not in name:         name ...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ... name = name.replace("pos_embed", "vit.embeddings.position_embeddings")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...   def convert_vit_mae_checkpoint(checkpoint_url, pytorch_dump_folder_path):     config = ViTMAEConfig()     if "large" in c...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ... ViTMAEForPreTraining, ViTMAEImageProcessor   def rename_key(name):     if "cls_token" in name:         name =...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: .../facebookresearch/mae"""  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._size)     inputs = image_processor(images=image, return_tensors="pt")      # forward pass     torch.manual_seed(2...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)      print(f"Saving ima...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...16      model = ViTMAEForPreTraining(config)      state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...h/mae"""  import argparse  import requests import torch from PIL import Image  from transformers import V...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import ViTMAEConfig, ViTMAEForPreTraining, ViTMAE...

[View in documentation](convert_vit_mae_to_pytorch.py_docs.md)

