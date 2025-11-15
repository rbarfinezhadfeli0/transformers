# Keywords: convert_dpt_hybrid_to_pytorch.py

**File**: `src/transformers/models/dpt/convert_dpt_hybrid_to_pytorch.py`
**Keywords extracted**: 78

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `DPTConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DPTConfig, DPTForDepthEstimation, DPTForSemanticSegmentatio...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DPTConfig, DPTForDepthE...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... required=False,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...,                 mode="bicubic",                 align_corners=False,             )             .squeeze()      ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...y. URL: https://github.com/isl-org/DPT"""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `auxiliary_head`

Occurrences: 1

Context: ...in name:         name = name.replace("auxlayer", "auxiliary_head.head")     if "backbone" in name:         name = ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `backbone_out_indices`

Occurrences: 1

Context: ...   config.num_attention_heads = 16         config.backbone_out_indices = [5, 11, 17, 23]         config.neck_hidden_size...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ... "bn" in name:         name = name.replace("bn", "batch_norm")     if "head" in name:         name = name.repl...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 14

Context: ...logging.get_logger(__name__)   def get_dpt_config(checkpoint_url):     config = DPTConfig(embedding_type="hybrid")...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...(         "pretrained.model" in name         and "cls_token" not in name         and "pos_embed" not in name ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `dpt_large`

Occurrences: 1

Context: ...://github.com/intel-isl/DPT/releases/download/1_0/dpt_large-midas-2f21e586.pt",         type=str,         hel...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `embedding_type`

Occurrences: 1

Context: ...pt_config(checkpoint_url):     config = DPTConfig(embedding_type="hybrid")      if "large" in checkpoint_url:     ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model to {pytorch_du...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 5

Context: ...eck_hidden_sizes = [256, 512, 1024, 1024]         expected_shape = (1, 384, 384)      if "nyu" in checkpoint_url o...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `fusion_stage`

Occurrences: 1

Context: ...   name = name.replace(f"refinenet{layer_idx}", f"fusion_stage.layers.{abs(layer_idx - 4)}")     if "out_conv" i...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(checkpoint_url):     config = DPTConfig(embedding...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(checkpoint_url):  ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...     if "large" in checkpoint_url:         config.hidden_size = 1024         config.intermediate_size = 4096   ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ..._shape   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weight", "pretrained.mo...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ize = 480 if "ade" in checkpoint_url else 384     image_processor = DPTImageProcessor(size=size)      image = prepa...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...f"dpt.encoder.layer.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"dpt.encoder.layer.{i}.attn.qkv...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"dpt.encoder.layer.{i}.attn.qkv...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...         config.hidden_size = 1024         config.intermediate_size = 4096         config.num_hidden_layers = 24     ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...github.com/isl-org/DPT"""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...", "convs.3")     if "refinenet" in name:         layer_idx = int(name[len("neck.refinenet") : len("neck.refi...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...ot in name:         name = name.replace("norm2", "layernorm_after")     if "scratch.output_conv" in name:         n...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...ot in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name and "backbone" not in na...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._url else DPTForDepthEstimation(config)     model.load_state_dict(state_dict)     model.eval()      # Check outputs...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ... state_dict from URL     # state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     state_dic...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ... DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     state_dict = torch.load(checkpoint_url...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...point_url, pytorch_dump_folder_path, push_to_hub, model_name, show_prediction):     """     Copy/paste/tweak m...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 2

Context: ...bone_out_indices = [5, 11, 17, 23]         config.neck_hidden_sizes = [256, 512, 1024, 1024]         expected_shape =...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(checkpoint_url, pyto...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 24         config.num_attention_heads = 16         config.backbone_out_indices = [5, 11...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...   config.intermediate_size = 4096         config.num_hidden_layers = 24         config.num_attention_heads = 16     ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...idden_sizes = [256, 512, 768, 768]         config.num_labels = 150         config.patch_size = 16         expe...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ...usion_stage.layers.{abs(layer_idx - 4)}")     if "out_conv" in name:         name = name.replace("out_conv",...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `output_conv`

Occurrences: 2

Context: ...place("norm2", "layernorm_after")     if "scratch.output_conv" in name:         name = name.replace("scratch.ou...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...    action="store_true",     )      args = parser.parse_args()     convert_dpt_checkpoint(         args.checkp...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ...         and "pos_embed" not in name         and "patch_embed" not in name     ):         name = name.replace("...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...8]         config.num_labels = 150         config.patch_size = 16         expected_shape = (1, 384, 384)      ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: .../isl-org/DPT"""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...         and "cls_token" not in name         and "pos_embed" not in name         and "patch_embed" not in nam...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...n name:         name = name.replace("pos_embed", "position_embeddings")     if "attn.proj" in name:         name = name...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `predicted_depth`

Occurrences: 1

Context: ...if "ade" in checkpoint_url else model(**encoding).predicted_depth      if show_prediction:         prediction = (  ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub, model_name, show_prediction):     """     Copy/p...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...grad() def convert_dpt_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub, model_name, show_prediction):     "...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.nu...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...download(repo_id, filename, repo_type="dataset")).read_text())         id2label = {int(k): v for k, v in id2l...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `readout_projects`

Occurrences: 4

Context: ...postprocess1.0.project.0", "neck.reassemble_stage.readout_projects.0.0")     if "pretrained.act_postprocess2.0.proje...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `readout_type`

Occurrences: 1

Context: ...ch_norm_in_fusion_residual = False         config.readout_type = "project"      if "ade" in checkpoint_url:     ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `reassemble_factors`

Occurrences: 1

Context: ...:         config.hidden_size = 768         config.reassemble_factors = [1, 1, 1, 0.5]         config.neck_hidden_sizes...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `reassemble_stage`

Occurrences: 12

Context: ...e         config.hidden_size = 768         config.reassemble_stage = [1, 1, 1, 0.5]         config.num_labels = 150 ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...80, 480]      return config, expected_shape   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(name):     if (         "pretrained.model" in nam...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...bels = 150         config.patch_size = 16         repo_id = "huggingface/label-files"         filename = "a...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...son.loads(Path(hf_hub_download(repo_id, filename, repo_type="dataset")).read_text())         id2label = {int(...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...epare_img()     encoding = image_processor(image, return_tensors="pt")      # forward pass     outputs = model(**e...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...del to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `show_prediction`

Occurrences: 4

Context: ...ytorch_dump_folder_path, push_to_hub, model_name, show_prediction):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 20

Context: ... config, expected_shape   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weigh...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",     )     parser.add_argument(         "--model...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DPTConfig, DPTForDepthEstimation, DPTForSe...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...PTForSemanticSegmentation, DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `use_batch_norm_in_fusion_residual`

Occurrences: 2

Context: ...    expected_shape = (1, 384, 384)         config.use_batch_norm_in_fusion_residual = False         config.readout_type = "project"  ...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... = torch.load(checkpoint_url, map_location="cpu", weights_only=True)     # remove certain keys     remove_ignore...

[View in documentation](convert_dpt_hybrid_to_pytorch.py_docs.md)

