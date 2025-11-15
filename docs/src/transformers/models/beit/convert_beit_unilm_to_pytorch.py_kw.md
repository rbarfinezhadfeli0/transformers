# Keywords: convert_beit_unilm_to_pytorch.py

**File**: `src/transformers/models/beit/convert_beit_unilm_to_pytorch.py`
**Keywords extracted**: 89

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `BeitConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     BeitConfig,     BeitForImageClassification,     BeitForMaske...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `BeitForImageClassification`

Occurrences: 2

Context: ...e  from transformers import (     BeitConfig,     BeitForImageClassification,     BeitForMaskedImageModeling,     BeitForSeman...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `BeitForMaskedImageModeling`

Occurrences: 2

Context: ...  BeitConfig,     BeitForImageClassification,     BeitForMaskedImageModeling,     BeitForSemanticSegmentation,     BeitImagePr...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `BeitForSemanticSegmentation`

Occurrences: 2

Context: ...assification,     BeitForMaskedImageModeling,     BeitForSemanticSegmentation,     BeitImageProcessor, ) from transformers.imag...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `BeitImageProcessor`

Occurrences: 3

Context: ...ageModeling,     BeitForSemanticSegmentation,     BeitImageProcessor, ) from transformers.image_utils import PILImageR...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     BeitConfig,     B...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `ImageNet`

Occurrences: 2

Context: ...== "ft22k":         # intermediate fine-tuning on ImageNet-22k         config.use_relative_position_bias = T...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...Processor, ) from transformers.image_utils import PILImageResampling from transformers.utils import logging   logging....

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from datasets impor...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...      type=str,         help="URL to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...       is_semantic = True     else:         raise ValueError("Checkpoint not supported, URL should either end ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...checkpoints from the unilm repository."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `auxiliary_head`

Occurrences: 4

Context: ..."decode_head.classifier.bias"),                 ("auxiliary_head.conv_seg.weight", "auxiliary_head.classifier.weig...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `big_transfer`

Occurrences: 1

Context: ...s mentioned in https://github.com/google-research/big_transfer/issues/18         del id2label[9205]         del ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `check_hash`

Occurrences: 1

Context: ...dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)     state_dict = state_dict["model"] if "ad...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 29

Context: ...im   @torch.no_grad() def convert_beit_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ame_keys.extend(         [             (f"{prefix}cls_token", "beit.embeddings.cls_token"),             (f"{p...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `conv_seg`

Occurrences: 4

Context: ...tend(             [                 ("decode_head.conv_seg.weight", "decode_head.classifier.weight"),       ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `convert_beit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_beit_checkpoint(checkpoint_url, pytorch_dump_folder_path):     ""...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, has_lm_head=False, is_semantic=False):   ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ib import Path  import requests import torch from datasets import load_dataset from huggingface_hub import h...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `decode_head`

Occurrences: 4

Context: ...name_keys.extend(             [                 ("decode_head.conv_seg.weight", "decode_head.classifier.weight"...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...ssor = BeitImageProcessor(size=config.image_size, do_center_crop=False)         ds = load_dataset("hf-internal-tes...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ected")      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `expected_class_idx`

Occurrences: 10

Context: ... = torch.tensor([2.2288, 2.4671, 0.7395])         expected_class_idx = 2397     elif checkpoint_url[:-4].endswith("bei...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 13

Context: ...  expected_shape = torch.Size([1, 21841])         expected_logits = torch.tensor([2.2288, 2.4671, 0.7395])         ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 9

Context: ... logits = outputs.logits      # verify logits     expected_shape = torch.Size([1, 1000])     if checkpoint_url[:-4...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `fc_norm`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("fc_norm.weight", "beit.pooler.layernorm.weight"),        ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...da because otherwise they are renamed when using .from_pretrained         gamma_1 = state_dict.pop(f"{prefix}blocks...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `has_lm_head`

Occurrences: 11

Context: ...name on the right) def create_rename_keys(config, has_lm_head=False, is_semantic=False):     prefix = "backbone...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...s import load_dataset from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"beit.encoder.la...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...port torch from datasets import load_dataset from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...k outputs on an image     if is_semantic:         image_processor = BeitImageProcessor(size=config.image_size, do_c...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...   if "384" in checkpoint_url:             config.image_size = 384         if "512" in checkpoint_url:        ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...tion,     BeitImageProcessor, ) from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...lse ""         # queries, keys and values         in_proj_weight = state_dict.pop(f"{prefix}blocks.{i}.attn.qkv.we...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `index`

Occurrences: 4

Context: ...gamma_2          # relative_position bias table + index         if not has_lm_head:             # each la...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...         config.hidden_size = 1024         config.intermediate_size = 4096         config.num_hidden_layers = 24     ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `is_semantic`

Occurrences: 14

Context: ...def create_rename_keys(config, has_lm_head=False, is_semantic=False):     prefix = "backbone." if is_semantic e...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `json`

Occurrences: 7

Context: ... the unilm repository."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...locks.{i}.norm2.weight", f"beit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"{prefix}b...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...locks.{i}.norm1.weight", f"beit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"{prefix}b...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...import requests import torch from datasets import load_dataset from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...Classification(config)     model.eval()     model.load_state_dict(state_dict)      # Check outputs on an image     ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...e and rename some keys     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=Tr...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", check_hash=True)     state_dict = state_di...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("mask_token", "beit.embeddings.mask_token"),                 ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_beit_checkpoint(checkpoint_url, pyt...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 24         config.num_attention_heads = 16         if "ade20k" in checkpoint_url:      ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."      rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ....use_relative_position_bias = True         config.num_labels = 21841         filename = "imagenet-22k-id2label...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...       config.image_size = 640             config.out_indices = [7, 11, 15, 23]     else:         raise ValueEr...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()     convert_beit_checkpoint(args.checkpoint_url...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...it.embeddings.cls_token"),             (f"{prefix}patch_embed.proj.weight", "beit.embeddings.patch_embeddings.p...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...prefix}patch_embed.proj.weight", "beit.embeddings.patch_embeddings.projection.weight"),             (f"{prefix}patch...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... repository."""  import argparse import json from pathlib import Path  import requests import torch from da...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ..._processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]      outputs = model(p...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...rad() def convert_beit_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...op(f"{prefix}blocks.{i}.attn.qkv.weight")         q_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.q_bias...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semanti...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `rel_pos_bias`

Occurrences: 2

Context: ...k_token"),                 (                     "rel_pos_bias.relative_position_bias_table",                   ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `relative_position`

Occurrences: 1

Context: ...encoder.layer.{i}.lambda_2"] = gamma_2          # relative_position bias table + index         if not has_lm_head:   ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `relative_position_bias`

Occurrences: 4

Context: ...on_bias_table",                     "beit.encoder.relative_position_bias.relative_position_bias_table",                 ),...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 4

Context: ...              (                     "rel_pos_bias.relative_position_bias_table",                     "beit.encoder.relative_posi...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...              (                     "rel_pos_bias.relative_position_index",                     "beit.encoder.relative_posi...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ative_position_index"             ] = index   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 18

Context: ... prefix = "backbone." if is_semantic else ""      rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...  has_lm_head = False     is_semantic = False     repo_id = "huggingface/label-files"     # set config para...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from datasets import load_dataset fr...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...g()      encoding = image_processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 29

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semantic=False):  ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 21

Context: ... from pathlib import Path  import requests import torch from datasets import load_dataset from huggingfac...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     BeitConfig,     BeitForImageClassifi...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...anticSegmentation,     BeitImageProcessor, ) from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...ared_relative_position_bias = True         config.use_mask_token = True         has_lm_head = True     elif checkp...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `use_relative_position_bias`

Occurrences: 3

Context: ...ediate fine-tuning on ImageNet-22k         config.use_relative_position_bias = True         config.num_labels = 21841         ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `use_shared_relative_position_bias`

Occurrences: 1

Context: ...":         # masked image modeling         config.use_shared_relative_position_bias = True         config.use_mask_token = True      ...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ...ct.pop(f"{prefix}blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.v_bias...

[View in documentation](convert_beit_unilm_to_pytorch.py_docs.md)

