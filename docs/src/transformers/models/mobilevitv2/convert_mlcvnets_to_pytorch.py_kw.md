# Keywords: convert_mlcvnets_to_pytorch.py

**File**: `src/transformers/models/mobilevitv2/convert_mlcvnets_to_pytorch.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `FullLoader`

Occurrences: 1

Context: ...           cfg = yaml.load(yaml_file, Loader=yaml.FullLoader)              flat_cfg = flatten_yaml_as_dict(cfg...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     MobileViTImagePro...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `ImageNet`

Occurrences: 6

Context: ..."             """                 Classification (ImageNet-1k)                     - MobileViTV2 (256x256) :...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ...se k             if isinstance(v, collections.abc.MutableMapping):                 items.extend(flatten_yaml_as_di...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `Path`

Occurrences: 5

Context: ...mport collections import json from pathlib import Path  import requests import torch import yaml from hu...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...required=True, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--task",         default="imagenet1k_25...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...heckpoints from the ml-cvnets library."""  import argparse import collections import json from pathlib impor...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_dropout`

Occurrences: 1

Context: ...etattr(orig_config, "model.segmentation.deeplabv3.aspp_dropout", 0.1)      # id2label     repo_id = "huggingface...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_dropout_prob`

Occurrences: 1

Context: ...labv3.aspp_out_channels", 512)             config.aspp_dropout_prob = getattr(orig_config, "model.segmentation.deepla...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_layer`

Occurrences: 2

Context: ...e("seg_head.", "segmentation_head.")         if ".aspp_layer." in k:             k_new = k_new.replace(".aspp_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_out_channels`

Occurrences: 2

Context: ...bv3.aspp_rates", [12, 24, 36])             config.aspp_out_channels = getattr(orig_config, "model.segmentation.deepla...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_pool`

Occurrences: 2

Context: ...= k_new.replace(".aspp_layer.", ".")         if ".aspp_pool." in k:             k_new = k_new.replace(".aspp_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_rates`

Occurrences: 1

Context: ...etattr(orig_config, "model.segmentation.deeplabv3.aspp_rates", [12, 24, 36])             config.aspp_out_chann...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `atrous_rates`

Occurrences: 1

Context: ... if "_deeplabv3" in task_name:             config.atrous_rates = getattr(orig_config, "model.segmentation.deepla...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `attn_norm_layer`

Occurrences: 1

Context: ... getattr(orig_config, "model.classification.mitv2.attn_norm_layer", -1) == "layer_norm_2d", (         "Norm layers ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aux_head`

Occurrences: 2

Context: ..._dict):     """remove unused keys (e.g.: seg_head.aux_head)"""     keys_to_ignore = []     for k in state_di...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 6

Context: ...t[new] = val   def create_rename_keys(state_dict, base_model=False):     if base_model:         model_prefix =...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...d() def convert_mobilevitv2_checkpoint(task_name, checkpoint_path, orig_config_path, pytorch_dump_folder_path):    ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `collections`

Occurrences: 2

Context: ...the ml-cvnets library."""  import argparse import collections import json from pathlib import Path  import requ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_kxk`

Occurrences: 1

Context: ...al_rep.0.", f"{model_prefix}encoder.layer.{i - 1}.conv_kxk.")             if f"layer_{i}.1.local_rep.1." in ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_proj`

Occurrences: 2

Context: ..."                 )              if f"layer_{i}.1.conv_proj." in k:                 k_new = k_new.replace(   ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_projection`

Occurrences: 1

Context: ...onv_proj.", f"{model_prefix}encoder.layer.{i - 1}.conv_projection."                 )          if "pre_norm_attn.0....

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_stem`

Occurrences: 1

Context: ... k_new = k_new.replace("conv_1.", f"{model_prefix}conv_stem.")         for i in [1, 2]:             if f"laye...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `convert_mobilevitv2_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_mobilevitv2_checkpoint(task_name, checkpoint_path, orig_config_path, pyt...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def create_rename_keys(state_dict, base_model=False):     if base_model:...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...sor     image_processor = MobileViTImageProcessor(crop_size=config.image_size, size=config.image_size + 32)  ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `crop_size_width`

Occurrences: 1

Context: ...g.image_size == getattr(orig_config,  'sampler.bs.crop_size_width', 256)      if is_segmentation_model:         con...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `downsampling_layer`

Occurrences: 1

Context: ...er_{i}.0.", f"{model_prefix}encoder.layer.{i - 1}.downsampling_layer.")             if f"layer_{i}.1.local_rep.0." in ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-4)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {task_name} to {py...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ...and config.width_multiplier == 1.0:             # expected_logits for base variant             expected_logits = to...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `flat_cfg`

Occurrences: 2

Context: ...d(yaml_file, Loader=yaml.FullLoader)              flat_cfg = flatten_yaml_as_dict(cfg)             for k, v ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `flatten_yaml_as_dict`

Occurrences: 3

Context: ...le):     print("Loading config file...")      def flatten_yaml_as_dict(d, parent_key="", sep="."):         items = []   ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_orig_config_file(orig_cfg_fi...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `get_mobilevitv2_config`

Occurrences: 2

Context: ...ror message: {str(exc)}")     return config   def get_mobilevitv2_config(task_name, orig_cfg_file):     config = MobileViT...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `global_rep`

Occurrences: 4

Context: ...  for j in j_in:                 if f"layer_{i}.1.global_rep.{j}." in k:                     k_new = k_new.rep...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort torch import yaml from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ... layer_norm_2d is not supported"     )     config.hidden_act = getattr(orig_config, "model.classification.acti...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...th  import requests import torch import yaml from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...an image, prepared by MobileViTImageProcessor     image_processor = MobileViTImageProcessor(crop_size=config.image_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...trip().split("_")[-1]) == 384:             config.image_size = 384         else:             config.image_size...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `is_segmentation_model`

Occurrences: 4

Context: ..._cfg_file):     config = MobileViTV2Config()      is_segmentation_model = False      # dataset     if task_name.startswit...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `j_in`

Occurrences: 4

Context: ...[3, 4, 5]:             if i == 3:                 j_in = [0, 1]             elif i == 4:                ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `json`

Occurrences: 6

Context: ...ry."""  import argparse import collections import json from pathlib import Path  import requests import ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `k_new`

Occurrences: 47

Context: ...dict:         if k[:8] == "encoder.":             k_new = k[8:]         else:             k_new = k      ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `keys_to_ignore`

Occurrences: 3

Context: ...move unused keys (e.g.: seg_head.aux_head)"""     keys_to_ignore = []     for k in state_dict:         if k.starts...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...        k_new = k_new.replace("pre_norm_ffn.0.", "layernorm_after.")         if "pre_norm_ffn.1." in k:            ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...       k_new = k_new.replace("pre_norm_attn.0.", "layernorm_before.")         if "pre_norm_attn.1." in k:           ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `load_orig_config_file`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_orig_config_file(orig_cfg_file):     print("Loading config file......

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...y_dest)      # load modified state_dict     model.load_state_dict(state_dict)      # Check outputs on an image, pre...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `local_rep`

Occurrences: 4

Context: ...ownsampling_layer.")             if f"layer_{i}.1.local_rep.0." in k:                 k_new = k_new.replace(f...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ticSegmentation, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # load huggingface...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `model_prefix`

Occurrences: 10

Context: ...ct, base_model=False):     if base_model:         model_prefix = ""     else:         model_prefix = "mobilevitv...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...s = []         for k, v in d.items():             new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_mobilevitv2_checkpoint(task_name, c...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...sk_name.startswith("imagenet1k_"):         config.num_labels = 1000         if int(task_name.strip().split("_"...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `orig_cfg_file`

Occurrences: 5

Context: ....get_logger(__name__)   def load_orig_config_file(orig_cfg_file):     print("Loading config file...")      def fl...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `orig_checkpoint_path`

Occurrences: 2

Context: ...    ],     )      parser.add_argument(         "--orig_checkpoint_path", required=True, type=str, help="Path to the orig...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `orig_config`

Occurrences: 11

Context: ...json"         is_segmentation_model = True      # orig_config     orig_config = load_orig_config_file(orig_cfg_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `orig_config_path`

Occurrences: 4

Context: ...obilevitv2_checkpoint(task_name, checkpoint_path, orig_config_path, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...56)      if is_segmentation_model:         config.output_stride = getattr(orig_config, "model.segmentation.output...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...config file...")      def flatten_yaml_as_dict(d, parent_key="", sep="."):         items = []         for k, v...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_mobilevitv2_checkpoint(         arg...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...port argparse import collections import json from pathlib import Path  import requests import torch import ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pre_norm_attn`

Occurrences: 4

Context: ....conv_projection."                 )          if "pre_norm_attn.0." in k:             k_new = k_new.replace("pre_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pre_norm_ffn`

Occurrences: 6

Context: ...ace("pre_norm_attn.1.", "attention.")         if "pre_norm_ffn.0." in k:             k_new = k_new.replace("pre_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...agenet"):         logits = outputs.logits         predicted_class_idx = logits.argmax(-1).item()         print("Predict...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...int(task_name, checkpoint_path, orig_config_path, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `remove_unused_keys`

Occurrences: 2

Context: ...s.append((k, k_new))     return rename_keys   def remove_unused_keys(state_dict):     """remove unused keys (e.g.: seg...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..., v in id2label.items()}      return config   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `rename_key_dest`

Occurrences: 2

Context: ...t, base_model=base_model)     for rename_key_src, rename_key_dest in rename_keys:         rename_key(state_dict, re...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `rename_key_src`

Occurrences: 2

Context: ...e_keys(state_dict, base_model=base_model)     for rename_key_src, rename_key_dest in rename_keys:         rename_k...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 5

Context: ... else:         model_prefix = "mobilevitv2."      rename_keys = []     for k in state_dict:         if k[:8] ==...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...deeplabv3.aspp_dropout", 0.1)      # id2label     repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ions import json from pathlib import Path  import requests import torch import yaml from huggingface_hub imp...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     outputs = model(**encoding)      # veri...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...k_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `seg_head`

Occurrences: 4

Context: ...lace("classifier.1.", "classifier.")          if "seg_head." in k:             k_new = k_new.replace("seg_he...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `segmentation_head`

Occurrences: 1

Context: ...:             k_new = k_new.replace("seg_head.", "segmentation_head.")         if ".aspp_layer." in k:             k_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...(old)     dct[new] = val   def create_rename_keys(state_dict, base_model=False):     if base_model:         mo...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `task_name`

Occurrences: 15

Context: ...")     return config   def get_mobilevitv2_config(task_name, orig_cfg_file):     config = MobileViTV2Config()...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ... from pathlib import Path  import requests import torch import yaml from huggingface_hub import hf_hub_do...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     MobileViTImageProcessor,     MobileV...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...n,     MobileViTV2ForSemanticSegmentation, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # load huggingface model     if task_n...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `width_multiplier`

Occurrences: 3

Context: ...-1) == "mobilevit_v2", "Invalid model"     config.width_multiplier = getattr(orig_config, "model.classification.mitv...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `yaml`

Occurrences: 5

Context: ... import Path  import requests import torch import yaml from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `yaml_file`

Occurrences: 2

Context: ....Namespace()     with open(orig_cfg_file, "r") as yaml_file:         try:             cfg = yaml.load(yaml_fi...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

