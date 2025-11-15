# Keywords: convert_dinov2_depth_to_hf.py

**File**: `src/transformers/models/dpt/convert_dinov2_depth_to_hf.py`
**Keywords extracted**: 106

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `CenterPadding`

Occurrences: 2

Context: ...  def get_original_pixel_values(image):     class CenterPadding:         def __init__(self, multiple):           ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `Dinov2Config`

Occurrences: 5

Context: ...ision import transforms  from transformers import Dinov2Config, DPTConfig, DPTForDepthEstimation, DPTImageProces...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...s = [192, 384, 768, 1536]     else:         raise NotImplementedError("To do")      config = DPTConfig(         backbon...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `Path`

Occurrences: 4

Context: ... import itertools import math from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...Compose(             [                 transforms.ToTensor(),                 lambda x: 255.0 * x[:3],  # Di...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...return pad_size_left, pad_size_right          def __call__(self, img):             pads = list(itertools.cha...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lues(image):     class CenterPadding:         def __init__(self, multiple):             super().__init__()  ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...img, pads)             return output          def __repr__(self):             return self.__class__.__name__...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `_get_pad`

Occurrences: 2

Context: ...            self.multiple = multiple          def _get_pad(self, size):             new_size = math.ceil(siz...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="dpt-din...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `add_projection`

Occurrences: 1

Context: ...       use_bias_in_fusion_residual=False,         add_projection=True,     )      return config   # here we list a...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `apply_layernorm`

Occurrences: 4

Context: ...acebook/dinov2-small", out_indices=[3, 6, 9, 12], apply_layernorm=False, reshape_hidden_states=False         )     ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ....com/facebookresearch/dinov2/tree/main"""  import argparse import itertools import math from pathlib import ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 10

Context: ...nt to stage 3, stage 6, stage 9, stage 12         backbone_config = Dinov2Config.from_pretrained(             "face...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `backbone_state_dict`

Occurrences: 7

Context: ...entedError("To do")     original_model.eval()     backbone_state_dict = original_model.state_dict()      # rename keys ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 3

Context: ...      # define DPT configuration based on URL     checkpoint_url = name_to_url[model_name]     config = get_dpt_co...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ... # patch embedding layer     rename_keys.append(("cls_token", "backbone.embeddings.cls_token"))     rename_ke...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `conv_depth`

Occurrences: 2

Context: ... 5, 2):         rename_keys.append((f"decode_head.conv_depth.head.{i}.weight", f"head.head.{i}.weight"))      ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...turn original_pixel_values   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `create_rename_keys_backbone`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys_backbone(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `create_rename_keys_dpt`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys_dpt(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `decode_head`

Occurrences: 17

Context: ... for i in range(4):         rename_keys.append((f"decode_head.reassemble_blocks.projects.{i}.conv.weight", f"ne...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...    do_pad=True,         size_divisor=14,         do_normalize=True,         image_mean=(123.675, 116.28, 103.53...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...o_resize=False,         do_rescale=False,         do_pad=True,         size_divisor=14,         do_normali...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...TImageProcessor(         do_resize=False,         do_rescale=False,         do_pad=True,         size_divisor=...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...cessor     processor = DPTImageProcessor(         do_resize=False,         do_rescale=False,         do_pad=T...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `dpt_state_dict`

Occurrences: 3

Context: ...ct from URL     print("URL:", checkpoint_url)     dpt_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...model_name == "dpt-dinov2-small-nyu":             expected_shape = torch.Size([1, 576, 736])             expected_...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...ted_shape = torch.Size([1, 576, 736])             expected_slice = torch.tensor(                 [[3.3576, 3.4741,...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `from_iterable`

Occurrences: 1

Context: ...lf, img):             pads = list(itertools.chain.from_iterable(self._get_pad(m) for m in img.shape[-2:][::-1])) ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ..., stage 12         backbone_config = Dinov2Config.from_pretrained(             "facebook/dinov2-small", out_indices...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `fusion_blocks`

Occurrences: 6

Context: ...nge(4):         rename_keys.append((f"decode_head.fusion_blocks.{i}.project.conv.weight", f"neck.fusion_stage.lay...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 8

Context: ...ad.fusion_blocks.{i}.project.conv.weight", f"neck.fusion_stage.layers.{i}.projection.weight"))         rename_ke...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name:       ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     i...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `get_original_pixel_values`

Occurrences: 2

Context: ...vitg14/dinov2_vitg14_kitti_dpt_head.pth", }   def get_original_pixel_values(image):     class CenterPadding:         def __in...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ate_dict.pop(f"blocks.{i}.attn.qkv.bias")         hidden_size = config.backbone_config.hidden_size         # ne...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...ze_divisor=14,         do_normalize=True,         image_mean=(123.675, 116.28, 103.53),         image_std=(58....

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...    image_mean=(123.675, 116.28, 103.53),         image_std=(58.395, 57.12, 57.375),     )      image = prepa...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...earch/dinov2/tree/main"""  import argparse import itertools import math from pathlib import Path  import requ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     print("Missing keys...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...", checkpoint_url)     dpt_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `make_depth_transform`

Occurrences: 2

Context: ...   return self.__class__.__name__ + "()"      def make_depth_transform() -> transforms.Compose:         return transform...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]     # rename keys     rename...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ....embeddings.cls_token"))     rename_keys.append(("mask_token", "backbone.embeddings.mask_token"))     rename_k...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `math`

Occurrences: 2

Context: .../main"""  import argparse import itertools import math from pathlib import Path  import requests import ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...del     model = DPTForDepthEstimation(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `model_name`

Occurrences: 17

Context: ...logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name:         # equival...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `name_to_url`

Occurrences: 3

Context: ...quests.get(url, stream=True).raw)     return im   name_to_url = {     "dpt-dinov2-small-nyu": "https://dl.fbaip...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 6

Context: ...se, reshape_hidden_states=False         )         neck_hidden_sizes = [48, 96, 192, 384]     elif "base" in model_nam...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `new_size`

Occurrences: 2

Context: ...le          def _get_pad(self, size):             new_size = math.ceil(size / self.multiple) * self.multiple...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...eze(0)      return original_pixel_values   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...encoder     for i in range(config.backbone_config.num_hidden_layers):         # layernorms         rename_keys.append...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `original_model`

Occurrences: 6

Context: ...ct from URL     if "small" in model_name:         original_model = torch.hub.load("facebookresearch/dinov2", "dino...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 4

Context: ...    )      transform = make_depth_transform()     original_pixel_values = transform(image).unsqueeze(0)      return origi...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ..._pretrained(             "facebook/dinov2-small", out_indices=[3, 6, 9, 12], apply_layernorm=False, reshape_hid...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pad_size`

Occurrences: 3

Context: ...size / self.multiple) * self.multiple             pad_size = new_size - size             pad_size_left = pad...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pad_size_left`

Occurrences: 3

Context: ...           pad_size = new_size - size             pad_size_left = pad_size // 2             pad_size_right = pad_...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pad_size_right`

Occurrences: 2

Context: ...        pad_size_left = pad_size // 2             pad_size_right = pad_size - pad_size_left             return pad...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...Torch model directory.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...s.position_embeddings"))     rename_keys.append(("patch_embed.proj.weight", "backbone.embeddings.patch_embeddin...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...(("patch_embed.proj.weight", "backbone.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pat...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import argparse import itertools import math from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...12, 57.375),     )      image = prepare_img()     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...embeddings.mask_token"))     rename_keys.append(("pos_embed", "backbone.embeddings.position_embeddings"))    ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...me_keys.append(("pos_embed", "backbone.embeddings.position_embeddings"))     rename_keys.append(("patch_embed.proj.weig...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...rad():         outputs = model(pixel_values)      predicted_depth = outputs.predicted_depth      print("Shape of pr...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "https://dl.fbaipublicfiles.com/dino...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak mod...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/pa...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.ba...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `readout_projects`

Occurrences: 4

Context: ...name_keys.append((f"decode_head.reassemble_blocks.readout_projects.{i}.0.weight", f"neck.reassemble_stage.readout_pr...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `reassemble_blocks`

Occurrences: 6

Context: ...nge(4):         rename_keys.append((f"decode_head.reassemble_blocks.projects.{i}.conv.weight", f"neck.reassemble_stag...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 6

Context: ...assemble_blocks.projects.{i}.conv.weight", f"neck.reassemble_stage.layers.{i}.projection.weight"))         rename_ke...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `rename_key`

Occurrences: 3

Context: ....value.bias"] = in_proj_bias[-hidden_size:]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 48

Context: ...he right) def create_rename_keys_dpt(config):     rename_keys = []      # fmt: off     # activation postprocess...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...d processor to hub...")         model.push_to_hub(repo_id=f"facebook/{model_name}")         processor.push_...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ools import math from pathlib import Path  import requests import torch from PIL import Image from torchvisi...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 4

Context: ...out_indices=[3, 6, 9, 12], apply_layernorm=False, reshape_hidden_states=False         )         neck_hidden_sizes = [48, ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `resize_layers`

Occurrences: 2

Context: ...name_keys.append((f"decode_head.reassemble_blocks.resize_layers.{i}.weight", f"neck.reassemble_stage.layers.{i}.r...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...prepare_img()     pixel_values = processor(image, return_tensors="pt").pixel_values.float()     original_pixel_val...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `size_divisor`

Occurrences: 1

Context: ...   do_rescale=False,         do_pad=True,         size_divisor=14,         do_normalize=True,         image_mean...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `state_dict`

Occurrences: 15

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.backbone_conf...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `state_dicts`

Occurrences: 1

Context: ...      backbone_state_dict[key] = val      # merge state_dicts     state_dict = {**backbone_state_dict, **dpt_st...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: ... from pathlib import Path  import requests import torch from PIL import Image from torchvision import tra...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ... requests import torch from PIL import Image from torchvision import transforms  from transformers import Dinov...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt Image from torchvision import transforms  from transformers import Dinov2Config, DPTConfig, DPTForDepthEstima...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ig, DPTForDepthEstimation, DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...rch from PIL import Image from torchvision import transforms  from transformers import Dinov2Config, DPTConfig...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...= DPTForDepthEstimation(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `use_bias_in_fusion_residual`

Occurrences: 1

Context: ...     neck_hidden_sizes=neck_hidden_sizes,         use_bias_in_fusion_residual=False,         add_projection=True,     )      re...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 1

Context: ...)         # MLP         if config.backbone_config.use_swiglu_ffn:             rename_keys.append((f"blocks.{i}.mlp...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...odel_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `weights_in`

Occurrences: 1

Context: ...12" in key:             key = key.replace("w12", "weights_in")         if "w3" in key:             key = key.r...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

### `weights_out`

Occurrences: 1

Context: ..."w3" in key:             key = key.replace("w3", "weights_out")         backbone_state_dict[key] = val      # m...

[View in documentation](convert_dinov2_depth_to_hf.py_docs.md)

