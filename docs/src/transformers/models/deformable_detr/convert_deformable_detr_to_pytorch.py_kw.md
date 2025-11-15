# Keywords: convert_deformable_detr_to_pytorch.py

**File**: `src/transformers/models/deformable_detr/convert_deformable_detr_to_pytorch.py`
**Keywords extracted**: 75

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `DeformableDetrConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DeformableDetrConfig, DeformableDetrForObjectDetection, DeformableDetr...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `DeformableDetrForObjectDetection`

Occurrences: 2

Context: ...e  from transformers import DeformableDetrConfig, DeformableDetrForObjectDetection, DeformableDetrImageProcessor from transformers.u...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `DeformableDetrImageProcessor`

Occurrences: 2

Context: ...ableDetrConfig, DeformableDetrForObjectDetection, DeformableDetrImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DeformableDetrConfig, D...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `Path`

Occurrences: 5

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...odel and image processor     logger.info(f"Saving PyTorch model and image processor to {pytorch_dump_folder...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_path",         type=str,  ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...""Convert Deformable DETR checkpoints."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 1

Context: ...startswith("class_embed") and not key.startswith("bbox_embed"):             val = state_dict.pop(key)         ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rad() def convert_deformable_detr_checkpoint(     checkpoint_path,     single_scale,     dilation,     with_box_ref...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 1

Context: ...state_dict.copy():         if not key.startswith("class_embed") and not key.startswith("bbox_embed"):          ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ..._processor = DeformableDetrImageProcessor(format="coco_detection")      # prepare image     img = prepare_img()   ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 1

Context: ...o_path_or_name=model_name, organization="nielsr", commit_message="Add model")   if __name__ == "__main__":     par...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `conv_encoder`

Occurrences: 1

Context: ...y = orig_key.replace("backbone.0.body", "backbone.conv_encoder.model")     if "transformer" in orig_key:        ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `convert_deformable_detr_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_deformable_detr_checkpoint(     checkpoint_path,     single_scale,     dilat...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...uery_embed", "query_position_embeddings")     if "cross_attn" in orig_key:         orig_key = orig_key.replace...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...ype=str,         default="/home/niels/checkpoints/deformable_detr/r50_deformable_detr-checkpoint.pth",         help...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...       orig_key = orig_key.replace("cross_attn", "encoder_attn")      return orig_key   def read_in_q_k_v(state_...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...            orig_key = orig_key.replace("norm1", "encoder_attn_layer_norm")     if "norm2" in orig_key:         if "encoder...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...th}...")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `expected_boxes`

Occurrences: 6

Context: ...-5.0724], [-10.5634, -5.3379, -7.5116]]     )     expected_boxes = torch.tensor([[0.8693, 0.2289, 0.2492], [0.3150...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 6

Context: ...    outputs = model(pixel_values.to(device))      expected_logits = torch.tensor(         [[-9.6645, -4.3449, -5.87...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...            orig_key = orig_key.replace("norm2", "final_layer_norm")         else:             orig_key = orig_key.r...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def rename_key(orig_key):     if "bac...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...id2label.items()}      # load image processor     image_processor = DeformableDetrImageProcessor(format="coco_detec...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 5

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"decoder.layers.{i}.self_attn.i...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 5

Context: ... input projection layer of self-attention         in_proj_weight = state_dict.pop(f"decoder.layers.{i}.self_attn.i...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...  model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"     model.to(device)     # verify ou...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...able DETR checkpoints."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...        state_dict[f"decoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]         sta...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...eformableDetrForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      device = "cuda"...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...DetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     # rename k...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...h)      # Push to hub     if push_to_hub:         model_name = "deformable-detr"         model_name += "-singl...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_deformable_detr_checkpoint(     che...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `num_feature_levels`

Occurrences: 1

Context: ...ig attributes     if single_scale:         config.num_feature_levels = 1     config.dilation = dilation     config.wit...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `num_features_levels`

Occurrences: 1

Context: ... action="store_true", help="Whether to set config.num_features_levels = 1.")     parser.add_argument("--dilation", acti...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...two_stage = two_stage     # set labels     config.num_labels = 91     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `orig_key`

Occurrences: 35

Context: ...r = logging.get_logger(__name__)   def rename_key(orig_key):     if "backbone.0.body" in orig_key:         o...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     convert_deformable_detr_checkpoint(        ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...checkpoints."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...ge_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]      logger.info("Conv...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...ce), atol=1e-4)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_boxes.to(device), atol=1e-4)...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...     two_stage,     pytorch_dump_folder_path,     push_to_hub, ):     """     Copy/paste/tweak model's weights ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...dilation,     with_box_refine,     two_stage,     pytorch_dump_folder_path,     push_to_hub, ):     """     Copy/paste/tweak...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...        state_dict[f"decoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]         state_...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 2

Context: ..._key = orig_key.replace("linear2", "fc2")     if "query_embed" in orig_key:         orig_key = orig_key.replace...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...      orig_key = orig_key.replace("query_embed", "query_position_embeddings")     if "cross_attn" in orig_key:         orig_k...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...attn", "encoder_attn")      return orig_key   def read_in_q_k_v(state_dict):     # transformer decoder self-atten...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): v for k, v in id2label...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def rename_key(orig_key):     if "backbone.0.body" in orig_key: ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...e     # set labels     config.num_labels = 91     repo_id = "huggingface/label-files"     filename = "coco-...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 1

Context: ...shing model to hub...")         model.push_to_hub(repo_path_or_name=model_name, organization="nielsr", commit_message...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...son.loads(Path(hf_hub_download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._img()     encoding = image_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     image_processor.sav...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...proj_weight = state_dict.pop(f"decoder.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dic...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...            orig_key = orig_key.replace("norm1", "self_attn_layer_norm")         else:             orig_key = orig_key.r...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def ren...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `single_scale`

Occurrences: 7

Context: ...ormable_detr_checkpoint(     checkpoint_path,     single_scale,     dilation,     with_box_refine,     two_stage...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r_attn")      return orig_key   def read_in_q_k_v(state_dict):     # transformer decoder self-attention layers...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 5

Context: ...    parser.add_argument("--single_scale", action="store_true", help="Whether to set config.num_features_levels...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `torch`

Occurrences: 16

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DeformableDetrConfig, DeformableDetrForObj...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...bjectDetection, DeformableDetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `two_stage`

Occurrences: 8

Context: ...gle_scale,     dilation,     with_box_refine,     two_stage,     pytorch_dump_folder_path,     push_to_hub, )...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...        state_dict[f"decoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]         state...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     # rename keys     for key in s...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

### `with_box_refine`

Occurrences: 9

Context: ...ckpoint_path,     single_scale,     dilation,     with_box_refine,     two_stage,     pytorch_dump_folder_path,    ...

[View in documentation](convert_deformable_detr_to_pytorch.py_docs.md)

