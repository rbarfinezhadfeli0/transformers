# Keywords: convert_mlcvnets_to_pytorch.py

**File**: `src/transformers/models/mobilevit/convert_mlcvnets_to_pytorch.py`
**Keywords extracted**: 80

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     MobileViTConfig, ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...required=True, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...  ]             )         else:             raise ValueError(f"Unknown mobilevit_name: {mobilevit_name}")     ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--mobilevit_name",         default="mob...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...former.layer[transformer_num].attention.attention.all_head_size             prefix = (                 f"{model_p...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...heckpoints from the ml-cvnets library."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_layer`

Occurrences: 2

Context: ...".transformer.", ".transformer.layer.")      if ".aspp_layer." in name:         name = name.replace(".aspp_lay...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `aspp_pool`

Occurrences: 2

Context: ...name = name.replace(".aspp_layer.", ".")     if ".aspp_pool." in name:         name = name.replace(".aspp_poo...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 5

Context: ...tems()}      return config   def rename_key(name, base_model=False):     for i in range(1, 6):         if f"la...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ... def convert_movilevit_checkpoint(mobilevit_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):   ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_kxk`

Occurrences: 1

Context: ...    name = name.replace(".local_rep.conv_3x3.", ".conv_kxk.")     if ".local_rep.conv_1x1." in name:        ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_proj`

Occurrences: 2

Context: ... name.replace(".conv.", ".convolution.")     if ".conv_proj." in name:         name = name.replace(".conv_pro...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_projection`

Occurrences: 1

Context: ...ame:         name = name.replace(".conv_proj.", ".conv_projection.")      for i in range(0, 2):         for j in ra...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `conv_stem`

Occurrences: 1

Context: ... in name:         name = name.replace("conv_1.", "conv_stem.")     if ".block." in name:         name = name....

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `convert_movilevit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_movilevit_checkpoint(mobilevit_name, checkpoint_path, pytorch_dump_fol...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...name = "mobilevit." + name      return name   def convert_state_dict(orig_state_dict, model, base_model=False):     if...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...sor     image_processor = MobileViTImageProcessor(crop_size=config.image_size, size=config.image_size + 32)  ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `downsampling_layer`

Occurrences: 3

Context: ...               name = name.replace("expand_1x1", "downsampling_layer.expand_1x1")                 if "conv_3x3" in nam...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-4)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {mobilevit_name} t...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `expand_ratio`

Occurrences: 1

Context: ... config.hidden_dropout_prob = 0.05         config.expand_ratio = 2.0      if mobilevit_name.startswith("deeplabv...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 8

Context: ...evit_name == "deeplabv3_mobilevit_s":             expected_logits = torch.tensor(                 [                ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_mobilevit_config(mobilevit_na...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `get_mobilevit_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_mobilevit_config(mobilevit_name):     config = MobileViTConfig()  ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...num = int(key_split[3])             layer = model.get_submodule(f"{model_prefix}encoder.layer.{layer_num}")      ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `global_rep`

Occurrences: 6

Context: ...ce_1x1")      for i in range(2, 5):         if f".global_rep.{i}.weight" in name:             name = name.repl...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...es = [16, 16, 24, 48, 64, 80, 320]         config.hidden_dropout_prob = 0.05         config.expand_ratio = 2.0      if ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...f "mobilevit_s" in mobilevit_name:         config.hidden_sizes = [144, 192, 240]         config.neck_hidden_size...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...an image, prepared by MobileViTImageProcessor     image_processor = MobileViTImageProcessor(crop_size=config.image_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...vit_name.startswith("deeplabv3_"):         config.image_size = 512         config.output_stride = 16         c...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...the ml-cvnets library."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...y = key[8:]          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...           key_split = key.split(".")             layer_num = int(key_split[0][6:]) - 1             transform...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...        name = name.replace(".pre_norm_ffn.0.", ".layernorm_after.")     if ".pre_norm_ffn.1." in name:         nam...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...        name = name.replace(".pre_norm_mha.0.", ".layernorm_before.")     if ".pre_norm_mha.1.out_proj." in name:   ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      # Check outputs on an image,...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `local_rep`

Occurrences: 4

Context: ... = name.replace("red_1x1", "reduce_1x1")     if ".local_rep.conv_3x3." in name:         name = name.replace("...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...TImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # load 🤗 model    ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `mobilevit_name`

Occurrences: 23

Context: ...g.get_logger(__name__)   def get_mobilevit_config(mobilevit_name):     config = MobileViTConfig()      # size of t...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `mobilevit_s`

Occurrences: 5

Context: ...TConfig()      # size of the architecture     if "mobilevit_s" in mobilevit_name:         config.hidden_sizes =...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `mobilevit_xs`

Occurrences: 4

Context: ...sizes = [16, 32, 64, 96, 128, 160, 640]     elif "mobilevit_xs" in mobilevit_name:         config.hidden_sizes =...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `mobilevit_xxs`

Occurrences: 4

Context: ...n_sizes = [16, 32, 48, 64, 80, 96, 384]     elif "mobilevit_xxs" in mobilevit_name:         config.hidden_sizes =...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `model_mapping`

Occurrences: 2

Context: ...ch_dump_folder_path)      if push_to_hub:         model_mapping = {             "mobilevit_s": "mobilevit-small",...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...}          print("Pushing to the hub...")         model_name = model_mapping[mobilevit_name]         image_pro...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `model_prefix`

Occurrences: 4

Context: ...el, base_model=False):     if base_model:         model_prefix = ""     else:         model_prefix = "mobilevit....

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 3

Context: ...fig.hidden_sizes = [144, 192, 240]         config.neck_hidden_sizes = [16, 32, 64, 96, 128, 160, 640]     elif "mobil...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...bileViTForImageClassification(config).eval()      new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_movilevit_checkpoint(mobilevit_name...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...         config.output_stride = 16         config.num_labels = 21         filename = "pascal-voc-id2label.json...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ... + name      return name   def convert_state_dict(orig_state_dict, model, base_model=False):     if base_model:    ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....", ".layernorm_before.")     if ".pre_norm_mha.1.out_proj." in name:         name = name.replace(".pre_norm...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `output_stride`

Occurrences: 1

Context: ...):         config.image_size = 512         config.output_stride = 16         config.num_labels = 21         filen...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_movilevit_checkpoint(         args....

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ets library."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pre_norm_ffn`

Occurrences: 6

Context: ....out_proj.", ".attention.output.dense.")     if ".pre_norm_ffn.0." in name:         name = name.replace(".pre_no...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pre_norm_mha`

Occurrences: 4

Context: ...replace(".global_rep.", ".transformer.")     if ".pre_norm_mha.0." in name:         name = name.replace(".pre_no...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...levit_checkpoint(mobilevit_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..., v in id2label.items()}      return config   def rename_key(name, base_model=False):     for i in range(1, 6)...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...      filename = "imagenet-1k-id2label.json"      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     outputs = model(**encoding)     logits ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...t_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `seg_head`

Occurrences: 2

Context: ...  name = name.replace(".aspp_pool.", ".")     if "seg_head." in name:         name = name.replace("seg_head....

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `segmentation_head`

Occurrences: 5

Context: ...n name:         name = name.replace("seg_head.", "segmentation_head.")     if "segmentation_head.classifier.classifie...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...levit_config(mobilevit_name)      # load original state_dict     state_dict = torch.load(checkpoint_path, map_...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `torch`

Occurrences: 11

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `transformer_num`

Occurrences: 3

Context: ...layer_num = int(key_split[0][6:]) - 1             transformer_num = int(key_split[3])             layer = model.get...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     MobileViTConfig,     MobileViTForIma...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...Segmentation,     MobileViTImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # load 🤗 model     if mobilevit_name.s...

[View in documentation](convert_mlcvnets_to_pytorch.py_docs.md)

