# Keywords: convert_yolos_to_pytorch.py

**File**: `src/transformers/models/yolos/convert_yolos_to_pytorch.py`
**Keywords extracted**: 85

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import YolosConfig, YolosForOb...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....1984, 0.1635]]         )     else:         raise ValueError(f"Unknown yolos_name: {yolos_name}")      assert ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `YolosConfig`

Occurrences: 4

Context: ...d from PIL import Image  from transformers import YolosConfig, YolosForObjectDetection, YolosImageProcessor fro...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `YolosForObjectDetection`

Occurrences: 3

Context: ...port Image  from transformers import YolosConfig, YolosForObjectDetection, YolosImageProcessor from transformers.utils impo...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `YolosImageProcessor`

Occurrences: 3

Context: ...mers import YolosConfig, YolosForObjectDetection, YolosImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--yolos_name",         default="yolos_s...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ....vit.encoder.layer[layer_num].attention.attention.all_head_size             if "weight" in key:                 o...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: .... URL: https://github.com/hustvl/YOLOS"""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...d_in_q_k_v(state_dict: dict, config: YolosConfig, base_model: bool = False):     for i in range(config.num_hid...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 2

Context: ..."class_embed", "class_labels_classifier")     if "bbox_embed" in name:         name = name.replace("bbox_embed...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `bbox_predictor`

Occurrences: 1

Context: ... name:         name = name.replace("bbox_embed", "bbox_predictor")     if "vit.norm" in name:         name = name....

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ef convert_yolos_checkpoint(     yolos_name: str, checkpoint_path: str, pytorch_dump_folder_path: str, push_to_hub:...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...= name.replace("mlp.fc2", "output.dense")     if "class_embed" in name:         name = name.replace("class_embe...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `class_labels_classifier`

Occurrences: 1

Context: ...name:         name = name.replace("class_embed", "class_labels_classifier")     if "bbox_embed" in name:         name = nam...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...   name = name.replace("backbone", "vit")     if "cls_token" in name:         name = name.replace("cls_token"...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...    image_processor = YolosImageProcessor(format="coco_detection", size=size)     encoding = image_processor(image...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...it.norm", "vit.layernorm")      return name   def convert_state_dict(orig_state_dict: dict, model: YolosForObjectDetec...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `convert_yolos_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_yolos_checkpoint(     yolos_name: str, checkpoint_path: str, pytor...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `det_token`

Occurrences: 2

Context: ...lace("cls_token", "embeddings.cls_token")     if "det_token" in name:         name = name.replace("det_token"...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `detection_tokens`

Occurrences: 1

Context: ...     name = name.replace("det_token", "embeddings.detection_tokens")     if "mid_pos_embed" in name:         name = ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-4)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {yolos_name} to {p...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `expected_slice_boxes`

Occurrences: 7

Context: ...s, outputs.pred_boxes      expected_slice_logits, expected_slice_boxes = None, None     if yolos_name == "yolos_ti":    ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `expected_slice_logits`

Occurrences: 7

Context: ...d_boxes = outputs.logits, outputs.pred_boxes      expected_slice_logits, expected_slice_boxes = None, None     if yolos_n...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_yolos_config(yolos_name: str)...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `get_yolos_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_yolos_config(yolos_name: str) -> YolosConfig:     config = Yol...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import Y...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...e     if "yolos_ti" in yolos_name:         config.hidden_size = 192         config.intermediate_size = 768     ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ze = 800 if yolos_name != "yolos_ti" else 512     image_processor = YolosImageProcessor(format="coco_detection", si...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...    config.num_attention_heads = 3         config.image_size = [800, 1333]         config.use_mid_position_emb...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...:         config.hidden_size = 192         config.intermediate_size = 768         config.num_hidden_layers = 12      ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ithub.com/hustvl/YOLOS"""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 2

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ...           key_split = key.split(".")             layer_num = int(key_split[2])             dim = model.vit.e...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      # Check outputs on an image,...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...olosImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      # load 🤗 ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `mid_pos_embed`

Occurrences: 2

Context: ...et_token", "embeddings.detection_tokens")     if "mid_pos_embed" in name:         name = name.replace("mid_pos_em...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `mid_position_embeddings`

Occurrences: 1

Context: ...    name = name.replace("mid_pos_embed", "encoder.mid_position_embeddings")     if "pos_embed" in name:         name = name...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `model_mapping`

Occurrences: 2

Context: ...ch_dump_folder_path)      if push_to_hub:         model_mapping = {             "yolos_ti": "yolos-tiny",        ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...}          print("Pushing to the hub...")         model_name = model_mapping[yolos_name]         image_process...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...osForObjectDetection(config)     model.eval()     new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_yolos_checkpoint(     yolos_name: s...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...     config.num_hidden_layers = 12         config.num_attention_heads = 3         config.image_size = [800, 1333]      ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    config.intermediate_size = 768         config.num_hidden_layers = 12         config.num_attention_heads = 3      ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...      config.image_size = [800, 1344]      config.num_labels = 91     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ...rnorm")      return name   def convert_state_dict(orig_state_dict: dict, model: YolosForObjectDetection) -> dict:  ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_yolos_checkpoint(args.yolos_name, a...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...embed", "embeddings.position_embeddings")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "blocks" in name:         nam...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...hustvl/YOLOS"""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...mbed", "encoder.mid_position_embeddings")     if "pos_embed" in name:         name = name.replace("pos_embed"...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...     name = name.replace("pos_embed", "embeddings.position_embeddings")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `pred_boxes`

Occurrences: 3

Context: ..."pt")     outputs = model(**encoding)     logits, pred_boxes = outputs.logits, outputs.pred_boxes      expecte...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img() -> torch.Tensor:     url = "http://images.cocod...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint_path: str, pytorch_dump_folder_path: str, push_to_hub: bool = False ):     """     Copy/paste/tweak mod...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...point(     yolos_name: str, checkpoint_path: str, pytorch_dump_folder_path: str, push_to_hub: bool = False ):     """     Co...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 1

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict: dict, config: YolosConfig, base_model...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def rename_key(name: str) -> str:     if "backbone" in name:    ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...ize = [800, 1344]      config.num_labels = 91     repo_id = "huggingface/label-files"     filename = "coco-...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     outputs = model(**encoding)     logits,...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...s_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict: dict, config: YolosConfig, base_model: bool = Fa...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `torch`

Occurrences: 16

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import YolosConfig, YolosForObjectDetection, Yolo...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...YolosForObjectDetection, YolosImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `use_mid_position_embeddings`

Occurrences: 1

Context: ...   config.image_size = [800, 1333]         config.use_mid_position_embeddings = False     elif yolos_name == "yolos_s_dWr":    ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      # load 🤗 model     model = Yo...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `yolos_b`

Occurrences: 1

Context: ...         config.num_attention_heads = 6     elif "yolos_b" in yolos_name:         config.image_size = [800,...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `yolos_base`

Occurrences: 3

Context: ....1548, 0.9994]]         )     elif yolos_name == "yolos_base":         expected_slice_logits = torch.tensor(  ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `yolos_name`

Occurrences: 19

Context: ...gging.get_logger(__name__)   def get_yolos_config(yolos_name: str) -> YolosConfig:     config = YolosConfig() ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `yolos_s`

Occurrences: 1

Context: ...        config.intermediate_size = 1320     elif "yolos_s" in yolos_name:         config.hidden_size = 384 ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

### `yolos_ti`

Occurrences: 5

Context: ...sConfig()      # size of the architecture     if "yolos_ti" in yolos_name:         config.hidden_size = 192 ...

[View in documentation](convert_yolos_to_pytorch.py_docs.md)

