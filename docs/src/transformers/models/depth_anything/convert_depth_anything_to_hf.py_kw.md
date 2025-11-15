# Keywords: convert_depth_anything_to_hf.py

**File**: `src/transformers/models/depth_anything/convert_depth_anything_to_hf.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `DepthAnythingConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DepthAnythingConfig, DepthAnythingForDepthEstimation, Dinov2Config, D...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `DepthAnythingForDepthEstimation`

Occurrences: 2

Context: ...ge  from transformers import DepthAnythingConfig, DepthAnythingForDepthEstimation, Dinov2Config, DPTImageProcessor from transformer...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DepthAnythingConfig, De...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `LiheYoung`

Occurrences: 4

Context: ... the original repository. URL: https://github.com/LiheYoung/Depth-Anything"""  import argparse from pathlib i...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... = [256, 512, 1024, 1024]     else:         raise NotImplementedError(f"Model not supported: {model_name}")      if "me...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...-Anything"""  import argparse from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...5]]             )         else:             raise ValueError("Not supported")          assert predicted_depth....

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="depth-a...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ..."facebook/dinov2-small", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )      ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...://github.com/LiheYoung/Depth-Anything"""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 10

Context: ...f "v2" in model_name else [9, 10, 11, 12]         backbone_config = Dinov2Config.from_pretrained(             "face...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ff     # stem     rename_keys.append(("pretrained.cls_token", "backbone.embeddings.cls_token"))     rename_ke...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...,     # v2-giant pending }   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...x_depth=max_depth,     )      return config   def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `depth_estimation_type`

Occurrences: 4

Context: ...l_name}")      if "metric" in model_name:         depth_estimation_type = "metric"         max_depth = 20 if "indoor" in ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `depth_head`

Occurrences: 21

Context: ... for i in range(4):         rename_keys.append((f"depth_head.projects.{i}.weight", f"neck.reassemble_stage.lay...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...pect_ratio=True,         do_rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],  ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...le_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normalize=True,         image_me...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...val()      processor = DPTImageProcessor(         do_resize=True,         size={"height": 518, "width": 518},...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `ensure_multiple_of`

Occurrences: 1

Context: ...      size={"height": 518, "width": 518},         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_re...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...    # assert logits     if verify_logits:         expected_shape = torch.Size([1, 518, 686])         if model_name...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 13

Context: ...model_name == "depth-anything-small":             expected_slice = torch.tensor(                 [[8.8204, 8.6468,...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...0, 11, 12]         backbone_config = Dinov2Config.from_pretrained(             "facebook/dinov2-small", out_indices...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...ue, reshape_hidden_states=False         )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 38...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 10

Context: ...ead.scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projection.weight"))         rename_ke...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name:       ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     i...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...g(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,  ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ..._rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, 0.224, 0.225],     )      url = "http://i...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...f"pretrained.blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"pretrained.blocks.{i}.attn.qkv...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...entation, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"pretrained.blocks.{i}.attn.qkv...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 1

Context: ...th": 518},         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normali...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...DepthAnythingForDepthEstimation(config)     model.load_state_dict(state_dict)     model.eval()      processor = DPT...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...e}",     )      state_dict = torch.load(filepath, map_location="cpu", weights_only=True)     # rename keys     r...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ....cls_token"))     rename_keys.append(("pretrained.mask_token", "backbone.embeddings.mask_token"))     rename_k...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `max_depth`

Occurrences: 4

Context: ...         depth_estimation_type = "metric"         max_depth = 20 if "indoor" in model_name else 80     else: ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `model_name`

Occurrences: 30

Context: ...logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name:         out_indic...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `model_name_to_repo`

Occurrences: 2

Context: ...tion     config = get_dpt_config(model_name)      model_name_to_repo = {         "depth-anything-small": "LiheYoung/de...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `name_to_checkpoint`

Occurrences: 3

Context: ...quests.get(url, stream=True).raw)     return im   name_to_checkpoint = {     "depth-anything-small": "pytorch_model.bi...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...        )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 384]     elif "base" in model_nam...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...itti_vitl.pth",     # v2-giant pending }   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...encoder     for i in range(config.backbone_config.num_hidden_layers):         rename_keys.append((f"pretrained.blocks...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ...me_keys.append((f"depth_head.scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projectio...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `out_indices`

Occurrences: 9

Context: ...odel_name):     if "small" in model_name:         out_indices = [3, 6, 9, 12] if "v2" in model_name else [9, 10...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...gits after conversion.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...embeddings"))     rename_keys.append(("pretrained.patch_embed.proj.weight", "backbone.embeddings.patch_embeddin...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...ed.patch_embed.proj.weight", "backbone.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pre...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ..._hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,         backbone_conf...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...LiheYoung/Depth-Anything"""  import argparse from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...age.open(requests.get(url, stream=True).raw)      pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...mask_token"))     rename_keys.append(("pretrained.pos_embed", "backbone.embeddings.position_embeddings"))    ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...end(("pretrained.pos_embed", "backbone.embeddings.position_embeddings"))     rename_keys.append(("pretrained.patch_embe...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...():         outputs = model(pixel_values)         predicted_depth = outputs.predicted_depth      print("Shape of pr...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 1

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak mod...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/pa...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ...me_to_checkpoint = {     "depth-anything-small": "pytorch_model.bin",     "depth-anything-base": "pytorch_model.b...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     hidden_size = config.bac...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `readout_projects`

Occurrences: 1

Context: ...s)     # Depth Anything does not use CLS token => readout_projects not required      for i in range(4):         rena...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...= None      config = DepthAnythingConfig(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=b...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 4

Context: ...append((f"depth_head.projects.{i}.weight", f"neck.reassemble_stage.layers.{i}.projection.weight"))         rename_ke...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ....value.bias"] = in_proj_bias[-hidden_size:]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 44

Context: ...turn config   def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...Large",     }      # load original state_dict     repo_id = model_name_to_repo[model_name]     filename = n...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ... import argparse from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 3

Context: ...", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )         fusion_hidden_size = 64  ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `resize_layers`

Occurrences: 2

Context: ...= 2:             rename_keys.append((f"depth_head.resize_layers.{i}.weight", f"neck.reassemble_stage.layers.{i}.r...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...m=True).raw)      pixel_values = processor(image, return_tensors="pt").pixel_values      # Verify forward pass    ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config):     hidden_size = config.backbone_confi...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...ument(         "--verify_logits",         action="store_false",         required=False,         help="Whether t...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `torch`

Occurrences: 19

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DepthAnythingConfig, DepthAnythingForDepth...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...hEstimation, Dinov2Config, DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...odel_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...e_dict = torch.load(filepath, map_location="cpu", weights_only=True)     # rename keys     rename_keys = create_...

[View in documentation](convert_depth_anything_to_hf.py_docs.md)

