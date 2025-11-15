# Keywords: convert_textnet_to_hf.py

**File**: `src/transformers/models/textnet/convert_textnet_to_hf.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2024 the Fast authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import TextNetBackbone, TextNe...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ... import logging import re from collections import OrderedDict  import requests import torch from huggingface_hu...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...      type=str,         help="URL to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `TextNetBackbone`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import TextNetBackbone, TextNetConfig, TextNetImageProcessor   tiny_conf...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `TextNetConfig`

Occurrences: 2

Context: ... Image  from transformers import TextNetBackbone, TextNetConfig, TextNetImageProcessor   tiny_config_url = "https...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `TextNetImageProcessor`

Occurrences: 2

Context: ...ansformers import TextNetBackbone, TextNetConfig, TextNetImageProcessor   tiny_config_url = "https://raw.githubuserconten...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `act_func`

Occurrences: 1

Context: ...         stem_act_func=config_dict["first_conv"]["act_func"],         conv_layer_kernel_sizes=[             ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `adjust_stage`

Occurrences: 2

Context: ... pattern = r"textnet\.stage(\d)"              def adjust_stage(match):                 stage_number = int(match....

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import json import logging import re from collect...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 14

Context: ...on.loads(requests.get(size_config_url).text)      backbone_config = {}     for stage_ix in range(1, 5):         sta...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `base_config_url`

Occurrences: 2

Context: ...T/main/config/fast/nas-configs/fast_small.config" base_config_url = "https://raw.githubusercontent.com/czczup/FAST/...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...: "textnet",     "first_conv": "stem",     "bn": "batch_norm",     "ver": "vertical",     "hor": "horizontal",...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `check_hash`

Occurrences: 1

Context: ...dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)["ema"]     state_dict_changed = OrderedDict...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `checkpoint_config_filename`

Occurrences: 6

Context: ...   def convert_textnet_checkpoint(checkpoint_url, checkpoint_config_filename, pytorch_dump_folder_path):     config_filepath =...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 4

Context: ...n textnet_config   def convert_textnet_checkpoint(checkpoint_url, checkpoint_config_filename, pytorch_dump_folder_...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `collections`

Occurrences: 1

Context: ...rgparse import json import logging import re from collections import OrderedDict  import requests import torch ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `config_dict`

Occurrences: 9

Context: ...   def prepare_config(size_config_url, size):     config_dict = json.loads(requests.get(size_config_url).text) ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `config_filepath`

Occurrences: 2

Context: ...t_config_filename, pytorch_dump_folder_path):     config_filepath = hf_hub_download(repo_id="Raghavan/fast_model_co...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `conv_layer_kernel_sizes`

Occurrences: 1

Context: ...nc=config_dict["first_conv"]["act_func"],         conv_layer_kernel_sizes=[             backbone_config["stage1"]["kernel_s...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `conv_layer_strides`

Occurrences: 1

Context: ...nfig["stage4"]["kernel_size"],         ],         conv_layer_strides=[             backbone_config["stage1"]["stride"]...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `convert_textnet_checkpoint`

Occurrences: 2

Context: ... 2, 3, 4],     )      return textnet_config   def convert_textnet_checkpoint(checkpoint_url, checkpoint_config_filename, pytor...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `expected_slice_backbone`

Occurrences: 4

Context: ...g = prepare_config(tiny_config_url, size)         expected_slice_backbone = torch.tensor(             [0.0000, 0.0000, 0.00...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `fast_base`

Occurrences: 1

Context: ...tent.com/czczup/FAST/main/config/fast/nas-configs/fast_base.config"  rename_key_mappings = {     "module.back...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `fast_model_config_files`

Occurrences: 1

Context: ...nfig_filepath = hf_hub_download(repo_id="Raghavan/fast_model_config_files", filename="fast_model_configs.json")      with o...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `fast_model_configs`

Occurrences: 1

Context: ..._id="Raghavan/fast_model_config_files", filename="fast_model_configs.json")      with open(config_filepath) as f:     ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `fast_small`

Occurrences: 1

Context: ...tent.com/czczup/FAST/main/config/fast/nas-configs/fast_small.config" base_config_url = "https://raw.githubuser...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `fast_tiny`

Occurrences: 1

Context: ...tent.com/czczup/FAST/main/config/fast/nas-configs/fast_tiny.config" small_config_url = "https://raw.githubuse...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...(pixel_values)      assert torch.allclose(output["feature_maps"][-1][0][10][12][:10].detach(), expected_slice_ba...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `first_conv`

Occurrences: 7

Context: ...ppings = {     "module.backbone": "textnet",     "first_conv": "stem",     "bn": "batch_norm",     "ver": "ver...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import T...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `hidden_sizes`

Occurrences: 1

Context: ...ne_config["stage4"]["stride"],         ],         hidden_sizes=[             config_dict["first_conv"]["out_chan...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt OrderedDict  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...s             neck_in_channels.append(layer_dict["in_channels"])             neck_out_channels.append(layer_dic...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ...ations under the License.  import argparse import json import logging import re from collections import ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...)             neck_kernel_size.append(layer_dict["kernel_size"])             neck_stride.append(layer_dict["str...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `layer_dict`

Occurrences: 8

Context: ...):         layer_key = f"reduce_layer{i}"         layer_dict = config_dict["neck"].get(layer_key)          if ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `layer_key`

Occurrences: 2

Context: ...ck_groups = []      for i in range(1, 5):         layer_key = f"reduce_layer{i}"         layer_dict = config_...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...      state_dict_changed[new_key] = val     model.load_state_dict(state_dict_changed)     model.eval()      url = "...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...shortest_edge": size})     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=Tr...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `logging`

Occurrences: 2

Context: ... the License.  import argparse import json import logging import re from collections import OrderedDict  im...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)["ema"]     state_dict_cha...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `merged_dict`

Occurrences: 7

Context: ...config = config_dict[f"stage{stage_ix}"]          merged_dict = {}          # Iterate through the list of dicti...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_dilation`

Occurrences: 2

Context: ...   neck_kernel_size = []     neck_stride = []     neck_dilation = []     neck_groups = []      for i in range(1, ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_groups`

Occurrences: 2

Context: ...]     neck_stride = []     neck_dilation = []     neck_groups = []      for i in range(1, 5):         layer_key...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_in_channels`

Occurrences: 2

Context: ...one_config[f"stage{stage_ix}"] = merged_dict      neck_in_channels = []     neck_out_channels = []     neck_kernel_s...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_kernel_size`

Occurrences: 2

Context: ...k_in_channels = []     neck_out_channels = []     neck_kernel_size = []     neck_stride = []     neck_dilation = [] ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_out_channels`

Occurrences: 2

Context: ...x}"] = merged_dict      neck_in_channels = []     neck_out_channels = []     neck_kernel_size = []     neck_stride = ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `neck_stride`

Occurrences: 2

Context: ...k_out_channels = []     neck_kernel_size = []     neck_stride = []     neck_dilation = []     neck_groups = [] ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `new_key`

Occurrences: 7

Context: ...ey:             val = state_dict[key]             new_key = key             for search, replacement in rena...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._values[0][0][3][:10], atol=1e-4)      with torch.no_grad():         output = model(pixel_values)      asse...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw).convert("RGB")      original_pixel_values = torch.tensor(         [0.1939, 0.3481, 0.4166, ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `out_channels`

Occurrences: 7

Context: ...             neck_out_channels.append(layer_dict["out_channels"])             neck_kernel_size.append(layer_dict...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `out_features`

Occurrences: 1

Context: ..."stage4"]["out_channels"][-1],         ],         out_features=["stage1", "stage2", "stage3", "stage4"],        ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...["stage1", "stage2", "stage3", "stage4"],         out_indices=[1, 2, 3, 4],     )      return textnet_config   ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()      convert_textnet_checkpoint(         args.c...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...0.4679, 0.4851, 0.4851, 0.3309, 0.4337]     )     pixel_values = textnet_image_processor(image, return_tensors="...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `prepare_config`

Occurrences: 4

Context: ...er": "vertical",     "hor": "horizontal", }   def prepare_config(size_config_url, size):     config_dict = json.lo...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...point(checkpoint_url, checkpoint_config_filename, pytorch_dump_folder_path):     config_filepath = hf_hub_download(repo_id="...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `reduce_layer`

Occurrences: 1

Context: ...      for i in range(1, 5):         layer_key = f"reduce_layer{i}"         layer_dict = config_dict["neck"].get(...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `rename_key_mappings`

Occurrences: 2

Context: ...T/main/config/fast/nas-configs/fast_base.config"  rename_key_mappings = {     "module.backbone": "textnet",     "first_...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...lder_path):     config_filepath = hf_hub_download(repo_id="Raghavan/fast_model_config_files", filename="fas...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ...rt re from collections import OrderedDict  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    pixel_values = textnet_image_processor(image, return_tensors="pt").pixel_values      assert torch.allclose(ori...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...), expected_slice_backbone, atol=1e-3)      model.save_pretrained(pytorch_dump_folder_path)     textnet_image_proce...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `short_size`

Occurrences: 1

Context: ...      size = content[checkpoint_config_filename]["short_size"]      if "tiny" in content[checkpoint_config_fil...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...et_image_processor = TextNetImageProcessor(size={"shortest_edge": size})     state_dict = torch.hub.load_state_di...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `size_config_url`

Occurrences: 2

Context: ...,     "hor": "horizontal", }   def prepare_config(size_config_url, size):     config_dict = json.loads(requests.get...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `small_config_url`

Occurrences: 2

Context: ...ST/main/config/fast/nas-configs/fast_tiny.config" small_config_url = "https://raw.githubusercontent.com/czczup/FAST/...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stage_config`

Occurrences: 2

Context: ...fig = {}     for stage_ix in range(1, 5):         stage_config = config_dict[f"stage{stage_ix}"]          merged...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stage_ix`

Occurrences: 3

Context: ...nfig_url).text)      backbone_config = {}     for stage_ix in range(1, 5):         stage_config = config_dic...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stage_number`

Occurrences: 2

Context: ...         def adjust_stage(match):                 stage_number = int(match.group(1)) - 1                 return ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...tImageProcessor(size={"shortest_edge": size})     state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `state_dict_changed`

Occurrences: 3

Context: ..., map_location="cpu", check_hash=True)["ema"]     state_dict_changed = OrderedDict()     for key in state_dict:       ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stem_act_func`

Occurrences: 1

Context: ...onfig_dict["first_conv"]["out_channels"],         stem_act_func=config_dict["first_conv"]["act_func"],         co...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stem_kernel_size`

Occurrences: 1

Context: ...s"])      textnet_config = TextNetConfig(         stem_kernel_size=config_dict["first_conv"]["kernel_size"],        ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stem_num_channels`

Occurrences: 1

Context: ...ride=config_dict["first_conv"]["stride"],         stem_num_channels=config_dict["first_conv"]["in_channels"],        ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stem_out_channels`

Occurrences: 1

Context: ...config_dict["first_conv"]["in_channels"],         stem_out_channels=config_dict["first_conv"]["out_channels"],       ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `stem_stride`

Occurrences: 1

Context: ...config_dict["first_conv"]["kernel_size"],         stem_stride=config_dict["first_conv"]["stride"],         stem...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `textnet_config`

Occurrences: 2

Context: ...    neck_groups.append(layer_dict["groups"])      textnet_config = TextNetConfig(         stem_kernel_size=config_...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `textnet_image_processor`

Occurrences: 3

Context: ...       )      model = TextNetBackbone(config)     textnet_image_processor = TextNetImageProcessor(size={"shortest_edge": si...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `tiny_config_url`

Occurrences: 2

Context: ...tBackbone, TextNetConfig, TextNetImageProcessor   tiny_config_url = "https://raw.githubusercontent.com/czczup/FAST/...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ctions import OrderedDict  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_textnet_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import TextNetBackbone, TextNetConfig, TextNetIma...

[View in documentation](convert_textnet_to_hf.py_docs.md)

