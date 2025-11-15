# Keywords: convert_dpt_swinv2_to_hf.py

**File**: `src/transformers/models/dpt/convert_dpt_swinv2_to_hf.py`
**Keywords extracted**: 74

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `DPTConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import DPTConfig, DPTForDepthEstimation, DPTImageProcessor, Swinv2...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ath  import requests import torch from PIL import Image  from transformers import DPTConfig, DPTForDepthE...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...org/MiDaS"""  import argparse from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...ge_size, image_size)),                 transforms.ToTensor(),             ]         )         pixel_values =...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         image_size = 256     else:         raise ValueError("Model not supported, to do")      backbone_confi...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="dpt-swi...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...ckbone.encoder.layers[i].blocks[j].attention.self.all_head_size             # read in weights + bias of input pro...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... URL: https://github.com/isl-org/MiDaS"""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 7

Context: ...ise ValueError("Model not supported, to do")      backbone_config = Swinv2Config(         image_size=image_size,   ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...      # define DPT configuration based on URL     checkpoint_url = name_to_url[model_name]     config, image_size ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `continuous_position_bias_mlp`

Occurrences: 3

Context: ...bone.encoder.layers.{i}.blocks.{j}.attention.self.continuous_position_bias_mlp.0.weight"))             rename_keys.append((f"pre...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, verify_logi...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `cpb_mlp`

Occurrences: 3

Context: ...nd((f"pretrained.model.layers.{i}.blocks.{j}.attn.cpb_mlp.0.weight", f"backbone.encoder.layers.{i}.blocks.{...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...model_name):     if "tiny" in model_name:         embed_dim = 96         depths = (2, 2, 6, 2)         num_he...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...-base-384":             # OK, checked             expected_shape = torch.Size([1, 384, 384])             expected_...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...ted_shape = torch.Size([1, 384, 384])             expected_slice = torch.tensor(                 [                ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 10

Context: ...((f"scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projection.weight"))         rename_ke...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     if "tiny" in model_name:        ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     i...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...e_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weight", "pretrained.mo...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `image_size`

Occurrences: 10

Context: ..., 12, 12, 6)      if "384" in model_name:         image_size = 384     elif "256" in model_name:         image...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...tion, this is a single matrix + bias)             in_proj_weight = state_dict.pop(f"pretrained.model.layers.{i}.bl...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...weight", f"backbone.encoder.layers.{i}.blocks.{j}.layernorm_after.weight"))             rename_keys.append((f"pretr...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...weight", f"backbone.encoder.layers.{i}.blocks.{j}.layernorm_before.weight"))             rename_keys.append((f"pretr...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...model)      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     print("Missing keys...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...al state_dict from URL     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")      # load H...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ssor, Swinv2Config from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...nd((f"pretrained.model.layers.{i}.blocks.{j}.attn.logit_scale", f"backbone.encoder.layers.{i}.blocks.{j}.attent...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")      # load HuggingFace model     model = ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...    read_in_q_k_v(state_dict, config, model)      missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...logging.get_logger(__name__)   def get_dpt_config(model_name):     if "tiny" in model_name:         embed_dim ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `name_to_url`

Occurrences: 2

Context: ...odel's weights to our DPT structure.     """      name_to_url = {         "dpt-swinv2-tiny-256": "https://githu...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...  if model_name == "dpt-swinv2-tiny-256":         neck_hidden_sizes = [96, 192, 384, 768]     elif model_name == "dpt...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...ed_dim = 96         depths = (2, 2, 6, 2)         num_heads = (3, 6, 12, 24)         window_size = 16        ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ...       rename_keys.append((f"scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projectio...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...indow_sizes,         num_heads=num_heads,         out_features=["stage1", "stage2", "stage3", "stage4"],     )  ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `output_conv`

Occurrences: 2

Context: ...e(0, 5, 2):         rename_keys.append((f"scratch.output_conv.{i}.weight", f"head.head.{i}.weight"))         re...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... hub after conversion.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ... # stem     rename_keys.append(("pretrained.model.patch_embed.proj.weight", "backbone.embeddings.patch_embeddin...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...el.patch_embed.proj.weight", "backbone.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pre...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...github.com/isl-org/MiDaS"""  import argparse from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...forms.ToTensor(),             ]         )         pixel_values = transforms(image).unsqueeze(0)          # forwa...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...           outputs = model(pixel_values)          predicted_depth = outputs.predicted_depth          print("Shape o...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `pretrained_window_sizes`

Occurrences: 5

Context: ...14d58263decb/midas/backbones/swin2.py#L26         pretrained_window_sizes = (0, 0, 0, 0)     elif "base" in model_name:    ...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...el_name, pytorch_dump_folder_path, verify_logits, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, verify_logits, push_to_hub):     """     Copy/pa...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `q_bias`

Occurrences: 1

Context: ...nd((f"pretrained.model.layers.{i}.blocks.{j}.attn.q_bias", f"backbone.encoder.layers.{i}.blocks.{j}.attent...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, model):     for i in range(le...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...ad.head.{i}.bias"))      return rename_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ght[                 -dim:, :             ]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 40

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...d processor to hub...")         model.push_to_hub(repo_id=f"Intel/{model_name}")         processor.push_to_...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ... import argparse from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...)      image = prepare_img()     processor(image, return_tensors="pt")      if verify_logits:         from torchvi...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 13

Context: ...     return rename_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weigh...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...ument(         "--verify_logits",         action="store_true",         help="Whether to verify logits after co...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import D...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...tensors="pt")      if verify_logits:         from torchvision import transforms          url = "http://images.c...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import DPTConfig, DPTForDepthEstimation, DPTImage...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...hEstimation, DPTImageProcessor, Swinv2Config from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `transforms`

Occurrences: 6

Context: ...if verify_logits:         from torchvision import transforms          url = "http://images.cocodataset.org/val...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...k_v(state_dict, config, model)      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `v_bias`

Occurrences: 1

Context: ...nd((f"pretrained.model.layers.{i}.blocks.{j}.attn.v_bias", f"backbone.encoder.layers.{i}.blocks.{j}.attent...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, verify_logits, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

### `window_size`

Occurrences: 6

Context: ... 6, 2)         num_heads = (3, 6, 12, 24)         window_size = 16         # note: for Swinv2-tiny authors used...

[View in documentation](convert_dpt_swinv2_to_hf.py_docs.md)

