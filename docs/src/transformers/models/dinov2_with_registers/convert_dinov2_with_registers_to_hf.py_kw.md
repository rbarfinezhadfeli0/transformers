# Keywords: convert_dinov2_with_registers_to_hf.py

**File**: `src/transformers/models/dinov2_with_registers/convert_dinov2_with_registers_to_hf.py`
**Keywords extracted**: 83

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `BitImageProcessor`

Occurrences: 2

Context: ...import transforms  from transformers import (     BitImageProcessor,     Dinov2WithRegistersConfig,     Dinov2WithReg...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `CenterCrop`

Occurrences: 1

Context: ...nterpolationMode.BICUBIC),             transforms.CenterCrop(224),             transforms.ToTensor(),         ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 3

Context: ...tersModel, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling from tr...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...  transforms.Resize(256, interpolation=transforms.InterpolationMode.BICUBIC),             transforms.CenterCrop(224),...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch import torch.nn as ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...ransforms.CenterCrop(224),             transforms.ToTensor(),             transforms.Normalize(             ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....num_attention_heads = 24     else:         raise ValueError("Model not supported")      if image_classifier: ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="dinov2_...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...com/facebookresearch/dinov2/tree/main """  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `class_idx`

Occurrences: 2

Context: ...sifier:         print("Predicted class:")         class_idx = outputs.logits.argmax(-1).item()         print(...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `classifier_state_dict`

Occurrences: 3

Context: ...l_name_to_classifier_dict_url[model_name]         classifier_state_dict = torch.hub.load_state_dict_from_url(url, map_loc...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ... # patch embedding layer     rename_keys.append(("cls_token", "embeddings.cls_token"))     rename_keys.append...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `convert_dinov2_with_registers_checkpoint`

Occurrences: 2

Context: ...rt("RGB")     return image   @torch.no_grad() def convert_dinov2_with_registers_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...config.id2label.items()}      return config   def create_rename_keys(config):     rename_keys = []     # fmt: off     ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `get_dinov2_with_registers_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dinov2_with_registers_config(model_name, image_classifier=False):     config =...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dinov2_with_registers_config(...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...import torch.nn as nn from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...cture     if "vits" in model_name:         config.hidden_size = 384         config.num_attention_heads = 6     ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... requests import torch import torch.nn as nn from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `image_classifier`

Occurrences: 7

Context: ... def get_dinov2_with_registers_config(model_name, image_classifier=False):     config = Dinov2WithRegistersConfig(im...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...     resample=PILImageResampling.BICUBIC,         image_mean=IMAGENET_DEFAULT_MEAN,         image_std=IMAGENET...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...er=False):     config = Dinov2WithRegistersConfig(image_size=518, patch_size=14)      # size of the architectu...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=IMAGENET_DEFAULT_MEAN,         image_std=IMAGENET_DEFAULT_STD,     )     pixel_values = pr...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...    Dinov2WithRegistersModel, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...arch/dinov2/tree/main """  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...abel[class_idx])     else:         assert outputs.last_hidden_state[:, 0].shape == original_outputs.shape         ass...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...onfig).eval()         model.dinov2_with_registers.load_state_dict(state_dict)         model_name_to_classifier_dict...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...l_name]         classifier_state_dict = torch.hub.load_state_dict_from_url(url, map_location="cpu")         model.classifier...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...te_dict = torch.hub.load_state_dict_from_url(url, map_location="cpu")         model.classifier.weight = nn.Param...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ..."embeddings.cls_token"))     rename_keys.append(("mask_token", "embeddings.mask_token"))     rename_keys.appen...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...(__name__)   def get_dinov2_with_registers_config(model_name, image_classifier=False):     config = Dinov2With...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `model_name_to_classifier_dict_url`

Occurrences: 2

Context: ...ith_registers.load_state_dict(state_dict)         model_name_to_classifier_dict_url = {             "dinov2_vits14_reg_1layer": "http...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `model_name_to_hf_name`

Occurrences: 2

Context: ...ch_dump_folder_path)      if push_to_hub:         model_name_to_hf_name = {             "dinov2_vits14_reg": "dinov2-with...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ue).raw).convert("RGB")     return image   @torch.no_grad() def convert_dinov2_with_registers_checkpoint(mo...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...:         config.hidden_size = 384         config.num_attention_heads = 6     elif "vitb" in model_name:         pass  ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...         config.hidden_size = 1024         config.num_hidden_layers = 24         config.num_attention_heads = 16     ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...name = "imagenet-1k-id2label.json"         config.num_labels = 1000         config.id2label = json.load(open(h...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `original_model`

Occurrences: 4

Context: ...er)      # load original model from torch hub     original_model = torch.hub.load("facebookresearch/dinov2", model...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `original_outputs`

Occurrences: 3

Context: ...(pixel_values, output_hidden_states=True)         original_outputs = original_model(pixel_values)      # assert valu...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...hoto dataset.             ),         ]     )      original_pixel_values = transformations(image).unsqueeze(0)  # insert b...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ....no_grad():         outputs = model(pixel_values, output_hidden_states=True)         original_outputs = original_model(p...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_dinov2_with_registers_checkpoint(ar...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...dings.register_tokens"))     rename_keys.append(("patch_embed.proj.weight", "embeddings.patch_embeddings.projec...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...ys.append(("patch_embed.proj.weight", "embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pat...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...onfig = Dinov2WithRegistersConfig(image_size=518, patch_size=14)      # size of the architecture     if "vits"...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...2/tree/main """  import argparse import json from pathlib import Path  import requests import torch import ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...        image_std=IMAGENET_DEFAULT_STD,     )     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...embeddings.mask_token"))     rename_keys.append(("pos_embed", "embeddings.position_embeddings"))     rename_k...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...     rename_keys.append(("pos_embed", "embeddings.position_embeddings"))     rename_keys.append(("register_tokens", "em...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...vert_dinov2_with_registers_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.nu...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `register_tokens`

Occurrences: 2

Context: ...s.position_embeddings"))     rename_keys.append(("register_tokens", "embeddings.register_tokens"))     rename_keys....

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))      # fmt: on     return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 28

Context: ...turn config   def create_rename_keys(config):     rename_keys = []     # fmt: off      # patch embedding layer ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...not supported")      if image_classifier:         repo_id = "huggingface/label-files"         filename = "i...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         config.id2label = {int(...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch import torch.nn as nn from huggingfa...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...LT_STD,     )     pixel_values = processor(image, return_tensors="pt").pixel_values      assert torch.allclose(ori...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...    processor = BitImageProcessor(         size={"shortest_edge": 256},         resample=PILImageResampling.BICUB...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `state_dict`

Occurrences: 19

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.num_hidden_la...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ... from pathlib import Path  import requests import torch import torch.nn as nn from huggingface_hub import...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Path  import requests import torch import torch.nn as nn from huggingface_hub import hf_hub_download...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import (    ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rt Image from torchvision import transforms  from transformers import (     BitImageProcessor,     Dinov2WithReg...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ssification,     Dinov2WithRegistersModel, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...AN, IMAGENET_DEFAULT_STD, PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `transforms`

Occurrences: 7

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import (     BitImageProcessor...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 2

Context: ... 16     elif "vitg" in model_name:         config.use_swiglu_ffn = True         config.hidden_size = 1536         ...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `weights_in`

Occurrences: 1

Context: ...12" in key:             key = key.replace("w12", "weights_in")         if "w3" in key:             key = key.r...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

### `weights_out`

Occurrences: 1

Context: ..."w3" in key:             key = key.replace("w3", "weights_out")         state_dict[key] = val      # load Huggi...

[View in documentation](convert_dinov2_with_registers_to_hf.py_docs.md)

