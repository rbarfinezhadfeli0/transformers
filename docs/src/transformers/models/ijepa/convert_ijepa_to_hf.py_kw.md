# Keywords: convert_ijepa_to_hf.py

**File**: `src/transformers/models/ijepa/convert_ijepa_to_hf.py`
**Keywords extracted**: 75

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...nal  import requests import torch from PIL import Image  from transformers import (     IJepaConfig,     ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rt re from pathlib import Path from typing import Optional  import requests import torch from PIL import Ima...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ... argparse import gc import re from pathlib import Path from typing import Optional  import requests impo...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....intermediate_size = 6144     else:         raise ValueError("Model not supported, only supports huge and gian...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="ijepa_v...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ... HuggingFace model     model = IJepaModel(config, add_pooling_layer=False).eval()     model.load_state_dict(state_dic...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...s://github.com/facebookresearch/ijepa """  import argparse import gc import re from pathlib import Path from...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `checkpoint_mapping`

Occurrences: 2

Context: ...on     config = get_ijepa_config(model_name)      checkpoint_mapping = {         "ijepa_vith14_1k": "https://dl.fbaipu...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...h.tar",     }      # Load original checkpoint     checkpoint_url = checkpoint_mapping[model_name]     original_sta...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...             r"layernorm.bias", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...")         IJepaModel.from_pretrained(output_dir, device_map="auto")         print("Model reloaded successfull...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...    if output_dir:         Path(output_dir).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `expected_slices`

Occurrences: 2

Context: ...           outputs = model(pixel_values)          expected_slices = {             "ijepa_vith14_1k": torch.Tensor( ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...eck if it's saved correctly.")         IJepaModel.from_pretrained(output_dir, device_map="auto")         print("Mod...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `get_ijepa_config`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def get_ijepa_config(model_name):     patch_size = int(model_name.spli...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # fmt: off ORIGINAL_TO_CONVERTED_KEY_M...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...ttention.query.weight"] = in_proj_weight[: config.hidden_size, :]         state_dict[f"encoder.layer.{i}.attent...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...onfig.image_size, "width": config.image_size}     image_processor = ViTImageProcessor(size=size)      if verify_log...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...del_name == "ijepa_vith16_1k":             config.image_size = 448     elif "vitg" in model_name:         conf...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ... 1e-6         config.mlp_ratio = 4         config.intermediate_size = 5120         if model_name == "ijepa_vith16_1k"...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ... expected_slices[model_name],             outputs.last_hidden_state[0, :3, :3],             atol=1e-4,         )     ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...   config.num_attention_heads = 16         config.layer_norm_eps = 1e-6         config.mlp_ratio = 4         confi...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...).norm2.weight":               r"encoder.layer.\1.layernorm_after.weight",     r"blocks.(\d+).norm2.bias":         ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...).norm1.weight":               r"encoder.layer.\1.layernorm_before.weight",     r"blocks.(\d+).norm1.bias":         ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config, add_pooling_layer=False).eval()     model.load_state_dict(state_dict)     size = {"height": config.image_si...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...g[model_name]     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["encoder"]   ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...TImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["encoder"]     original_state_dict = {k.re...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...      config.layer_norm_eps = 1e-6         config.mlp_ratio = 4         config.intermediate_size = 5120      ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...m=True).raw)     return im   def get_ijepa_config(model_name):     patch_size = int(model_name.split("_")[1][4...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...s_to_new_keys(state_dict.keys())     for old_key, new_key in new_keys.items():         rename_key(state_dic...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...s     state_dict = original_state_dict.copy()     new_keys = convert_old_keys_to_new_keys(state_dict.keys())...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text          # Apply regex-based mapping  ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ge and giant models.")     return config   @torch.no_grad() def write_model(model_name, output_dir, safe_se...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...     config.num_hidden_layers = 32         config.num_attention_heads = 16         config.layer_norm_eps = 1e-6        ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..._v(state_dict, config):     for i in range(config.num_hidden_layers):         # read in weights + bias of input proje...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `old_key`

Occurrences: 2

Context: ...t_old_keys_to_new_keys(state_dict.keys())     for old_key, new_key in new_keys.items():         rename_key(...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ...eckpoint_url = checkpoint_mapping[model_name]     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ... A mapping from old keys to new keys.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `output_dir`

Occurrences: 10

Context: ...ig   @torch.no_grad() def write_model(model_name, output_dir, safe_serialization, push_to_hub, verify_logits):...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...   )      parser.set_defaults()     args = parser.parse_args()     write_model(args.model_name, args.output_di...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...         r"embeddings.position_embeddings",     r"patch_embed.proj.weight":                 r"embeddings.patch_...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ..._embed.proj.weight":                 r"embeddings.patch_embeddings.projection.weight",     r"patch_embed.proj.bias":...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...return im   def get_ijepa_config(model_name):     patch_size = int(model_name.split("_")[1][4:])     config = ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...epa """  import argparse import gc import re from pathlib import Path from typing import Optional  import r...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...mages=prepare_img(), return_tensors="pt")         pixel_values = encoding["pixel_values"]         with torch.no_...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...   # Projection layer + position embeddings     r"pos_embed":                               r"embeddings.posi...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...mbed":                               r"embeddings.position_embeddings",     r"patch_embed.proj.weight":                ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model(model_name, output_dir, safe_serialization, push_to_hub, verify_logits):     """     Copy/paste/tweak mod...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     for i in range(config.nu...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... push_to_hub:         image_processor.push_to_hub(repo_id=f"jmtzt/{model_name}", safe_serialization=safe_se...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...b import Path from typing import Optional  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")         pixel_values = encoding["pixel_valu...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 11

Context: ...no_grad() def write_model(model_name, output_dir, safe_serialization, push_to_hub, verify_logits):     """     Copy/pa...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_name} to {output_dir}")         image_processor.save_pretrained(output_dir, safe_serialization=safe_serialization...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `set_defaults`

Occurrences: 1

Context: ...erify logits after conversion."     )      parser.set_defaults()     args = parser.parse_args()     write_model(...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # fmt: o...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `state_dict`

Occurrences: 16

Context: ...        state_dict_keys (dict): The keys from the state_dict to convert.      Returns:         dict: A mapping...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 4

Context: ...", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     Converts old...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ....add_argument(         "--verify_logits", action="store_false", help="Whether or not to verify logits after con...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the model ...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...om typing import Optional  import requests import torch from PIL import Image  from transformers import (...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import (     IJepaConfig,     IJepaModel,     ViT...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ig,     IJepaModel,     ViTImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import gc import re from pathlib import Path from typing import Optional  import requests import torch fro...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...ame, output_dir, safe_serialization, push_to_hub, verify_logits):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...odels.")     return config   @torch.no_grad() def write_model(model_name, output_dir, safe_serialization, push_...

[View in documentation](convert_ijepa_to_hf.py_docs.md)

