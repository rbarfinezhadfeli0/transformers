# Keywords: convert_detr_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/detr/convert_detr_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 79

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetrConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, Det...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 2

Context: ...mport Image  from transformers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor from tra...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetrForSegmentation`

Occurrences: 2

Context: ...ormers import DetrConfig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor from transformers.utils impor...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ...fig, DetrForObjectDetection, DetrForSegmentation, DetrImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DetrConfig, DetrForObje...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port argparse import json from collections import OrderedDict from pathlib import Path  import requests import ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name", default="detr_resnet50",...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...t DETR checkpoints with timm backbone."""  import argparse import json from collections import OrderedDict f...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bbox_attention`

Occurrences: 1

Context: ...r." + key] = val             elif key.startswith("bbox_attention") or key.startswith("mask_head"):                ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 6

Context: ...bias", "class_labels_classifier.bias"),         ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bbox_predictor`

Occurrences: 9

Context: ...r.bias"),         ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight"),         ("bbox_embed.layers.0....

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ....norm.bias", "decoder.layernorm.bias"),         ("class_embed.weight", "class_labels_classifier.weight"),      ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_labels_classifier`

Occurrences: 5

Context: ...layernorm.bias"),         ("class_embed.weight", "class_labels_classifier.weight"),         ("class_embed.bias", "class_lab...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...    format = "coco_panoptic" if is_panoptic else "coco_detection"     image_processor = DetrImageProcessor(format=...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `coco_panoptic`

Occurrences: 1

Context: ...tems()}      # load image processor     format = "coco_panoptic" if is_panoptic else "coco_detection"     image_p...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...mm backbone."""  import argparse import json from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_encoder`

Occurrences: 1

Context: ...ew_key = key.replace("backbone.0.body", "backbone.conv_encoder.model")             new_state_dict[new_key] = val...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_detr_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_detr_checkpoint(model_name, pytorch_dump_folder_path):     """   ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...ut_proj.weight",             f"decoder.layers.{i}.encoder_attn.out_proj.weight",         )     )     rename_keys...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...er.layers.{i}.norm2.weight", f"decoder.layers.{i}.encoder_attn_layer_norm.weight")     )     rename_keys.append(         (f...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...th}...")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm2.weight", f"encoder.layers.{i}.final_layer_norm.weight"))     rename_keys.append((f"transformer.e...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # here we list all keys to be renamed ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...anoptic" if is_panoptic else "coco_detection"     image_processor = DetrImageProcessor(format=format)      # prepar...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 11

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_bias_cross_attn`

Occurrences: 4

Context: ....multihead_attn.in_proj_weight"         )         in_proj_bias_cross_attn = state_dict.pop(f"{prefix}transformer.decoder.la...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 11

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight_cross_attn`

Occurrences: 4

Context: ...input projection layer of cross-attention         in_proj_weight_cross_attn = state_dict.pop(             f"{prefix}transform...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...ing box heads rename_keys.extend(     [         ("input_proj.weight", "input_projection.weight"),         ("in...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...keys.extend(     [         ("input_proj.weight", "input_projection.weight"),         ("input_proj.bias", "input_proj...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_panoptic`

Occurrences: 12

Context: ...rn new_state_dict   def read_in_q_k_v(state_dict, is_panoptic=False):     prefix = ""     if is_panoptic:      ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ts with timm backbone."""  import argparse import json from collections import OrderedDict from pathlib ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]         sta...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...tic else DetrForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()     # verify our con...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...DetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_head`

Occurrences: 1

Context: ...y.startswith("bbox_attention") or key.startswith("mask_head"):                 continue             else:    ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...im   @torch.no_grad() def convert_detr_checkpoint(model_name, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...   (             f"transformer.decoder.layers.{i}.multihead_attn.out_proj.weight",             f"decoder.layers.{i...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...         if "backbone.0.body" in key:             new_key = key.replace("backbone.0.body", "backbone.conv_e...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 4

Context: ...= val   def rename_backbone_keys(state_dict):     new_state_dict = OrderedDict()     for key, value in state_dict....

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_detr_checkpoint(model_name, pytorch...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ... in model_name     if is_panoptic:         config.num_labels = 250     else:         config.num_labels = 91   ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_outputs`

Occurrences: 4

Context: ...     model.eval()     # verify our conversion     original_outputs = detr(pixel_values)     outputs = model(pixel_va...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 12

Context: ...      (f"transformer.encoder.layers.{i}.self_attn.out_proj.weight", f"encoder.layers.{i}.self_attn.out_proj....

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()     convert_detr_checkpoint(args.model_name, ar...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort json from collections import OrderedDict from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...ge_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]      logger.info(f"Con...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...s"], atol=1e-4)     assert torch.allclose(outputs.pred_boxes, original_outputs["pred_boxes"], atol=1e-4)     i...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pred_logits`

Occurrences: 1

Context: ... torch.allclose(outputs.logits, original_outputs["pred_logits"], atol=1e-4)     assert torch.allclose(outputs.p...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pred_masks`

Occurrences: 2

Context: ...s_panoptic:         assert torch.allclose(outputs.pred_masks, original_outputs["pred_masks"], atol=1e-4)      ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...no_grad() def convert_detr_checkpoint(model_name, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]         state_...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...t_proj.bias", "input_projection.bias"),         ("query_embed.weight", "query_position_embeddings.weight"),    ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...rojection.bias"),         ("query_embed.weight", "query_position_embeddings.weight"),         ("transformer.decoder.norm.weig...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...ict[key] = value      return new_state_dict   def read_in_q_k_v(state_dict, is_panoptic=False):     prefix = ""  ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_backbone_keys`

Occurrences: 2

Context: ...ate_dict.pop(old)     state_dict[new] = val   def rename_backbone_keys(state_dict):     new_state_dict = OrderedDict()  ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...", "bbox_predictor.layers.2.bias"),     ] )   def rename_key(state_dict, old, new):     val = state_dict.pop(o...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 27

Context: ...original name on the left, our name on the right) rename_keys = [] for i in range(6):     # encoder layers: out...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...     else:         config.num_labels = 91         repo_id = "huggingface/label-files"         filename = "c...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port OrderedDict from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._img()     encoding = image_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     image_processor.sav...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ...append(         (f"transformer.encoder.layers.{i}.self_attn.out_proj.weight", f"encoder.layers.{i}.self_attn....

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm1.weight", f"encoder.layers.{i}.self_attn_layer_norm.weight")     )     rename_keys.append((f"transfor...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # here w...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 46

Context: ...edictor.layers.2.bias"),     ] )   def rename_key(state_dict, old, new):     val = state_dict.pop(old)     sta...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DetrConfig, DetrForObjectDetection, DetrFo...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ion, DetrForSegmentation, DetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]         state...

[View in documentation](convert_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

