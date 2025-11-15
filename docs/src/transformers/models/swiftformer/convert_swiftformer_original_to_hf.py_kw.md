# Keywords: convert_swiftformer_original_to_hf.py

**File**: `src/transformers/models/swiftformer/convert_swiftformer_original_to_hf.py`
**Keywords extracted**: 65

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     SwiftFormerConfig...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ...     config = SwiftFormerConfig()      # dataset (ImageNet-21k only or also fine-tuned on ImageNet 2012), pa...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `SwiftFormer`

Occurrences: 4

Context: ...s and # limitations under the License. """Convert SwiftFormer checkpoints from the original implementation.""" ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `SwiftFormerConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     SwiftFormerConfig,     SwiftFormerForImageClassification,     ViTIm...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `SwiftFormerForImageClassification`

Occurrences: 2

Context: ... transformers import (     SwiftFormerConfig,     SwiftFormerForImageClassification,     ViTImageProcessor, ) from transformers.utils...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--swiftformer_name",         default="s...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ints from the original implementation."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `both`

Occurrences: 1

Context: ... return_tensors="pt")      # compare outputs from both models     timm_logits = get_expected_output(swif...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `check_hash`

Occurrences: 1

Context: ..._dict_from_url(original_ckpt, map_location="cpu", check_hash=True)         else:             checkpoint = torc...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `convert_swiftformer_checkpoint`

Occurrences: 2

Context: ...w))     return rename_keys   @torch.no_grad() def convert_swiftformer_checkpoint(swiftformer_name, pytorch_dump_folder_path, origi...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `converted_outputs`

Occurrences: 1

Context: ... "--pytorch_dump_folder_path",         default="./converted_outputs/",         type=str,         help="Path to the ou...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def create_rename_keys(state_dict):     rename_keys = []     for k in st...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `depth_wise_conv`

Occurrences: 1

Context: ...k:             k_new = k_new.replace(".dwconv", ".depth_wise_conv")         if ".Proj." in k:             k_new = k...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `embed_dims`

Occurrences: 4

Context: ...      config.depths = [3, 3, 6, 4]         config.embed_dims = [48, 56, 112, 220]      elif swiftformer_name =...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-3)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {swiftformer_name}...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...= prepare_img()     processor = ViTImageProcessor.from_pretrained("preprocessor_config")     inputs = processor(ima...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `get_expected_output`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def get_expected_output(swiftformer_name):     if swiftformer_name == "sw...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  device = torch.device("cpu")   # We wi...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `hf_logits`

Occurrences: 3

Context: ...ogits = get_expected_output(swiftformer_name)     hf_logits = hf_model(inputs["pixel_values"]).logits      as...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ...ename_key_dest)      # load HuggingFace model     hf_model = SwiftFormerForImageClassification(config).eval(...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...also fine-tuned on ImageNet 2012), patch_size and image_size     config.num_labels = 1000     repo_id = "huggi...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...iginal implementation."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `k_new`

Occurrences: 16

Context: ...rename_keys = []     for k in state_dict:         k_new = k         if ".pwconv" in k:             k_new ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orImageClassification(config).eval()     hf_model.load_state_dict(state_dict)      # prepare test inputs     image ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...with("https"):             checkpoint = torch.hub.load_state_dict_from_url(original_ckpt, map_location="cpu", check_hash=Tru...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...TImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...torch.hub.load_state_dict_from_url(original_ckpt, map_location="cpu", check_hash=True)         else:            ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ppend((k, k_new))     return rename_keys   @torch.no_grad() def convert_swiftformer_checkpoint(swiftformer_...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...geNet 2012), patch_size and image_size     config.num_labels = 1000     repo_id = "huggingface/label-files"   ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `original_ckpt`

Occurrences: 7

Context: ...point(swiftformer_name, pytorch_dump_folder_path, original_ckpt):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e original model checkpoint.")      args = parser.parse_args()     convert_swiftformer_checkpoint(args.swiftfo...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ...w = k_new.replace(".Proj.", ".proj.")         if "patch_embed" in k_new:             k_new = k_new.replace("pat...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...w.replace("patch_embed", "swiftformer.patch_embed.patch_embedding")         if "network" in k_new:             ls =...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...et-21k only or also fine-tuned on ImageNet 2012), patch_size and image_size     config.num_labels = 1000     r...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...lementation."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...wiftformer_name)     hf_logits = hf_model(inputs["pixel_values"]).logits      assert hf_logits.shape == torch.Si...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `point_wise_conv`

Occurrences: 1

Context: ...k:             k_new = k_new.replace(".pwconv", ".point_wise_conv")         if ".dwconv" in k:             k_new = ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...   processor = ViTImageProcessor.from_pretrained("preprocessor_config")     inputs = processor(images=image, return_ten...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ... convert_swiftformer_checkpoint(swiftformer_name, pytorch_dump_folder_path, original_ckpt):     """     Copy/paste/tweak mod...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...01, -6.0185e-01, -8.2789e-01, -6.0446e-02])   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `rename_key_dest`

Occurrences: 2

Context: ...e_rename_keys(state_dict)     for rename_key_src, rename_key_dest in rename_keys:         rename_key(state_dict, re...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `rename_key_src`

Occurrences: 2

Context: ...ame_keys = create_rename_keys(state_dict)     for rename_key_src, rename_key_dest in rename_keys:         rename_k...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 5

Context: ...] = val   def create_rename_keys(state_dict):     rename_keys = []     for k in state_dict:         k_new = k  ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...e and image_size     config.num_labels = 1000     repo_id = "huggingface/label-files"     filename = "image...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...sor_config")     inputs = processor(images=image, return_tensors="pt")      # compare outputs from both models    ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ame} to {pytorch_dump_folder_path}")     hf_model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  device =...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...(old)     dct[new] = val   def create_rename_keys(state_dict):     rename_keys = []     for k in state_dict:  ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `swiftformer_name`

Occurrences: 14

Context: ...rue).raw)     return im   def get_expected_output(swiftformer_name):     if swiftformer_name == "swiftformer_xs":   ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `swiftformer_s`

Occurrences: 3

Context: ...e-01, 2.4360e-01])      elif swiftformer_name == "swiftformer_s":         return torch.tensor([3.9636e-01, 2.3478...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `swiftformer_xs`

Occurrences: 4

Context: ...ut(swiftformer_name):     if swiftformer_name == "swiftformer_xs":         return torch.tensor([-2.1703e00, 2.1107...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `timm_logits`

Occurrences: 2

Context: ..."pt")      # compare outputs from both models     timm_logits = get_expected_output(swiftformer_name)     hf_lo...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `torch`

Occurrences: 11

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     SwiftFormerConfig,     SwiftFormerFo...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...mageClassification,     ViTImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...t = torch.load(original_ckpt, map_location="cpu", weights_only=True)     state_dict = checkpoint      rename_key...

[View in documentation](convert_swiftformer_original_to_hf.py_docs.md)

