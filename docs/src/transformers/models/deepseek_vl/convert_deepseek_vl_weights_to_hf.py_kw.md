# Keywords: convert_deepseek_vl_weights_to_hf.py

**File**: `src/transformers/models/deepseek_vl/convert_deepseek_vl_weights_to_hf.py`
**Keywords extracted**: 104

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ccessfully.")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id"...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... import load_file  from transformers import (     AutoTokenizer,     DeepseekVLConfig,     DeepseekVLForCondition...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `DeepSeek`

Occurrences: 1

Context: ...on  # Adopted from https://github.com/deepseek-ai/DeepSeek-VL/blob/main/deepseek_vl/utils/conversation.py#L8...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `DeepseekAI`

Occurrences: 1

Context: ...,         help="Location of official weights from DeepseekAI on HF",     )     parser.add_argument(         "-...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `HFValidationError`

Occurrences: 2

Context: ...pshot_download from huggingface_hub.errors import HFValidationError from safetensors.torch import load_file  from tra...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `IMAGENET_STANDARD_MEAN`

Occurrences: 2

Context: ...Processor, ) from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_STD   # fmt: off ORIGINAL_TO_C...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...mport gc import json import os from typing import Optional  import regex as re import torch from accelerate ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...file_path, device="cpu")      else:         raise ValueError(f"No model files found in {input_path}")   def co...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...rt Optional  import regex as re import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_repo_id",         default="deepsee...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...' %}"     "Assistant:{% if not (loop.last and not add_generation_prompt and message['content'][0]['type']=='text' and mes...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...dict   def update_state_dict(old_state_dict):     all_keys = list(old_state_dict.keys())     new_keys = conv...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import json import os from typing impor...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `attn_pool`

Occurrences: 4

Context: ...st_layernorm.\1",     r"vision_model.vision_tower.attn_pool.latent":                           r"model.vision...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...e_processor,         tokenizer=tokenizer,         chat_template=CHAT_TEMPLATE,     )      if output_dir:         ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...or(f"No model files found in {input_path}")   def convert_model(     hf_repo_id: str,     output_dir: Optional[st...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...eneration_prompt %}Assistant:{% endif %}" )   def convert_old_keys_to_new_keys(state_dict_keys: dict):     output_dict = {}     ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 5

Context: ...all_keys:         new_key = new_keys[key]         current_parameter = old_state_dict.pop(key)          if "qkv" in ke...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `deepseek_vl`

Occurrences: 1

Context: ...ps://github.com/deepseek-ai/DeepSeek-VL/blob/main/deepseek_vl/utils/conversation.py#L80-L91 CHAT_TEMPLATE = (  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ConditionalGeneration.from_pretrained(output_dir, device_map="auto")         print("Local model reloaded succe...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...   if output_dir:         os.makedirs(output_dir, exist_ok=True)      try:         input_path = snapshot_dow...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...izer.from_pretrained(         input_path,         extra_special_tokens={             "pad_token": "<｜end▁of▁sentence｜>",...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...TANDARD_STD,     )      tokenizer = AutoTokenizer.from_pretrained(         input_path,         extra_special_tokens...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `get_qkv_state_dict`

Occurrences: 2

Context: ..._text.split("\n")))      return output_dict   def get_qkv_state_dict(key, parameter):     """     new key which looks ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `hf_repo_id`

Occurrences: 6

Context: ... found in {input_path}")   def convert_model(     hf_repo_id: str,     output_dir: Optional[str] = None,     o...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...: 384,             "patch_size": 16,             "hidden_act": "gelu",             "vision_use_head": False,  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...pseekVLConfig(         text_config={             "hidden_size": 2048,             "intermediate_size": 5632,   ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `https`

Occurrences: 1

Context: ...       r"lm_head.\1", } # fmt: on  # Adopted from https://github.com/deepseek-ai/DeepSeek-VL/blob/main/de...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import snapshot_download from huggingface_hub.err...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `huggingface_hub.errors`

Occurrences: 1

Context: ...rom huggingface_hub import snapshot_download from huggingface_hub.errors import HFValidationError from safetensors.torch i...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...age_processor = DeepseekVLImageProcessor(         image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENE...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...r     "{% if content['type'] == 'image' %}"     "<image_placeholder>"     # If content is text, handle formatting    ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...--------------------------------------------      image_processor = DeepseekVLImageProcessor(         image_mean=IM...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...          "intermediate_size": 4096,             "image_size": 384,             "patch_size": 16,             ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...       image_mean=IMAGENET_STANDARD_MEAN,         image_std=IMAGENET_STANDARD_STD,     )      tokenizer = Aut...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ... "pad_token": "<｜end▁of▁sentence｜>",             "image_token": "<image_placeholder>",         },     )      pr...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...sor,     DeepseekVLProcessor, ) from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `index_path`

Occurrences: 3

Context: ...ndling both single and sharded files.     """     index_path = os.path.join(input_path, "model.safetensors.ind...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...t regex as re import torch from accelerate import init_empty_weights from huggingface_hub import snapshot_download fro...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `input_path`

Occurrences: 9

Context: ...    return state_dict   def load_model_state_dict(input_path: str) -> dict:     """     Load model state dict,...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...g={             "hidden_size": 2048,             "intermediate_size": 5632,             "max_position_embeddings": 16...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...der the License. import argparse import gc import json import os from typing import Optional  import reg...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...gner.linear2.\1",      # Llama (Text Model)     r"language_model.model.(\w+)":                   r"model.language_...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...model.vision_model.vision_model.encoder.layers.\1.layer_norm\2.\3",     r"vision_model.vision_tower.blocks.(\d...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... r"model.language_model.\1",     r"language_model.lm_head.(weight|bias)":         r"lm_head.\1", } # fmt: o...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 3

Context: ...t HFValidationError from safetensors.torch import load_file  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `load_model_state_dict`

Occurrences: 2

Context: ... = current_parameter      return state_dict   def load_model_state_dict(input_path: str) -> dict:     """     Load model ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...onverted weights into model...")     info = model.load_state_dict(state_dict, strict=False, assign=True)     if len...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...          "intermediate_size": 5632,             "max_position_embeddings": 16384,             "num_attention_heads": 16,  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ..._dict, strict=False, assign=True)     if len(info.missing_keys) > 0:         raise ValueError(f"Missing keys: {i...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         current_parameter = old_s...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...):     all_keys = list(old_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...{}      old_text = "\n".join(state_dict_keys)     new_text = old_text     for pattern, replacement in ORIGIN...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...   "max_position_embeddings": 16384,             "num_attention_heads": 16,             "num_hidden_layers": 24,       ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...          "num_attention_heads": 16,             "num_hidden_layers": 24,             "vocab_size": 102400,         }...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `old_state_dict`

Occurrences: 3

Context: ...    return qkv_state_dict   def update_state_dict(old_state_dict):     all_keys = list(old_state_dict.keys())     ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ...state_dict_keys: dict):     output_dict = {}      old_text = "\n".join(state_dict_keys)     new_text = old_t...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...on_model.vision_model.encoder.layers.\1.self_attn.out_proj.\2",     r"vision_model.vision_tower.blocks.(\d+)...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ..._old_keys_to_new_keys(state_dict_keys: dict):     output_dict = {}      old_text = "\n".join(state_dict_keys)  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 16

Context: ...}")   def convert_model(     hf_repo_id: str,     output_dir: Optional[str] = None,     output_hub_path: Optio...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 10

Context: ...d: str,     output_dir: Optional[str] = None,     output_hub_path: Optional[str] = None,     safe_serialization: bo...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...path,         extra_special_tokens={             "pad_token": "<｜end▁of▁sentence｜>",             "image_token...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ave using `safetensors`."     )     args = parser.parse_args()      convert_model(         hf_repo_id=args.hf_...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...mbedding.weight",     r"vision_model.vision_tower.patch_embed.proj.(weight|bias)":             r"model.vision_m...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...     r"model.vision_model.vision_model.embeddings.patch_embedding.\1",     r"vision_model.vision_tower.blocks.(\d+)...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...4096,             "image_size": 384,             "patch_size": 16,             "hidden_act": "gelu",          ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ... (Low Resolution)     r"vision_model.vision_tower.pos_embed":                                  r"model.vision...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...     r"model.vision_model.vision_model.embeddings.position_embedding.weight",     r"vision_model.vision_tower.patch_em...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...                r"model.vision_model.vision_model.post_layernorm.\1",     r"vision_model.vision_tower.attn_pool.la...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...o hub at {output_hub_path}...")         processor.push_to_hub(output_hub_path)      # -------------------------...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `qkv_state_dict`

Occurrences: 5

Context: ... n)     xxxx.v.xxxx         (m//3, n)     """     qkv_state_dict = {}     placeholder = re.search(r"(\(.*?\))", ke...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...son import os from typing import Optional  import regex as re import torch from accelerate import init_em...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `replacement_key`

Occurrences: 2

Context: ...0) // len(replacements_keys), dim=0     )     for replacement_key, replacement_val in zip(replacements_keys, replac...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `replacement_val`

Occurrences: 2

Context: ...ments_keys), dim=0     )     for replacement_key, replacement_val in zip(replacements_keys, replacements_vals):    ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `replacements_keys`

Occurrences: 3

Context: ... key).group(1)  # finds   "(query|key|value)"     replacements_keys = placeholder[1:-1].split("|")  # creates ['query...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `replacements_vals`

Occurrences: 2

Context: ...lit("|")  # creates ['query', 'key', 'value']     replacements_vals = torch.split(         parameter, split_size_or_s...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 8

Context: ...e,     output_hub_path: Optional[str] = None,     safe_serialization: bool = True, ):     if output_dir:         os.ma...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...gingface_hub.errors import HFValidationError from safetensors.torch import load_file  from transformers import (     ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...  # save config     if output_dir:         config.save_pretrained(output_dir)         print("Model config saved suc...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...model.vision_model.vision_model.encoder.layers.\1.self_attn.(q|k|v)_proj.\2",     r"vision_model.vision_tower...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `shard_dict`

Occurrences: 2

Context: ... os.path.join(input_path, shard_file)             shard_dict = load_file(shard_path)             state_dict.up...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `shard_file`

Occurrences: 3

Context: ...ed(set(index["weight_map"].values()))         for shard_file in unique_shard_files:             print(f"Loadin...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `shard_path`

Occurrences: 2

Context: ...int(f"Loading shard {shard_file}...")             shard_path = os.path.join(input_path, shard_file)           ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `single_file_path`

Occurrences: 3

Context: ...n(input_path, "model.safetensors.index.json")     single_file_path = os.path.join(input_path, "model.safetensors")  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...rt init_empty_weights from huggingface_hub import snapshot_download from huggingface_hub.errors import HFValidationEr...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `split_size_or_sections`

Occurrences: 1

Context: ...placements_vals = torch.split(         parameter, split_size_or_sections=parameter.size(0) // len(replacements_keys), dim=...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...eys = convert_old_keys_to_new_keys(all_keys)      state_dict = {}     for key in all_keys:         new_key = n...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 2

Context: ...{% endif %}" )   def convert_old_keys_to_new_keys(state_dict_keys: dict):     output_dict = {}      old_text = "\n"...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...---------      config = DeepseekVLConfig(         text_config={             "hidden_size": 2048,             "i...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...e mapping     print("Tying weights...")     model.tie_weights()      # Save the model     if output_dir:       ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...typing import Optional  import regex as re import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ror from safetensors.torch import load_file  from transformers import (     AutoTokenizer,     DeepseekVLConfig,...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...VLImageProcessor,     DeepseekVLProcessor, ) from transformers.image_utils import IMAGENET_STANDARD_MEAN, IMAGENET_STANDARD_...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort argparse import gc import json import os from typing import Optional  import regex as re import torch ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `unique_shard_files`

Occurrences: 2

Context: ...e shard files and load each one only once         unique_shard_files = sorted(set(index["weight_map"].values()))      ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `update_state_dict`

Occurrences: 2

Context: ...= replacement_val     return qkv_state_dict   def update_state_dict(old_state_dict):     all_keys = list(old_state_di...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...         "vocab_size": 102400,         },         vision_config={             "hidden_size": 1024,             "i...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 33

Context: ...Y_MAPPING = {     # Siglip (Low Resolution)     r"vision_model.vision_tower.pos_embed":                         ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 11

Context: ...     # Siglip (Low Resolution)     r"vision_model.vision_tower.pos_embed":                                  r"mo...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vision_tower_high`

Occurrences: 2

Context: ...state_dict.pop(key)          if "qkv" in key and "vision_tower_high" not in key:             qkv_state_dict = get_qkv...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...6,             "hidden_act": "gelu",             "vision_use_head": False,             "num_attention_heads": 16,  ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...            "num_hidden_layers": 24,             "vocab_size": 102400,         },         vision_config={     ...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...ce         unique_shard_files = sorted(set(index["weight_map"].values()))         for shard_file in unique_sha...

[View in documentation](convert_deepseek_vl_weights_to_hf.py_docs.md)

