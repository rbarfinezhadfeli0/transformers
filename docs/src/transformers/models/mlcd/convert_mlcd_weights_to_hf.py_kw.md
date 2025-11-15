# Keywords: convert_mlcd_weights_to_hf.py

**File**: `src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `CLIPImageProcessor`

Occurrences: 3

Context: ...h from PIL import Image  from transformers import CLIPImageProcessor  from ...utils import logging from .configuration...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s np import requests import torch from PIL import Image  from transformers import CLIPImageProcessor  fro...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `MLCDVisionConfig`

Occurrences: 3

Context: ...ls import logging from .configuration_mlcd import MLCDVisionConfig from .modeling_mlcd import MLCDVisionModel   logg...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `MLCDVisionModel`

Occurrences: 2

Context: ...mport MLCDVisionConfig from .modeling_mlcd import MLCDVisionModel   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ...y else k         if isinstance(v, collections.abc.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="mlcd-vi...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...github.com/deepglint/unicom/tree/main """  import argparse import collections import os import re  import nu...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `assert_allclose`

Occurrences: 1

Context: ...= EXPECTED_OUTPUTS[model_name]         np.testing.assert_allclose(last_hidden_state.cpu().numpy(), expected_hidden_...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...orm2.bias",     r"transformer.resblocks_(\d+).mlp.c_fc.weight":                 r"vision_model.encoder.l...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ....fc1.bias",     r"transformer.resblocks_(\d+).mlp.c_proj.weight":               r"vision_model.encoder.lay...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...t = MODEL_NAME_TO_CHECKPOINT_PATH[model_name]     checkpoint_path = os.path.join(input_dir, checkpoint)     assert ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `chunk_qkv_for_attn`

Occurrences: 2

Context: ...[new_name] = weight_i     return state_dict   def chunk_qkv_for_attn(state_dict: dict) -> dict:     """     Chunk the ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...n_model.embeddings.patch_embedding.weight",     r"class_embedding":                                             r"v...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `class_pos_emb`

Occurrences: 2

Context: ...   r"vision_model.vision_rotary_embedding",     r"class_pos_emb":                                               r...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: ...lint/unicom/tree/main """  import argparse import collections import os import re  import numpy as np import re...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `config_params`

Occurrences: 11

Context: ...t found in the list of COMMON_CONFIG_PARAMS."     config_params = COMMON_CONFIG_PARAMS[model_name]     config = M...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `configuration_mlcd`

Occurrences: 1

Context: ...mageProcessor  from ...utils import logging from .configuration_mlcd import MLCDVisionConfig from .modeling_mlcd impor...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `convert_mlcd_checkpoint`

Occurrences: 2

Context: ...--------------------------   @torch.no_grad() def convert_mlcd_checkpoint(model_name, input_dir, output_dir, verify_hidden_...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...[new_name] = weight_i     return state_dict   def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...        size=config_params["image_size"],         crop_size=config_params["image_size"],     )     return ima...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...    image_processor = CLIPImageProcessor(         do_center_crop=True,         do_normalize=True,         do_resiz...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...geProcessor(         do_center_crop=True,         do_normalize=True,         do_resize=True,         feature_ext...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...ter_crop=True,         do_normalize=True,         do_resize=True,         feature_extractor_type="CLIPFeature...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `dst_dir`

Occurrences: 5

Context: ...Save model     if output_dir is not None:         dst_dir = os.path.join(output_dir, model_name)         pr...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `expected_hidden_state`

Occurrences: 2

Context: ...states=True).last_hidden_state[0, :5, :5]         expected_hidden_state = EXPECTED_OUTPUTS[model_name]         np.testing...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `feature_extractor_type`

Occurrences: 1

Context: ...o_normalize=True,         do_resize=True,         feature_extractor_type="CLIPFeatureExtractor",         image_mean=[0.481...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 3

Context: ...-------------------------------------------   def flatten_nested_dict(params: dict, parent_key: str = "", sep: str = "....

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...inal_key)         new_state_dict[new_key] = torch.from_numpy(parameter)      # load HuggingFace model     prin...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l   logging.set_verbosity_info() logger = logging.get_logger(__name__)   COMMON_CONFIG_PARAMS = {     "mlcd-vi...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `get_mlcd_config`

Occurrences: 2

Context: ...-------------------------------------------   def get_mlcd_config(model_name: str) -> MLCDVisionConfig:     """    ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `get_mlcd_image_processor`

Occurrences: 2

Context: ...["projection_dim"],     )     return config   def get_mlcd_image_processor(model_name: str) -> CLIPImageProcessor:     """  ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `hf_keys`

Occurrences: 2

Context: ...)     original_keys = list(state_dict.keys())     hf_keys = convert_old_keys_to_new_keys(original_keys)    ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...S = {     "mlcd-vit-bigG-patch14-336": {         "hidden_size": 1664,         "image_size": 336,         "inter...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...ion="store_true",         help="Whether to verify hidden_state against the original implementation.",     )     ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...re_extractor_type="CLIPFeatureExtractor",         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...fig_params = COMMON_CONFIG_PARAMS[model_name]     image_processor = CLIPImageProcessor(         do_center_crop=True...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...h14-336": {         "hidden_size": 1664,         "image_size": 336,         "intermediate_size": 8192,        ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],         res...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `in_proj`

Occurrences: 2

Context: ...te_dict.keys())     for key in keys:         if ".in_proj." in key:             weight = state_dict.pop(key...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 4

Context: ...no_grad() def convert_mlcd_checkpoint(model_name, input_dir, output_dir, verify_hidden_state=True, push_to_hu...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ..._size": 1664,         "image_size": 336,         "intermediate_size": 8192,         "num_attention_heads": 16,       ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...            for name, weight_i in zip(["q_proj", "k_proj", "v_proj"], qkv_weights):                 new_na...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...age, return_tensors="pt")["pixel_values"]         last_hidden_state = model(pixel_values, output_hidden_states=True)....

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ....self_attn.\2_proj.bias",     # Vision norm     r"ln_post.weight":                                         ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ...       r"vision_model.post_layernorm.bias",     r"ln_pre.weight":                                         ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... model = MLCDVisionModel(config).eval()     model.load_state_dict(new_state_dict)      # Create processor     print...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...s import CLIPImageProcessor  from ...utils import logging from .configuration_mlcd import MLCDVisionConfig ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `model_name`

Occurrences: 21

Context: ...---------------------------   def get_mlcd_config(model_name: str) -> MLCDVisionConfig:     """     Create a c...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `modeling_mlcd`

Occurrences: 1

Context: ....configuration_mlcd import MLCDVisionConfig from .modeling_mlcd import MLCDVisionModel   logging.set_verbosity_in...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...tems = []     for k, v in params.items():         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `new_name`

Occurrences: 4

Context: ...i, weight_i in enumerate(weight):                 new_name = key.replace("resblocks", f"resblocks_{i}")     ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...= convert_old_keys_to_new_keys(original_keys)     new_state_dict = {}     for original_key in original_keys:      ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...----------------------------------------   @torch.no_grad() def convert_mlcd_checkpoint(model_name, input_d...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ... 336,         "intermediate_size": 8192,         "num_attention_heads": 16,         "num_hidden_layers": 48,         "p...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...8192,         "num_attention_heads": 16,         "num_hidden_layers": 48,         "patch_size": 14,         "projecti...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...se import collections import os import re  import numpy as np import requests import torch from PIL impor...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `original_key`

Occurrences: 3

Context: ...ys(original_keys)     new_state_dict = {}     for original_key in original_keys:         new_key = hf_keys[origi...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `original_keys`

Occurrences: 3

Context: ...print("Renaming and transforming weights...")     original_keys = list(state_dict.keys())     hf_keys = convert_o...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ef convert_mlcd_checkpoint(model_name, input_dir, output_dir, verify_hidden_state=True, push_to_hub=False):   ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...]         last_hidden_state = model(pixel_values, output_hidden_states=True).last_hidden_state[0, :5, :5]         expect...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...---------   def flatten_nested_dict(params: dict, parent_key: str = "", sep: str = ".") -> dict:     """     F...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_mlcd_checkpoint(         args.model...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...                        r"vision_model.embeddings.patch_embedding.weight",     r"class_embedding":                 ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...s": 16,         "num_hidden_layers": 48,         "patch_size": 14,         "projection_dim": 1024,     },     ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ....open(requests.get(url, stream=True).raw)         pixel_values = image_processor(image, return_tensors="pt")["pi...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...", ""): v for k, v in state_dict.items()}     if "positional_embedding" in state_dict:         state_dict.pop("positiona...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...                                   r"vision_model.post_layernorm.weight",     r"ln_post.bias":                    ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `pre_layernorm`

Occurrences: 2

Context: ...                                   r"vision_model.pre_layernorm.weight",     r"ln_pre.bias":                     ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...n_layers": 48,         "patch_size": 14,         "projection_dim": 1024,     },     "mlcd-vit-bigG-patch14-448": {...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ... input_dir, output_dir, verify_hidden_state=True, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...3, dim=0)             for name, weight_i in zip(["q_proj", "k_proj", "v_proj"], qkv_weights):             ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `qkv_weights`

Occurrences: 2

Context: ...         weight = state_dict.pop(key)             qkv_weights = weight.chunk(3, dim=0)             for name, we...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ns import os import re  import numpy as np import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...aw)         pixel_values = image_processor(image, return_tensors="pt")["pixel_values"]         last_hidden_state =...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...odel {model_name} to {dst_dir}...")         model.save_pretrained(dst_dir)         print(f"Saving processor to {dst...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...proj.weight":    r"vision_model.encoder.layers.\1.self_attn.\2_proj.weight",     r"transformer.resblocks_(\d+...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...m .modeling_mlcd import MLCDVisionModel   logging.set_verbosity_info() logger = logging.get_logger(__name__)   COMMON_...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `split_resblocks_layers`

Occurrences: 2

Context: ...append((new_key, v))     return dict(items)   def split_resblocks_layers(state_dict: dict) -> dict:     """     Split the ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 27

Context: ...  return dict(items)   def split_resblocks_layers(state_dict: dict) -> dict:     """     Split the resblocks w...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...urn state_dict   def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This function should ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...         "--verify_hidden_state",         action="store_true",         help="Whether to verify hidden_state ag...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ort re  import numpy as np import requests import torch from PIL import Image  from transformers import C...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import CLIPImageProcessor  from ...utils import l...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...  for name, weight_i in zip(["q_proj", "k_proj", "v_proj"], qkv_weights):                 new_name = key.r...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `verify_hidden_state`

Occurrences: 4

Context: ...lcd_checkpoint(model_name, input_dir, output_dir, verify_hidden_state=True, push_to_hub=False):     """     Copy/paste/...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 18

Context: ...                                                r"vision_model.embeddings.patch_embedding.weight",     r"class_e...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `vision_rotary_embedding`

Occurrences: 2

Context: ...r"vision_model.embeddings.class_embedding",     r"vision_rotary_embedding":                                     r"vision_mo...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

### `weight_i`

Occurrences: 4

Context: ...  weight = state_dict.pop(key)             for i, weight_i in enumerate(weight):                 new_name = ...

[View in documentation](convert_mlcd_weights_to_hf.py_docs.md)

