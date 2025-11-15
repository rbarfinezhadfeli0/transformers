# Keywords: convert_bloom_original_checkpoint_to_pytorch.py

**File**: `src/transformers/models/bloom/convert_bloom_original_checkpoint_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `BigScience`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert BigScience BLOOM checkpoint."""  import argparse import json...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `BloomConfig`

Occurrences: 5

Context: ...import re  import torch  from transformers import BloomConfig, BloomModel from transformers.file_utils import C...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `BloomModel`

Occurrences: 2

Context: ...port torch  from transformers import BloomConfig, BloomModel from transformers.file_utils import CONFIG_NAME, ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 3

Context: ...g, BloomModel from transformers.file_utils import CONFIG_NAME, WEIGHTS_NAME from transformers.utils import logg...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `ColumnParallel`

Occurrences: 2

Context: ...wParallelLinear in Megatron-Deepspeed, others are ColumnParallel                             cat_dim = 1 if any(te...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `DeepSpeed`

Occurrences: 3

Context: ..._name_mapping(key, file):     """Convert Megatron-DeepSpeed TP/PP weights mapping in transformers PP only""" ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...der_path + "/" + CONFIG_NAME         print(f"Save PyTorch model to {pytorch_weights_dump_path} with dtype {...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `RowParallelLinear`

Occurrences: 2

Context: ...e:                             # Some weights are RowParallelLinear in Megatron-Deepspeed, others are ColumnParallel ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...(dtype))     if bit_search is None:         raise ValueError(f"`dtype` is not a valid dtype: {dtype}.")     bi...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--bloom_checkpoint_path",         defau...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...""Convert BigScience BLOOM checkpoint."""  import argparse import json import os import re  import torch  fr...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `bit_search`

Occurrences: 3

Context: ... if dtype == torch.bool:         return 1 / 8     bit_search = re.search(r"[^\d](\d+)$", str(dtype))     if bi...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `bit_size`

Occurrences: 2

Context: ...or(f"`dtype` is not a valid dtype: {dtype}.")     bit_size = int(bit_search.groups()[0])     return bit_size...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `bloom_checkpoint_path`

Occurrences: 7

Context: ... 8   def convert_bloom_checkpoint_to_pytorch(     bloom_checkpoint_path, bloom_config_file, pytorch_dump_folder_path, sha...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `bloom_config_file`

Occurrences: 5

Context: ...checkpoint_to_pytorch(     bloom_checkpoint_path, bloom_config_file, pytorch_dump_folder_path, shard_model, pretraini...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `cat_dim`

Occurrences: 4

Context: ...rs are ColumnParallel                             cat_dim = 1 if any(text in key for text in WEIGHTS_WITH_R...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `convert_bloom_checkpoint_to_pytorch`

Occurrences: 2

Context: ...earch.groups()[0])     return bit_size // 8   def convert_bloom_checkpoint_to_pytorch(     bloom_checkpoint_path, bloom_config_file, py...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...del         os.makedirs(pytorch_dump_folder_path, exist_ok=True)         pytorch_weights_dump_path = pytorch...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `f_name`

Occurrences: 4

Context: ...              # load all TP files                 f_name = file.replace("model_00", f"model_0{i}")        ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `file_names`

Occurrences: 10

Context: ...e(bloom_config_file)      if shard_model:         file_names = os.listdir(bloom_checkpoint_path)         file_...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ... import BloomConfig, BloomModel from transformers.file_utils import CONFIG_NAME, WEIGHTS_NAME from transformer...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...omConfig()     else:         config = BloomConfig.from_json_file(bloom_config_file)      if shard_model:         f...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `get_dtype_size`

Occurrences: 2

Context: ... -= 3     return f"h.{layer_number}." + key   def get_dtype_size(dtype):     if dtype == torch.bool:         retur...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `index_dict`

Occurrences: 5

Context: ...ayer") and "model_00" in s, file_names))          index_dict = {"weight_map": {}, "metadata": {}}         tota...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...ight",     "word_embeddings_layernorm.bias",     "input_layernorm.weight",     "input_layernorm.bias",     "post_at...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...ence BLOOM checkpoint."""  import argparse import json import os import re  import torch  from transform...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `json_config`

Occurrences: 2

Context: ....json"), "w", encoding="utf-8") as f:             json_config = json.dumps(index_dict, indent=2, sort_keys=True...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `layer_name_mapping`

Occurrences: 3

Context: ...ight",     "self_attention.dense.weight", ]   def layer_name_mapping(key, file):     """Convert Megatron-DeepSpeed TP/...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `layer_number`

Occurrences: 3

Context: ...ame_map[key]      # Handle transformer blocks     layer_number = int(re.match(r".*layer_(\d*).*", file)[1])     ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `layer_rename_map`

Occurrences: 3

Context: ...PP only"""     # Handle first and last layers     layer_rename_map = {         "word_embeddings.weight": "word_embed...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `ln_f`

Occurrences: 4

Context: ...n.dense.bias",     "mlp.dense_4h_to_h.bias",     "ln_f.weight",     "ln_f.bias", ]  WEIGHTS_WITH_ROW_PAR...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... / pretraining_tp              other_keys = model.load_state_dict(tensors, strict=False)             assert not oth...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...NAME, WEIGHTS_NAME from transformers.utils import logging   logging.set_verbosity_info()  WEIGHTS_TO_AVERAG...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...load(os.path.join(bloom_checkpoint_path, f_name), map_location="cpu", weights_only=True)                  # Rena...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 10

Context: ..., "metadata": {}}         total_size = 0          missing_keys = None          config = BloomConfig()          f...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `other_keys`

Occurrences: 5

Context: ...key] = tensors[key] / pretraining_tp              other_keys = model.load_state_dict(tensors, strict=False)   ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...model in Megatron-LM \n",     )     args = parser.parse_args()     convert_bloom_checkpoint_to_pytorch(       ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...yernorm.weight",     "input_layernorm.bias",     "post_attention_layernorm.weight",     "post_attention_layernorm.bias",    ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `pretraining_tp`

Occurrences: 7

Context: ...nfig_file, pytorch_dump_folder_path, shard_model, pretraining_tp ):     # Construct model     if bloom_config_file...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 5

Context: ...        )          config = BloomConfig()         pytorch_config_dump_path = pytorch_dump_folder_path + "/" + CONFIG_NAME   ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...ch(     bloom_checkpoint_path, bloom_config_file, pytorch_dump_folder_path, shard_model, pretraining_tp ):     # Construct m...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model_`

Occurrences: 2

Context: ...  pytorch_dump_folder_path,                     f"pytorch_model_{str(j + 1).zfill(5)}-of-{str(len(file_names)).zfi...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...(pytorch_dump_folder_path, exist_ok=True)         pytorch_weights_dump_path = pytorch_dump_folder_path + "/" + WEIGHTS_NAME  ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...eight",     "post_attention_layernorm.bias",     "self_attention.dense.bias",     "mlp.dense_4h_to_h.bias",     "l...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()  WEIGHTS_TO_AVERAGE_ENDSWITH = [     "word_embe...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `shard_model`

Occurrences: 4

Context: ...ath, bloom_config_file, pytorch_dump_folder_path, shard_model, pretraining_tp ):     # Construct model     if b...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...   json_config = json.dumps(index_dict, indent=2, sort_keys=True) + "\n"             f.write(json_config)    ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...= model.to(config.dtype)         torch.save(model.state_dict(), pytorch_weights_dump_path)         print(f"Sav...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--shard_model",         action="store_true",         help="An optional setting to shard the ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `sync_layer_norms`

Occurrences: 2

Context: ...science-workshop/Megatron-DeepSpeed/blob/olruwase/sync_layer_norms/megatron/training.py#L425)                       ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...ncoding="utf-8") as f:             f.write(config.to_json_string())         with open(os.path.join(pytorch_dump_fo...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ... argparse import json import os import re  import torch  from transformers import BloomConfig, BloomModel...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `total_size`

Occurrences: 4

Context: ...dict = {"weight_map": {}, "metadata": {}}         total_size = 0          missing_keys = None          config ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...port json import os import re  import torch  from transformers import BloomConfig, BloomModel from transformers....

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `transformers.file_utils`

Occurrences: 1

Context: ... transformers import BloomConfig, BloomModel from transformers.file_utils import CONFIG_NAME, WEIGHTS_NAME from transformer...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ....file_utils import CONFIG_NAME, WEIGHTS_NAME from transformers.utils import logging   logging.set_verbosity_info()  WE...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ..., strict=False)             assert not other_keys.unexpected_keys, f"The keys {other_keys.unexpected_keys} are unex...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `weight_map`

Occurrences: 3

Context: ...el_00" in s, file_names))          index_dict = {"weight_map": {}, "metadata": {}}         total_size = 0     ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...oom_checkpoint_path, f_name), map_location="cpu", weights_only=True)                  # Rename keys in the trans...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...and last layers     layer_rename_map = {         "word_embeddings.weight": "word_embeddings.weight",         "word_...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings_layernorm`

Occurrences: 4

Context: ...sity_info()  WEIGHTS_TO_AVERAGE_ENDSWITH = [     "word_embeddings_layernorm.weight",     "word_embeddings_layernorm.bias",   ...

[View in documentation](convert_bloom_original_checkpoint_to_pytorch.py_docs.md)

