# Keywords: convert_aimv2_original_pytorch_to_hf.py

**File**: `src/transformers/models/aimv2/convert_aimv2_original_pytorch_to_hf.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...age_processor   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id"...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `AttentionPoolingHead`

Occurrences: 1

Context: ...eckpoint `apple/aimv2-large-patch14-224-lit` uses AttentionPoolingHead hence set the required attr in config.     if hf_...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...     Aimv2VisionConfig,     Aimv2VisionModel,     AutoImageProcessor,     AutoProcessor, )   ORIGINAL_TO_CONVERTED_KEY...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...    Aimv2VisionModel,     AutoImageProcessor,     AutoProcessor, )   ORIGINAL_TO_CONVERTED_KEY_MAPPING_VISION_MOD...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `BooleanOptionalAction`

Occurrences: 1

Context: ...         "--push_to_hub",         action=argparse.BooleanOptionalAction,         help="Whether or not to push the convert...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ... import gc import os import re from typing import Optional  import torch from huggingface_hub import snapsho...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id",         default="apple/a...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `all_keys`

Occurrences: 2

Context: ...to_new_keys(original_state_dict, key_mapping)     all_keys = list(original_state_dict.keys())      for key i...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...o_id=model_id,         revision=revision,         allow_patterns=["model.safetensors"],     )      original_state_...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `apple`

Occurrences: 7

Context: ...d on the checkpoint name."""      if model_id == "apple/aimv2-large-patch14-224-lit":         return Aimv...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import gc import os import re from typing import ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...tion",     # Vision Head     r"image_encoder.head.cls_token": r"vision_model.head.cls_token",     r"image_enc...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...e model, config, and key mapping     model_class, config_class, key_mapping = get_model_config_mapping(hf_repo_i...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...tensor(key)      return original_state_dict   def convert_old_keys_to_new_keys(state_dict_keys: dict, ORIGINAL_TO_CONVERTED_KEY_...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...  model = model_class.from_pretrained(output_dir, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...   # Download only the model.safetensors file     directory_path = snapshot_download(         repo_id=model_id,   ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...nk.blocks.(\d+).mlp.fc2": r"encoder.layers.\1.ffn.down_proj",     r"trunk.blocks.(\d+).mlp.fc3": r"encoder.la...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...g Face model.     """     os.makedirs(output_dir, exist_ok=True)      # Get the appropriate model, config, a...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...and original state dict     config = config_class.from_pretrained(hf_repo_id)      # Checkpoint `apple/aimv2-large-...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 3

Context: ...nk.blocks.(\d+).mlp.fc1": r"encoder.layers.\1.ffn.gate_proj",     r"trunk.blocks.(\d+).mlp.fc2": r"encoder.la...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `get_model_config_mapping`

Occurrences: 2

Context: ...s[i] for i, new_key in enumerate(new_keys)}   def get_model_config_mapping(model_id: str):     """Determines the correct mod...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ....keys():             original_state_dict[key] = f.get_tensor(key)      return original_state_dict   def conver...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `hf_repo_id`

Occurrences: 16

Context: ...D_KEY_MAPPING_VISION_MODEL   def write_model(     hf_repo_id: str,     output_dir: str,     safe_serialization...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `hub_repo_id`

Occurrences: 3

Context: ... hub.",     )     parser.add_argument(         "--hub_repo_id",         default=None,         help="Huggingface...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...re from typing import Optional  import torch from huggingface_hub import snapshot_download from safetensors import ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 15

Context: ...TED_KEY_MAPPING = {     # Vision Embeddings     r"image_encoder.preprocessor.patchifier.proj": r"vision_model.emb...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...d == "apple/aimv2-large-patch14-224-lit":         image_processor = AutoProcessor.from_pretrained(hf_repo_id, use_f...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `image_projector`

Occurrences: 1

Context: ...post_trunk_norm": r"vision_model.rms_norm",     r"image_projector": r"visual_projection",     # Vision Head     r"i...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `is_native`

Occurrences: 1

Context: ...apple/aimv2-large-patch14-native":         config.is_native = True      original_state_dict = load_original_s...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...     r"image_encoder.head.k": r"vision_model.head.k_proj",     r"image_encoder.head.v": r"vision_model.hea...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 2

Context: ...g, and key mapping     model_class, config_class, key_mapping = get_model_config_mapping(hf_repo_id)      # Loa...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...,     r"log_logit_scale": r"logit_scale", }   def load_original_state_dict(model_id: str, revision: Optional[str] = None) ->...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...e__}.")     model = model_class(config)     model.load_state_dict(state_dict, strict=True, assign=True)     print("...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `log_logit_scale`

Occurrences: 1

Context: ...     r"text_projector": r"text_projection",     r"log_logit_scale": r"logit_scale", }   def load_original_state_dic...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...r": r"text_projection",     r"log_logit_scale": r"logit_scale", }   def load_original_state_dict(model_id: str,...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `model_class`

Occurrences: 4

Context: ...he appropriate model, config, and key mapping     model_class, config_class, key_mapping = get_model_config_map...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `model_id`

Occurrences: 4

Context: ... r"logit_scale", }   def load_original_state_dict(model_id: str, revision: Optional[str] = None) -> dict[str...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `new_key`

Occurrences: 8

Context: ...plit_size, dim=0)      return {key.replace("qkv", new_key): split_tensors[i] for i, new_key in enumerate(ne...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ... tensors and updates the key accordingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size =...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 7

Context: ... allow_patterns=["model.safetensors"],     )      original_state_dict = {}     safetensor_path = f"{directory_path}/mod...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...s.(\d+).attn.proj": r"encoder.layers.\1.attention.out_proj",     r"trunk.blocks.(\d+).mlp.fc1": r"encoder.la...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ys from the old format to the new format."""      output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `output_dir`

Occurrences: 12

Context: ...MODEL   def write_model(     hf_repo_id: str,     output_dir: str,     safe_serialization: bool = True, ):    ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `output_proj`

Occurrences: 1

Context: ...r"image_encoder.head.linear": r"vision_model.head.output_proj",     # Text Embeddings     r"text_encoder.prepro...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ted model and processor",     )     args = parser.parse_args()      model = write_model(         hf_repo_id=ar...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...    r"preprocessor.patchifier.proj": r"embeddings.patch_embed",     r"preprocessor.pos_embed": r"embeddings.pos...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...j": r"embeddings.patch_embed",     r"preprocessor.pos_embed": r"embeddings.position_embedding.weight",     r"...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 4

Context: ...bed",     r"preprocessor.pos_embed": r"embeddings.position_embedding.weight",     r"preprocessor.patchifier.norm.weigh...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ...mbedding.weight",     r"text_encoder.preprocessor.positional_embedding": r"text_model.embeddings.position_embedding.weig...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `post_trunk_norm`

Occurrences: 3

Context: ...ayers.\1.rms_norm2",     # Final Norm     r"trunk.post_trunk_norm": r"rms_norm", }  ORIGINAL_TO_CONVERTED_KEY_MAPPI...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...sors`."     )     parser.add_argument(         "--push_to_hub",         action=argparse.BooleanOptionalAction, ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...updates the key accordingly."""      new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.sha...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `qkv_state_dict`

Occurrences: 2

Context: ...op(key)          if "qkv" in new_key:             qkv_state_dict = split_qkv_tensor(new_key, value)             st...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...e     directory_path = snapshot_download(         repo_id=model_id,         revision=revision,         allo...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `rms_norm`

Occurrences: 5

Context: ...reprocessor.patchifier.norm.weight": r"embeddings.rms_norm.weight",     # Encoder Layers     r"trunk.blocks....

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ... import snapshot_download from safetensors import safe_open  from transformers import (     Aimv2Config,     ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 7

Context: ...el(     hf_repo_id: str,     output_dir: str,     safe_serialization: bool = True, ):     """     Converts a model che...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `safetensor_path`

Occurrences: 2

Context: ...ensors"],     )      original_state_dict = {}     safetensor_path = f"{directory_path}/model.safetensors"      with...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `safetensors`

Occurrences: 5

Context: ...rom huggingface_hub import snapshot_download from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ully.")      print("Saving the model.")     model.save_pretrained(output_dir, safe_serialization=safe_serialization...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ptional  import torch from huggingface_hub import snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `split_qkv_tensor`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def split_qkv_tensor(key, tensor):     """Splits a qkv tensor into sep...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `split_size`

Occurrences: 2

Context: ...    new_keys = ["q_proj", "k_proj", "v_proj"]     split_size = tensor.shape[0] // 3     split_tensors = torch....

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `split_tensors`

Occurrences: 2

Context: ..._proj"]     split_size = tensor.shape[0] // 3     split_tensors = torch.split(tensor, split_size, dim=0)      ret...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...f_repo_id)      print("Converting model...")      state_dict = {}     result = convert_old_keys_to_new_keys(or...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...nal_state_dict   def convert_old_keys_to_new_keys(state_dict_keys: dict, ORIGINAL_TO_CONVERTED_KEY_MAPPING: dict): ...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `text_embedding`

Occurrences: 1

Context: ...# Text Embeddings     r"text_encoder.preprocessor.text_embedding.weight": r"text_model.embeddings.token_embedding....

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `text_encoder`

Occurrences: 10

Context: ...el.head.output_proj",     # Text Embeddings     r"text_encoder.preprocessor.text_embedding.weight": r"text_model...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 10

Context: ...xt_encoder.preprocessor.text_embedding.weight": r"text_model.embeddings.token_embedding.weight",     r"text_en...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ... r"text_model.rms_norm",     r"text_projector": r"text_projection",     r"log_logit_scale": r"logit_scale", }   def...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `text_projector`

Occurrences: 1

Context: ...k.post_trunk_norm": r"text_model.rms_norm",     r"text_projector": r"text_projection",     r"log_logit_scale": r"l...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 1

Context: ...r.text_embedding.weight": r"text_model.embeddings.token_embedding.weight",     r"text_encoder.preprocessor.position...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ... os import re from typing import Optional  import torch from huggingface_hub import snapshot_download fro...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ..._download from safetensors import safe_open  from transformers import (     Aimv2Config,     Aimv2Model,     Aim...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport argparse import gc import os import re from typing import Optional  import torch from huggingface_hu...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `up_proj`

Occurrences: 3

Context: ...nk.blocks.(\d+).mlp.fc3": r"encoder.layers.\1.ffn.up_proj",     # Normalization Layers     r"trunk.blocks.(...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...essor = AutoProcessor.from_pretrained(hf_repo_id, use_fast=True)     else:         image_processor = AutoIma...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `use_head`

Occurrences: 1

Context: ...pple/aimv2-large-patch14-224-lit":         config.use_head = False      if hf_repo_id == "apple/aimv2-large-...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...     r"image_encoder.head.v": r"vision_model.head.v_proj",     r"image_encoder.head.linear": r"vision_mode...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 15

Context: ... r"image_encoder.preprocessor.patchifier.proj": r"vision_model.embeddings.patch_embed",     r"image_encoder.prep...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...vision_model.rms_norm",     r"image_projector": r"visual_projection",     # Vision Head     r"image_encoder.head.cls_...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...l reloaded successfully.")     return model   def write_image_processor(hf_repo_id: str, output_dir: str):     if hf_repo...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...GINAL_TO_CONVERTED_KEY_MAPPING_VISION_MODEL   def write_model(     hf_repo_id: str,     output_dir: str,     sa...

[View in documentation](convert_aimv2_original_pytorch_to_hf.py_docs.md)

