# Keywords: convert_pvt_v2_to_pytorch.py

**File**: `src/transformers/models/pvt_v2/convert_pvt_v2_to_pytorch.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image  from transformers import PvtImageProcessor, PvtV...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `ImageNet`

Occurrences: 4

Context: ...        print("Verifying conversion of pretrained ImageNet weights...")         encoding = image_processor(i...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ... library."""  import argparse from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `PvtImageProcessor`

Occurrences: 3

Context: ...h from PIL import Image  from transformers import PvtImageProcessor, PvtV2Config, PvtV2ForImageClassification from tr...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...h = "OpenGVLab/pvt_v2_b5"     else:         raise ValueError(             f"Available model sizes: 'b0', 'b1',...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pvt_v2_size",         default="b0",  ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...checkpoints from the original library."""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 8

Context: ...configuration     if pvt_v2_size == "b0":         config_path = "OpenGVLab/pvt_v2_b0"     elif pvt_v2_size == "...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `convert_pvt_v2_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_pvt_v2_checkpoint(pvt_v2_size, pvt_v2_checkpoint, pytorch_dump_fold...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []     for i in range(...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...sful.")      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model pytorch_model.bin ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `expected_slice_logits`

Occurrences: 8

Context: ...pu()          if pvt_v2_size == "b0":             expected_slice_logits = torch.tensor([-1.1939, -1.4547, -0.1076])      ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...e}' was given"         )     config = PvtV2Config.from_pretrained(config_path)     # load original model from https...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...ey.weight"] = kv_weight[                 : config.hidden_sizes[i], :             ]             state_dict[f"pvt_...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `https`

Occurrences: 1

Context: ...ained(config_path)     # load original model from https://github.com/whai362/PVT     state_dict = torch.l...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ....eval()     model.load_state_dict(state_dict)     image_processor = PvtImageProcessor(size=config.image_size)      ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...  image_processor = PvtImageProcessor(size=config.image_size)      if verify_imagenet_weights:         # Check...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `kv_bias`

Occurrences: 3

Context: ....{i}.blocks.{j}.attention.kv.weight")             kv_bias = state_dict.pop(f"pvt_v2.encoder.layers.{i}.bloc...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `kv_weight`

Occurrences: 3

Context: ...atrix in the original implementation)             kv_weight = state_dict.pop(f"pvt_v2.encoder.layers.{i}.bloc...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...ght", f"pvt_v2.encoder.layers.{i}.patch_embedding.layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `linear_attention`

Occurrences: 1

Context: ...on.kv.bias")             )              if config.linear_attention or config.sr_ratios[i] > 1:                 renam...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...V2ForImageClassification(config).eval()     model.load_state_dict(state_dict)     image_processor = PvtImageProcess...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...mageClassification from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...VT     state_dict = torch.load(pvt_v2_checkpoint, map_location="cpu", weights_only=True)      rename_keys = crea...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_pvt_v2_checkpoint(pvt_v2_size, pvt_...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `num_encoder_blocks`

Occurrences: 2

Context: ...):     rename_keys = []     for i in range(config.num_encoder_blocks):         # Rename embeddings' parameters        ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ined ImageNet weights.",     )      args = parser.parse_args()     convert_pvt_v2_checkpoint(         pvt_v2_s...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...meters         rename_keys.append(             (f"patch_embed{i + 1}.proj.weight", f"pvt_v2.encoder.layers.{i}....

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...{i + 1}.proj.weight", f"pvt_v2.encoder.layers.{i}.patch_embedding.proj.weight")         )         rename_keys.appen...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...om the original library."""  import argparse from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...mages=prepare_img(), return_tensors="pt")         pixel_values = encoding["pixel_values"]         outputs = mode...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...pvt_v2_checkpoint(pvt_v2_size, pvt_v2_checkpoint, pytorch_dump_folder_path, verify_imagenet_weights=False):     """     Copy...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...th).mkdir(exist_ok=True)     print(f"Saving model pytorch_model.bin to {pytorch_dump_folder_path}")     model.sav...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `read_in_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_k_v(state_dict, config):     # for each of the encode...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...     config.hidden_sizes[i] :             ]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 31

Context: ...on the right) def create_rename_keys(config):     rename_keys = []     for i in range(config.num_encoder_blocks...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ... import argparse from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")         pixel_values = encoding["pixel_valu...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...del.bin to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `spatial_reduction`

Occurrences: 2

Context: ... f"pvt_v2.encoder.layers.{i}.blocks.{j}.attention.spatial_reduction.weight",                     )                 ) ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `sr_ratios`

Occurrences: 1

Context: ...             if config.linear_attention or config.sr_ratios[i] > 1:                 rename_keys.append(      ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...yer into queries, keys and values def read_in_k_v(state_dict, config):     # for each of the encoder blocks:  ...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     "--verify-imagenet-weights",         action="store_true",         default=False,         help="Verifies t...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `torch`

Occurrences: 11

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import P...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import PvtImageProcessor, PvtV2Config, PvtV2ForIm...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...or, PvtV2Config, PvtV2ForImageClassification from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `verify_imagenet_weights`

Occurrences: 4

Context: ...ize, pvt_v2_checkpoint, pytorch_dump_folder_path, verify_imagenet_weights=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...torch.load(pvt_v2_checkpoint, map_location="cpu", weights_only=True)      rename_keys = create_rename_keys(confi...

[View in documentation](convert_pvt_v2_to_pytorch.py_docs.md)

