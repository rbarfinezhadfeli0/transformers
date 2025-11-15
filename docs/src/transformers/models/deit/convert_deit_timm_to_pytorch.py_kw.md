# Keywords: convert_deit_timm_to_pytorch.py

**File**: `src/transformers/models/deit/convert_deit_timm_to_pytorch.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `DeiTConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DeiTConfig, DeiTForImageClassificationWithTeacher, DeiTImage...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DeiTConfig, DeiTForImag...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...  base_model = False     # dataset (fine-tuned on ImageNet 2012), patch_size and image_size     config.num_l...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import timm import torch from hu...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--deit_name",         default="vit_deit...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...led checkpoints from the timm library."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 7

Context: ...name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(c...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `cls_classifier`

Occurrences: 2

Context: ...ayernorm.bias"),                 ("head.weight", "cls_classifier.weight"),                 ("head.bias", "cls_clas...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("cls_token", "deit.embeddings.cls_token"),             ("dis...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `convert_deit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_deit_checkpoint(deit_name, pytorch_dump_folder_path):     """    ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...ad original model from timm     timm_model = timm.create_model(deit_name, pretrained=True)     timm_model.eval()...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []  ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...  image_processor = DeiTImageProcessor(size=size, crop_size=config.image_size)     encoding = image_processor...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `deit_name`

Occurrences: 11

Context: ...im   @torch.no_grad() def convert_deit_checkpoint(deit_name, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `dist_token`

Occurrences: 1

Context: ...ken", "deit.embeddings.cls_token"),             ("dist_token", "deit.embeddings.distillation_token"),         ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `distillation_classifier`

Occurrences: 2

Context: ...ier.bias"),                 ("head_dist.weight", "distillation_classifier.weight"),                 ("head_dist.bias", "dis...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `distillation_token`

Occurrences: 1

Context: ...en"),             ("dist_token", "deit.embeddings.distillation_token"),             ("patch_embed.proj.weight", "deit....

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-3)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {deit_name} to {py...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `head_dist`

Occurrences: 2

Context: ....bias", "cls_classifier.bias"),                 ("head_dist.weight", "distillation_classifier.weight"),      ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort timm import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...th  import requests import timm import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...c6cad5740714b2216d55aeae052e/datasets.py#L103     image_processor = DeiTImageProcessor(size=size, crop_size=config....

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...set (fine-tuned on ImageNet 2012), patch_size and image_size     config.num_labels = 1000     repo_id = "huggi...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...:         config.hidden_size = 192         config.intermediate_size = 768         config.num_hidden_layers = 12      ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...from the timm library."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...locks.{i}.norm2.weight", f"deit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...locks.{i}.norm1.weight", f"deit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...lassificationWithTeacher(config).eval()     model.load_state_dict(state_dict)      # Check outputs on an image, pre...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...DeiTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_deit_checkpoint(deit_name, pytorch_...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...     config.num_hidden_layers = 12         config.num_attention_heads = 3     elif deit_name[9:].startswith("small"):  ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...):     rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...geNet 2012), patch_size and image_size     config.num_labels = 1000     repo_id = "huggingface/label-files"   ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_deit_checkpoint(args.deit_name, arg...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...it.embeddings.distillation_token"),             ("patch_embed.proj.weight", "deit.embeddings.patch_embeddings.p...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...     ("patch_embed.proj.weight", "deit.embeddings.patch_embeddings.projection.weight"),             ("patch_embed.pr...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...alse     # dataset (fine-tuned on ImageNet 2012), patch_size and image_size     config.num_labels = 1000     r...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...imm library."""  import argparse import json from pathlib import Path  import requests import timm import t...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...or(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]     outputs = model(pi...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...patch_embeddings.projection.bias"),             ("pos_embed", "deit.embeddings.position_embeddings"),        ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ias"),             ("pos_embed", "deit.embeddings.position_embeddings"),         ]     )      if base_model:         # ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `pre_logits`

Occurrences: 2

Context: ..."norm.bias", "layernorm.bias"),                 ("pre_logits.fc.weight", "pooler.dense.weight"),              ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_deit_checkpoint(deit_name, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 19

Context: ...create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...e and image_size     config.num_labels = 1000     repo_id = "huggingface/label-files"     filename = "image...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import timm import torch from huggingface_hub imp...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...t_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 15

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i in range(co...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `timm`

Occurrences: 6

Context: ...e. """Convert DeiT distilled checkpoints from the timm library."""  import argparse import json from pat...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `timm_logits`

Occurrences: 3

Context: ...l_values"]     outputs = model(pixel_values)      timm_logits = timm_model(pixel_values)     assert timm_logits...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `timm_model`

Occurrences: 4

Context: ...ads = 16      # load original model from timm     timm_model = timm.create_model(deit_name, pretrained=True)  ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...b import Path  import requests import timm import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DeiTConfig, DeiTForImageClassificationWith...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...lassificationWithTeacher, DeiTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_deit_timm_to_pytorch.py_docs.md)

