# Keywords: convert_detr_to_pytorch.py

**File**: `src/transformers/models/detr/convert_detr_to_pytorch.py`
**Keywords extracted**: 88

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `DetrConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, Det...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 2

Context: ...mport Image  from transformers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor, ResNetC...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `DetrForSegmentation`

Occurrences: 2

Context: ...ormers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor, ResNetConfig from transforme...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ...fig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor, ResNetConfig from transformers.utils import logg...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DetrConfig, DetrForObje...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `ResNetConfig`

Occurrences: 3

Context: ...tection, DetrForSegmentation, DetrImageProcessor, ResNetConfig from transformers.utils import logging   logging....

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...d("microsoft/resnet-101")     else:         raise ValueError("Model name should include either resnet50 or res...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name",         default="detr-re...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...s with native (Transformers) backbone."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 6

Context: ... config     if "resnet-50" in model_name:         backbone_config = ResNetConfig.from_pretrained("microsoft/resnet-...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `bbox_attention`

Occurrences: 1

Context: ...r." + key] = val             elif key.startswith("bbox_attention") or key.startswith("mask_head"):                ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 6

Context: ...", "class_labels_classifier.bias"),             ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `bbox_predictor`

Occurrences: 9

Context: ...as"),             ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight"),             ("bbox_embed.layer...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...m.bias", "decoder.layernorm.bias"),             ("class_embed.weight", "class_labels_classifier.weight"),      ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `class_labels_classifier`

Occurrences: 5

Context: ...rnorm.bias"),             ("class_embed.weight", "class_labels_classifier.weight"),             ("class_embed.bias", "class...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...    format = "coco_panoptic" if is_panoptic else "coco_detection"     processor = DetrImageProcessor(format=format...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `coco_panoptic`

Occurrences: 1

Context: ...# verify our conversion on an image     format = "coco_panoptic" if is_panoptic else "coco_detection"     process...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `conv_encoder`

Occurrences: 15

Context: ...append(("backbone.0.body.conv1.weight", "backbone.conv_encoder.model.embedder.embedder.convolution.weight"))    ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `convert_detr_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_detr_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...el.items()}      return config, is_panoptic   def create_rename_keys(config):     # here we list all keys to be rename...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...roj.weight",                 f"decoder.layers.{i}.encoder_attn.out_proj.weight",             )         )        ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...er.layers.{i}.norm2.weight", f"decoder.layers.{i}.encoder_attn_layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...       )     # fmt: on      for i in range(config.encoder_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: .....")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm2.weight", f"encoder.layers.{i}.final_layer_norm.weight")         )         rename_keys.append((f"...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...odel_name:         backbone_config = ResNetConfig.from_pretrained("microsoft/resnet-50")     elif "resnet-101" in m...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `get_detr_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_detr_config(model_name):     # initialize config     if "resn...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_detr_config(model_name):     ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 11

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `in_proj_bias_cross_attn`

Occurrences: 4

Context: ....multihead_attn.in_proj_weight"         )         in_proj_bias_cross_attn = state_dict.pop(f"{prefix}transformer.decoder.la...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 11

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `in_proj_weight_cross_attn`

Occurrences: 4

Context: ...input projection layer of cross-attention         in_proj_weight_cross_attn = state_dict.pop(             f"{prefix}transform...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("input_proj.weight", "input_projection.weight"),             ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...end(         [             ("input_proj.weight", "input_projection.weight"),             ("input_proj.bias", "input_...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `is_panoptic`

Occurrences: 14

Context: ...=backbone_config)      # set label attributes     is_panoptic = "panoptic" in model_name     if is_panoptic:   ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ransformers) backbone."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]         sta...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 22

Context: ...(len(config.backbone_config.depths)):         for layer_idx in range(config.backbone_config.depths[stage_idx]...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...tic else DetrForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      # verify our co...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ssor, ResNetConfig from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `mask_head`

Occurrences: 1

Context: ...y.startswith("bbox_attention") or key.startswith("mask_head"):                 continue             else:    ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...ogging.get_logger(__name__)   def get_detr_config(model_name):     # initialize config     if "resnet-50" in m...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `model_name_to_original_name`

Occurrences: 2

Context: ...me)      # load original model from torch hub     model_name_to_original_name = {         "detr-resnet-50": "detr_resnet50",   ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...                 f"transformer.decoder.layers.{i}.multihead_attn.out_proj.weight",                 f"decoder.layer...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_detr_checkpoint(model_name, pytorch...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ... in model_name     if is_panoptic:         config.num_labels = 250     else:         config.num_labels = 91   ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `original_outputs`

Occurrences: 4

Context: ...     pixel_values = encoding["pixel_values"]      original_outputs = detr(pixel_values)     outputs = model(pixel_va...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 12

Context: ...       f"transformer.encoder.layers.{i}.self_attn.out_proj.weight",                 f"encoder.layers.{i}.sel...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the model to the hub or not.")     args = parser.parse_args()     convert_detr_checkpoint(args.model_name, ar...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s) backbone."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...or(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]      original_outputs ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...s"], atol=1e-3)     assert torch.allclose(outputs.pred_boxes, original_outputs["pred_boxes"], atol=1e-3)     i...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pred_logits`

Occurrences: 1

Context: ... torch.allclose(outputs.logits, original_outputs["pred_logits"], atol=1e-3)     assert torch.allclose(outputs.p...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pred_masks`

Occurrences: 2

Context: ...s_panoptic:         assert torch.allclose(outputs.pred_masks, original_outputs["pred_masks"], atol=1e-4)     p...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...no_grad() def convert_detr_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     """     Copy/paste/...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]         state_...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...oj.bias", "input_projection.bias"),             ("query_embed.weight", "query_position_embeddings.weight"),    ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...ction.bias"),             ("query_embed.weight", "query_position_embeddings.weight"),             ("transformer.decoder.norm....

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...ate_dict.pop(old)     state_dict[new] = val   def read_in_q_k_v(state_dict, is_panoptic=False):     prefix = ""  ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..."),         ]     )      return rename_keys   def rename_key(state_dict, old, new):     val = state_dict.pop(o...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 42

Context: ...inal name on the left, our name on the right)     rename_keys = []      # stem     # fmt: off     rename_keys.a...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...     else:         config.num_labels = 91         repo_id = "huggingface/label-files"         filename = "c...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...)      encoding = processor(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s"))     rename_keys.append(("backbone.0.body.bn1.running_mean", "backbone.conv_encoder.model.embedder.embedder....

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n"))     rename_keys.append(("backbone.0.body.bn1.running_var", "backbone.conv_encoder.model.embedder.embedder....

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ...                 f"transformer.encoder.layers.{i}.self_attn.out_proj.weight",                 f"encoder.layer...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm1.weight", f"encoder.layers.{i}.self_attn_layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `stage_idx`

Occurrences: 22

Context: ...normalization.running_var"))     # stages     for stage_idx in range(len(config.backbone_config.depths)):    ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 42

Context: ... ]     )      return rename_keys   def rename_key(state_dict, old, new):     val = state_dict.pop(old)     sta...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether to push the model to the hub or n...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DetrConfig, DetrForObjectDetection, DetrFo...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...gmentation, DetrImageProcessor, ResNetConfig from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `use_timm_backbone`

Occurrences: 1

Context: ... resnet50 or resnet101")      config = DetrConfig(use_timm_backbone=False, backbone_config=backbone_config)      # se...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]         state...

[View in documentation](convert_detr_to_pytorch.py_docs.md)

