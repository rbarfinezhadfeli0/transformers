# Keywords: convert_swin_upernet_to_pytorch.py

**File**: `src/transformers/models/upernet/convert_swin_upernet_to_pytorch.py`
**Keywords extracted**: 72

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import SegformerImageProcessor...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `SegformerImageProcessor`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import SegformerImageProcessor, SwinConfig, UperNetConfig, UperNetForSemanticSeg...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...from transformers import SegformerImageProcessor, SwinConfig, UperNetConfig, UperNetForSemanticSegmentation   ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `UperNet`

Occurrences: 2

Context: ... under the License. """Convert Swin Transformer + UperNet checkpoints from mmsegmentation.  URL: https://gi...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `UperNetConfig`

Occurrences: 2

Context: ...rmers import SegformerImageProcessor, SwinConfig, UperNetConfig, UperNetForSemanticSegmentation   def get_upernet...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `UperNetForSemanticSegmentation`

Occurrences: 2

Context: ...gformerImageProcessor, SwinConfig, UperNetConfig, UperNetForSemanticSegmentation   def get_upernet_config(model_name):     auxilia...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="upernet...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...segmentation/tree/master/configs/swin """  import argparse import json  import requests import torch from hu...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `auxiliary_head`

Occurrences: 4

Context: ...s", "decode_head.classifier.bias"),             ("auxiliary_head.conv_seg.weight", "auxiliary_head.classifier.weig...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `auxiliary_in_channels`

Occurrences: 5

Context: ...ntation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     window_size = 7     if "tiny" in model_...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 11

Context: ...bel2id = {v: k for k, v in id2label.items()}      backbone_config = SwinConfig(         embed_dim=embed_dim,       ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...(config)     model.eval()      # replace "bn" => "batch_norm"     for key in state_dict.copy():         val = ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...k_ade20k_20220318_091743-9ba68901.pth",     }     checkpoint_url = model_name_to_url[model_name]     state_dict = ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `ckpt_convert`

Occurrences: 1

Context: ...4287a8be2b99cbf87a6dcf12e57753/mmdet/models/utils/ckpt_convert.py#L96. def reverse_correct_unfold_norm_order(x):...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `conv_seg`

Occurrences: 4

Context: ..._keys.extend(         [             ("decode_head.conv_seg.weight", "decode_head.classifier.weight"),       ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `convert_upernet_checkpoint`

Occurrences: 2

Context: ...pose(0, 1).reshape(in_channel)     return x   def convert_upernet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `correct_unfold_norm_order`

Occurrences: 1

Context: ...hape(out_channel, in_channel)      return x   def correct_unfold_norm_order(x):     in_channel = x.shape[0]     x = x.reshape...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `correct_unfold_reduction_order`

Occurrences: 1

Context: ... in_proj_bias[-dim :]             # fmt: on   def correct_unfold_reduction_order(x):     out_channel, in_channel = x.shape     x =...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `decode_head`

Occurrences: 4

Context: ...d     rename_keys.extend(         [             ("decode_head.conv_seg.weight", "decode_head.classifier.weight"...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ...dow_size = 7     if "tiny" in model_name:         embed_dim = 96         depths = (2, 2, 6, 2)         num_he...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 5

Context: ...    if model_name == "upernet-swin-tiny":         expected_slice = torch.tensor(             [[-7.5958, -7.5958, -...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `file_name`

Occurrences: 1

Context: ...dict_from_url(checkpoint_url, map_location="cpu", file_name=model_name)[         "state_dict"     ]      for ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `get_upernet_config`

Occurrences: 2

Context: ...erNetConfig, UperNetForSemanticSegmentation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import S...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ...ys.append((f"backbone.norm{i}.weight", f"backbone.hidden_states_norms.stage{i+1}.weight"))         rename_keys.append((...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...se import json  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `in_channel`

Occurrences: 12

Context: ...rrect_unfold_reduction_order(x):     out_channel, in_channel = x.shape     x = x.reshape(out_channel, 4, in_ch...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...i}.blocks.{j}.attn.w_msa.qkv.weight")             in_proj_bias = state_dict.pop(f"backbone.stages.{i}.blocks.{j}...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...tion, this is a single matrix + bias)             in_proj_weight = state_dict.pop(f"backbone.stages.{i}.blocks.{j}...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...e/master/configs/swin """  import argparse import json  import requests import torch from huggingface_hu...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...weight", f"backbone.encoder.layers.{i}.blocks.{j}.layernorm_after.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...weight", f"backbone.encoder.layers.{i}.blocks.{j}.layernorm_before.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...verse_correct_unfold_norm_order(value)      model.load_state_dict(state_dict)      # verify on image     url = "htt...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ame_to_url[model_name]     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", file_name=mod...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", file_name=model_name)[         "state_dict...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...tForSemanticSegmentation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     window_size...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `model_name_to_url`

Occurrences: 2

Context: ...name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         "upernet-swin-tiny": "https://downloa...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...return_tensors="pt").pixel_values      with torch.no_grad():         outputs = model(pixel_values)         ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...f read_in_q_k_v(state_dict, backbone_config):     num_features = [int(backbone_config.embed_dim * 2**i) for i in...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...ed_dim = 96         depths = (2, 2, 6, 2)         num_heads = (3, 6, 12, 24)     elif "small" in model_name: ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...n_channels = 768      # set label information     num_labels = 150     repo_id = "huggingface/label-files"    ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `out_channel`

Occurrences: 6

Context: ...: on   def correct_unfold_reduction_order(x):     out_channel, in_channel = x.shape     x = x.reshape(out_chann...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...m_heads,         window_size=window_size,         out_features=["stage1", "stage2", "stage3", "stage4"],     )  ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_upernet_checkpoint(args.model_name,...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ... off     # stem     rename_keys.append(("backbone.patch_embed.projection.weight", "backbone.embeddings.patch_em...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...ch_embed.projection.weight", "backbone.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("bac...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...")      processor = SegformerImageProcessor()     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         "upernet-swin...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...rn x   def convert_upernet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, backbone_config):     num_features = ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...pend((f"backbone.stages.{i}.blocks.{j}.attn.w_msa.relative_position_bias_table", f"backbone.encoder.layers.{i}.blocks.{j}.attent...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...pend((f"backbone.stages.{i}.blocks.{j}.attn.w_msa.relative_position_index", f"backbone.encoder.layers.{i}.blocks.{j}.attent...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...    )     # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 26

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... # set label information     num_labels = 150     repo_id = "huggingface/label-files"     filename = "ade20...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...igs/swin """  import argparse import json  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...geProcessor()     pixel_values = processor(image, return_tensors="pt").pixel_values      with torch.no_grad():    ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `reverse_correct_unfold_norm_order`

Occurrences: 2

Context: ...57753/mmdet/models/utils/ckpt_convert.py#L96. def reverse_correct_unfold_norm_order(x):     in_channel = x.shape[0]     x = x.reshape...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `reverse_correct_unfold_reduction_order`

Occurrences: 2

Context: ...shape(out_channel, in_channel)     return x   def reverse_correct_unfold_reduction_order(x):     out_channel, in_channel = x.shape     x =...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 21

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, backbone_config):     num_features = [int(backbo...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ...port argparse import json  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import SegformerImageProcessor, SwinConfig, UperN...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `w_msa`

Occurrences: 6

Context: ...eys.append((f"backbone.stages.{i}.blocks.{j}.attn.w_msa.relative_position_bias_table", f"backbone.encoder...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 5

Context: ...(model_name):     auxiliary_in_channels = 384     window_size = 7     if "tiny" in model_name:         embed_di...

[View in documentation](convert_swin_upernet_to_pytorch.py_docs.md)

