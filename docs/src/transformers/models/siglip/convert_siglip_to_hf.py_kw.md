# Keywords: convert_siglip_to_hf.py

**File**: `src/transformers/models/siglip/convert_siglip_to_hf.py`
**Keywords extracted**: 121

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 3

Context: ... PIL import Image  from transformers import (     GemmaTokenizerFast,     SiglipConfig,     SiglipImageProcessor,     ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `Image`

Occurrences: 5

Context: ...b_download from numpy import load from PIL import Image  from transformers import (     GemmaTokenizerFas...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ... else k          if isinstance(v, collections.abc.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `SiglipConfig`

Occurrences: 2

Context: ...transformers import (     GemmaTokenizerFast,     SiglipConfig,     SiglipImageProcessor,     SiglipModel,     S...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 4

Context: ...t (     GemmaTokenizerFast,     SiglipConfig,     SiglipImageProcessor,     SiglipModel,     SiglipProcessor,     Siglip...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `SiglipModel`

Occurrences: 2

Context: ...,     SiglipConfig,     SiglipImageProcessor,     SiglipModel,     SiglipProcessor,     SiglipTokenizer, ) from...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `SiglipProcessor`

Occurrences: 2

Context: ...g,     SiglipImageProcessor,     SiglipModel,     SiglipProcessor,     SiglipTokenizer, ) from transformers.utils i...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `SiglipTokenizer`

Occurrences: 2

Context: ...cessor,     SiglipModel,     SiglipProcessor,     SiglipTokenizer, ) from transformers.utils import logging   loggi...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...el_values_512.pt"         else:             raise ValueError("Image size not supported")          filepath = h...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="siglip-...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...(             "google/gemma-2-9b-it",             add_bos_token=False,             add_eos_token=True,           ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ...it",             add_bos_token=False,             add_eos_token=True,             padding_side="right",          ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../google-research/big_vision/tree/main """  import argparse import collections import os  import numpy as np ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...           # important: make tokenizer NOT return attention_mask since original one doesn't require it            ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `big_vision`

Occurrences: 1

Context: ...ository.  URL: https://github.com/google-research/big_vision/tree/main """  import argparse import collections...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: .../big_vision/tree/main """  import argparse import collections import os  import numpy as np import requests imp...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `convert_siglip_checkpoint`

Occurrences: 2

Context: ...v))     return dict(items)   @torch.no_grad() def convert_siglip_checkpoint(model_name, pytorch_dump_folder_path, verify_logi...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...[new_name] = weight_i     return state_dict   def create_rename_keys(config):     rename_keys = []     # fmt: off     ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...ue,             padding_side="right",             do_lower_case=True,             # important: make tokenizer NOT...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 4

Context: ...      rename_keys.append(("params/img/Transformer/encoder_norm/scale", "vision_model.post_layernorm.weight"))   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `english_vocab`

Occurrences: 1

Context: ... vocab_file = "/Users/nielsrogge/Documents/SigLIP/english_vocab/sentencepiece.model"     return vocab_file   def ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...me)         os.makedirs(pytorch_dump_folder_path, exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 9

Context: ...el_name == "siglip-base-patch16-224":             expected_slice = torch.tensor(                 [[-2.9621, -2.167...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...ms/txt/Encoder_0/encoder_norm/scale", "text_model.final_layer_norm.weight"))     rename_keys.append(("params/txt/Enc...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 3

Context: ...get(url, stream=True).raw)     return image   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []  ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ...      val = val.reshape(-1)      dct[new] = torch.from_numpy(val)   def read_in_q_k_v_head(state_dict, config)...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...odel_name:         tokenizer = GemmaTokenizerFast.from_pretrained(             "google/gemma-2-9b-it",             ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_image_processor`

Occurrences: 2

Context: ...t_names=["input_ids"])     return tokenizer   def get_image_processor(model_name: str) -> SiglipImageProcessor:     ima...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_image_size_from_model_name`

Occurrences: 3

Context: ...-------------------------------------------   def get_image_size_from_model_name(model_name: str) -> int:     if "-i18n" not in mo...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   MODEL_CONFIGS = {     "base": {      ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_patch_size_from_model_name`

Occurrences: 2

Context: ...el_name.split("-")[-2]     return int(size)   def get_patch_size_from_model_name(model_name: str) -> int:     patch_str = [x for x...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_siglip_config`

Occurrences: 2

Context: ...t": ("so400m", "giant-opt"),     }[variant]   def get_siglip_config(model_name):     text_variant, vision_variant = g...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_text_and_vision_vit_variants`

Occurrences: 2

Context: .../sentencepiece.model"     return vocab_file   def get_text_and_vision_vit_variants(model_name: str) -> tuple[str, str]:     variant ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_tokenizer`

Occurrences: 2

Context: ...-------------------------------------------   def get_tokenizer(model_name: str) -> GemmaTokenizerFast:     if "s...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_vocab_file_from_model_name`

Occurrences: 2

Context: ...   vocab_size = 32000     return vocab_size   def get_vocab_file_from_model_name(model_name: str) -> str:     # get vocab file    ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `get_vocab_size_from_model_name`

Occurrences: 2

Context: ...ch" in x][0]     return int(patch_str[-2:])   def get_vocab_size_from_model_name(model_name: str) -> int:     if "siglip2" in mode...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...requests import torch from huggingface_hub import hf_hub_download from numpy import load from PIL import Image  fro...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...ame__)   MODEL_CONFIGS = {     "base": {         "hidden_size": 768,         "intermediate_size": 3072,        ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from numpy import load fro...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...age_size}     if "siglip2" in model_name:         image_processor = SiglipImageProcessor(size=size, resample=2)  # ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...ze_from_model_name(model_name)     vision_config["image_size"] = get_image_size_from_model_name(model_name)   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...    )     state_dict["vision_model.head.attention.in_proj_bias"] = torch.from_numpy(         np.concatenate([que...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...ector     state_dict["vision_model.head.attention.in_proj_weight"] = torch.from_numpy(         np.concatenate([que...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...oesn't require it             model_input_names=["input_ids"],         )     else:         # for siglip v1   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...   "base": {         "hidden_size": 768,         "intermediate_size": 3072,         "num_hidden_layers": 12,         ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...nel", f"vision_model.encoder.layers.{i}.self_attn.k_proj.weight"))         rename_keys.append((f"params/im...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `key_proj_bias`

Occurrences: 2

Context: ...g.vision_config.hidden_size)         .T     )     key_proj_bias = state_dict.pop("params/img/MAPHead_0/MultiHeadD...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `key_proj_weight`

Occurrences: 2

Context: ... # read in individual input projection layers     key_proj_weight = (         state_dict.pop("params/img/MAPHead_0/...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `load`

Occurrences: 4

Context: ...face_hub import hf_hub_download from numpy import load from PIL import Image  from transformers import (...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...     model = SiglipModel(config).eval()     model.load_state_dict(state_dict)      # Create processor     image_pro...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...SiglipTokenizer, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `logit_bias`

Occurrences: 1

Context: ...git_scale"))     rename_keys.append(("params/b", "logit_bias"))      # fmt: on     return rename_keys   def re...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...ure and bias     rename_keys.append(("params/t", "logit_scale"))     rename_keys.append(("params/b", "logit_bia...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `logits_per_image`

Occurrences: 3

Context: ...lues=original_pixel_values)         print(outputs.logits_per_image[:3, :3])          probs = torch.sigmoid(outputs.l...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...r(images=[image_1, image_2], text=texts, padding="max_length", max_length=64, return_tensors="pt")     with to...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...since original one doesn't require it             model_input_names=["input_ids"],         )     else:         # for ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `model_name`

Occurrences: 45

Context: ...------------   def get_image_size_from_model_name(model_name: str) -> int:     if "-i18n" not in model_name:  ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `model_name_to_checkpoint`

Occurrences: 3

Context: ... 27,         "num_attention_heads": 16,     }, }  model_name_to_checkpoint = {     # base checkpoints     "siglip-base-patch...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `multilingual_vocab`

Occurrences: 1

Context: ... vocab_file = "/Users/nielsrogge/Documents/SigLIP/multilingual_vocab/sentencepiece.model"     else:         vocab_file...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...ems = []      for k, v in params.items():         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `new_name`

Occurrences: 2

Context: ...i, weight_i in enumerate(weight):                 new_name = key.replace("encoderblock", f"encoderblock_{i}"...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...end((new_key, v))     return dict(items)   @torch.no_grad() def convert_siglip_checkpoint(model_name, pytor...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...: 3072,         "num_hidden_layers": 12,         "num_attention_heads": 12,     },     "large": {         "hidden_size"...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ... 768,         "intermediate_size": 3072,         "num_hidden_layers": 12,         "num_attention_heads": 12,     },  ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ort argparse import collections import os  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `original_input_ids`

Occurrences: 3

Context: ...iglip_input_ids.pt", repo_type="dataset")         original_input_ids = torch.load(filepath, weights_only=True)        ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 3

Context: ..., filename=filename, repo_type="dataset")         original_pixel_values = torch.load(filepath, weights_only=True)        ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...nel", f"vision_model.encoder.layers.{i}.self_attn.out_proj.weight"))         rename_keys.append((f"params/im...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...alse,             add_eos_token=True,             padding_side="right",             do_lower_case=True,         ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...   return image   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []      for k, v in par...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_siglip_checkpoint(args.model_name, ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...s/img/embedding/kernel", "vision_model.embeddings.patch_embedding.weight"))     rename_keys.append(("params/img/emb...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...ze_from_model_name(model_name)     vision_config["patch_size"] = get_patch_size_from_model_name(model_name)   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `patch_str`

Occurrences: 2

Context: ...size_from_model_name(model_name: str) -> int:     patch_str = [x for x in model_name.split("-") if "patch" in...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...        print("Mean of new pixel values:", inputs.pixel_values.mean())          # note: we're testing with origi...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `pos_embedding`

Occurrences: 2

Context: ...dding.bias"))     rename_keys.append(("params/img/pos_embedding", "vision_model.embeddings.position_embedding.wei...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 5

Context: ...rams/img/pos_embedding", "vision_model.embeddings.position_embedding.weight"))      for i in range(config.vision_confi...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...mg/Transformer/encoder_norm/scale", "vision_model.post_layernorm.weight"))     rename_keys.append(("params/img/Tra...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 1

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `projection_size`

Occurrences: 1

Context: ...ision_config["hidden_size"]:         text_config["projection_size"] = vision_config["hidden_size"]      return Sigl...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...me, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 11

Context: ..._grad() def convert_siglip_checkpoint(model_name, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """ ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...nel", f"vision_model.encoder.layers.{i}.self_attn.q_proj.weight"))         rename_keys.append((f"params/im...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `query_proj_bias`

Occurrences: 2

Context: ...g.vision_config.hidden_size)         .T     )     query_proj_bias = state_dict.pop("params/img/MAPHead_0/MultiHeadD...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `query_proj_weight`

Occurrences: 2

Context: ...otProductAttention_0/value/bias").reshape(-1)     query_proj_weight = (         state_dict.pop("params/img/MAPHead_0/...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `read_in_q_k_v_head`

Occurrences: 2

Context: ...e(-1)      dct[new] = torch.from_numpy(val)   def read_in_q_k_v_head(state_dict, config):     # read in individual inp...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))      # fmt: on     return rename_keys   def rename_key(dct, old, new, config):     val = dct.pop(old)   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 58

Context: ... state_dict   def create_rename_keys(config):     rename_keys = []     # fmt: off      # vision encoder      re...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...  if not os.path.exists(checkpoint):         org, repo_id, *filepath = checkpoint.split("/")         checkp...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...d(repo_id="nielsr/test-image", filename=filename, repo_type="dataset")         original_pixel_values = torch....

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `requests`

Occurrences: 4

Context: ... collections import os  import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... text=texts, padding="max_length", max_length=64, return_tensors="pt")     with torch.no_grad():         outputs =...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `self_attn`

Occurrences: 16

Context: ..._0/key/kernel", f"vision_model.encoder.layers.{i}.self_attn.k_proj.weight"))         rename_keys.append((f"pa...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   MODEL_C...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `siglip_input_ids`

Occurrences: 1

Context: ...b_download(repo_id="nielsr/test-image", filename="siglip_input_ids.pt", repo_type="dataset")         original_input_...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `siglip_pixel_values`

Occurrences: 1

Context: ...    if image_size == 224:             filename = "siglip_pixel_values.pt"         elif image_size == 256:             f...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `split_encoderblock_layers`

Occurrences: 2

Context: ...-------------------------------------------   def split_encoderblock_layers(state_dict: dict) -> dict:     """     Split the ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `state_dict`

Occurrences: 22

Context: ...-----------------   def split_encoderblock_layers(state_dict: dict) -> dict:     """     Split the encoderbloc...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...ument(         "--verify_logits",         action="store_true",         help="Whether to verify logits against ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `text_config`

Occurrences: 9

Context: ... get_text_and_vision_vit_variants(model_name)     text_config = MODEL_CONFIGS[text_variant].copy()     vision_c...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `text_model`

Occurrences: 22

Context: ...ame_keys.append(("params/txt/Embed_0/embedding", "text_model.embeddings.token_embedding.weight"))     rename_k...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `text_variant`

Occurrences: 2

Context: ...variant]   def get_siglip_config(model_name):     text_variant, vision_variant = get_text_and_vision_vit_variant...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...ms/txt/Embed_0/embedding", "text_model.embeddings.token_embedding.weight"))     rename_keys.append(("params/txt/pos...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `torch`

Occurrences: 19

Context: ...ort os  import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rom numpy import load from PIL import Image  from transformers import (     GemmaTokenizerFast,     SiglipConfig...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...     SiglipProcessor,     SiglipTokenizer, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...nel", f"vision_model.encoder.layers.{i}.self_attn.v_proj.weight"))         rename_keys.append((f"params/im...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `value_proj_bias`

Occurrences: 2

Context: ...g.vision_config.hidden_size)         .T     )     value_proj_bias = state_dict.pop("params/img/MAPHead_0/MultiHeadD...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `value_proj_weight`

Occurrences: 2

Context: ...dDotProductAttention_0/key/bias").reshape(-1)     value_proj_weight = (         state_dict.pop("params/img/MAPHead_0/...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """     Copy/paste/...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `vision_config`

Occurrences: 14

Context: ...t_config = MODEL_CONFIGS[text_variant].copy()     vision_config = MODEL_CONFIGS[vision_variant].copy()      text_...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `vision_model`

Occurrences: 32

Context: ...name_keys.append(("params/img/embedding/kernel", "vision_model.embeddings.patch_embedding.weight"))     rename_k...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `vision_variant`

Occurrences: 2

Context: ... get_siglip_config(model_name):     text_variant, vision_variant = get_text_and_vision_vit_variants(model_name)   ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 6

Context: ...t vocab file     if "i18n" in model_name:         vocab_file = "/Users/nielsrogge/Documents/SigLIP/multilingua...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...) -> int:     if "siglip2" in model_name:         vocab_size = 256000     elif "-i18n" in model_name:         ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `weight_i`

Occurrences: 2

Context: ...  weight = state_dict.pop(key)             for i, weight_i in enumerate(weight):                 new_name = ...

[View in documentation](convert_siglip_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...     original_pixel_values = torch.load(filepath, weights_only=True)         filepath = hf_hub_download(repo_id=...

[View in documentation](convert_siglip_to_hf.py_docs.md)

