# Keywords: convert_dinov3_vit_to_hf.py

**File**: `src/transformers/models/dinov3_vit/convert_dinov3_vit_to_hf.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `DINOv3ViTConfig`

Occurrences: 8

Context: ...ision import transforms  from transformers import DINOv3ViTConfig, DINOv3ViTImageProcessorFast, DINOv3ViTModel   HU...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Image from torch...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...hub import HfApi, hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...t argparse import os import re from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...size_size: int = 224):     to_tensor = transforms.ToTensor()     resize = transforms.Resize((resize_size, re...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...den_act="silu",         )     else:         raise ValueError("Model not supported")   def prepare_img():     u...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `actual_outputs`

Occurrences: 6

Context: ...n_state[:, config.num_register_tokens + 1 :]      actual_outputs = {}     actual_outputs[f"{model_name}_cls"] = la...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model-name",         default="vith16p...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...com/facebookresearch/dinov3/tree/main """  import argparse import os import re from typing import Optional  ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...or(image, return_tensors="pt")      torch.testing.assert_close(original_pixel_values, inputs["pixel_values"], at...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `bias_mask`

Occurrences: 1

Context: ...ht_tensor = original_state_dict[key]          if "bias_mask" in key or "attn.k_proj.bias" in key or "local_cl...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...: off ORIGINAL_TO_CONVERTED_KEY_MAPPING = {     r"cls_token":                   r"embeddings.cls_token",     ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `convert_and_test_dinov3_checkpoint`

Occurrences: 2

Context: ...ample=2,  # BILINEAR     )   @torch.no_grad() def convert_and_test_dinov3_checkpoint(args):     expected_outputs = {         "vits16_l...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...                  r"down_proj", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `converted_models`

Occurrences: 1

Context: ..._argument(         "--save-dir",         default="converted_models",         type=str,         help="Directory to sa...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 3

Context: ... convert_old_keys_to_new_keys(original_keys)      converted_state_dict = {}     for key in original_keys:         new_ke...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...:     return DINOv3ViTImageProcessorFast(         do_resize=True,         size={"height": resize_size, "width...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...   r"blocks.(\d+).mlp.fc2":        r"layer.\1.mlp.down_proj",     r"blocks.(\d+).mlp":            r"layer.\1....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...s.save_dir, model_name)     os.makedirs(save_dir, exist_ok=True)     model.save_pretrained(save_dir)     ima...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `expected_outputs`

Occurrences: 4

Context: ...def convert_and_test_dinov3_checkpoint(args):     expected_outputs = {         "vits16_lvd1689m_cls": [0.463561, -0....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ... HUB_MODELS[model_name]         api.upload_folder(folder_path=save_dir, repo_id=repo, repo_type="model")   if _...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...r.\1.norm",     r"w1":                          r"gate_proj",     r"w2":                          r"up_proj",...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `get_dinov3_config`

Occurrences: 2

Context: ..."qkv", "v_proj")] = v     return state_dict   def get_dinov3_config(model_name: str) -> DINOv3ViTConfig:     # size o...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `get_image_processor`

Occurrences: 2

Context: ...rms.Compose([to_tensor, resize, normalize])   def get_image_processor(resize_size: int = 224):     return DINOv3ViTImag...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `get_transform`

Occurrences: 2

Context: ...=True).raw).convert("RGB")     return image   def get_transform(resize_size: int = 224):     to_tensor = transfor...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...s=4,             use_gated_mlp=False,             hidden_act="gelu",         )     elif model_name == "vits16p...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...ViTConfig(             patch_size=16,             hidden_size=384,             intermediate_size=1536,         ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Ima...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...model.eval()      transform = get_transform()     image_processor = get_image_processor()     image = prepare_img()...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ... print("Preprocessing looks ok!")      with torch.inference_mode(), torch.autocast("cuda", dtype=torch.float):    ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...size=16,             hidden_size=384,             intermediate_size=1536,             num_hidden_layers=12,          ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...mbeddings",     r"periods":                     r"inv_freq",     r"rope_embed":                  r"rope_embe...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...roj")] = q         state_dict[key.replace("qkv", "k_proj")] = k         state_dict[key.replace("qkv", "v_p...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...output     last_layer_patch_tokens = model_output.last_hidden_state[:, config.num_register_tokens + 1 :]      actual_...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `last_layer_class_token`

Occurrences: 2

Context: ...oat):         model_output = model(**inputs)      last_layer_class_token = model_output.pooler_output     last_layer_patch...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `last_layer_patch_tokens`

Occurrences: 2

Context: ...ayer_class_token = model_output.pooler_output     last_layer_patch_tokens = model_output.last_hidden_state[:, config.num_re...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ...",     r"blocks.(\d+).ls(\d+).gamma":  r"layer.\1.layer_scale\2.lambda1",     r"blocks.(\d+).mlp.fc1":        r...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ed_state_dict[new_key] = weight_tensor      model.load_state_dict(converted_state_dict, strict=True)     model = mo...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `local_cls_norm`

Occurrences: 1

Context: ...ias_mask" in key or "attn.k_proj.bias" in key or "local_cls_norm" in key:             continue         if "embeddi...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `mask_token`

Occurrences: 3

Context: ...                   r"embeddings.cls_token",     r"mask_token":                  r"embeddings.mask_token",     ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `model_name`

Occurrences: 22

Context: ...= v     return state_dict   def get_dinov3_config(model_name: str) -> DINOv3ViTConfig:     # size of the archi...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `model_output`

Occurrences: 3

Context: ...orch.autocast("cuda", dtype=torch.float):         model_output = model(**inputs)      last_layer_class_token = m...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `new_key`

Occurrences: 4

Context: ...e_dict = {}     for key in original_keys:         new_key = new_keys[key]         weight_tensor = original_...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...ginal_keys = list(original_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(original_keys)    ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...},         resample=2,  # BILINEAR     )   @torch.no_grad() def convert_and_test_dinov3_checkpoint(args):  ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...36,             num_hidden_layers=12,             num_attention_heads=6,             proj_bias=True,             num_re...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...,             intermediate_size=1536,             num_hidden_layers=12,             num_attention_heads=6,           ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `num_register_tokens`

Occurrences: 7

Context: ..._heads=6,             proj_bias=True,             num_register_tokens=4,             use_gated_mlp=False,             h...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...locks.(\d+).attn.proj":      r"layer.\1.attention.o_proj",     r"blocks.(\d+).attn.":          r"layer.\1....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `original_keys`

Occurrences: 3

Context: ...l_state_dict = split_qkv(original_state_dict)     original_keys = list(original_state_dict.keys())     new_keys =...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...ge = prepare_img()      # check preprocessing     original_pixel_values = transform(image).unsqueeze(0)  # add batch dime...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 5

Context: ..._name], filename=HUB_CHECKPOINTS[model_name])     original_state_dict = torch.load(state_dict_path, mmap=True)      ori...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face Hub.",     )     args = parser.parse_args()     convert_and_test_dinov3_checkpoint(args) ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...             r"embeddings.register_tokens",     r"patch_embed.proj":            r"embeddings.patch_embeddings",...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...     r"patch_embed.proj":            r"embeddings.patch_embeddings",     r"periods":                     r"inv_freq"...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...89m":         return DINOv3ViTConfig(             patch_size=16,             hidden_size=384,             inte...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...sting.assert_close(original_pixel_values, inputs["pixel_values"], atol=1e-6, rtol=1e-6)     print("Preprocessing...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...nputs)      last_layer_class_token = model_output.pooler_output     last_layer_patch_tokens = model_output.last_h...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...    raise ValueError("Model not supported")   def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `proj_bias`

Occurrences: 2

Context: ...2,             num_attention_heads=6,             proj_bias=True,             num_register_tokens=4,         ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ... print(f"Model saved to {save_dir}")      if args.push_to_hub:         api = HfApi()         repo = HUB_MODELS[...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... 3, dim=0)         state_dict[key.replace("qkv", "q_proj")] = q         state_dict[key.replace("qkv", "k_p...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `query_bias`

Occurrences: 1

Context: ...,             num_attention_heads=32,             query_bias=False,             value_bias=False,             ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `register_tokens`

Occurrences: 1

Context: ...     r"storage_tokens":              r"embeddings.register_tokens",     r"patch_embed.proj":            r"embedding...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...fig).eval()     state_dict_path = hf_hub_download(repo_id=HUB_MODELS[model_name], filename=HUB_CHECKPOINTS[...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...upload_folder(folder_path=save_dir, repo_id=repo, repo_type="model")   if __name__ == "__main__":     parser ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ... os import re from typing import Optional  import requests import torch from huggingface_hub import HfApi, h...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `resize_size`

Occurrences: 6

Context: ...nvert("RGB")     return image   def get_transform(resize_size: int = 224):     to_tensor = transforms.ToTensor(...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...tch dimension     inputs = image_processor(image, return_tensors="pt")      torch.testing.assert_close(original_pi...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `rope_embed`

Occurrences: 1

Context: ..."periods":                     r"inv_freq",     r"rope_embed":                  r"rope_embeddings",     r"bloc...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `rope_embeddings`

Occurrences: 1

Context: ..."inv_freq",     r"rope_embed":                  r"rope_embeddings",     r"blocks.(\d+).attn.proj":      r"layer.\1....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `save_dir`

Occurrences: 7

Context: ...3,     )     print("Forward pass looks ok!")      save_dir = os.path.join(args.save_dir, model_name)     os....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...   os.makedirs(save_dir, exist_ok=True)     model.save_pretrained(save_dir)     image_processor.save_pretrained(sav...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `split_qkv`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def split_qkv(state_dict: dict):     keys = [x for x in state_d...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...it("\n")))     return output_dict   def split_qkv(state_dict: dict):     keys = [x for x in state_dict.keys() ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `state_dict_path`

Occurrences: 2

Context: ...e)      model = DINOv3ViTModel(config).eval()     state_dict_path = hf_hub_download(repo_id=HUB_MODELS[model_name],...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `storage_tokens`

Occurrences: 1

Context: ...                  r"embeddings.mask_token",     r"storage_tokens":              r"embeddings.register_tokens",    ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push-to-hub",         action="store_true",         help="Push the converted model to the H...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `to_tensor`

Occurrences: 2

Context: ...   def get_transform(resize_size: int = 224):     to_tensor = transforms.ToTensor()     resize = transforms.R...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: ...om typing import Optional  import requests import torch from huggingface_hub import HfApi, hf_hub_downloa...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...HfApi, hf_hub_download from PIL import Image from torchvision import transforms  from transformers import DINOv...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rt Image from torchvision import transforms  from transformers import DINOv3ViTConfig, DINOv3ViTImageProcessorFa...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import DINOv3ViTConfig, DINOv3...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ain """  import argparse import os import re from typing import Optional  import requests import torch fro...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...   r"blocks.(\d+).mlp.fc1":        r"layer.\1.mlp.up_proj",     r"blocks.(\d+).mlp.fc2":        r"layer.\1....

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `upload_folder`

Occurrences: 1

Context: ...        repo = HUB_MODELS[model_name]         api.upload_folder(folder_path=save_dir, repo_id=repo, repo_type="mo...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `use_gated_mlp`

Occurrences: 6

Context: ...e,             num_register_tokens=4,             use_gated_mlp=False,             hidden_act="gelu",         )  ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...roj")] = k         state_dict[key.replace("qkv", "v_proj")] = v     return state_dict   def get_dinov3_con...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `value_bias`

Occurrences: 1

Context: ...ads=32,             query_bias=False,             value_bias=False,             num_register_tokens=4,        ...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

### `weight_tensor`

Occurrences: 4

Context: ...nal_keys:         new_key = new_keys[key]         weight_tensor = original_state_dict[key]          if "bias_mask...

[View in documentation](convert_dinov3_vit_to_hf.py_docs.md)

