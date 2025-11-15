# Keywords: convert_jukebox.py

**File**: `src/transformers/models/deprecated/jukebox/convert_jukebox.py`
**Keywords extracted**: 74

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_jukebox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_jukebox.py_docs.md)

### `JukeboxConfig`

Occurrences: 2

Context: ...t requests import torch  from transformers import JukeboxConfig, JukeboxModel from transformers.utils import logg...

[View in documentation](convert_jukebox.py_docs.md)

### `JukeboxModel`

Occurrences: 2

Context: ...rt torch  from transformers import JukeboxConfig, JukeboxModel from transformers.utils import logging   logging....

[View in documentation](convert_jukebox.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rgparse import json import os from pathlib import Path  import requests import torch  from transformers ...

[View in documentation](convert_jukebox.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     args = parser.parse_...

[View in documentation](convert_jukebox.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="jukebox...

[View in documentation](convert_jukebox.py_docs.md)

### `allow_redirects`

Occurrences: 1

Context: ...:             r = requests.get(f"{PREFIX}{file}", allow_redirects=True)             os.makedirs(f"{pytorch_dump_fol...

[View in documentation](convert_jukebox.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert Jukebox checkpoints"""  import argparse import json import os from pathlib import Path  i...

[View in documentation](convert_jukebox.py_docs.md)

### `block_index`

Occurrences: 12

Context: ...        groups = regex_match.groups()             block_index = int(groups[2]) * 2 + int(groups[3])            ...

[View in documentation](convert_jukebox.py_docs.md)

### `conditioner_blocks`

Occurrences: 9

Context: ...e(".model.3.weight", ".conv1d_2.weight")      if "conditioner_blocks.0." in key:         key = key.replace("conditione...

[View in documentation](convert_jukebox.py_docs.md)

### `conv_index`

Occurrences: 6

Context: ...= int(groups[2]) * 2 + int(groups[3])             conv_index = {"1": 1, "3": 2}[groups[-2]]             prefix...

[View in documentation](convert_jukebox.py_docs.md)

### `convert_openai_checkpoint`

Occurrences: 2

Context: ...value      return new_dict   @torch.no_grad() def convert_openai_checkpoint(model_name=None, pytorch_dump_folder_path=None): ...

[View in documentation](convert_jukebox.py_docs.md)

### `dict_name`

Occurrences: 3

Context: ...     weight_dict = []     mapping = {}     for i, dict_name in enumerate(model_to_convert):         old_dic =...

[View in documentation](convert_jukebox.py_docs.md)

### `downsample_block`

Occurrences: 2

Context: ...= f"encoders.{groups[0]}.level_blocks.{groups[1]}.downsample_block.{block_index}.{groups[-1]}"             key = re_...

[View in documentation](convert_jukebox.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...in key:         key = key.replace("0.x_emb.emb", "embed_tokens")      if "prime_state_ln" in key:         return...

[View in documentation](convert_jukebox.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...      os.makedirs(f"{pytorch_dump_folder_path}/", exist_ok=True)             open(f"{pytorch_dump_folder_pat...

[View in documentation](convert_jukebox.py_docs.md)

### `fc_proj_out`

Occurrences: 1

Context: ...out" in key:         return key.replace("x_out", "fc_proj_out")     if "x_emb" in key:         return key.repla...

[View in documentation](convert_jukebox.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...    return key.replace("prime_state_ln", "encoder.final_layer_norm")     if ".ln" in key:         return key.replace...

[View in documentation](convert_jukebox.py_docs.md)

### `fix_jukebox_keys`

Occurrences: 2

Context: ...ce("x_emb", "embed_tokens")      return key   def fix_jukebox_keys(state_dict, model_state_dict, key_prefix, mapping...

[View in documentation](convert_jukebox.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._name.split("/")[-1]]      config = JukeboxConfig.from_pretrained(model_name)     model = JukeboxModel(config)     ...

[View in documentation](convert_jukebox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   PREFIX = "https://openaipublic.azuree...

[View in documentation](convert_jukebox.py_docs.md)

### `json`

Occurrences: 3

Context: ...rt Jukebox checkpoints"""  import argparse import json import os from pathlib import Path  import reques...

[View in documentation](convert_jukebox.py_docs.md)

### `key_prefix`

Occurrences: 6

Context: ...ef fix_jukebox_keys(state_dict, model_state_dict, key_prefix, mapping):     new_dict = {}     import re      r...

[View in documentation](convert_jukebox.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...".ln" in key:         return key.replace(".ln", ".layer_norm")     if "_ln" in key:         return key.replace...

[View in documentation](convert_jukebox.py_docs.md)

### `level_blocks`

Occurrences: 12

Context: ...coder_block_conv_in = re.compile(r"encoders.(\d*).level_blocks.(\d*).model.(\d*).(\d).(bias|weight)")     re_enc...

[View in documentation](convert_jukebox.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...       return key.replace("prime_x_out", "encoder.lm_head")     if "prior.x_out" in key:         return key...

[View in documentation](convert_jukebox.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...e_state_dict = weight_dict.pop(0)     model.vqvae.load_state_dict(vqvae_state_dict)     for i in range(len(weight_d...

[View in documentation](convert_jukebox.py_docs.md)

### `logging`

Occurrences: 3

Context: ...nfig, JukeboxModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_jukebox.py_docs.md)

### `metadata_embedding`

Occurrences: 1

Context: ...b." in key:         return key.replace("y_emb.", "metadata_embedding.")      if "x_emb.emb." in key:         key = key...

[View in documentation](convert_jukebox.py_docs.md)

### `model_name`

Occurrences: 7

Context: ...   @torch.no_grad() def convert_openai_checkpoint(model_name=None, pytorch_dump_folder_path=None):     """    ...

[View in documentation](convert_jukebox.py_docs.md)

### `model_state_dict`

Occurrences: 4

Context: ...    return key   def fix_jukebox_keys(state_dict, model_state_dict, key_prefix, mapping):     new_dict = {}     impo...

[View in documentation](convert_jukebox.py_docs.md)

### `model_to_convert`

Occurrences: 2

Context: ...ile.split('/')[-1]}", "wb").write(r.content)      model_to_convert = MODEL_MAPPING[model_name.split("/")[-1]]      c...

[View in documentation](convert_jukebox.py_docs.md)

### `new_dic`

Occurrences: 8

Context: ...('/')[-1]}", weights_only=True)["model"]          new_dic = {}         for k in old_dic:             if k.e...

[View in documentation](convert_jukebox.py_docs.md)

### `new_dict`

Occurrences: 3

Context: ...dict, model_state_dict, key_prefix, mapping):     new_dict = {}     import re      re_encoder_block_conv_in ...

[View in documentation](convert_jukebox.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...w_dict[key] = value      return new_dict   @torch.no_grad() def convert_openai_checkpoint(model_name=None, ...

[View in documentation](convert_jukebox.py_docs.md)

### `old_dic`

Occurrences: 6

Context: ...dict_name in enumerate(model_to_convert):         old_dic = torch.load(f"{pytorch_dump_folder_path}/{dict_n...

[View in documentation](convert_jukebox.py_docs.md)

### `original_key`

Occurrences: 33

Context: ...s.(\d*).cond.model.(\d*).(bias|weight)")      for original_key, value in state_dict.items():         # rename vq...

[View in documentation](convert_jukebox.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory.",     )     args = parser.parse_args()     convert_openai_checkpoint(args.model_name, ...

[View in documentation](convert_jukebox.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ts"""  import argparse import json import os from pathlib import Path  import requests import torch  from t...

[View in documentation](convert_jukebox.py_docs.md)

### `prime_prior`

Occurrences: 2

Context: ...itioner_blocks.0", "conditioner_blocks")      if "prime_prior" in key:         key = key.replace("prime_prior",...

[View in documentation](convert_jukebox.py_docs.md)

### `prime_state_ln`

Occurrences: 2

Context: ...y.replace("0.x_emb.emb", "embed_tokens")      if "prime_state_ln" in key:         return key.replace("prime_state_...

[View in documentation](convert_jukebox.py_docs.md)

### `prime_state_proj`

Occurrences: 2

Context: ...return key.replace("_ln", "_layer_norm")      if "prime_state_proj" in key:         return key.replace("prime_state_...

[View in documentation](convert_jukebox.py_docs.md)

### `prime_x_out`

Occurrences: 2

Context: ...ce("prime_state_proj", "encoder.proj_in")     if "prime_x_out" in key:         return key.replace("prime_x_out"...

[View in documentation](convert_jukebox.py_docs.md)

### `proj_in`

Occurrences: 3

Context: ...  return key.replace("prime_state_proj", "encoder.proj_in")     if "prime_x_out" in key:         return key...

[View in documentation](convert_jukebox.py_docs.md)

### `proj_out`

Occurrences: 1

Context: ...= f"encoders.{groups[0]}.level_blocks.{groups[1]}.proj_out.{groups[-1]}"             key = re_encoder_block_...

[View in documentation](convert_jukebox.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 11

Context: ...() def convert_openai_checkpoint(model_name=None, pytorch_dump_folder_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_jukebox.py_docs.md)

### `re_decoder_block_conv_out`

Occurrences: 4

Context: ...vel_blocks.(\d*).model.(\d*).(bias|weight)")      re_decoder_block_conv_out = re.compile(r"decoders.(\d*).level_blocks.(\d*)....

[View in documentation](convert_jukebox.py_docs.md)

### `re_decoder_block_proj_in`

Occurrences: 4

Context: ....model.(\d*).model.(\d*).(bias|weight)"     )     re_decoder_block_proj_in = re.compile(r"decoders.(\d*).level_blocks.(\d*)....

[View in documentation](convert_jukebox.py_docs.md)

### `re_decoder_block_resnet`

Occurrences: 4

Context: ...blocks.(\d*).model.(\d*).(\d).(bias|weight)")     re_decoder_block_resnet = re.compile(         r"decoders.(\d*).level_bloc...

[View in documentation](convert_jukebox.py_docs.md)

### `re_encoder_block_conv_in`

Occurrences: 4

Context: ...x, mapping):     new_dict = {}     import re      re_encoder_block_conv_in = re.compile(r"encoders.(\d*).level_blocks.(\d*)....

[View in documentation](convert_jukebox.py_docs.md)

### `re_encoder_block_proj_out`

Occurrences: 4

Context: ....model.(\d*).model.(\d*).(bias|weight)"     )     re_encoder_block_proj_out = re.compile(r"encoders.(\d*).level_blocks.(\d*)....

[View in documentation](convert_jukebox.py_docs.md)

### `re_encoder_block_resnet`

Occurrences: 4

Context: ...blocks.(\d*).model.(\d*).(\d).(bias|weight)")     re_encoder_block_resnet = re.compile(         r"encoders.(\d*).level_bloc...

[View in documentation](convert_jukebox.py_docs.md)

### `re_new_key`

Occurrences: 18

Context: ...= int(groups[2]) * 2 + int(groups[3])             re_new_key = f"encoders.{groups[0]}.level_blocks.{groups[1]}...

[View in documentation](convert_jukebox.py_docs.md)

### `re_prior_cond_conv_out`

Occurrences: 4

Context: ...vel_blocks.(\d*).model.(\d*).(bias|weight)")      re_prior_cond_conv_out = re.compile(r"conditioner_blocks.(\d*).cond.mode...

[View in documentation](convert_jukebox.py_docs.md)

### `re_prior_cond_proj_in`

Occurrences: 4

Context: ....model.(\d*).model.(\d*).(bias|weight)"     )     re_prior_cond_proj_in = re.compile(r"conditioner_blocks.(\d*).cond.mode...

[View in documentation](convert_jukebox.py_docs.md)

### `re_prior_cond_resnet`

Occurrences: 4

Context: ...s.(\d*).cond.model.(\d*).(\d).(bias|weight)")     re_prior_cond_resnet = re.compile(         r"conditioner_blocks.(\d*)....

[View in documentation](convert_jukebox.py_docs.md)

### `regex_match`

Occurrences: 18

Context: ...lock_conv_in.fullmatch(original_key):             regex_match = re_encoder_block_conv_in.match(original_key)   ...

[View in documentation](convert_jukebox.py_docs.md)

### `replace_key`

Occurrences: 2

Context: ..."5b_lyrics/prior_level_2.pth.tar",     ], }   def replace_key(key):     if key.endswith(".model.1.bias") and le...

[View in documentation](convert_jukebox.py_docs.md)

### `requests`

Occurrences: 2

Context: ...t json import os from pathlib import Path  import requests import torch  from transformers import JukeboxCon...

[View in documentation](convert_jukebox.py_docs.md)

### `resnet_block`

Occurrences: 9

Context: ...[1]}.downsample_block.{block_index}."             resnet_block = f"resnet_block.{groups[-3]}.conv1d_{conv_index}...

[View in documentation](convert_jukebox.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...l_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)      return weight_dict...

[View in documentation](convert_jukebox.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   PREFIX ...

[View in documentation](convert_jukebox.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...d_tokens")      return key   def fix_jukebox_keys(state_dict, model_state_dict, key_prefix, mapping):     new_...

[View in documentation](convert_jukebox.py_docs.md)

### `torch`

Occurrences: 3

Context: ... from pathlib import Path  import requests import torch  from transformers import JukeboxConfig, JukeboxM...

[View in documentation](convert_jukebox.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...b import Path  import requests import torch  from transformers import JukeboxConfig, JukeboxModel from transform...

[View in documentation](convert_jukebox.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers import JukeboxConfig, JukeboxModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_jukebox.py_docs.md)

### `upsample_block`

Occurrences: 5

Context: ...= f"decoders.{groups[0]}.level_blocks.{groups[1]}.upsample_block.{block_index}.{groups[-1]}"             key = re_...

[View in documentation](convert_jukebox.py_docs.md)

### `vqvae_state_dict`

Occurrences: 2

Context: ...mapping)         weight_dict.append(new_dic)      vqvae_state_dict = weight_dict.pop(0)     model.vqvae.load_state_d...

[View in documentation](convert_jukebox.py_docs.md)

### `weight_dict`

Occurrences: 6

Context: ...model_name)     model = JukeboxModel(config)      weight_dict = []     mapping = {}     for i, dict_name in enu...

[View in documentation](convert_jukebox.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ch_dump_folder_path}/{dict_name.split('/')[-1]}", weights_only=True)["model"]          new_dic = {}         for ...

[View in documentation](convert_jukebox.py_docs.md)

### `x_emb`

Occurrences: 4

Context: ...replace("y_emb.", "metadata_embedding.")      if "x_emb.emb." in key:         key = key.replace("0.x_emb....

[View in documentation](convert_jukebox.py_docs.md)

### `x_out`

Occurrences: 2

Context: ...e("prime_x_out", "encoder.lm_head")     if "prior.x_out" in key:         return key.replace("x_out", "fc_...

[View in documentation](convert_jukebox.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...    return key.replace(".k", ".codebook")     if "y_emb." in key:         return key.replace("y_emb.", "m...

[View in documentation](convert_jukebox.py_docs.md)

