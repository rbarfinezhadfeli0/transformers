# Keywords: convert_distill_any_depth_to_hf.py

**File**: `src/transformers/models/depth_anything/convert_distill_any_depth_to_hf.py`
**Keywords extracted**: 85

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name"...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `DepthAnythingConfig`

Occurrences: 2

Context: ....torch import load_file  from transformers import DepthAnythingConfig, DepthAnythingForDepthEstimation, Dinov2Config, D...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `DepthAnythingForDepthEstimation`

Occurrences: 2

Context: ...le  from transformers import DepthAnythingConfig, DepthAnythingForDepthEstimation, Dinov2Config, DPTImageProcessor from transformer...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image from safetensors.torch import load_file  from tra...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... = [256, 512, 1024, 1024]     else:         raise NotImplementedError(f"Model not supported: {model_name}")      depth_...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...""  import argparse import re from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...8]]             )         else:             raise ValueError("Not supported")          assert predicted_depth....

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name",         default="distill...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ..."facebook/dinov2-small", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )      ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...com/Westlake-AGI-Lab/Distill-Any-Depth"""  import argparse import re from pathlib import Path  import reques...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...name:         out_indices = [3, 6, 9, 12]         backbone_config = Dinov2Config.from_pretrained(             "face...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...RTED_KEY_MAPPING = {     r"(backbone|pretrained)\.cls_token": r"backbone.embeddings.cls_token",     r"(backbo...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...arge/model.safetensors", }   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `convert_key_pattern`

Occurrences: 2

Context: ...x_depth=max_depth,     )      return config   def convert_key_pattern(key, mapping):     for pattern, replacement in ma...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `convert_keys`

Occurrences: 2

Context: ...(pattern, replacement, key)     return None   def convert_keys(state_dict, config):     new_state_dict = {}     ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 2

Context: ..._name])     state_dict = load_file(filepath)      converted_state_dict = convert_keys(state_dict, config)      model = D...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `depth_estimation_type`

Occurrences: 3

Context: ...dError(f"Model not supported: {model_name}")      depth_estimation_type = "relative"     max_depth = None      config = D...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `depth_head`

Occurrences: 6

Context: ...)": r"backbone.encoder.layer.\4.norm\5.\6",     r"depth_head\.projects\.(\d+)\.(weight|bias)": r"neck.reassemb...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...pect_ratio=True,         do_rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],  ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...le_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normalize=True,         image_me...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...val()      processor = DPTImageProcessor(         do_resize=True,         size={"height": 518, "width": 518},...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `ensure_multiple_of`

Occurrences: 1

Context: ...      size={"height": 518, "width": 518},         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_re...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...its:         print("Verifying logits...")         expected_shape = torch.Size([1, 518, 686])          if model_nam...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...el_name == "distill-any-depth-small":             expected_slice = torch.tensor(                 [[2.5653, 2.5249,...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... 6, 9, 12]         backbone_config = Dinov2Config.from_pretrained(             "facebook/dinov2-small", out_indices...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...ue, reshape_hidden_states=False         )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 38...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 2

Context: ...(\d+)\.out_conv\.(weight|bias)": lambda m: f"neck.fusion_stage.layers.{3 - (int(m[1]) - 1)}.projection.{m[2]}", ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...al_layer{m[2]}.convolution{m[3]}.{m[4]}", }   def get_dpt_config(model_name):     if "small" in model_name:       ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINAL_TO_CONVERTED_KEY_MAPPING = {...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from safetensors.torch impo...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...g(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,  ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ..._rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, 0.224, 0.225],     )      url = "http://i...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 1

Context: ...th": 518},         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normali...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `layer_scale`

Occurrences: 1

Context: ...d+)\.ls(1|2)\.gamma": r"backbone.encoder.layer.\4.layer_scale\5.lambda1",     r"(backbone|pretrained)(\.blocks(...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...om PIL import Image from safetensors.torch import load_file  from transformers import DepthAnythingConfig, De...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...DepthAnythingForDepthEstimation(config)     model.load_state_dict(converted_state_dict)     model.eval()      proce...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...beddings.cls_token",     r"(backbone|pretrained)\.mask_token": r"backbone.embeddings.mask_token",     r"(backb...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `max_depth`

Occurrences: 3

Context: ...me}")      depth_estimation_type = "relative"     max_depth = None      config = DepthAnythingConfig(        ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `model_name`

Occurrences: 15

Context: ...convolution{m[3]}.{m[4]}", }   def get_dpt_config(model_name):     if "small" in model_name:         out_indic...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `name_to_checkpoint`

Occurrences: 3

Context: ... Image.open(requests.get(url, stream=True).raw)   name_to_checkpoint = {     "distill-any-depth-small": "small/model.s...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...        )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 384]     elif "base" in model_nam...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `new_key`

Occurrences: 4

Context: ..."query", "key", "value"], [q, k, v]):             new_key = f"backbone.encoder.layer.{layer}.attention.atte...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 4

Context: ... None   def convert_keys(state_dict, config):     new_state_dict = {}     qkv_pattern = r"(backbone|pretrained)(\....

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...pth-large": "large/model.safetensors", }   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...dict.keys()) if re.match(qkv_pattern, k)]     for old_key in qkv_keys:         value = state_dict.pop(old_k...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `out_conv`

Occurrences: 1

Context: ...    ),     r"depth_head\.scratch\.refinenet(\d+)\.out_conv\.(weight|bias)": lambda m: f"neck.fusion_stage.la...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `out_indices`

Occurrences: 9

Context: ...odel_name):     if "small" in model_name:         out_indices = [3, 6, 9, 12]         backbone_config = Dinov2C...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `output_conv`

Occurrences: 1

Context: ...nt(m[1]) - 1}.weight",     r"depth_head\.scratch\.output_conv(\d+)(?:\.(\d+))?\.(weight|bias)": lambda m: (    ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...gits after conversion.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...osition_embeddings",     r"(backbone|pretrained)\.patch_embed\.proj\.(weight|bias)": r"backbone.embeddings.patc...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...mbed\.proj\.(weight|bias)": r"backbone.embeddings.patch_embeddings.projection.\2",     r"(backbone|pretrained)\.norm...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ..._hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,         backbone_conf...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...till-Any-Depth"""  import argparse import re from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...age.open(requests.get(url, stream=True).raw)      pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...eddings.mask_token",     r"(backbone|pretrained)\.pos_embed": r"backbone.embeddings.position_embeddings",    ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ne|pretrained)\.pos_embed": r"backbone.embeddings.position_embeddings",     r"(backbone|pretrained)\.patch_embed\.proj\...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...():         outputs = model(pixel_values)         predicted_depth = outputs.predicted_depth      print("Shape of pr...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 1

Context: ...new_key] = value      return new_state_dict   def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     config = get_dpt_config(mode...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     config = get_dp...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `qkv_keys`

Occurrences: 2

Context: ...s(\.\d+)?)?\.(\d+)\.attn\.qkv\.(weight|bias)"     qkv_keys = [k for k in list(state_dict.keys()) if re.match...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `qkv_pattern`

Occurrences: 3

Context: ...(state_dict, config):     new_state_dict = {}     qkv_pattern = r"(backbone|pretrained)(\.blocks(\.\d+)?)?\.(\d...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...= None      config = DepthAnythingConfig(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=b...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 2

Context: ...pth_head\.projects\.(\d+)\.(weight|bias)": r"neck.reassemble_stage.layers.\1.projection.\2",     r"depth_head\.resiz...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...ts):     config = get_dpt_config(model_name)      repo_id = "xingyang1/Distill-Any-Depth"     filepath = hf...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ...gparse import re from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 3

Context: ...", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )         fusion_hidden_size = 64  ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `residual_layer`

Occurrences: 1

Context: ... f"neck.fusion_stage.layers.{3 - (int(m[1]) - 1)}.residual_layer{m[2]}.convolution{m[3]}.{m[4]}", }   def get_dpt_...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `resize_layers`

Occurrences: 1

Context: ...stage.layers.\1.projection.\2",     r"depth_head\.resize_layers\.(?!2)(\d+)\.(weight|bias)": r"neck.reassemble_st...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...m=True).raw)      pixel_values = processor(image, return_tensors="pt").pixel_values      with torch.no_grad():    ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from safetensors.torch import load_file  from transformers import DepthA...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   ORIGINA...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...lacement, key)     return None   def convert_keys(state_dict, config):     new_state_dict = {}     qkv_pattern...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `torch`

Occurrences: 10

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...age from safetensors.torch import load_file  from transformers import DepthAnythingConfig, DepthAnythingForDepth...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...hEstimation, Dinov2Config, DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...odel_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     config = get_dpt_config(model_name)      re...

[View in documentation](convert_distill_any_depth_to_hf.py_docs.md)

