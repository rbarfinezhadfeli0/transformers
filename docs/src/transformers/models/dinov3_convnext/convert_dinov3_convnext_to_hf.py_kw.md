# Keywords: convert_dinov3_convnext_to_hf.py

**File**: `src/transformers/models/dinov3_convnext/convert_dinov3_convnext_to_hf.py`
**Keywords extracted**: 82

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `DINOv3ConvNextConfig`

Occurrences: 6

Context: ...ision import transforms  from transformers import DINOv3ConvNextConfig, DINOv3ConvNextModel, DINOv3ViTImageProcessorFast...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Image from torch...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...hub import HfApi, hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...t argparse import os import re from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...size_size: int = 224):     to_tensor = transforms.ToTensor()     resize = transforms.Resize((resize_size, re...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...84, 768, 1536],         )     else:         raise ValueError("Model not supported")   def prepare_img():     u...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `actual_outputs`

Occurrences: 7

Context: ...kens = model_output.last_hidden_state[:, 1:]      actual_outputs = {}     actual_outputs[f"{model_name}_cls"] = la...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model-name",         default="convnex...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...com/facebookresearch/dinov3/tree/main """  import argparse import os import re from typing import Optional  ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...or(image, return_tensors="pt")      torch.testing.assert_close(original_pixel_values, inputs["pixel_values"], at...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convert_and_test_dinov3_checkpoint`

Occurrences: 2

Context: ...)))     return output_dict   @torch.no_grad() def convert_and_test_dinov3_checkpoint(args):     expected_outputs = {         "convnext...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...ize},         resample=2,  # BILINEAR     )   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `converted_models`

Occurrences: 1

Context: ..._argument(         "--save-dir",         default="converted_models",         type=str,         help="Directory to sa...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 3

Context: ... convert_old_keys_to_new_keys(original_keys)      converted_state_dict = {}     for key in original_keys:         new_ke...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_base`

Occurrences: 4

Context: ...ok/dinov3-convnext-small-pretrain-lvd1689m",     "convnext_base": "facebook/dinov3-convnext-base-pretrain-lvd1689...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_base_cls`

Occurrences: 1

Context: ...0.637362, 3.748765, 0.170179, 1.445153],         "convnext_base_cls": [0.155366, -0.378771, -0.735157, -2.818718, 0.0...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_base_patch`

Occurrences: 1

Context: ...378771, -0.735157, -2.818718, 0.015095],         "convnext_base_patch": [3.039118, 0.778155, -1.961322, -1.607147, -2.4...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_large`

Occurrences: 4

Context: ...ook/dinov3-convnext-base-pretrain-lvd1689m",     "convnext_large": "facebook/dinov3-convnext-large-pretrain-lvd168...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_large_cls`

Occurrences: 1

Context: ...78155, -1.961322, -1.607147, -2.411941],         "convnext_large_cls": [-2.219094, -0.594451, -2.300294, -0.957415, -0...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_large_patch`

Occurrences: 1

Context: ...94451, -2.300294, -0.957415, -0.520473],         "convnext_large_patch": [-1.477349, -0.217038, -3.128137, 0.418962, 0.3...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_small`

Occurrences: 4

Context: ...ook/dinov3-convnext-tiny-pretrain-lvd1689m",     "convnext_small": "facebook/dinov3-convnext-small-pretrain-lvd168...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_small_cls`

Occurrences: 1

Context: ...713466, 1.848513, -1.040319, -1.090818],         "convnext_small_cls": [-0.903914, 1.412183, 0.287465, 0.175296, -2.39...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_small_patch`

Occurrences: 1

Context: ....412183, 0.287465, 0.175296, -2.397940],         "convnext_small_patch": [-1.081114, 0.637362, 3.748765, 0.170179, 1.445...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_tiny`

Occurrences: 5

Context: ...DINOv3ViTImageProcessorFast   HUB_MODELS = {     "convnext_tiny": "facebook/dinov3-convnext-tiny-pretrain-lvd1689...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_tiny_cls`

Occurrences: 1

Context: ...eckpoint(args):     expected_outputs = {         "convnext_tiny_cls": [-6.372119, 1.300791, 2.074303, -0.079975, 0.60...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `convnext_tiny_patch`

Occurrences: 1

Context: ....300791, 2.074303, -0.079975, 0.607205],         "convnext_tiny_patch": [0.490530, -3.713466, 1.848513, -1.040319, -1.0...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `depthwise_conv`

Occurrences: 1

Context: ...= {     r"dwconv":                              r"depthwise_conv",     r"pwconv":                              r"p...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...:     return DINOv3ViTImageProcessorFast(         do_resize=True,         size={"height": resize_size, "width...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `downsample_layers`

Occurrences: 2

Context: ...":                  r"stages.\1.layers.\2",     r"downsample_layers.(\d+).(\d+)":       r"stages.\1.downsample_layers...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...s.save_dir, model_name)     os.makedirs(save_dir, exist_ok=True)     model.save_pretrained(save_dir)     ima...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `expected_outputs`

Occurrences: 5

Context: ...def convert_and_test_dinov3_checkpoint(args):     expected_outputs = {         "convnext_tiny_cls": [-6.372119, 1.30...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ... HUB_MODELS[model_name]         api.upload_folder(folder_path=save_dir, repo_id=repo, repo_type="model")   if _...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `get_dinov3_config`

Occurrences: 2

Context: ...tages.\1.downsample_layers.\2", } # fmt: on   def get_dinov3_config(model_name: str) -> DINOv3ConvNextConfig:     # s...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `get_image_processor`

Occurrences: 2

Context: ...rms.Compose([to_tensor, resize, normalize])   def get_image_processor(resize_size: int = 224):     return DINOv3ViTImag...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `get_transform`

Occurrences: 2

Context: ...=True).raw).convert("RGB")     return image   def get_transform(resize_size: int = 224):     to_tensor = transfor...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...fig(             depths=[3, 3, 9, 3],             hidden_sizes=[96, 192, 384, 768],         )     elif model_nam...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import HfApi, hf_hub_download from PIL import Ima...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...model.eval()      transform = get_transform()     image_processor = get_image_processor()     image = prepare_img()...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ... print("Preprocessing looks ok!")      with torch.inference_mode(), torch.autocast("cuda", dtype=torch.float):    ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...output     last_layer_patch_tokens = model_output.last_hidden_state[:, 1:]      actual_outputs = {}     actual_output...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `last_layer_class_token`

Occurrences: 2

Context: ...oat):         model_output = model(**inputs)      last_layer_class_token = model_output.pooler_output     last_layer_patch...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `last_layer_patch_tokens`

Occurrences: 2

Context: ...ayer_class_token = model_output.pooler_output     last_layer_patch_tokens = model_output.last_hidden_state[:, 1:]      actu...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...v",     r"norm":                                r"layer_norm",     r"stages.(\d+).(\d+)":                  r"s...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ted_state_dict[new_key] = weight_tensor     model.load_state_dict(converted_state_dict, strict=True)     model = mo...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `model_name`

Occurrences: 22

Context: ...e_layers.\2", } # fmt: on   def get_dinov3_config(model_name: str) -> DINOv3ConvNextConfig:     # size of the ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `model_output`

Occurrences: 3

Context: ...orch.autocast("cuda", dtype=torch.float):         model_output = model(**inputs)      last_layer_class_token = m...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...e_dict = {}     for key in original_keys:         new_key = new_keys[key]         weight_tensor = original_...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...ginal_keys = list(original_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(original_keys)    ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ext.split("\n")))     return output_dict   @torch.no_grad() def convert_and_test_dinov3_checkpoint(args):  ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `original_keys`

Occurrences: 3

Context: ...inal_state_dict = torch.load(state_dict_path)     original_keys = list(original_state_dict.keys())     new_keys =...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...ge = prepare_img()      # check preprocessing     original_pixel_values = transform(image).unsqueeze(0)  # add batch dime...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ..._name], filename=HUB_CHECKPOINTS[model_name])     original_state_dict = torch.load(state_dict_path)     original_keys =...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face Hub.",     )     args = parser.parse_args()     convert_and_test_dinov3_checkpoint(args) ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...sting.assert_close(original_pixel_values, inputs["pixel_values"], atol=1e-6, rtol=1e-6)     print("Preprocessing...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `pointwise_conv`

Occurrences: 1

Context: ...v",     r"pwconv":                              r"pointwise_conv",     r"norm":                                r"l...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...nputs)      last_layer_class_token = model_output.pooler_output     last_layer_patch_tokens = model_output.last_h...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...    raise ValueError("Model not supported")   def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ... print(f"Model saved to {save_dir}")      if args.push_to_hub:         api = HfApi()         repo = HUB_MODELS[...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...fig).eval()     state_dict_path = hf_hub_download(repo_id=HUB_MODELS[model_name], filename=HUB_CHECKPOINTS[...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...upload_folder(folder_path=save_dir, repo_id=repo, repo_type="model")   if __name__ == "__main__":     parser ...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ... os import re from typing import Optional  import requests import torch from huggingface_hub import HfApi, h...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `resize_size`

Occurrences: 6

Context: ...nvert("RGB")     return image   def get_transform(resize_size: int = 224):     to_tensor = transforms.ToTensor(...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...tch dimension     inputs = image_processor(image, return_tensors="pt")      torch.testing.assert_close(original_pi...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `save_dir`

Occurrences: 7

Context: ...3,     )     print("Forward pass looks ok!")      save_dir = os.path.join(args.save_dir, model_name)     os....

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...   os.makedirs(save_dir, exist_ok=True)     model.save_pretrained(save_dir)     image_processor.save_pretrained(sav...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...BILINEAR     )   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `state_dict_path`

Occurrences: 2

Context: ...   model = DINOv3ConvNextModel(config).eval()     state_dict_path = hf_hub_download(repo_id=HUB_MODELS[model_name],...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push-to-hub",         action="store_true",         help="Push the converted model to the H...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `to_tensor`

Occurrences: 2

Context: ...   def get_transform(resize_size: int = 224):     to_tensor = transforms.ToTensor()     resize = transforms.R...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `torch`

Occurrences: 13

Context: ...om typing import Optional  import requests import torch from huggingface_hub import HfApi, hf_hub_downloa...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...HfApi, hf_hub_download from PIL import Image from torchvision import transforms  from transformers import DINOv...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rt Image from torchvision import transforms  from transformers import DINOv3ConvNextConfig, DINOv3ConvNextModel,...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import DINOv3ConvNextConfig, D...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ain """  import argparse import os import re from typing import Optional  import requests import torch fro...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `upload_folder`

Occurrences: 1

Context: ...        repo = HUB_MODELS[model_name]         api.upload_folder(folder_path=save_dir, repo_id=repo, repo_type="mo...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

### `weight_tensor`

Occurrences: 2

Context: ...nal_keys:         new_key = new_keys[key]         weight_tensor = original_state_dict[key]         if key == "nor...

[View in documentation](convert_dinov3_convnext_to_hf.py_docs.md)

