# Keywords: convert_rt_detr_original_pytorch_checkpoint_to_hf.py

**File**: `src/transformers/models/rt_detr/convert_rt_detr_original_pytorch_checkpoint_to_hf.py`
**Keywords extracted**: 112

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name"...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...forms.Resize([640, 640], interpolation=transforms.InterpolationMode.BILINEAR),             transforms.ToTensor(),    ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `RTDetrConfig`

Occurrences: 3

Context: ...ision import transforms  from transformers import RTDetrConfig, RTDetrForObjectDetection, RTDetrImageProcessor f...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...terpolationMode.BILINEAR),             transforms.ToTensor(),         ]     )     original_pixel_values = tr...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...,             ]         )     else:         raise ValueError(f"Unknown rt_detr_name: {model_name}")      asser...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name",         default="rtdetr_...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...RT Detr checkpoints with Timm backbone"""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `attention_weights`

Occurrences: 4

Context: ...          f"decoder.decoder.layers.{i}.cross_attn.attention_weights.weight",                 f"model.decoder.layers.{...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 15

Context: ...  if model_name == "rtdetr_r18vd":         config.backbone_config.hidden_sizes = [64, 128, 256, 512]         config...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 7

Context: ...layers.0.weight",                 f"model.decoder.bbox_embed.{i}.layers.0.weight",             )         )    ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `block_levels`

Occurrences: 3

Context: ..., f"model.encoder_input_proj.{j}.1.{last}"))      block_levels = 3 if config.backbone_config.layer_type != "basi...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `class_embed`

Occurrences: 3

Context: ...head.{i}.weight",                 f"model.decoder.class_embed.{i}.weight",             )         )         rena...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ... config.push_to_hub(             repo_id=repo_id, commit_message="Add config from convert_rt_detr_original_pytorch...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_rt_detr_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_rt_detr_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_rt_detr_original_pytorch_checkpoint_to_pytorch`

Occurrences: 3

Context: ... repo_id=repo_id, commit_message="Add config from convert_rt_detr_original_pytorch_checkpoint_to_pytorch.py"         )         model.push_to_hub(         ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_rt_detr_original_pytorch_checkpoint_to_pytorch.py`

Occurrences: 3

Context: ... repo_id=repo_id, commit_message="Add config from convert_rt_detr_original_pytorch_checkpoint_to_pytorch.py"         )         model.push_to_hub(            ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...annels = [384, 384, 384]      return config   def create_rename_keys(config):     # here we list all keys to be rename...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 8

Context: ...   (                 f"decoder.decoder.layers.{i}.cross_attn.sampling_offsets.weight",                 f"model...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dec_bbox_head`

Occurrences: 6

Context: ...s.append(             (                 f"decoder.dec_bbox_head.{i}.layers.0.weight",                 f"model.dec...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dec_score_head`

Occurrences: 2

Context: ...s.append(             (                 f"decoder.dec_score_head.{i}.weight",                 f"model.decoder.clas...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_in_channels`

Occurrences: 3

Context: ...   config.encoder_hidden_dim = 384         config.decoder_in_channels = [384, 384, 384]     elif model_name == "rtdetr_...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_input_proj`

Occurrences: 2

Context: ...ut_proj.{i}.conv.weight",                 f"model.decoder_input_proj.{i}.0.weight",             )         )         fo...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 6

Context: ...     config.hidden_expansion = 0.5         config.decoder_layers = 3     elif model_name == "rtdetr_r34vd":       ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `denoising_class_embed`

Occurrences: 2

Context: ...name_keys.extend(         [             ("decoder.denoising_class_embed.weight", "model.denoising_class_embed.weight"),  ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `downsample_convs`

Occurrences: 4

Context: ...       rename_keys.append(             (f"encoder.downsample_convs.{i}.conv.weight", f"model.encoder.downsample_conv...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_bbox_head`

Occurrences: 12

Context: ...odel.enc_score_head.bias"),             ("decoder.enc_bbox_head.layers.0.weight", "model.enc_bbox_head.layers.0.w...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_output`

Occurrences: 8

Context: ...y_pos_head.layers.1.bias"),             ("decoder.enc_output.0.weight", "model.enc_output.0.weight"),         ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_score_head`

Occurrences: 4

Context: ..."model.enc_output.1.bias"),             ("decoder.enc_score_head.weight", "model.enc_score_head.weight"),         ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...ight",                 f"model.decoder.layers.{i}.encoder_attn.sampling_offsets.weight",             )         )...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...ers.{i}.norm2.weight", f"model.decoder.layers.{i}.encoder_attn_layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...bone_config.depths = [3, 4, 23, 3]         config.encoder_ffn_dim = 2048         config.encoder_hidden_dim = 384   ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 12

Context: ...     config.encoder_ffn_dim = 2048         config.encoder_hidden_dim = 384         config.decoder_in_channels = [384, ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_in_channels`

Occurrences: 4

Context: ...ckbone_config.layer_type = "basic"         config.encoder_in_channels = [128, 256, 512]         config.hidden_expansion...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_input_proj`

Occurrences: 2

Context: ...pend((f"encoder.input_proj.{j}.0.weight", f"model.encoder_input_proj.{j}.0.weight"))         for last in last_key:    ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...      ))     # fmt: on      for i in range(config.encoder_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `expected_slice_boxes`

Occurrences: 9

Context: ...473, -6.9027247],             ]         )         expected_slice_boxes = torch.tensor(             [                 [0....

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `expected_slice_logits`

Occurrences: 9

Context: ...es)      if model_name == "rtdetr_r18vd":         expected_slice_logits = torch.tensor(             [                 [-4...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...             f"model.encoder.encoder.{i}.layers.0.final_layer_norm.weight",             )         )         rename_k...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `fpn_blocks`

Occurrences: 8

Context: ...   rename_keys.append(                 (f"encoder.fpn_blocks.{i}.conv{j}.conv.weight", f"model.encoder.fpn_blo...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_rt_detr_config(model_name: st...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `get_rt_detr_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_rt_detr_config(model_name: str) -> RTDetrConfig:     config = RT...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hidden_expansion`

Occurrences: 3

Context: ...oder_in_channels = [128, 256, 512]         config.hidden_expansion = 0.5         config.decoder_layers = 3     elif ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...== "rtdetr_r18vd":         config.backbone_config.hidden_sizes = [64, 128, 256, 512]         config.backbone_con...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     model.eval()      # load image processor     image_processor = RTDetrImageProcessor()      # prepare image    ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 10

Context: ...r.{i}.layers.0.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 10

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `input_proj`

Occurrences: 4

Context: ...ange(0, 3):         rename_keys.append((f"encoder.input_proj.{j}.0.weight", f"model.encoder_input_proj.{j}.0.w...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...)      device = torch.device("cuda" if torch.cuda.is_available() else "cpu")     model.to(device)     pixel_valu...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...nts with Timm backbone"""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.k_proj.weight"] = in_proj_weight[             encoder_hi...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `last_key`

Occurrences: 15

Context: ...  rename_keys = []      # stem     # fmt: off     last_key = ["weight", "bias", "running_mean", "running_var...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `lateral_convs`

Occurrences: 4

Context: ...         )          rename_keys.append((f"encoder.lateral_convs.{i}.conv.weight", f"model.encoder.lateral_convs.{...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...(len(config.backbone_config.depths)):         for layer_idx in range(config.backbone_config.depths[stage_idx]...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `layer_type`

Occurrences: 5

Context: ...ths = [2, 2, 2, 2]         config.backbone_config.layer_type = "basic"         config.encoder_in_channels = [1...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...odel = RTDetrForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      # load image pr...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...odel {model_name}...")     state_dict = torch.hub.load_state_dict_from_url(model_name_to_checkpoint_url[model_name], map_loc...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...DetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...rom_url(model_name_to_checkpoint_url[model_name], map_location="cpu")[         "ema"     ]["module"]      # rena...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `model_name`

Occurrences: 26

Context: ...ing.get_logger(__name__)   def get_rt_detr_config(model_name: str) -> RTDetrConfig:     config = RTDetrConfig(...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `model_name_to_checkpoint_url`

Occurrences: 2

Context: ...me)      # load original model from torch hub     model_name_to_checkpoint_url = {         "rtdetr_r18vd": "https://github.com/l...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_rt_detr_checkpoint(model_name, pyto...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...ey in state_dict.copy():         if key.endswith("num_batches_tracked"):             del state_dict[key]         # for ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...trConfig:     config = RTDetrConfig()      config.num_labels = 80     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...       transforms.ToTensor(),         ]     )     original_pixel_values = transformations(img).unsqueeze(0)  # insert bat...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...         f"encoder.encoder.{i}.layers.0.self_attn.out_proj.weight",                 f"model.encoder.encoder....

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...          f"decoder.decoder.layers.{i}.cross_attn.output_proj.weight",                 f"model.decoder.layers.{...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pan_blocks`

Occurrences: 8

Context: ...   rename_keys.append(                 (f"encoder.pan_blocks.{i}.conv{j}.conv.weight", f"model.encoder.pan_blo...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...odel will be pushed to.",     )     args = parser.parse_args()     convert_rt_detr_checkpoint(args.model_name,...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...imm backbone"""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ge_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]      assert torch.allc...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...ce), atol=1e-4)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_slice_boxes.to(outputs.pred_...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, repo_id):     """     Copy/paste/tweak model's w...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...grad() def convert_rt_detr_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, repo_id):     """     Copy/paste/tw...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.q_proj.weight"] = in_proj_weight[             :encoder_h...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `query_pos_head`

Occurrences: 8

Context: ...ising_class_embed.weight"),             ("decoder.query_pos_head.layers.0.weight", "model.decoder.query_pos_head.l...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...w] = val     except Exception:         pass   def read_in_q_k_v(state_dict, config):     prefix = ""     encoder_...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..."),         ]     )      return rename_keys   def rename_key(state_dict, old, new):     try:         val = sta...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 69

Context: ...inal name on the left, our name on the right)     rename_keys = []      # stem     # fmt: off     last_key = ["...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ... = RTDetrConfig()      config.num_labels = 80     repo_id = "huggingface/label-files"     filename = "coco-...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `res_layers`

Occurrences: 10

Context: ...         (                             f"backbone.res_layers.{stage_idx}.blocks.0.short.conv.weight",         ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nsion      encoding = image_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `rt_detr_name`

Occurrences: 1

Context: ...   )     else:         raise ValueError(f"Unknown rt_detr_name: {model_name}")      assert torch.allclose(output...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `rtdetr_pytorch`

Occurrences: 1

Context: ...ETR/blob/94f5e16708329d2f2716426868ec89aa774af016/rtdetr_pytorch/src/nn/backbone/presnet.py#L171             if co...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `running_mean`

Occurrences: 1

Context: ...    # fmt: off     last_key = ["weight", "bias", "running_mean", "running_var"]      for level in range(3):     ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `running_var`

Occurrences: 1

Context: ...   last_key = ["weight", "bias", "running_mean", "running_var"]      for level in range(3):         rename_keys...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `sampling_offsets`

Occurrences: 4

Context: ...          f"decoder.decoder.layers.{i}.cross_attn.sampling_offsets.weight",                 f"model.decoder.layers.{...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ... (                 f"encoder.encoder.{i}.layers.0.self_attn.out_proj.weight",                 f"model.encoder...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...             f"model.encoder.encoder.{i}.layers.0.self_attn_layer_norm.weight",             )         )         rename_k...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_idx`

Occurrences: 23

Context: ...embedder.{level}.normalization.{last}"))      for stage_idx in range(len(config.backbone_config.depths)):    ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `state_dict`

Occurrences: 28

Context: ... ]     )      return rename_keys   def rename_key(state_dict, old, new):     try:         val = state_dict.pop...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether to push the model to the hub or n...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `torch`

Occurrences: 25

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import RTDet...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt Image from torchvision import transforms  from transformers import RTDetrConfig, RTDetrForObjectDetection, RT...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...DetrForObjectDetection, RTDetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import RTDetrConfig, RTDetrFor...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ..."):             del state_dict[key]         # for two_stage         if "bbox_embed" in key or ("class_embed" ...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.v_proj.weight"] = in_proj_weight[             -encoder_h...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...          f"decoder.decoder.layers.{i}.cross_attn.value_proj.weight",                 f"model.decoder.layers.{...

[View in documentation](convert_rt_detr_original_pytorch_checkpoint_to_hf.py_docs.md)

