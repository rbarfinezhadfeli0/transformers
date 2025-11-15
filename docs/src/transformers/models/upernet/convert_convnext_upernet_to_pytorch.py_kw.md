# Keywords: convert_convnext_upernet_to_pytorch.py

**File**: `src/transformers/models/upernet/convert_convnext_upernet_to_pytorch.py`
**Keywords extracted**: 57

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `ConvNext`

Occurrences: 2

Context: ...s and # limitations under the License. """Convert ConvNext + UperNet checkpoints from mmsegmentation."""  im...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `ConvNextConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import ConvNextConfig, SegformerImageProcessor, UperNetConfig, UperNetF...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import ConvNextConfig, Segform...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `SegformerImageProcessor`

Occurrences: 2

Context: ...t Image  from transformers import ConvNextConfig, SegformerImageProcessor, UperNetConfig, UperNetForSemanticSegmentation   ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `UperNet`

Occurrences: 2

Context: ...itations under the License. """Convert ConvNext + UperNet checkpoints from mmsegmentation."""  import argpa...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `UperNetConfig`

Occurrences: 2

Context: ...s import ConvNextConfig, SegformerImageProcessor, UperNetConfig, UperNetForSemanticSegmentation   def get_upernet...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `UperNetForSemanticSegmentation`

Occurrences: 2

Context: ...xtConfig, SegformerImageProcessor, UperNetConfig, UperNetForSemanticSegmentation   def get_upernet_config(model_name):     auxilia...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="upernet...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...erNet checkpoints from mmsegmentation."""  import argparse import json  import requests import torch from hu...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `auxiliary_head`

Occurrences: 4

Context: ...s", "decode_head.classifier.bias"),             ("auxiliary_head.conv_seg.weight", "auxiliary_head.classifier.weig...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `auxiliary_in_channels`

Occurrences: 6

Context: ...ntation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     if "tiny" in model_name:         depths...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 5

Context: ...bel2id = {v: k for k, v in id2label.items()}      backbone_config = ConvNextConfig(         depths=depths, hidden_s...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...(config)     model.eval()      # replace "bn" => "batch_norm"     for key in state_dict.copy():         val = ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...k_ade20k_20220226_080344-95fc38c2.pth",     }     checkpoint_url = model_name_to_url[model_name]     state_dict = ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `conv_seg`

Occurrences: 4

Context: ..._keys.extend(         [             ("decode_head.conv_seg.weight", "decode_head.classifier.weight"),       ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `convert_upernet_checkpoint`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def convert_upernet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `decode_head`

Occurrences: 4

Context: ...d     rename_keys.extend(         [             ("decode_head.conv_seg.weight", "decode_head.classifier.weight"...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...    rename_keys.append((f"backbone.stages.{i}.{j}.depthwise_conv.weight", f"backbone.encoder.stages.{i}.layers.{j}...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `downsample_layers`

Occurrences: 8

Context: ... off     # stem     rename_keys.append(("backbone.downsample_layers.0.0.weight", "backbone.embeddings.patch_embedding...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `downsampling_layer`

Occurrences: 4

Context: ...yers.{i}.0.weight", f"backbone.encoder.stages.{i}.downsampling_layer.0.weight"))             rename_keys.append((f"bac...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...if model_name == "upernet-convnext-tiny":         expected_slice = torch.tensor(             [[-8.8110, -8.8110, -...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `get_upernet_config`

Occurrences: 2

Context: ...erNetConfig, UperNetForSemanticSegmentation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import C...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...model_name:         depths = [3, 3, 9, 3]         hidden_sizes = [96, 192, 384, 768]     if "small" in model_nam...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ...ys.append((f"backbone.norm{i}.weight", f"backbone.hidden_states_norms.stage{i+1}.weight"))         rename_keys.append((...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...se import json  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...s from mmsegmentation."""  import argparse import json  import requests import torch from huggingface_hu...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `layer_scale_parameter`

Occurrences: 1

Context: ....gamma", f"backbone.encoder.stages.{i}.layers.{j}.layer_scale_parameter"))             rename_keys.append((f"backbone.sta...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...     rename_key(state_dict, src, dest)      model.load_state_dict(state_dict)      # verify on image     url = "htt...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ame_to_url[model_name]     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["state_dict"]      config = get_upernet_co...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 20

Context: ...tForSemanticSegmentation   def get_upernet_config(model_name):     auxiliary_in_channels = 384     if "tiny" i...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `model_name_to_url`

Occurrences: 2

Context: ...name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         "upernet-convnext-tiny": "https://dow...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...return_tensors="pt").pixel_values      with torch.no_grad():         outputs = model(pixel_values)      if ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ..._channels = 1024      # set label information     num_labels = 150     repo_id = "huggingface/label-files"    ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...        depths=depths, hidden_sizes=hidden_sizes, out_features=["stage1", "stage2", "stage3", "stage4"]     )   ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_upernet_checkpoint(args.model_name,...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...wnsample_layers.0.0.weight", "backbone.embeddings.patch_embeddings.weight"))     rename_keys.append(("backbone.downs...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...")      processor = SegformerImageProcessor()     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         "upernet-conv...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ... val   def convert_upernet_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     model_name_to_url = {         ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...    )     # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 24

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... # set label information     num_labels = 150     repo_id = "huggingface/label-files"     filename = "ade20...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...entation."""  import argparse import json  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...geProcessor()     pixel_values = processor(image, return_tensors="pt").pixel_values      with torch.no_grad():    ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...heckpoint_url = model_name_to_url[model_name]     state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `torch`

Occurrences: 9

Context: ...port argparse import json  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import ConvNextConfig, SegformerImageProcessor, U...

[View in documentation](convert_convnext_upernet_to_pytorch.py_docs.md)

