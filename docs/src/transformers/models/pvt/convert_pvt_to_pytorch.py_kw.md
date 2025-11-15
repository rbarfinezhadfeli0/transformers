# Keywords: convert_pvt_to_pytorch.py

**File**: `src/transformers/models/pvt/convert_pvt_to_pytorch.py`
**Keywords extracted**: 58

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image  from transformers import PvtConfig, PvtForImageC...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ... library."""  import argparse from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `PvtConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import PvtConfig, PvtForImageClassification, PvtImageProcessor fro...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `PvtForImageClassification`

Occurrences: 2

Context: ...import Image  from transformers import PvtConfig, PvtForImageClassification, PvtImageProcessor from transformers.utils import...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `PvtImageProcessor`

Occurrences: 2

Context: ...mers import PvtConfig, PvtForImageClassification, PvtImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... "Zetatech/pvt-large-224"     else:         raise ValueError(f"Available model's size: 'tiny', 'small', 'mediu...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pvt_size",         default="tiny",   ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...checkpoints from the original library."""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...n     rename_keys.extend(         [             ("cls_token", "pvt.encoder.patch_embeddings.3.cls_token"),   ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ... configuration     if pvt_size == "tiny":         config_path = "Zetatech/pvt-tiny-224"     elif pvt_size == "s...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `convert_pvt_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_pvt_checkpoint(pvt_size, pvt_checkpoint, pytorch_dump_folder_pat...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []     for i in range(...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-4)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model pytorch_model.bin ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `expected_slice_logits`

Occurrences: 5

Context: ...etach().cpu()      if pvt_size == "tiny":         expected_slice_logits = torch.tensor([-1.4192, -1.9158, -0.9702])     e...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ....attention.self.key.weight"] = kv_weight[: config.hidden_sizes[i], :]             state_dict[f"pvt.encoder.block...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `https`

Occurrences: 1

Context: ..._path=config_path)     # load original model from https://github.com/whai362/PVT     state_dict = torch.l...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ... on an image, prepared by PVTFeatureExtractor     image_processor = PvtImageProcessor(size=config.image_size)     e...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...  image_processor = PvtImageProcessor(size=config.image_size)     encoding = image_processor(images=prepare_im...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `kv_bias`

Occurrences: 3

Context: ...ck.{i}.{j}.attention.self.kv.weight")             kv_bias = state_dict.pop(f"pvt.encoder.block.{i}.{j}.atte...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `kv_weight`

Occurrences: 3

Context: ...atrix in the original implementation)             kv_weight = state_dict.pop(f"pvt.encoder.block.{i}.{j}.atte...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ....norm.weight", f"pvt.encoder.patch_embeddings.{i}.layer_norm.weight"))         rename_keys.append((f"patch_emb...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...vtForImageClassification(config).eval()     model.load_state_dict(state_dict)      # Check outputs on an image, pre...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ... PvtImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...2/PVT     state_dict = torch.load(pvt_checkpoint, map_location="cpu", weights_only=True)      rename_keys = crea...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...t '{pvt_size}' was given")     config = PvtConfig(name_or_path=config_path)     # load original model from https...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_pvt_checkpoint(pvt_size, pvt_checkp...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `num_encoder_blocks`

Occurrences: 2

Context: ...):     rename_keys = []     for i in range(config.num_encoder_blocks):         # Rename embeddings' parameters        ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_pvt_checkpoint(args.pvt_size, args....

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...tion_embeddings"))          rename_keys.append((f"patch_embed{i + 1}.proj.weight", f"pvt.encoder.patch_embeddin...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 6

Context: ...e_keys.append((f"pos_embed{i + 1}", f"pvt.encoder.patch_embeddings.{i}.position_embeddings"))          rename_keys.a...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...om the original library."""  import argparse from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...or(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]     outputs = model(pi...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...eddings' parameters         rename_keys.append((f"pos_embed{i + 1}", f"pvt.encoder.patch_embeddings.{i}.posit...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...embed{i + 1}", f"pvt.encoder.patch_embeddings.{i}.position_embeddings"))          rename_keys.append((f"patch_embed{i +...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pvt_checkpoint`

Occurrences: 4

Context: ...ch.no_grad() def convert_pvt_checkpoint(pvt_size, pvt_checkpoint, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pvt_size`

Occurrences: 13

Context: ... im   @torch.no_grad() def convert_pvt_checkpoint(pvt_size, pvt_checkpoint, pytorch_dump_folder_path):     "...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pvt_tiny`

Occurrences: 1

Context: ...ent(         "--pvt_checkpoint",         default="pvt_tiny.pth",         type=str,         help="Checkpoint ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ... convert_pvt_checkpoint(pvt_size, pvt_checkpoint, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...th).mkdir(exist_ok=True)     print(f"Saving model pytorch_model.bin to {pytorch_dump_folder_path}")     model.sav...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `read_in_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_k_v(state_dict, config):     # for each of the encode...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ....bias"] = kv_bias[config.hidden_sizes[i] :]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 29

Context: ...on the right) def create_rename_keys(config):     rename_keys = []     for i in range(config.num_encoder_blocks...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ... import argparse from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...del.bin to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `sequence_reduction`

Occurrences: 2

Context: ...       f"pvt.encoder.block.{i}.{j}.attention.self.sequence_reduction.weight",                     )                 ) ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `sequence_reduction_ratios`

Occurrences: 1

Context: ....attention.self.kv.bias"))              if config.sequence_reduction_ratios[i] > 1:                 rename_keys.append(      ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...yer into queries, keys and values def read_in_k_v(state_dict, config):     # for each of the encoder blocks:  ...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import P...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import PvtConfig, PvtForImageClassification, PvtI...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...PvtForImageClassification, PvtImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... = torch.load(pvt_checkpoint, map_location="cpu", weights_only=True)      rename_keys = create_rename_keys(confi...

[View in documentation](convert_pvt_to_pytorch.py_docs.md)

