# Keywords: convert_focalnet_to_hf_format.py

**File**: `src/transformers/models/focalnet/convert_focalnet_to_hf_format.py`
**Keywords extracted**: 70

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `BitImageProcessor`

Occurrences: 2

Context: ...ision import transforms  from transformers import BitImageProcessor, FocalNetConfig, FocalNetForImageClassification f...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `CenterCrop`

Occurrences: 1

Context: ...   transforms.Resize(256),             transforms.CenterCrop(224),             transforms.ToTensor(),         ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `FocalNet`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert FocalNet checkpoints from the original repository. URL: ht...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `FocalNetConfig`

Occurrences: 2

Context: ...orms  from transformers import BitImageProcessor, FocalNetConfig, FocalNetForImageClassification from transformers...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `FocalNetForImageClassification`

Occurrences: 2

Context: ...formers import BitImageProcessor, FocalNetConfig, FocalNetForImageClassification from transformers.image_utils import IMAGENET_DEF...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...assification from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling   def g...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...ransforms.CenterCrop(224),             transforms.ToTensor(),             transforms.Normalize(mean=[0.485, ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="focalne...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ithub.com/microsoft/FocalNet/tree/main"""  import argparse import json  import requests import torch from hu...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `checkpoint_url`

Occurrences: 3

Context: ...xlarge_lrf_384_fl4.pth",     }     # fmt: on      checkpoint_url = model_name_to_url[model_name]     print("Checkp...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `convert_focalnet_checkpoint`

Occurrences: 2

Context: ... name = "focalnet." + name      return name   def convert_focalnet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ng.BILINEAR,         do_center_crop=True,         crop_size=224,         do_normalize=True,         image_mea...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...    resample=PILImageResampling.BILINEAR,         do_center_crop=True,         crop_size=224,         do_normalize...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ..._center_crop=True,         crop_size=224,         do_normalize=True,         image_mean=IMAGENET_DEFAULT_MEAN,  ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ....jpg"      processor = BitImageProcessor(         do_resize=True,         size={"shortest_edge": 256},       ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `embed_dim`

Occurrences: 8

Context: ...2, 2, 2, 2]      if "tiny" in model_name:         embed_dim = 96     elif "small" in model_name:         embe...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `expected_slice`

Occurrences: 7

Context: ...])      if model_name == "focalnet-tiny":         expected_slice = torch.tensor([0.2166, -0.4368, 0.2191])     eli...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focal_levels`

Occurrences: 6

Context: ...name:         if "fl3" in model_name:             focal_levels = [3, 3, 3, 3]             focal_windows = [5, 5,...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focal_windows`

Occurrences: 5

Context: ...          focal_levels = [3, 3, 3, 3]             focal_windows = [5, 5, 5, 5]         elif "fl4" in model_name: ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_base_lrf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_base_lrf.pth",         "focalnet-large-lrf-fl3": "https://...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_base_srf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_base_srf.pth",         "focalnet-base-lrf": "https://proje...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_small_lrf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_small_lrf.pth",         "focalnet-base": "https://projects4...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_small_srf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_small_srf.pth",         "focalnet-small-lrf": "https://proj...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_tiny_lrf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_tiny_lrf.pth",         "focalnet-small": "https://projects...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `focalnet_tiny_srf`

Occurrences: 1

Context: ....core.windows.net/focalnet/release/classification/focalnet_tiny_srf.pth",         "focalnet-tiny-lrf": "https://proje...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `get_focalnet_config`

Occurrences: 2

Context: ...N, IMAGENET_DEFAULT_STD, PILImageResampling   def get_focalnet_config(model_name):     depths = [2, 2, 6, 2] if "tiny" ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...se import json  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...crop_size=224,         do_normalize=True,         image_mean=IMAGENET_DEFAULT_MEAN,         image_std=IMAGENET...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=IMAGENET_DEFAULT_MEAN,         image_std=IMAGENET_DEFAULT_STD,     )     image = Image.ope...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...processor(images=image, return_tensors="pt")      image_transforms = transforms.Compose(         [             trans...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... FocalNetForImageClassification from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `json`

Occurrences: 4

Context: ...oft/FocalNet/tree/main"""  import argparse import json  import requests import torch from huggingface_hu...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...    model.eval()      # load state dict     model.load_state_dict(state_dict)      # verify conversion     url = "h...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...RL: ", checkpoint_url)     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]      # rename keys     for key in...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `model_name`

Occurrences: 40

Context: ...STD, PILImageResampling   def get_focalnet_config(model_name):     depths = [2, 2, 6, 2] if "tiny" in model_na...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `model_name_to_url`

Occurrences: 2

Context: ...lder_path, push_to_hub=False):     # fmt: off     model_name_to_url = {         "focalnet-tiny": "https://projects4jw...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ... std=[0.229, 0.224, 0.225]),         ]     )      original_pixel_values = image_transforms(image).unsqueeze(0)      # ver...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... processor to the hub.",     )      args = parser.parse_args()     convert_focalnet_checkpoint(args.model_name...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...    return config   def rename_key(name):     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...mage_transforms(image).unsqueeze(0)      # verify pixel_values     assert torch.allclose(inputs.pixel_values, or...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...s, atol=1e-4)      outputs = model(**inputs)      predicted_class_idx = outputs.logits.argmax(-1).item()     print("Pre...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `projection_context`

Occurrences: 1

Context: ...  name = name.replace("modulation.h", "modulation.projection_context")     if "modulation.proj.weight" in name or "mod...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `projection_in`

Occurrences: 1

Context: ...  name = name.replace("modulation.f", "modulation.projection_in")     if "modulation.h.weight" in name or "modula...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `projection_out`

Occurrences: 1

Context: ...ame = name.replace("modulation.proj", "modulation.projection_out")      if name == "norm.weight":         name = "...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     # fmt: off     model_name_to_url = { ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...ame   def convert_focalnet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     # fmt: off     model_nam...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...le=use_layerscale,     )      return config   def rename_key(name):     if "patch_embed.proj" in name:        ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... embed_dim = 352      # set label information     repo_id = "huggingface/label-files"     if "large" in mod...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `requests`

Occurrences: 2

Context: ...tree/main"""  import argparse import json  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...m=True).raw)     inputs = processor(images=image, return_tensors="pt")      image_transforms = transforms.Compose(...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...Processor(         do_resize=True,         size={"shortest_edge": 256},         resample=PILImageResampling.BILIN...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...    print("Checkpoint URL: ", checkpoint_url)     state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `torch`

Occurrences: 10

Context: ...port argparse import json  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import BitIm...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt Image from torchvision import transforms  from transformers import BitImageProcessor, FocalNetConfig, FocalNe...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...calNetConfig, FocalNetForImageClassification from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `transforms`

Occurrences: 6

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import BitImageProcessor, Foca...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `use_conv_embed`

Occurrences: 3

Context: ...2] if "tiny" in model_name else [2, 2, 18, 2]     use_conv_embed = bool("large" in model_name or "huge" in model_n...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `use_layerscale`

Occurrences: 3

Context: ...large" in model_name or "huge" in model_name)     use_layerscale = bool("large" in model_name or "huge" in model_n...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

### `use_post_layernorm`

Occurrences: 3

Context: ...large" in model_name or "huge" in model_name)     use_post_layernorm = bool("large" in model_name or "huge" in model_n...

[View in documentation](convert_focalnet_to_hf_format.py_docs.md)

