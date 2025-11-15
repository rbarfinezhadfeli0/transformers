# Keywords: convert_rt_detr_v2_weights_to_hf.py

**File**: `src/transformers/models/rt_detr_v2/convert_rt_detr_v2_weights_to_hf.py`
**Keywords extracted**: 113

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name"...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...forms.Resize([640, 640], interpolation=transforms.InterpolationMode.BILINEAR),             transforms.ToTensor(),    ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rt re from pathlib import Path from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 2

Context: ...rgparse import json import re from pathlib import Path from typing import Optional  import requests impo...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `RTDetrImageProcessor`

Occurrences: 2

Context: ...ision import transforms  from transformers import RTDetrImageProcessor, RTDetrV2Config, RTDetrV2ForObjectDetection from ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...terpolationMode.BILINEAR),             transforms.ToTensor(),         ]     )     original_pixel_values = tr...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....1993, 0.2108]]         )     else:         raise ValueError(f"Unknown rt_detr_v2_name: {model_name}")     ass...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name",         default="rtdetr_...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...Detr V2 checkpoints with Timm backbone"""  import argparse import json import re from pathlib import Path fr...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `attention_weights`

Occurrences: 4

Context: ...s",     r"decoder.decoder.layers.(\d+).cross_attn.attention_weights.weight": r"model.decoder.layers.\1.encoder_attn.a...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 7

Context: ...f model_name == "rtdetr_v2_r18vd":         config.backbone_config.hidden_sizes = [64, 128, 256, 512]         config...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 2

Context: ...\d+).layers.(\d+).(weight|bias)": r"model.decoder.bbox_embed.\1.layers.\2.\3",     r"decoder.denoising_class_e...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `class_embed`

Occurrences: 3

Context: ...der.dec_score_head.(\d+).weight": r"model.decoder.class_embed.\1.weight",     r"decoder.dec_score_head.(\d+).bi...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ..._to_hub(             repo_id=repo_id,             commit_message="Add config from convert_rt_detr_v2_original_pyto...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...*)": r"model.decoder_input_proj.\1.1.\2", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     # Us...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `convert_rt_detr_v2_original_pytorch_checkpoint_to_pytorch.py`

Occurrences: 3

Context: ...o_id,             commit_message="Add config from convert_rt_detr_v2_original_pytorch_checkpoint_to_pytorch.py",         )         model.push_to_hub(           ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `converted_key`

Occurrences: 2

Context: ... the mapping to rename keys     for original_key, converted_key in ORIGINAL_TO_CONVERTED_KEY_MAPPING.items():    ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 9

Context: ...ut_proj.bias",     r"decoder.decoder.layers.(\d+).cross_attn.sampling_offsets.weight": r"model.decoder.layers....

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `dec_bbox_head`

Occurrences: 1

Context: ...model.decoder.class_embed.\1.bias",     r"decoder.dec_bbox_head.(\d+).layers.(\d+).(weight|bias)": r"model.decode...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `dec_score_head`

Occurrences: 2

Context: ...rs.\1.encoder_attn.n_points_scale",     r"decoder.dec_score_head.(\d+).weight": r"model.decoder.class_embed.\1.wei...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `decoder_in_channels`

Occurrences: 1

Context: ...   config.encoder_hidden_dim = 384         config.decoder_in_channels = [384, 384, 384]      return config   # Define a...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `decoder_input_proj`

Occurrences: 2

Context: ... r"decoder.input_proj.(\d+).conv.weight": r"model.decoder_input_proj.\1.0.weight",     r"decoder.input_proj.(\d+).norm...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...     config.hidden_expansion = 0.5         config.decoder_layers = 3     elif model_name == "rtdetr_v2_r34vd":    ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `denoising_class_embed`

Occurrences: 2

Context: ...ecoder.bbox_embed.\1.layers.\2.\3",     r"decoder.denoising_class_embed.weight": r"model.denoising_class_embed.weight",  ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `downsample_convs`

Occurrences: 4

Context: ....\1.bottlenecks.\2.conv\3.norm.\4",     r"encoder.downsample_convs.(\d+).conv.weight": r"model.encoder.downsample_co...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `enc_bbox_head`

Occurrences: 2

Context: ...ias": r"model.enc_score_head.bias",     r"decoder.enc_bbox_head.layers.(\d+).(weight|bias)": r"model.enc_bbox_hea...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `enc_output`

Occurrences: 8

Context: ...oder.query_pos_head.layers.1.bias",     r"decoder.enc_output.proj.weight": r"model.enc_output.0.weight",     r...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `enc_score_head`

Occurrences: 4

Context: ....bias": r"model.enc_output.1.bias",     r"decoder.enc_score_head.weight": r"model.enc_score_head.weight",     r"de...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 9

Context: ...mpling_offsets.weight": r"model.decoder.layers.\1.encoder_attn.sampling_offsets.weight",     r"decoder.decoder.l...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...rs.(\d+).norm2.weight": r"model.decoder.layers.\1.encoder_attn_layer_norm.weight",     r"decoder.decoder.layers.(\d+).norm2...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...bone_config.depths = [3, 4, 23, 3]         config.encoder_ffn_dim = 2048         config.encoder_hidden_dim = 384   ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 11

Context: ...     config.encoder_ffn_dim = 2048         config.encoder_hidden_dim = 384         config.decoder_in_channels = [384, ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_in_channels`

Occurrences: 2

Context: ...ckbone_config.layer_type = "basic"         config.encoder_in_channels = [128, 256, 512]         config.hidden_expansion...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_input_proj`

Occurrences: 2

Context: ... r"encoder.input_proj.(\d+).conv.weight": r"model.encoder_input_proj.\1.0.weight",     r"encoder.input_proj.(\d+).norm...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...st: transformer encoder     for i in range(config.encoder_layers):         # read in weights + bias of input proje...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...t_dir is not None:         Path(output_dir).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `expected_slice_boxes`

Occurrences: 5

Context: ...], [-4.1287, -4.7463, -5.8634]]         )         expected_slice_boxes = torch.tensor(             [[0.2582, 0.5497, 0.4...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `expected_slice_logits`

Occurrences: 5

Context: ...      if model_name == "rtdetr_v2_r18vd":         expected_slice_logits = torch.tensor(             [[-3.7045, -5.1913, -...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...orm2.weight": r"model.encoder.encoder.\1.layers.0.final_layer_norm.weight",     r"encoder.encoder.(\d+).layers.0.nor...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `fpn_blocks`

Occurrences: 10

Context: ..."model.encoder_input_proj.\1.1.\2",     r"encoder.fpn_blocks.(\d+).conv(\d+).conv.weight": r"model.encoder.fpn...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_rt_detr_v2_config(model_name:...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `get_rt_detr_v2_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_rt_detr_v2_config(model_name: str) -> RTDetrV2Config:     config = ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `hidden_expansion`

Occurrences: 3

Context: ...oder_in_channels = [128, 256, 512]         config.hidden_expansion = 0.5         config.decoder_layers = 3     elif ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `hidden_sizes`

Occurrences: 2

Context: ..."rtdetr_v2_r18vd":         config.backbone_config.hidden_sizes = [64, 128, 256, 512]         config.backbone_con...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     model.eval()      # load image processor     image_processor = RTDetrImageProcessor()      # prepare image    ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 10

Context: ...r.{i}.layers.0.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 10

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `input_proj`

Occurrences: 4

Context: ...\1.layers.0.final_layer_norm.bias",     r"encoder.input_proj.(\d+).conv.weight": r"model.encoder_input_proj.\1...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...)      device = torch.device("cuda" if torch.cuda.is_available() else "cpu")     model.to(device)     pixel_valu...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...nts with Timm backbone"""  import argparse import json import re from pathlib import Path from typing im...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.k_proj.weight"] = in_proj_weight[             encoder_hi...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `lateral_convs`

Occurrences: 4

Context: ...oder.fpn_blocks.\1.conv\2.norm.\3",     r"encoder.lateral_convs.(\d+).conv.weight": r"model.encoder.lateral_convs...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...ths = [2, 2, 2, 2]         config.backbone_config.layer_type = "basic"         config.encoder_in_channels = [1...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...el = RTDetrV2ForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      # load image pr...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...odel {model_name}...")     state_dict = torch.hub.load_state_dict_from_url(model_name_to_checkpoint_url[model_name], map_loc...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...rom_url(model_name_to_checkpoint_url[model_name], map_location="cpu")[         "ema"     ]["module"]     # renam...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `model_name`

Occurrences: 19

Context: ....get_logger(__name__)   def get_rt_detr_v2_config(model_name: str) -> RTDetrV2Config:     config = RTDetrV2Con...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `model_name_to_checkpoint_url`

Occurrences: 2

Context: ...me)      # load original model from torch hub     model_name_to_checkpoint_url = {         "rtdetr_v2_r18vd": "https://github.co...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `n_points_scale`

Occurrences: 1

Context: ...ts_scale": r"model.decoder.layers.\1.encoder_attn.n_points_scale",     r"decoder.dec_score_head.(\d+).weight": r"m...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ... key in list(state_dict_keys.keys()):             new_key = re.sub(original_key, converted_key, key)       ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def write_model_and_image_processor(model_name,...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `num_batches_tracked`

Occurrences: 2

Context: ...ey in state_dict.copy():         if key.endswith("num_batches_tracked"):             del state_dict[key]     # query, k...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...Config:     config = RTDetrV2Config()      config.num_labels = 80     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `num_points_scale`

Occurrences: 1

Context: ...s",     r"decoder.decoder.layers.(\d+).cross_attn.num_points_scale": r"model.decoder.layers.\1.encoder_attn.n_points...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `original`

Occurrences: 2

Context: ...384]      return config   # Define a mapping from original keys to converted keys using regex ORIGINAL_TO_CO...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `original_key`

Occurrences: 2

Context: ...ne):     # Use the mapping to rename keys     for original_key, converted_key in ORIGINAL_TO_CONVERTED_KEY_MAPPI...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...       transforms.ToTensor(),         ]     )     original_pixel_values = transformations(img).unsqueeze(0)  # insert bat...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...",     r"encoder.encoder.(\d+).layers.0.self_attn.out_proj.weight": r"model.encoder.encoder.\1.layers.0.self...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 9

Context: ...) def write_model_and_image_processor(model_name, output_dir, push_to_hub, repo_id):     """     Copy/paste/tw...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...s",     r"decoder.decoder.layers.(\d+).cross_attn.output_proj.weight": r"model.decoder.layers.\1.encoder_attn.o...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `pan_blocks`

Occurrences: 8

Context: ....\1.bottlenecks.\2.conv\3.norm.\4",     r"encoder.pan_blocks.(\d+).conv(\d+).conv.weight": r"model.encoder.pan...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...odel will be pushed to.",     )     args = parser.parse_args()     write_model_and_image_processor(args.model_...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ne"""  import argparse import json import re from pathlib import Path from typing import Optional  import r...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ge_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]      assert torch.allc...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...ce), atol=1e-4)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_slice_boxes.to(outputs.pred_...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...model_and_image_processor(model_name, output_dir, push_to_hub, repo_id):     """     Copy/paste/tweak model's w...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.q_proj.weight"] = in_proj_weight[             :encoder_h...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `query_pos_head`

Occurrences: 8

Context: ...odel.denoising_class_embed.weight",     r"decoder.query_pos_head.layers.0.weight": r"model.decoder.query_pos_head....

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...t_keys.pop(key)      return state_dict_keys   def read_in_q_k_v(state_dict, config):     prefix = ""     encoder_...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ... RTDetrV2Config()      config.num_labels = 80     repo_id = "huggingface/label-files"     filename = "coco-...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...b import Path from typing import Optional  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `res_layers`

Occurrences: 12

Context: ...dder.embedder.2.normalization.\1",     r"backbone.res_layers.(\d+).blocks.(\d+).branch2a.conv.weight": r"model...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nsion      encoding = image_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `running_mean`

Occurrences: 12

Context: ...",     r"backbone.conv1.conv1_1.norm.(weight|bias|running_mean|running_var)": r"model.backbone.model.embedder.em...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `running_var`

Occurrences: 12

Context: ...bone.conv1.conv1_1.norm.(weight|bias|running_mean|running_var)": r"model.backbone.model.embedder.embedder.0.nor...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `sampling_offsets`

Occurrences: 4

Context: ...s",     r"decoder.decoder.layers.(\d+).cross_attn.sampling_offsets.weight": r"model.decoder.layers.\1.encoder_attn.s...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...odel {model_name} to {output_dir}")         model.save_pretrained(output_dir)         print(f"Saving image processo...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ...ization.\3",     r"encoder.encoder.(\d+).layers.0.self_attn.out_proj.weight": r"model.encoder.encoder.\1.laye...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...orm1.weight": r"model.encoder.encoder.\1.layers.0.self_attn_layer_norm.weight",     r"encoder.encoder.(\d+).layers.0.nor...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 30

Context: ...)      return state_dict_keys   def read_in_q_k_v(state_dict, config):     prefix = ""     encoder_hidden_dim ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 5

Context: ...oj.\1.1.\2", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     # Use the mapping to...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether to push the model to the hub or n...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 18

Context: ...om typing import Optional  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import RTDet...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt Image from torchvision import transforms  from transformers import RTDetrImageProcessor, RTDetrV2Config, RTDe...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., RTDetrV2Config, RTDetrV2ForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import RTDetrImageProcessor, R...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ..."):             del state_dict[key]         # for two_stage         if "bbox_embed" in key or ("class_embed" ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port json import re from pathlib import Path from typing import Optional  import requests import torch fro...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.v_proj.weight"] = in_proj_weight[             -encoder_h...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `valid_mask`

Occurrences: 1

Context: ...ct["decoder.anchors"]     del state_dict["decoder.valid_mask"]     # finally, create HuggingFace model and loa...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...s",     r"decoder.decoder.layers.(\d+).cross_attn.value_proj.weight": r"model.decoder.layers.\1.encoder_attn.v...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

### `write_model_and_image_processor`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def write_model_and_image_processor(model_name, output_dir, push_to_hub, repo_id):   ...

[View in documentation](convert_rt_detr_v2_weights_to_hf.py_docs.md)

