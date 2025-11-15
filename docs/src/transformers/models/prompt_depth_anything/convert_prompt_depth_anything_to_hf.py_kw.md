# Keywords: convert_prompt_depth_anything_to_hf.py

**File**: `src/transformers/models/prompt_depth_anything/convert_prompt_depth_anything_to_hf.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `DepthAnything`

Occurrences: 3

Context: ... the original repository. URL: https://github.com/DepthAnything/PromptDA"""  import argparse import re from pathl...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     Dinov2Config,    ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... = [256, 512, 1024, 1024]     else:         raise NotImplementedError(f"Model not supported: {model_name}")      depth_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rt re from pathlib import Path from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...""  import argparse import re from pathlib import Path from typing import Optional  import requests impo...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `PromptDepthAnythingConfig`

Occurrences: 2

Context: ... from transformers import (     Dinov2Config,     PromptDepthAnythingConfig,     PromptDepthAnythingForDepthEstimation,     P...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `PromptDepthAnythingForDepthEstimation`

Occurrences: 2

Context: ... Dinov2Config,     PromptDepthAnythingConfig,     PromptDepthAnythingForDepthEstimation,     PromptDepthAnythingImageProcessor, ) from tr...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `PromptDepthAnythingImageProcessor`

Occurrences: 2

Context: ...g,     PromptDepthAnythingForDepthEstimation,     PromptDepthAnythingImageProcessor, ) from transformers.utils import logging   loggi...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...8]]             )         else:             raise ValueError("Not supported")         assert predicted_depth.s...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="prompt_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `apply_layernorm`

Occurrences: 3

Context: ..."facebook/dinov2-small", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )      ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ps://github.com/DepthAnything/PromptDA"""  import argparse import re from pathlib import Path from typing im...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `arkit_depth`

Occurrences: 1

Context: ...Anything/PromptDA/blob/main/assets/example_images/arkit_depth.png?raw=true"     )     prompt_depth = Image.open...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...name:         out_indices = [3, 6, 9, 12]         backbone_config = Dinov2Config.from_pretrained(             "face...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ERTED_KEY_MAPPING = {     # Stem     r"pretrained.cls_token": r"backbone.embeddings.cls_token",     r"pretrai...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `convert_dpt_checkpoint`

Occurrences: 2

Context: ...key     return output_dict   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...conv2.2.(weight|bias)": r"head.conv3.\1", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `depth_estimation_type`

Occurrences: 3

Context: ...dError(f"Model not supported: {model_name}")      depth_estimation_type = "metric"     max_depth = None      config = Pro...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `depth_head`

Occurrences: 14

Context: ...|bias)": r"qkv_transform_\2_\1",     # Neck     r"depth_head.projects.(\d+).(weight|bias)": r"neck.reassemble_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...pect_ratio=True,         do_rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],  ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...le_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normalize=True,         image_me...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ssor = PromptDepthAnythingImageProcessor(         do_resize=True,         size=756,         ensure_multiple_o...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `ensure_multiple_of`

Occurrences: 1

Context: ...        do_resize=True,         size=756,         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_re...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `example_images`

Occurrences: 2

Context: ...ithub.com/DepthAnything/PromptDA/blob/main/assets/example_images/image.jpg?raw=true"     image = Image.open(reques...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...    # assert logits     if verify_logits:         expected_shape = torch.Size([1, 756, 1008])         if model_nam...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 4

Context: ...name == "prompt-depth-anything-vits":             expected_slice = torch.tensor(                 [[3.0100, 3.0016,...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... 6, 9, 12]         backbone_config = Dinov2Config.from_pretrained(             "facebook/dinov2-small", out_indices...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `fusion_hidden_size`

Occurrences: 5

Context: ...ue, reshape_hidden_states=False         )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 38...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 8

Context: ...et(\d+).out_conv.(weight|bias)": lambda m: f"neck.fusion_stage.layers.{4 - int(m.group(1))}.projection.{m.group(...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `get_dpt_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name or "vit...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_dpt_config(model_name):     i...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...g(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,  ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ..._rescale=True,         do_normalize=True,         image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, 0.224, 0.225],     )     url = "https://g...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `keep_aspect_ratio`

Occurrences: 1

Context: ... size=756,         ensure_multiple_of=14,         keep_aspect_ratio=True,         do_rescale=True,         do_normali...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 2

Context: ...ict}      # Convert state dict using mappings     key_mapping = convert_old_keys_to_new_keys(state_dict.keys())...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...swith("qkv_transform"):         return value      layer_idx = int(key.split("_")[-1])     hidden_size = confi...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...DepthAnythingForDepthEstimation(config)     model.load_state_dict(new_state_dict, strict=False)     model.eval()   ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...gImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...e}",     )      state_dict = torch.load(filepath, map_location="cpu", weights_only=True)["state_dict"]     state...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ..."backbone.embeddings.cls_token",     r"pretrained.mask_token": r"backbone.embeddings.mask_token",     r"pretra...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `max_depth`

Occurrences: 3

Context: ...name}")      depth_estimation_type = "metric"     max_depth = None      config = PromptDepthAnythingConfig(  ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...logging.get_logger(__name__)   def get_dpt_config(model_name):     if "small" in model_name or "vits" in model...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `model_name_to_repo`

Occurrences: 2

Context: ...tion     config = get_dpt_config(model_name)      model_name_to_repo = {         "prompt-depth-anything-vits": "depth-...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `name_to_checkpoint`

Occurrences: 3

Context: ...d = model_name_to_repo[model_name]     filename = name_to_checkpoint[model_name]     filepath = hf_hub_download(      ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `neck_hidden_sizes`

Occurrences: 5

Context: ...        )         fusion_hidden_size = 64         neck_hidden_sizes = [48, 96, 192, 384]     elif "base" in model_nam...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `new_key`

Occurrences: 7

Context: ...      for old_key in state_dict_keys:             new_key = old_key             for pattern, replacement in...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 4

Context: ...nvert_old_keys_to_new_keys(state_dict.keys())     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ld_key] = new_key     return output_dict   @torch.no_grad() def convert_dpt_checkpoint(model_name, pytorch_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `old_key`

Occurrences: 5

Context: ...}     if state_dict_keys is not None:         for old_key in state_dict_keys:             new_key = old_key...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `out_conv`

Occurrences: 1

Context: ... indices)     r"depth_head.scratch.refinenet(\d+).out_conv.(weight|bias)": lambda m: f"neck.fusion_stage.lay...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `out_indices`

Occurrences: 9

Context: ...l" in model_name or "vits" in model_name:         out_indices = [3, 6, 9, 12]         backbone_config = Dinov2C...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...eys to new keys using regex patterns.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...gits after conversion.",     )      args = parser.parse_args()     convert_dpt_checkpoint(args.model_name, arg...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...embeddings.position_embeddings",     r"pretrained.patch_embed.proj.(weight|bias)": r"backbone.embeddings.patch_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ..._embed.proj.(weight|bias)": r"backbone.embeddings.patch_embeddings.projection.\1",     # Backbone     r"pretrained.n...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ..._hidden_size=backbone_config.hidden_size,         patch_size=backbone_config.patch_size,         backbone_conf...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...thing/PromptDA"""  import argparse import re from pathlib import Path from typing import Optional  import r...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...backbone.embeddings.mask_token",     r"pretrained.pos_embed": r"backbone.embeddings.position_embeddings",    ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...   r"pretrained.pos_embed": r"backbone.embeddings.position_embeddings",     r"pretrained.patch_embed.proj.(weight|bias)...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `predicted_depth`

Occurrences: 6

Context: ...grad():         outputs = model(**inputs)         predicted_depth = outputs.predicted_depth      print("Shape of pr...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `prompt_depth`

Occurrences: 3

Context: ...xample_images/arkit_depth.png?raw=true"     )     prompt_depth = Image.open(requests.get(prompt_depth_url, strea...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `prompt_depth_anything_vits`

Occurrences: 1

Context: ...rgument(         "--model_name",         default="prompt_depth_anything_vits",         type=str,         choices=name_to_check...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `prompt_depth_layer`

Occurrences: 3

Context: ... f"neck.fusion_stage.layers.{4 - int(m.group(1))}.prompt_depth_layer.convolution1.{m.group(2)}",     r"depth_head.scra...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `prompt_depth_url`

Occurrences: 2

Context: ...age.open(requests.get(url, stream=True).raw)      prompt_depth_url = (         "https://github.com/DepthAnything/Pro...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak mod...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_dpt_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/pa...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `qkv_transform`

Occurrences: 1

Context: ...s(key, value, config):     if not key.startswith("qkv_transform"):         return value      layer_idx = int(key....

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `qkv_transform_`

Occurrences: 1

Context: ...retrained.blocks.(\d+).attn.qkv.(weight|bias)": r"qkv_transform_\2_\1",     # Neck     r"depth_head.projects.(\d+)...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `reassemble_hidden_size`

Occurrences: 1

Context: ...      config = PromptDepthAnythingConfig(         reassemble_hidden_size=backbone_config.hidden_size,         patch_size=b...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `reassemble_stage`

Occurrences: 2

Context: ..."depth_head.projects.(\d+).(weight|bias)": r"neck.reassemble_stage.layers.\1.projection.\2",     r"depth_head.scratc...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...-vitl",     }      # load original state_dict     repo_id = model_name_to_repo[model_name]     filename = n...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ...b import Path from typing import Optional  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `reshape_hidden_states`

Occurrences: 3

Context: ...", out_indices=out_indices, apply_layernorm=True, reshape_hidden_states=False         )         fusion_hidden_size = 64  ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `resize_layers`

Occurrences: 1

Context: ...s.{int(m.group(1)) - 1}.weight",     r"depth_head.resize_layers.(\d+).(weight|bias)": r"neck.reassemble_stage.lay...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... stream=True).raw)      inputs = processor(image, return_tensors="pt", prompt_depth=prompt_depth)      # Verify fo...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...-depth-anything-vitl",     }      # load original state_dict     repo_id = model_name_to_repo[model_name]     ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...d.conv3.\1", }   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     Convert old ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...ument(         "--verify_logits",         action="store_false",         required=False,         help="Whether t...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `torch`

Occurrences: 10

Context: ...om typing import Optional  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `transform_qkv_weights`

Occurrences: 2

Context: ...x_depth=max_depth,     )      return config   def transform_qkv_weights(key, value, config):     if not key.startswith("q...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `transformed_value`

Occurrences: 4

Context: ...ems():         new_key = key_mapping[key]         transformed_value = transform_qkv_weights(new_key, value, config)  ...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     Dinov2Config,     PromptDepthAnythin...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...on,     PromptDepthAnythingImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ... argparse import re from pathlib import Path from typing import Optional  import requests import torch fro...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...odel_name, pytorch_dump_folder_path, push_to_hub, verify_logits):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...e_dict = torch.load(filepath, map_location="cpu", weights_only=True)["state_dict"]     state_dict = {key[9:]: st...

[View in documentation](convert_prompt_depth_anything_to_hf.py_docs.md)

