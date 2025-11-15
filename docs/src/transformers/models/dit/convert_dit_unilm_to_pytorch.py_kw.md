# Keywords: convert_dit_unilm_to_pytorch.py

**File**: `src/transformers/models/dit/convert_dit_unilm_to_pytorch.py`
**Keywords extracted**: 77

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `BeitConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import BeitConfig, BeitForImageClassification, BeitForMaskedImageMo...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `BeitForImageClassification`

Occurrences: 2

Context: ...mport Image  from transformers import BeitConfig, BeitForImageClassification, BeitForMaskedImageModeling, BeitImageProcessor f...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `BeitForMaskedImageModeling`

Occurrences: 2

Context: ...rs import BeitConfig, BeitForImageClassification, BeitForMaskedImageModeling, BeitImageProcessor from transformers.image_utils...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `BeitImageProcessor`

Occurrences: 2

Context: ...rImageClassification, BeitForMaskedImageModeling, BeitImageProcessor from transformers.image_utils import PILImageResa...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import BeitConfig, BeitForImag...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...ageProcessor from transformers.image_utils import PILImageResampling from transformers.utils import logging   logging....

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 5

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...      type=str,         help="URL to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...checkpoints from the unilm repository."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 11

Context: ... im   @torch.no_grad() def convert_dit_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub=False):   ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ame_keys.extend(         [             (f"{prefix}cls_token", "beit.embeddings.cls_token"),             (f"{p...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...),             organization="nielsr",             commit_message="Add image processor",             use_temp_dir=T...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `convert_dit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_dit_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, has_lm_head=False, is_semantic=False):   ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...image_size, resample=PILImageResampling.BILINEAR, do_center_crop=False     )     image = prepare_img()      encodi...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...pected"      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ... logits = outputs.logits      # verify logits     expected_shape = [1, 16] if "rvlcdip" in checkpoint_url else [1,...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `fc_norm`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("fc_norm.weight", "beit.pooler.layernorm.weight"),        ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...da because otherwise they are renamed when using .from_pretrained         gamma_1 = state_dict.pop(f"{prefix}blocks...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `has_lm_head`

Occurrences: 11

Context: ...name on the right) def create_rename_keys(config, has_lm_head=False, is_semantic=False):     prefix = "backbone...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import B...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"beit.encoder.la...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...(state_dict)      # Check outputs on an image     image_processor = BeitImageProcessor(         size=config.image_s...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ocessor = BeitImageProcessor(         size=config.image_size, resample=PILImageResampling.BILINEAR, do_center_...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ageModeling, BeitImageProcessor from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...lse ""         # queries, keys and values         in_proj_weight = state_dict.pop(f"{prefix}blocks.{i}.attn.qkv.we...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...         config.hidden_size = 1024         config.intermediate_size = 4096         config.num_hidden_layers = 24     ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `is_semantic`

Occurrences: 4

Context: ...def create_rename_keys(config, has_lm_head=False, is_semantic=False):     prefix = "backbone." if is_semantic e...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ... the unilm repository."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...locks.{i}.norm2.weight", f"beit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"{prefix}b...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...locks.{i}.norm1.weight", f"beit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"{prefix}b...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...Classification(config)     model.eval()     model.load_state_dict(state_dict)      # Check outputs on an image     ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...e and rename some keys     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]      rename_keys = create_rename_...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("mask_token", "beit.embeddings.mask_token"),                 ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 4

Context: ... push_to_hub:         if has_lm_head:             model_name = "dit-base" if "base" in checkpoint_url else "di...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_dit_checkpoint(checkpoint_url, pyto...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 24         config.num_attention_heads = 16      # labels     if "rvlcdip" in checkpoint...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."      rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...   if "rvlcdip" in checkpoint_url:         config.num_labels = 16         repo_id = "huggingface/label-files" ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...     action="store_true",     )     args = parser.parse_args()     convert_dit_checkpoint(args.checkpoint_url,...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...it.embeddings.cls_token"),             (f"{prefix}patch_embed.proj.weight", "beit.embeddings.patch_embeddings.p...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...prefix}patch_embed.proj.weight", "beit.embeddings.patch_embeddings.projection.weight"),             (f"{prefix}patch...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... repository."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ..._processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]      outputs = model(p...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...eddings.projection.bias"),             (f"{prefix}pos_embed", "beit.embeddings.position_embeddings"),        ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...          (f"{prefix}pos_embed", "beit.embeddings.position_embeddings"),         ]     )      if has_lm_head:         #...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 10

Context: ...grad() def convert_dit_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...op(f"{prefix}blocks.{i}.attn.qkv.weight")         q_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.q_bias...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semanti...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...beit.encoder.layer.{i}.lambda_2"] = gamma_2   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 17

Context: ... prefix = "backbone." if is_semantic else ""      rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...point_url:         config.num_labels = 16         repo_id = "huggingface/label-files"         filename = "r...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...         image_processor.push_to_hub(             repo_path_or_name=Path(pytorch_dump_folder_path, model_name),      ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...g()      encoding = image_processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semantic=False):  ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",     )     args = parser.parse_args()     conver...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mport hf_hub_download from PIL import Image  from transformers import BeitConfig, BeitForImageClassification, Be...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...itForMaskedImageModeling, BeitImageProcessor from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 1

Context: ...ip" not in checkpoint_url     config = BeitConfig(use_absolute_position_embeddings=True, use_mask_token=has_lm_head)      # size of ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...BeitConfig(use_absolute_position_embeddings=True, use_mask_token=has_lm_head)      # size of the architecture     ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...commit_message="Add image processor",             use_temp_dir=True,         )         model.push_to_hub(       ...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ...ct.pop(f"{prefix}blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.v_bias...

[View in documentation](convert_dit_unilm_to_pytorch.py_docs.md)

