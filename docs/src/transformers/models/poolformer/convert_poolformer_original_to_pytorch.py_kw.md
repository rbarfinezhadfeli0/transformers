# Keywords: convert_poolformer_original_to_pytorch.py

**File**: `src/transformers/models/poolformer/convert_poolformer_original_to_pytorch.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import PoolFormerConfig, PoolF...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port argparse import json from collections import OrderedDict from pathlib import Path  import requests import ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...ollections import OrderedDict from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `PoolFormer`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert PoolFormer checkpoints from the original repository. URL: ht...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `PoolFormerConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import PoolFormerConfig, PoolFormerForImageClassification, PoolFormerImag...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `PoolFormerForImageClassification`

Occurrences: 2

Context: ...Image  from transformers import PoolFormerConfig, PoolFormerForImageClassification, PoolFormerImageProcessor from transformers.utils...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `PoolFormerImageProcessor`

Occurrences: 3

Context: ...olFormerConfig, PoolFormerForImageClassification, PoolFormerImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...odel and image processor     logger.info(f"Saving PyTorch model and image processor to {pytorch_dump_folder...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...6         crop_pct = 0.95     else:         raise ValueError(f"Size {size} not supported")      # load image p...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name",         default="poolfor...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `after_norm`

Occurrences: 1

Context: ..._key_with_offset(key, patch_emb_offset, "norm2", "after_norm")         if "layer_scale_1" in key:             ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... https://github.com/sail-sg/poolformer"""  import argparse import json from collections import OrderedDict f...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `before_norm`

Occurrences: 1

Context: ..._key_with_offset(key, patch_emb_offset, "norm1", "before_norm")         if "norm2" in key:             key = re...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...d() def convert_poolformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...g/poolformer"""  import argparse import json from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `convert_poolformer_checkpoint`

Occurrences: 2

Context: ...ue).raw)      return image   @torch.no_grad() def convert_poolformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `crop_pct`

Occurrences: 9

Context: ... 320, 512]         config.mlp_ratio = 4.0         crop_pct = 0.9     elif size == "s24":         config.dept...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...th}...")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...00     filename = "imagenet-1k-id2label.json"     expected_shape = (1, 1000)      # set config attributes     id2l...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 6

Context: ...or different models     if size == "s12":         expected_slice = torch.tensor([-0.3045, -0.6758, -0.4869])     e...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def replace_key_with_offset(key, offs...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import P...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...      config.depths = [2, 2, 6, 2]         config.hidden_sizes = [64, 128, 320, 512]         config.mlp_ratio = ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...} not supported")      # load image processor     image_processor = PoolFormerImageProcessor(crop_pct=crop_pct)    ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...com/sail-sg/poolformer"""  import argparse import json from collections import OrderedDict from pathlib ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `key_list`

Occurrences: 5

Context: ..."""     to_find = original_name.split(".")[0]     key_list = key.split(".")     orig_block_num = int(key_lis...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ... = int(key_list[key_list.index(to_find) - 2])     layer_num = int(key_list[key_list.index(to_find) - 1])     ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `layer_scale_init_value`

Occurrences: 3

Context: ...12]         config.mlp_ratio = 4.0         config.layer_scale_init_value = 1e-6         crop_pct = 0.9     elif size == "m...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...oolFormerForImageClassification(config)     model.load_state_dict(state_dict)     model.eval()      # Define image ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rmerImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     state_dict = torch.load(checkpoint_path, map_location=torch.device("cpu"), weights_only=True)      # re...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `mlp_ratio`

Occurrences: 5

Context: ...hidden_sizes = [64, 128, 320, 512]         config.mlp_ratio = 4.0         crop_pct = 0.9     elif size == "s2...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...torch.no_grad() def convert_poolformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `new_block_num`

Occurrences: 2

Context: ... = int(key_list[key_list.index(to_find) - 1])     new_block_num = orig_block_num - offset      key = key.replace(...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `new_name`

Occurrences: 2

Context: ...place_key_with_offset(key, offset, original_name, new_name):     """     Replaces the key by subtracting the...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...    return key   def rename_keys(state_dict):     new_state_dict = OrderedDict()     total_embed_found, patch_emb_...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...url, stream=True).raw)      return image   @torch.no_grad() def convert_poolformer_checkpoint(model_name, c...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...abel-files"     size = model_name[-3:]     config.num_labels = 1000     filename = "imagenet-1k-id2label.json"...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `orig_block_num`

Occurrences: 3

Context: ...e.split(".")[0]     key_list = key.split(".")     orig_block_num = int(key_list[key_list.index(to_find) - 2])     ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `original_name`

Occurrences: 3

Context: ...ame__)   def replace_key_with_offset(key, offset, original_name, new_name):     """     Replaces the key by subtr...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to output PyTorch model."     )     args = parser.parse_args()     convert_poolformer_checkpoint(args.model_na...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `patch_emb_offset`

Occurrences: 8

Context: ...state_dict = OrderedDict()     total_embed_found, patch_emb_offset = 0, 0     for key, value in state_dict.items(): ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...g layers             if key.endswith("bias") and "patch_embed" not in key:                 patch_emb_offset += ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...oj")]             key = key.replace(to_replace, f"patch_embeddings.{total_embed_found}.")             key = key.repl...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort json from collections import OrderedDict from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...    # Prepare image     image = prepare_img()     pixel_values = image_processor(images=image, return_tensors="p...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ... # We will verify our results on a COCO image def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...oolformer_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...um}.{layer_num}.{new_name}")     return key   def rename_keys(state_dict):     new_state_dict = OrderedDict()  ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `replace_key_with_offset`

Occurrences: 7

Context: ...nfo() logger = logging.get_logger(__name__)   def replace_key_with_offset(key, offset, original_name, new_name):     """   ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...g()      # set attributes based on model_name     repo_id = "huggingface/label-files"     size = model_name...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port OrderedDict from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...     pixel_values = image_processor(images=image, return_tensors="pt").pixel_values      logger.info(f"Converting ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def rep...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...um}.{new_name}")     return key   def rename_keys(state_dict):     new_state_dict = OrderedDict()     total_em...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `to_find`

Occurrences: 3

Context: ...offset from the original layer number     """     to_find = original_name.split(".")[0]     key_list = key....

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `to_replace`

Occurrences: 2

Context: ...                patch_emb_offset += 1             to_replace = key[: key.find("proj")]             key = key.r...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `total_embed_found`

Occurrences: 3

Context: ...ate_dict):     new_state_dict = OrderedDict()     total_embed_found, patch_emb_offset = 0, 0     for key, value in st...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import PoolFormerConfig, PoolFormerForImageClassi...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...mageClassification, PoolFormerImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...heckpoint_path, map_location=torch.device("cpu"), weights_only=True)      # rename keys     state_dict = rename_...

[View in documentation](convert_poolformer_original_to_pytorch.py_docs.md)

