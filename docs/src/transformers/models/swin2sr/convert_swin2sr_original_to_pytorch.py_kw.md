# Keywords: convert_swin2sr_original_to_pytorch.py

**File**: `src/transformers/models/swin2sr/convert_swin2sr_original_to_pytorch.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `Compose`

Occurrences: 2

Context: ...L import Image from torchvision.transforms import Compose, Normalize, Resize, ToTensor  from transformers i...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image from torchvision.transforms import Compose, Norma...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument("...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `Swin2SRConfig`

Occurrences: 2

Context: ...alize, Resize, ToTensor  from transformers import Swin2SRConfig, Swin2SRForImageSuperResolution, Swin2SRImageProc...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...ion.transforms import Compose, Normalize, Resize, ToTensor  from transformers import Swin2SRConfig, Swin2SRF...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...lse)      if len(missing_keys) > 0:         raise ValueError(f"Missing keys when converting: {missing_keys}") ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...URL: https://github.com/mv-lab/swin2sr"""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `block_num`

Occurrences: 7

Context: ...        stage_num = int(key_split[1])             block_num = int(key_split[4])             dim = config.embe...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 18

Context: ...esolution, Swin2SRImageProcessor   def get_config(checkpoint_url):     config = Swin2SRConfig()      if "Swin2SR_C...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `continuous_position_bias_mlp`

Occurrences: 1

Context: ... in name:         name = name.replace("cpb_mlp", "continuous_position_bias_mlp")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_before_upsample`

Occurrences: 4

Context: ...      if (         "upsample" in name         or "conv_before_upsample" in name         or "conv_bicubic" in name       ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_bicubic`

Occurrences: 1

Context: ...    or "conv_before_upsample" in name         or "conv_bicubic" in name         or "conv_up" in name         or ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_first`

Occurrences: 2

Context: ...m.bias":         name = "layernorm.bias"      if "conv_first" in name:         name = name.replace("conv_first...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_hr`

Occurrences: 1

Context: ... in name         or "conv_up" in name         or "conv_hr" in name         or "conv_last" in name         o...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_last`

Occurrences: 3

Context: ... in name         or "conv_hr" in name         or "conv_last" in name         or "aux" in name     ):         ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `conv_up`

Occurrences: 1

Context: ...ame         or "conv_bicubic" in name         or "conv_up" in name         or "conv_hr" in name         or ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...  name = "swin2sr." + name      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `convert_swin2sr_checkpoint`

Occurrences: 2

Context: ... config)] = val      return orig_state_dict   def convert_swin2sr_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `cpb_mlp`

Occurrences: 2

Context: ...me = name.replace("v_bias", "value.bias")     if "cpb_mlp" in name:         name = name.replace("cpb_mlp", ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...      config.depths = [6, 6, 6, 6]         config.embed_dim = 60         config.num_heads = [6, 6, 6, 6]     ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 7

Context: ...2SR_ClassicalSR_X2_64" in checkpoint_url:         expected_shape = torch.Size([1, 3, 512, 512])         expected_s...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...cted_shape = torch.Size([1, 3, 512, 512])         expected_slice = torch.tensor(             [[-0.7087, -0.7138, -...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `final_convolution`

Occurrences: 1

Context: ...me:             name = name.replace("conv_last", "final_convolution")         if config.upsampler in ["pixelshuffle",...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `first_convolution`

Occurrences: 1

Context: ... name:         name = name.replace("conv_first", "first_convolution")      if (         "upsample" in name         or...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ImageSuperResolution, Swin2SRImageProcessor   def get_config(checkpoint_url):     config = Swin2SRConfig()    ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...nt_url:         config.upscale = 4         config.image_size = 48         config.upsampler = "pixelshuffle_aux...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `img_range`

Occurrences: 1

Context: ...126         config.window_size = 7         config.img_range = 255.0         config.upsampler = ""      return...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `k_bias`

Occurrences: 2

Context: ...me = name.replace("q_bias", "query.bias")     if "k_bias" in name:         name = name.replace("k_bias", "...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             stage_num = int(key_...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)      if len(missing...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...fig)     model.eval()      state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     new_state...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     new_state_dict = convert_state_dict(st...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...dict = convert_state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...lworld-sr-x4-64-bsrgan-psnr"         ),     }     model_name = url_to_name[checkpoint_url]      if pytorch_dum...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ..._from_url(checkpoint_url, map_location="cpu")     new_state_dict = convert_state_dict(state_dict, config)     miss...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...R_Jpeg_dynamic" in checkpoint_url:         config.num_channels = 1         config.upscale = 1         config.ima...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ..., 6]         config.embed_dim = 60         config.num_heads = [6, 6, 6, 6]         config.upsampler = "pixels...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ... + name      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... converted model to the hub.")      args = parser.parse_args()     convert_swin2sr_checkpoint(args.checkpoint_...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 7

Context: ...rn config   def rename_key(name, config):     if "patch_embed.proj" in name and "layers" not in name:         n...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...B")     processor = Swin2SRImageProcessor()     # pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `pixelshuffle_aux`

Occurrences: 2

Context: ...onfig.image_size = 48         config.upsampler = "pixelshuffle_aux"     elif "Swin2SR_Lightweight_X2_64" in checkpoi...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     config = get_config(checkpoint_url)     mod...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...   def convert_swin2sr_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     config = get_config(checkpoint...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 2

Context: ...= name.replace("mlp.fc2", "output.dense")     if "q_bias" in name:         name = name.replace("q_bias", "...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `relative_coords_table`

Occurrences: 1

Context: ...     if not ("relative_position_index" in key or "relative_coords_table" in key or "self_mask" in key):             raise...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 1

Context: ...     for key in unexpected_keys:         if not ("relative_position_index" in key or "relative_coords_table" in key or "sel...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...   config.upsampler = ""      return config   def rename_key(name, config):     if "patch_embed.proj" in name ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ub.com/mv-lab/swin2sr"""  import argparse  import requests import torch from PIL import Image from torchvisi...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `residual_group`

Occurrences: 2

Context: ... name.replace("layers", "encoder.stages")     if "residual_group.blocks" in name:         name = name.replace("res...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...Processor()     # pixel_values = processor(image, return_tensors="pt").pixel_values      image_size = 126 if "Jpeg...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `self_mask`

Occurrences: 1

Context: ...dex" in key or "relative_coords_table" in key or "self_mask" in key):             raise ValueError(f"Unexpect...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `stage_num`

Occurrences: 7

Context: ...           key_split = key.split(".")             stage_num = int(key_split[1])             block_num = int(k...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...mageSuperResolution(config)     model.eval()      state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether to push the converted model to th...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 13

Context: ...in2sr"""  import argparse  import requests import torch from PIL import Image from torchvision.transforms...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ... requests import torch from PIL import Image from torchvision.transforms import Compose, Normalize, Resize, ToTensor  from...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...import Compose, Normalize, Resize, ToTensor  from transformers import Swin2SRConfig, Swin2SRForImageSuperResolut...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ..._state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `url_to_name`

Occurrences: 2

Context: ...ted_slice, atol=1e-3)     print("Looks ok!")      url_to_name = {         "https://github.com/mv-lab/swin2sr/re...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 2

Context: ...name = name.replace("k_bias", "key.bias")     if "v_bias" in name:         name = name.replace("v_bias", "...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 1

Context: ... 1         config.image_size = 126         config.window_size = 7         config.img_range = 255.0         conf...

[View in documentation](convert_swin2sr_original_to_pytorch.py_docs.md)

