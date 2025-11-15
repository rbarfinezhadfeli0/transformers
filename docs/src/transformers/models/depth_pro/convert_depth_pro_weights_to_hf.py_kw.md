# Keywords: convert_depth_pro_weights_to_hf.py

**File**: `src/transformers/models/depth_pro/convert_depth_pro_weights_to_hf.py`
**Keywords extracted**: 82

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...age_processor   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id"...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `BooleanOptionalAction`

Occurrences: 1

Context: ...         "--push_to_hub",         action=argparse.BooleanOptionalAction,         help="Whether or not to push the convert...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `DepthPro`

Occurrences: 3

Context: ...parameter      print("Loading the checkpoint in a DepthPro model.")     model = DepthProForDepthEstimation(c...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `DepthProConfig`

Occurrences: 2

Context: ...t hf_hub_download  from transformers import (     DepthProConfig,     DepthProForDepthEstimation,     DepthProImag...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `DepthProForDepthEstimation`

Occurrences: 3

Context: ...rom transformers import (     DepthProConfig,     DepthProForDepthEstimation,     DepthProImageProcessorFast, )   # fmt: off O...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `DepthProImageProcessorFast`

Occurrences: 2

Context: ...pthProConfig,     DepthProForDepthEstimation,     DepthProImageProcessorFast, )   # fmt: off ORIGINAL_TO_CONVERTED_KEY_MAPPING...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...t argparse import gc import os from typing import Optional  import regex as re import torch from huggingface...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id",         default="apple/D...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ..._only=True)      print("Converting model...")     all_keys = list(loaded.keys())     new_keys = convert_old_...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `apple`

Occurrences: 3

Context: ...rgument(         "--hf_repo_id",         default="apple/DepthPro",         help="Location of official wei...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import gc import os from typing import Optional  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...------------------------      # create config     backbone_config = {         "model_type": "dinov2",         "num_...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ...    # encoder     r"encoder.(patch|image)_encoder.cls_token":                                 r"depth_pro.enc...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...deconv.{match.group(2)}"     ), } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     outp...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 3

Context: ...all_keys:         new_key = new_keys[key]         current_parameter = loaded.pop(key)          if "qkv" in key:      ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `depth_pro`

Occurrences: 15

Context: ...der.cls_token":                                 r"depth_pro.encoder.\1_encoder.model.embeddings.cls_token",  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ProForDepthEstimation.from_pretrained(output_dir, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...tion: bool = True, ):     os.makedirs(output_dir, exist_ok=True)      # ------------------------------------...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...weight": lambda match: (         f"depth_pro.neck.feature_projection.projections.{4-int(match.group(1))}.weight"     )...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `feature_upsample`

Occurrences: 3

Context: ...                                 r"depth_pro.neck.feature_upsample.image_block.layers.0.\1",     r"encoder.upsample_...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...  # download and load state_dict from hf repo     file_path = hf_hub_download(hf_repo_id, "depth_pro.pt")    ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fov_encoder`

Occurrences: 10

Context: ...                                      r"fov_model.fov_encoder.model.embeddings.cls_token",     r"fov.encoder.0....

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fov_model`

Occurrences: 12

Context: ...                                                r"fov_model.fov_encoder.model.embeddings.cls_token",     r"fo...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fov_model_config`

Occurrences: 1

Context: ...      patch_model_config=backbone_config,         fov_model_config=backbone_config,         use_fov_model=True,     ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...rrectly.")     model = DepthProForDepthEstimation.from_pretrained(output_dir, device_map="auto")     print("Model r...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fuse_image_with_low_res`

Occurrences: 1

Context: ...                                 r"depth_pro.neck.fuse_image_with_low_res.\1",      # fov     r"fov.encoder.0.cls_token":  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fuse_lowres`

Occurrences: 1

Context: ...der.\1_encoder.model.layernorm.\2",     r"encoder.fuse_lowres.(weight|bias)":                                  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `fusion_stage`

Occurrences: 5

Context: ...l.(\d+).(weight|bias)": lambda match: (         f"fusion_stage.intermediate.{4-int(match.group(1))}.residual_lay...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `get_qkv_state_dict`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def get_qkv_state_dict(key, parameter):     """     new key which looks ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ex as re import torch from huggingface_hub import hf_hub_download  from transformers import (     DepthProConfig,  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `hf_repo_id`

Occurrences: 5

Context: ...     return qkv_state_dict   def write_model(     hf_repo_id: str,     output_dir: str,     safe_serialization...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...n_layers": 24,         "patch_size": 16,         "hidden_size": 1024,         "num_attention_heads": 16,       ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `hub_repo_id`

Occurrences: 3

Context: ... hub.",     )     parser.add_argument(         "--hub_repo_id",         default="apple/DepthPro-hf",         he...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt Optional  import regex as re import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `image_block`

Occurrences: 1

Context: ...                r"depth_pro.neck.feature_upsample.image_block.layers.0.\1",     r"encoder.upsample_latent(\d+)....

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `image_model_config`

Occurrences: 1

Context: ...ntation uses same config for all 3 models         image_model_config=backbone_config,         patch_model_config=backb...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...  def write_image_processor(output_dir: str):     image_processor = DepthProImageProcessorFast()     image_processo...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...1024,         "num_attention_heads": 16,         "image_size": 384,         "use_mask_token": False,     }    ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `layer_scale`

Occurrences: 2

Context: ...pth_pro.encoder.\1_encoder.model.encoder.layer.\2.layer_scale\3.lambda1",     r"encoder.(patch|image)_encoder.b...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...el = DepthProForDepthEstimation(config)     model.load_state_dict(state_dict, strict=True, assign=True)     print("...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... # create config     backbone_config = {         "model_type": "dinov2",         "num_hidden_layers": 24,     ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         current_parameter = loade...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...model...")     all_keys = list(loaded.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._size": 16,         "hidden_size": 1024,         "num_attention_heads": 16,         "image_size": 384,         "use_mas...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...nfig = {         "model_type": "dinov2",         "num_hidden_layers": 24,         "patch_size": 16,         "hidden_s...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `out_conv`

Occurrences: 2

Context: ....group(3)}"     ),     r"decoder.fusions.([1234]).out_conv.(weight|bias)": lambda match: (         f"fusion_...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...keys(state_dict_keys: Optional[dict] = None):     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 12

Context: ..._dict   def write_model(     hf_repo_id: str,     output_dir: str,     safe_serialization: bool = True, ):    ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ted model and processor",     )     args = parser.parse_args()      model = write_model(         hf_repo_id=ar...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ..._embeddings",     r"encoder.(patch|image)_encoder.patch_embed.proj.(weight|bias)":            r"depth_pro.encod...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...  r"depth_pro.encoder.\1_encoder.model.embeddings.patch_embeddings.projection.\2",     r"encoder.(patch|image)_encod...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `patch_model_config`

Occurrences: 1

Context: ...      image_model_config=backbone_config,         patch_model_config=backbone_config,         fov_model_config=backbon...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...inov2",         "num_hidden_layers": 24,         "patch_size": 16,         "hidden_size": 1024,         "num_a...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...s.cls_token",     r"encoder.(patch|image)_encoder.pos_embed":                                 r"depth_pro.enc...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...  r"depth_pro.encoder.\1_encoder.model.embeddings.position_embeddings",     r"encoder.(patch|image)_encoder.patch_embed...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...sors`."     )     parser.add_argument(         "--push_to_hub",         action=argparse.BooleanOptionalAction, ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `qkv_state_dict`

Occurrences: 5

Context: ... n)     xxxx.v.xxxx         (m//3, n)     """     qkv_state_dict = {}     placeholder = re.search(r"(\(.*?\))", ke...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ... gc import os from typing import Optional  import regex as re import torch from huggingface_hub import hf...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `replacement_key`

Occurrences: 2

Context: ...0) // len(replacements_keys), dim=0     )     for replacement_key, replacement_val in zip(replacements_keys, replac...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `replacement_val`

Occurrences: 2

Context: ...ments_keys), dim=0     )     for replacement_key, replacement_val in zip(replacements_keys, replacements_vals):    ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `replacements_keys`

Occurrences: 3

Context: ... key).group(1)  # finds   "(query|key|value)"     replacements_keys = placeholder[1:-1].split("|")  # creates ['query...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `replacements_vals`

Occurrences: 2

Context: ...lit("|")  # creates ['query', 'key', 'value']     replacements_vals = torch.split(         parameter, split_size_or_s...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `residual_layer`

Occurrences: 2

Context: ...fusion_stage.intermediate.{4-int(match.group(1))}.residual_layer{match.group(2)}.convolution{(int(match.group(3))+...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...el(     hf_repo_id: str,     output_dir: str,     safe_serialization: bool = True, ):     os.makedirs(output_dir, exis...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...v_model=True,     )      # save config     config.save_pretrained(output_dir)     print("Model config saved success...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `scaled_images`

Occurrences: 1

Context: ...atch: (         f"depth_pro.neck.feature_upsample.scaled_images.{2-int(match.group(1))}.layers.{match.group(2)}.{...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `split_size_or_sections`

Occurrences: 1

Context: ...placements_vals = torch.split(         parameter, split_size_or_sections=parameter.size(0) // len(replacements_keys), dim=...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...------------------------      # download and load state_dict from hf repo     file_path = hf_hub_download(hf_r...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...), } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     output_dict = {}    ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...typing import Optional  import regex as re import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     DepthProConfig,     DepthProForDepth...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense.  import argparse import gc import os from typing import Optional  import regex as re import torch ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `upsample_latent`

Occurrences: 1

Context: ..._upsample.image_block.layers.0.\1",     r"encoder.upsample_latent(\d+).(\d+).(weight|bias)": lambda match: (       ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `upsample_lowres`

Occurrences: 1

Context: ...ead.layers.\1.\2",      # upsamples     r"encoder.upsample_lowres.(weight|bias)":                                  ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `use_fov_model`

Occurrences: 1

Context: ...        fov_model_config=backbone_config,         use_fov_model=True,     )      # save config     config.save_pr...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `use_mask_token`

Occurrences: 1

Context: ...n_heads": 16,         "image_size": 384,         "use_mask_token": False,     }     config = DepthProConfig(      ...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...depth_pro.pt")     loaded = torch.load(file_path, weights_only=True)      print("Converting model...")     all_k...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...l reloaded successfully.")     return model   def write_image_processor(output_dir: str):     image_processor = DepthProI...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...= replacement_val     return qkv_state_dict   def write_model(     hf_repo_id: str,     output_dir: str,     sa...

[View in documentation](convert_depth_pro_weights_to_hf.py_docs.md)

