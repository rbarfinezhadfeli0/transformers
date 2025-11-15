# Keywords: convert_dpt_beit_to_hf.py

**File**: `src/transformers/models/dpt/convert_dpt_beit_to_hf.py`
**Keywords extracted**: 81

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `BeitConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import BeitConfig, DPTConfig, DPTForDepthEstimation, DPTImageProces...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ath  import requests import torch from PIL import Image  from transformers import BeitConfig, DPTConfig, ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...org/MiDaS"""  import argparse from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...(image_size, image_size)),             transforms.ToTensor(),         ]     )     pixel_values = transforms(...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         image_size = 384     else:         raise ValueError("Model not supported")      backbone_config = Bei...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `act_postprocess`

Occurrences: 6

Context: ...ange(4):         rename_keys.append((f"pretrained.act_postprocess{i+1}.0.project.0.weight", f"neck.reassemble_stage...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="dpt-bei...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... URL: https://github.com/isl-org/MiDaS"""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 6

Context: ...     raise ValueError("Model not supported")      backbone_config = BeitConfig(         image_size=image_size,     ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...      # define DPT configuration based on URL     checkpoint_url = name_to_url[model_name]     config, image_size ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ... # stem     rename_keys.append(("pretrained.model.cls_token", "backbone.embeddings.cls_token"))     rename_ke...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `ensure_multiple_of`

Occurrences: 1

Context: ...e, "width": image_size}, keep_aspect_ratio=False, ensure_multiple_of=32     )      image = prepare_img()     pixel_val...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...pt-beit-large-512":         # OK, checked         expected_shape = torch.Size([1, 512, 512])         expected_slic...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...xpected_shape = torch.Size([1, 512, 512])         expected_slice = torch.tensor(             [[2804.6260, 2792.570...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `fc_norm`

Occurrences: 2

Context: ...   # assert unexpected_keys == ["pretrained.model.fc_norm.weight", "pretrained.model.fc_norm.bias"]     mod...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 10

Context: ...((f"scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projection.weight"))         rename_ke...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     hidden_size = 768     num_hidden...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     h...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...r(__name__)   def get_dpt_config(model_name):     hidden_size = 768     num_hidden_layers = 12     num_attentio...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...e_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weight", "pretrained.mo...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `image_size`

Occurrences: 10

Context: ... 11, 17, 23]      if "512" in model_name:         image_size = 512     elif "384" in model_name:         image...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...entation, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"pretrained.model.blocks.{i}.at...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...dden_layers = 12     num_attention_heads = 12     intermediate_size = 3072     out_features = ["stage3", "stage6", "s...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 2

Context: ...()      # Check outputs on an image     # We set `keep_aspect_ratio=False` as our current BEiT does not support arbit...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...s.{i}.norm2.weight", f"backbone.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"pretraine...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...s.{i}.norm1.weight", f"backbone.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"pretraine...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     print("Missing keys...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...al state_dict from URL     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # remove ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # remove certain keys     remove_ignor...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...del     model = DPTForDepthEstimation(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `model_name`

Occurrences: 15

Context: ...logging.get_logger(__name__)   def get_dpt_config(model_name):     hidden_size = 768     num_hidden_layers = 1...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `name_to_url`

Occurrences: 2

Context: ...odel's weights to our DPT structure.     """      name_to_url = {         "dpt-beit-large-512": "https://github...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 3

Context: ...se,         out_features=out_features,     )      neck_hidden_sizes = [256, 512, 1024, 1024] if "large" in model_name...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... hidden_size = 768     num_hidden_layers = 12     num_attention_heads = 12     intermediate_size = 3072     out_feature...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...dpt_config(model_name):     hidden_size = 768     num_hidden_layers = 12     num_attention_heads = 12     intermediat...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ...       rename_keys.append((f"scratch.refinenet{i}.out_conv.weight", f"neck.fusion_stage.layers.{j}.projectio...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...ntion_heads = 12     intermediate_size = 3072     out_features = ["stage3", "stage6", "stage9", "stage12"]  # be...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `output_conv`

Occurrences: 2

Context: ...e(0, 5, 2):         rename_keys.append((f"scratch.output_conv.{i}.weight", f"head.head.{i}.weight"))         re...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... hub after conversion.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...oken"))     rename_keys.append(("pretrained.model.patch_embed.proj.weight", "backbone.embeddings.patch_embeddin...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...el.patch_embed.proj.weight", "backbone.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pre...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...github.com/isl-org/MiDaS"""  import argparse from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...ltiple_of=32     )      image = prepare_img()     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...rad():         outputs = model(pixel_values)      predicted_depth = outputs.predicted_depth      print("Shape of pr...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...rained.model.blocks.{i}.attn.qkv.weight")         q_bias = state_dict.pop(f"pretrained.model.blocks.{i}.at...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config):     hidden_size = config.bac...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `readout_projects`

Occurrences: 2

Context: ...i+1}.0.project.0.weight", f"neck.reassemble_stage.readout_projects.{i}.0.weight"))         rename_keys.append((f"pre...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 6

Context: ....act_postprocess{i+1}.0.project.0.weight", f"neck.reassemble_stage.readout_projects.{i}.0.weight"))         rename_k...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `relative_position_bias`

Occurrences: 2

Context: ... f"backbone.encoder.layer.{i}.attention.attention.relative_position_bias.relative_position_bias_table"))         rename_ke...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...e_keys.append((f"pretrained.model.blocks.{i}.attn.relative_position_bias_table", f"backbone.encoder.layer.{i}.attention.attentio...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...e_keys.append((f"pretrained.model.blocks.{i}.attn.relative_position_index", f"backbone.encoder.layer.{i}.attention.attentio...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...ad.head.{i}.bias"))      return rename_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...}.attention.attention.value.bias"] = v_bias   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 40

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off     # stem     rename_keys.a...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...d processor to hub...")         model.push_to_hub(repo_id=f"nielsr/{model_name}")         processor.push_to...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `requests`

Occurrences: 4

Context: ... import argparse from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 1

Context: ...         use_relative_position_bias=True,         reshape_hidden_states=False,         out_features=out_features,     )  ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...prepare_img()     pixel_values = processor(image, return_tensors="pt").pixel_values      print("First values of pi...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...     return rename_keys   def remove_ignore_keys_(state_dict):     ignore_keys = ["pretrained.model.head.weigh...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import B...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...mport requests     from PIL import Image     from torchvision import transforms      url = "http://images.cocod...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import BeitConfig, DPTConfig, DPTForDepthEstimati...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ig, DPTForDepthEstimation, DPTImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `transforms`

Occurrences: 6

Context: ...from PIL import Image     from torchvision import transforms      url = "http://images.cocodataset.org/val2017...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...= DPTForDepthEstimation(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `use_relative_position_bias`

Occurrences: 1

Context: ... num_attention_heads=num_attention_heads,         use_relative_position_bias=True,         reshape_hidden_states=False,       ...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ...pretrained.model.blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"pretrained.model.blocks.{i}.at...

[View in documentation](convert_dpt_beit_to_hf.py_docs.md)

