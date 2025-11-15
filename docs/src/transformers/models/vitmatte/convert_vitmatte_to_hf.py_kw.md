# Keywords: convert_vitmatte_to_hf.py

**File**: `src/transformers/models/vitmatte/convert_vitmatte_to_hf.py`
**Keywords extracted**: 59

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import VitDetConfig, VitMatteC...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `VitDetConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import VitDetConfig, VitMatteConfig, VitMatteForImageMatting, VitMatt...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `VitMatte`

Occurrences: 2

Context: ...s and # limitations under the License. """Convert VitMatte checkpoints from the original repository.  URL: h...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `VitMatteConfig`

Occurrences: 2

Context: ...ort Image  from transformers import VitDetConfig, VitMatteConfig, VitMatteForImageMatting, VitMatteImageProcessor ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `VitMatteForImageMatting`

Occurrences: 2

Context: ...transformers import VitDetConfig, VitMatteConfig, VitMatteForImageMatting, VitMatteImageProcessor   def get_config(model_na...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `VitMatteImageProcessor`

Occurrences: 2

Context: ...tConfig, VitMatteConfig, VitMatteForImageMatting, VitMatteImageProcessor   def get_config(model_name):     hidden_size = 3...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="vitmatt...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...L: https://github.com/hustvl/ViTMatte """  import argparse  import requests import torch from huggingface_hu...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...n_heads = 6 if "small" in model_name else 12      backbone_config = VitDetConfig(         num_channels=4,         i...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ..."bn" in key:             key = key.replace("bn", "batch_norm")         state_dict[key] = val      # rename key...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `bulb_rgb`

Occurrences: 1

Context: ...https://github.com/hustvl/ViTMatte/blob/main/demo/bulb_rgb.png?raw=true"     image = Image.open(requests.get...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `bulb_trimap`

Occurrences: 1

Context: ...https://github.com/hustvl/ViTMatte/blob/main/demo/bulb_trimap.png?raw=true"     trimap = Image.open(requests.ge...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `convert_vitmatte_checkpoint`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def convert_vitmatte_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ..._name == "vitmatte-small-composition-1k":         expected_slice = torch.tensor([[0.9977, 0.9987, 0.9990], [0.9980...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `fusion_blks`

Occurrences: 2

Context: ...ey = key.replace("attn", "attention")         if "fusion_blks" in key:             key = key.replace("fusion_bl...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `fusion_blocks`

Occurrences: 1

Context: ...ey:             key = key.replace("fusion_blks", "fusion_blocks")         if "bn" in key:             key = key.r...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...atteForImageMatting, VitMatteImageProcessor   def get_config(model_name):     hidden_size = 384 if "small" in ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import V...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...eImageProcessor   def get_config(model_name):     hidden_size = 384 if "small" in model_name else 768     num_a...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport argparse  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...g = VitDetConfig(         num_channels=4,         image_size=512,         pretrain_image_size=224,         pat...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...    model.eval()      # load state dict     model.load_state_dict(state_dict)      # verify on dummy image + trimap...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...pe="model")     state_dict = torch.load(filepath, map_location="cpu", weights_only=True)      # rename keys     ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `model_name`

Occurrences: 16

Context: ...eMatting, VitMatteImageProcessor   def get_config(model_name):     hidden_size = 384 if "small" in model_name ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `model_name_to_filename`

Occurrences: 2

Context: ...g(model_name)      # load original state dict     model_name_to_filename = {         "vitmatte-small-composition-1k": "ViT...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...return_tensors="pt").pixel_values      with torch.no_grad():         alphas = model(pixel_values).alphas   ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..._size = 384 if "small" in model_name else 768     num_attention_heads = 6 if "small" in model_name else 12      backbon...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...e 12      backbone_config = VitDetConfig(         num_channels=4,         image_size=512,         pretrain_image...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...    residual_block_indices=[2, 5, 8, 11],         out_features=["stage12"],     )      return VitMatteConfig(bac...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_vitmatte_checkpoint(args.model_name...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...n_embeddings"))     rename_keys.append(("backbone.patch_embed.proj.weight", "backbone.embeddings.projection.wei...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...ize=512,         pretrain_image_size=224,         patch_size=16,         hidden_size=hidden_size,         num_...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...age.open(requests.get(url, stream=True).raw)      pixel_values = processor(images=image, trimaps=trimap.convert(...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ... off     # stem     rename_keys.append(("backbone.pos_embed", "backbone.embeddings.position_embeddings"))    ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ppend(("backbone.pos_embed", "backbone.embeddings.position_embeddings"))     rename_keys.append(("backbone.patch_embed....

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `pretrain_image_size`

Occurrences: 1

Context: ...  num_channels=4,         image_size=512,         pretrain_image_size=224,         patch_size=16,         hidden_size=h...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     config = get_config(model_name)      # load...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...val   def convert_vitmatte_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     config = get_config(model_name...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))     # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 7

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...lename[model_name]     filepath = hf_hub_download(repo_id="nielsr/vitmatte-checkpoints", filename=filename,...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ..."nielsr/vitmatte-checkpoints", filename=filename, repo_type="model")     state_dict = torch.load(filepath, ma...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ....com/hustvl/ViTMatte """  import argparse  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `residual_block_indices`

Occurrences: 1

Context: ..._block_indices=[0, 1, 3, 4, 6, 7, 9, 10],         residual_block_indices=[2, 5, 8, 11],         out_features=["stage12"], ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...cessor(images=image, trimaps=trimap.convert("L"), return_tensors="pt").pixel_values      with torch.no_grad():    ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...oints", filename=filename, repo_type="model")     state_dict = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...atte """  import argparse  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import VitDetConfig, VitMatteConfig, VitMatteForI...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ... num_attention_heads=num_attention_heads,         use_absolute_position_embeddings=True,         use_relative_position_embeddings=Tr...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `use_relative_position_embeddings`

Occurrences: 1

Context: ...   use_absolute_position_embeddings=True,         use_relative_position_embeddings=True,         window_size=14,         # 2, 5, 8, ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...e_dict = torch.load(filepath, map_location="cpu", weights_only=True)      # rename keys     for key in state_dic...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `window_block_indices`

Occurrences: 1

Context: ...       # 2, 5, 8, 11 for global attention         window_block_indices=[0, 1, 3, 4, 6, 7, 9, 10],         residual_block...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...   use_relative_position_embeddings=True,         window_size=14,         # 2, 5, 8, 11 for global attention   ...

[View in documentation](convert_vitmatte_to_hf.py_docs.md)

