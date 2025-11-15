# Keywords: convert_d_fine_original_pytorch_checkpoint_to_hf.py

**File**: `src/transformers/models/d_fine/convert_d_fine_original_pytorch_checkpoint_to_hf.py`
**Keywords extracted**: 141

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name"...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `DFineConfig`

Occurrences: 3

Context: ...ision import transforms  from transformers import DFineConfig, DFineForObjectDetection, RTDetrImageProcessor fr...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms  from transfor...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...forms.Resize([640, 640], interpolation=transforms.InterpolationMode.BILINEAR),             transforms.ToTensor(),    ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rt re from pathlib import Path from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rgparse import json import re from pathlib import Path from typing import Optional  import requests impo...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...terpolationMode.BILINEAR),             transforms.ToTensor(),         ]     )     original_pixel_values = tr...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...,             ]         )     else:         raise ValueError(f"Unknown d_fine_name: {model_name}")      assert...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_name",         default="dfine_s...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import json import re from pathlib import Path fr...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `attention_weights`

Occurrences: 2

Context: ...2",     r"decoder.decoder.layers.(\d+).cross_attn.attention_weights.(weight|bias)": r"model.decoder.layers.\1.encoder...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 57

Context: ...= {v: k for k, v in id2label.items()}      config.backbone_config.hidden_sizes = [64, 128, 256, 512]     config.bac...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 2

Context: ...\d+).layers.(\d+).(weight|bias)": r"model.decoder.bbox_embed.\1.layers.\2.\3",     r"decoder.pre_bbox_head.lay...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ..._score_head.(\d+).(weight|bias)": r"model.decoder.class_embed.\1.\2",     r"decoder.dec_bbox_head.(\d+).layers....

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ..._to_hub(             repo_id=repo_id,             commit_message="Add config from convert_d_fine_original_pytorch_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_d_fine_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_d_fine_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_d_fine_original_pytorch_checkpoint_to_hf`

Occurrences: 3

Context: ...o_id,             commit_message="Add config from convert_d_fine_original_pytorch_checkpoint_to_hf.py",         )         model.push_to_hub(        ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_d_fine_original_pytorch_checkpoint_to_hf.py`

Occurrences: 3

Context: ...o_id,             commit_message="Add config from convert_d_fine_original_pytorch_checkpoint_to_hf.py",         )         model.push_to_hub(           ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...s)": r"model.enc_bbox_head.layers.\1.\2", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     # Us...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `converted_key`

Occurrences: 2

Context: ... the mapping to rename keys     for original_key, converted_key in ORIGINAL_TO_CONVERTED_KEY_MAPPING.items():    ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 5

Context: ....out_proj.\2",     r"decoder.decoder.layers.(\d+).cross_attn.sampling_offsets.(weight|bias)": r"model.decoder....

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `d_fine_name`

Occurrences: 1

Context: ...   )     else:         raise ValueError(f"Unknown d_fine_name: {model_name}")      assert torch.allclose(output...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...   config.encode_proj_layers = [1]         config.d_model = 128         config.encoder_hidden_dim = 128    ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dec_bbox_head`

Occurrences: 1

Context: ...r"model.decoder.class_embed.\1.\2",     r"decoder.dec_bbox_head.(\d+).layers.(\d+).(weight|bias)": r"model.decode...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dec_score_head`

Occurrences: 1

Context: ...    # Decoder heads and projections     r"decoder.dec_score_head.(\d+).(weight|bias)": r"model.decoder.class_embed...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...   config.encoder_hidden_dim = 128         config.decoder_ffn_dim = 512         config.encoder_in_channels = [512, ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_in_channels`

Occurrences: 2

Context: ...onfig.decoder_n_points = [3, 6, 3]         config.decoder_in_channels = [384, 384, 384]         if model_name == "dfine...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_input_proj`

Occurrences: 2

Context: ... r"decoder.input_proj.(\d+).conv.weight": r"model.decoder_input_proj.\1.0.weight",     r"decoder.input_proj.(\d+).norm...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...= 32     config.hidden_expansion = 1.0     config.decoder_layers = 6      if model_name in ["dfine_x_coco", "dfine...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `decoder_n_points`

Occurrences: 5

Context: ...     config.encoder_ffn_dim = 2048         config.decoder_n_points = [3, 6, 3]         config.decoder_in_channels = ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `denoising_class_embed`

Occurrences: 2

Context: ...\2",     # Other decoder components     r"decoder.denoising_class_embed.weight": r"model.denoising_class_embed.weight",  ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `depth_mult`

Occurrences: 3

Context: ....use_learnable_affine_block = True         config.depth_mult = 0.67         if model_name == "dfine_m_obj365":...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dfine_l_coco`

Occurrences: 2

Context: ... config.num_labels = 366     elif model_name in ["dfine_l_coco", "dfine_l_obj2coco_e25", "dfine_l_obj365"]:     ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dfine_m_coco`

Occurrences: 2

Context: ... config.num_labels = 366     elif model_name in ["dfine_m_coco", "dfine_m_obj2coco", "dfine_m_obj365"]:         ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dfine_n_coco`

Occurrences: 3

Context: ... config.num_labels = 366     elif model_name in ["dfine_n_coco", "dfine_n_obj2coco_e25", "dfine_n_obj365"]:     ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dfine_s_coco`

Occurrences: 2

Context: ...,             ]         )     elif model_name == "dfine_s_coco":         expected_slice_logits = torch.tensor(  ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `dfine_x_coco`

Occurrences: 2

Context: ...config.decoder_layers = 6      if model_name in ["dfine_x_coco", "dfine_x_obj2coco", "dfine_x_obj365"]:         ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...oad_original_state_dict(repo_id, model_name):     directory_path = hf_hub_download(repo_id=repo_id, filename=f"{mo...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `downsample_convs`

Occurrences: 4

Context: ....\3",     # Downsample convolutions     r"encoder.downsample_convs.(\d+).0.cv(\d+).conv.weight": r"model.encoder.dow...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...g.layer_type = "basic"     config.backbone_config.embedding_size = 32     config.hidden_expansion = 1.0     config...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_bbox_head`

Occurrences: 2

Context: ...bias)": r"model.enc_score_head.\1",     r"decoder.enc_bbox_head.layers.(\d+).(weight|bias)": r"model.enc_bbox_hea...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_output`

Occurrences: 4

Context: ...coder.query_pos_head.layers.\1.\2",     r"decoder.enc_output.proj.(weight|bias)": r"model.enc_output.0.\1",   ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `enc_score_head`

Occurrences: 2

Context: ...t|bias)": r"model.enc_output.1.\1",     r"decoder.enc_score_head.(weight|bias)": r"model.enc_score_head.\1",     r...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encode_proj_layers`

Occurrences: 1

Context: ...      config.encoder_ffn_dim = 512         config.encode_proj_layers = [1]         config.d_model = 128         config...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 5

Context: ...offsets.(weight|bias)": r"model.decoder.layers.\1.encoder_attn.sampling_offsets.\2",     r"decoder.decoder.layer...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...).norm2.(weight|bias)": r"model.decoder.layers.\1.encoder_attn_layer_norm.\2",     r"decoder.decoder.layers.(\d+).norm3.(we...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 3

Context: ...   config.encoder_hidden_dim = 384         config.encoder_ffn_dim = 2048         config.decoder_n_points = [3, 6, 3...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 12

Context: ...er_in_channels = [512, 1024, 2048]         config.encoder_hidden_dim = 384         config.encoder_ffn_dim = 2048      ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_in_channels`

Occurrences: 5

Context: ...config.stem_channels = [3, 32, 64]         config.encoder_in_channels = [512, 1024, 2048]         config.encoder_hidden...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_input_proj`

Occurrences: 2

Context: ... r"encoder.input_proj.(\d+).conv.weight": r"model.encoder_input_proj.\1.0.weight",     r"encoder.input_proj.(\d+).norm...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...st: transformer encoder     for i in range(config.encoder_layers):         # read in weights + bias of input proje...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `expected_slice_boxes`

Occurrences: 14

Context: ...4143, -4.139952],             ]         )         expected_slice_boxes = torch.tensor(             [                 [0....

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `expected_slice_logits`

Occurrences: 14

Context: ...es)      if model_name == "dfine_x_coco":         expected_slice_logits = torch.tensor(             [                 [-4...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `feat_strides`

Occurrences: 1

Context: ...g.decoder_in_channels = [128, 128]         config.feat_strides = [16, 32]         config.depth_mult = 0.5       ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...eight|bias)": r"model.encoder.encoder.\1.layers.0.final_layer_norm.\2",     # Encoder projections and convolutions  ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `fpn_blocks`

Occurrences: 48

Context: ... structure     # Basic convolutions     r"encoder.fpn_blocks.(\d+).cv1.conv.weight": r"model.encoder.fpn_block...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `get_d_fine_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_d_fine_config(model_name: str) -> DFineConfig:     config = DFi...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_d_fine_config(model_name: str...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hidden_expansion`

Occurrences: 3

Context: ...ig.backbone_config.embedding_size = 32     config.hidden_expansion = 1.0     config.decoder_layers = 6      if model...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ... in id2label.items()}      config.backbone_config.hidden_sizes = [64, 128, 256, 512]     config.backbone_config....

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...     model.eval()      # load image processor     image_processor = RTDetrImageProcessor()      # prepare image    ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 13

Context: ...r.{i}.layers.0.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 13

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}encoder.encoder.{i}.la...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `input_proj`

Occurrences: 4

Context: ...ncoder projections and convolutions     r"encoder.input_proj.(\d+).conv.weight": r"model.encoder_input_proj.\1...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...)      device = torch.device("cuda" if torch.cuda.is_available() else "cpu")     model.to(device)     pixel_valu...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ...ations under the License.  import argparse import json import re from pathlib import Path from typing im...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.k_proj.weight"] = in_proj_weight[             encoder_hi...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `lateral_convs`

Occurrences: 4

Context: ..."model.encoder_input_proj.\1.1.\2",     r"encoder.lateral_convs.(\d+).conv.weight": r"model.encoder.lateral_convs...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ... = [64, 128, 256, 512]     config.backbone_config.layer_type = "basic"     config.backbone_config.embedding_si...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ... config.num_labels = 366      return config   def load_original_state_dict(repo_id, model_name):     directory_path = hf_hub...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...e HuggingFace model and load state dict     model.load_state_dict(state_dict)     model.eval()      # load image pr...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...DetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `lqe_layers`

Occurrences: 2

Context: ...1.fc2.\2",     # LQE layers     r"decoder.decoder.lqe_layers.(\d+).reg_conf.layers.(\d+).(weight|bias)": r"mod...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ..._dict = {}     model = torch.load(directory_path, map_location="cpu")["model"]     for key in model:         ori...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `model_name`

Occurrences: 38

Context: ...ging.get_logger(__name__)   def get_d_fine_config(model_name: str) -> DFineConfig:     config = DFineConfig() ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ... key in list(state_dict_keys.keys()):             new_key = re.sub(original_key, converted_key, key)       ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_d_fine_checkpoint(model_name, pytor...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...ey in state_dict.copy():         if key.endswith("num_batches_tracked"):             del state_dict[key]         # for ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_feature_levels`

Occurrences: 1

Context: ....use_learnable_affine_block = True         config.num_feature_levels = 2         config.encoder_ffn_dim = 512         ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...ineConfig:     config = DFineConfig()      config.num_labels = 80     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `num_points_scale`

Occurrences: 2

Context: ...2",     r"decoder.decoder.layers.(\d+).cross_attn.num_points_scale": r"model.decoder.layers.\1.encoder_attn.num_poin...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `original_key`

Occurrences: 2

Context: ...ne):     # Use the mapping to rename keys     for original_key, converted_key in ORIGINAL_TO_CONVERTED_KEY_MAPPI...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...       transforms.ToTensor(),         ]     )     original_pixel_values = transformations(img).unsqueeze(0)  # insert bat...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...po_id=repo_id, filename=f"{model_name}.pth")      original_state_dict = {}     model = torch.load(directory_path, map_l...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...ers = [3, 3, 3, 3]         config.backbone_config.out_indices = [3, 4]         config.backbone_config.use_learn...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...gs     r"encoder.encoder.(\d+).layers.0.self_attn.out_proj.(weight|bias)": r"model.encoder.encoder.\1.layers...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...2",     r"decoder.decoder.layers.(\d+).cross_attn.output_proj.(weight|bias)": r"model.decoder.layers.\1.encoder...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pan_blocks`

Occurrences: 48

Context: ... structure     # Basic convolutions     r"encoder.pan_blocks.(\d+).cv1.conv.weight": r"model.encoder.pan_block...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...odel will be pushed to.",     )     args = parser.parse_args()     convert_d_fine_checkpoint(args.model_name, ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ense.  import argparse import json import re from pathlib import Path from typing import Optional  import r...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...ge_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]      assert torch.allc...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pre_bbox_head`

Occurrences: 2

Context: ...ecoder.bbox_embed.\1.layers.\2.\3",     r"decoder.pre_bbox_head.layers.(\d+).(weight|bias)": r"model.decoder.pre_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...ce), atol=1e-3)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_slice_boxes.to(outputs.pred_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, repo_id):     """     Copy/paste/tweak model's w...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ..._grad() def convert_d_fine_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, repo_id):     """     Copy/paste/tw...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.q_proj.weight"] = in_proj_weight[             :encoder_h...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `query_pos_head`

Occurrences: 2

Context: ...odel.denoising_class_embed.weight",     r"decoder.query_pos_head.layers.(\d+).(weight|bias)": r"model.decoder.quer...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...t_keys.pop(key)      return state_dict_keys   def read_in_q_k_v(state_dict, config, model_name):     prefix = "" ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `reg_conf`

Occurrences: 2

Context: ...LQE layers     r"decoder.decoder.lqe_layers.(\d+).reg_conf.layers.(\d+).(weight|bias)": r"model.decoder.lqe_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `reg_scale`

Occurrences: 3

Context: ...r"decoder.up": r"model.decoder.up",     r"decoder.reg_scale": r"model.decoder.reg_scale",     # Backbone stem...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `repo_id`

Occurrences: 16

Context: ...g = DFineConfig()      config.num_labels = 80     repo_id = "huggingface/label-files"     filename = "objec...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...b import Path from typing import Optional  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nsion      encoding = image_processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `running_mean`

Occurrences: 39

Context: ...ization     r"backbone.stem.stem1.bn.(weight|bias|running_mean|running_var)": r"model.backbone.model.embedder.st...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `running_var`

Occurrences: 39

Context: ..."backbone.stem.stem1.bn.(weight|bias|running_mean|running_var)": r"model.backbone.model.embedder.stem1.normaliz...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `sampling_offsets`

Occurrences: 2

Context: ...2",     r"decoder.decoder.layers.(\d+).cross_attn.sampling_offsets.(weight|bias)": r"model.decoder.layers.\1.encoder...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `self_attn`

Occurrences: 26

Context: ...der mappings     r"encoder.encoder.(\d+).layers.0.self_attn.out_proj.(weight|bias)": r"model.encoder.encoder....

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...eight|bias)": r"model.encoder.encoder.\1.layers.0.self_attn_layer_norm.\2",     r"encoder.encoder.(\d+).layers.0.norm2.(...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_downsample`

Occurrences: 5

Context: ...cks = [1, 2, 5, 2]         config.backbone_config.stage_downsample = [False, True, True, True]         config.backbo...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_in_channels`

Occurrences: 5

Context: ..., 512, 1024, 2048]         config.backbone_config.stage_in_channels = [64, 128, 512, 1024]         config.backbone_co...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_kernel_size`

Occurrences: 5

Context: ...False, True, True]         config.backbone_config.stage_kernel_size = [3, 3, 5, 5]         config.backbone_config.sta...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_light_block`

Occurrences: 5

Context: ... True, True, True]         config.backbone_config.stage_light_block = [False, False, True, True]         config.backb...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_mid_channels`

Occurrences: 5

Context: ...4, 128, 512, 1024]         config.backbone_config.stage_mid_channels = [64, 128, 256, 512]         config.backbone_con...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_num_blocks`

Occurrences: 5

Context: ..., 512, 1024, 2048]         config.backbone_config.stage_num_blocks = [1, 2, 5, 2]         config.backbone_config.sta...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_numb_of_layers`

Occurrences: 5

Context: ...ize = [3, 3, 5, 5]         config.backbone_config.stage_numb_of_layers = [6, 6, 6, 6]         config.backbone_config.ste...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stage_out_channels`

Occurrences: 5

Context: ...64, 128, 256, 512]         config.backbone_config.stage_out_channels = [128, 512, 1024, 2048]         config.backbone_...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `state_dict`

Occurrences: 36

Context: ...)      return state_dict_keys   def read_in_q_k_v(state_dict, config, model_name):     prefix = ""     encoder...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 5

Context: ...yers.\1.\2", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     # Use the mapping to...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `stem_channels`

Occurrences: 5

Context: ...ers = [6, 6, 6, 6]         config.backbone_config.stem_channels = [3, 32, 64]         config.encoder_in_channels ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether to push the model to the hub or n...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `torch`

Occurrences: 34

Context: ...om typing import Optional  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms  from transformers import DFine...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt Image from torchvision import transforms  from transformers import DFineConfig, DFineForObjectDetection, RTDe...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...FineForObjectDetection, RTDetrImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `transforms`

Occurrences: 5

Context: ...oad from PIL import Image from torchvision import transforms  from transformers import DFineConfig, DFineForOb...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ..."):             del state_dict[key]         # for two_stage         if "bbox_embed" in key or ("class_embed" ...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port json import re from pathlib import Path from typing import Optional  import requests import torch fro...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `use_learnable_affine_block`

Occurrences: 3

Context: ...= [384, 768, 1536]         config.backbone_config.use_learnable_affine_block = True         config.depth_mult = 0.67         i...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...ct[f"model.encoder.encoder.{i}.layers.0.self_attn.v_proj.weight"] = in_proj_weight[             -encoder_h...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `valid_mask`

Occurrences: 3

Context: ...ING = {     # Decoder base mappings     r"decoder.valid_mask": r"model.decoder.valid_mask",     r"decoder.anch...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...2",     r"decoder.decoder.layers.(\d+).cross_attn.value_proj.(weight|bias)": r"model.decoder.layers.\1.encoder...

[View in documentation](convert_d_fine_original_pytorch_checkpoint_to_hf.py_docs.md)

