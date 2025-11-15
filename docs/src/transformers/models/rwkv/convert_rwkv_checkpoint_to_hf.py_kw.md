# Keywords: convert_rwkv_checkpoint_to_hf.py

**File**: `src/transformers/models/rwkv/convert_rwkv_checkpoint_to_hf.py`
**Keywords extracted**: 60

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 2

Context: ..._state_dict_into_shards  from transformers import AutoModelForCausalLM, AutoTokenizer, PreTrainedTokenizerFast, RwkvConf...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...s  from transformers import AutoModelForCausalLM, AutoTokenizer, PreTrainedTokenizerFast, RwkvConfig from transfo...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `BlinkDL`

Occurrences: 1

Context: ...er the License. """Convert a RWKV checkpoint from BlinkDL to the Hugging Face format."""  import argparse i...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, PreTrainedTokenizerFast, RwkvConfig from transformers.modeling_utils impo...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...   # 5. Clean up shards (for some reason the file PyTorch saves take the same space as the whole state_dict...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `RwkvConfig`

Occurrences: 2

Context: ...CausalLM, AutoTokenizer, PreTrainedTokenizerFast, RwkvConfig from transformers.modeling_utils import WEIGHTS_I...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... break         if size is None:             raise ValueError("Could not infer the size, please provide it with...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `WEIGHTS_INDEX_NAME`

Occurrences: 2

Context: ...wkvConfig from transformers.modeling_utils import WEIGHTS_INDEX_NAME   NUM_HIDDEN_LAYERS_MAPPING = {     "169M": 12,  ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--repo_id", default=None, type=str, req...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...om BlinkDL to the Hugging Face format."""  import argparse import gc import json import os import re  import...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `checkpoint_file`

Occurrences: 6

Context: ...onvert_rmkv_checkpoint_to_hf_format(     repo_id, checkpoint_file, output_dir, size=None, tokenizer_file=None, push...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `convert_rmkv_checkpoint_to_hf_format`

Occurrences: 2

Context: ...e_dict[name] = weight     return state_dict   def convert_rmkv_checkpoint_to_hf_format(     repo_id, checkpoint_file, output_dir, size=N...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...": 2560,     "7B": 4096,     "14B": 5120, }   def convert_state_dict(state_dict):     state_dict_keys = list(state_dic...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...", r"blocks.\1.attention", name)         # ffn -> feed_forward         name = re.sub(r"blocks\.(\d+)\.ffn", r"bl...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `filename_to_tensors`

Occurrences: 1

Context: ... index = None     for tensors in state_dict_split.filename_to_tensors.values():         shards = {tensor: state_dict[te...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ab_size = 50277         tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neox-20b")     else:         toke...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...port re  import torch from huggingface_hub import hf_hub_download, split_torch_state_dict_into_shards  from transfo...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...n_layers=NUM_HIDDEN_LAYERS_MAPPING[size],         hidden_size=HIDDEN_SIZE_MAPPING[size],     )     config.save_...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport json import os import re  import torch from huggingface_hub import hf_hub_download, split_torch_state_dict_in...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `is_sharded`

Occurrences: 1

Context: ...r] for tensor in tensors}     if state_dict_split.is_sharded:         index = {             "metadata": state_...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `json`

Occurrences: 2

Context: ...Face format."""  import argparse import gc import json import os import re  import torch from huggingfac...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...int_file)     state_dict = torch.load(model_file, map_location="cpu", weights_only=True)     state_dict = conver...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `max_shard_size`

Occurrences: 1

Context: ...output_dir)         model.push_to_hub(model_name, max_shard_size="2GB")         tokenizer.push_to_hub(model_name) ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `model_file`

Occurrences: 2

Context: .... Download model file then convert state_dict     model_file = hf_hub_download(repo_id, checkpoint_file)     s...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...ize=None, tokenizer_file=None, push_to_hub=False, model_name=None ):     # 1. If possible, build the tokenizer...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rainedTokenizerFast, RwkvConfig from transformers.modeling_utils import WEIGHTS_INDEX_NAME   NUM_HIDDEN_LAYERS_MAP...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...wkvConfig(         vocab_size=vocab_size,         num_hidden_layers=NUM_HIDDEN_LAYERS_MAPPING[size],         hidden_s...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `output_dir`

Occurrences: 10

Context: ...point_to_hf_format(     repo_id, checkpoint_file, output_dir, size=None, tokenizer_file=None, push_to_hub=Fals...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ername / organization.",     )      args = parser.parse_args()     convert_rmkv_checkpoint_to_hf_format(      ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `possible_sizes`

Occurrences: 4

Context: ...rained(output_dir)      # 2. Build the config     possible_sizes = list(NUM_HIDDEN_LAYERS_MAPPING.keys())     if s...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `pre_ln`

Occurrences: 2

Context: ....replace("emb.", "embeddings.")         # ln_0 -> pre_ln (only present at block 0)         if name.startsw...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...file, output_dir, size=None, tokenizer_file=None, push_to_hub=False, model_name=None ):     # 1. If possible, b...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...t   def convert_rmkv_checkpoint_to_hf_format(     repo_id, checkpoint_file, output_dir, size=None, tokenize...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `save_index_file`

Occurrences: 2

Context: ..., shard_file))      if index is not None:         save_index_file = os.path.join(output_dir, WEIGHTS_INDEX_NAME)   ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...        vocab_size = len(tokenizer)     tokenizer.save_pretrained(output_dir)      # 2. Build the config     possib...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `shard_file`

Occurrences: 5

Context: ...dict_split.tensor_to_filename,         }      for shard_file, shard in shards.items():         torch.save(shar...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `shard_files`

Occurrences: 2

Context: ...till have converted the model."         )         shard_files = list(shards.keys())          del state_dict    ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...            content = json.dumps(index, indent=2, sort_keys=True) + "\n"             f.write(content)        ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `split_torch_state_dict_into_shards`

Occurrences: 2

Context: ...orch from huggingface_hub import hf_hub_download, split_torch_state_dict_into_shards  from transformers import AutoModelForCausalLM, A...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `state_dict`

Occurrences: 16

Context: ...4096,     "14B": 5120, }   def convert_state_dict(state_dict):     state_dict_keys = list(state_dict.keys())  ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 2

Context: ...5120, }   def convert_state_dict(state_dict):     state_dict_keys = list(state_dict.keys())     for name in state_d...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `state_dict_split`

Occurrences: 5

Context: ...tate_dict)      # 4. Split in shards and save     state_dict_split = split_torch_state_dict_into_shards(state_dict) ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Push to the Hub the converted mod...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `tensor_to_filename`

Occurrences: 1

Context: ...adata,             "weight_map": state_dict_split.tensor_to_filename,         }      for shard_file, shard in shards.i...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_k`

Occurrences: 3

Context: ....ffn", r"blocks.\1.feed_forward", name)         # time_mix_k -> time_mix_key and reshape         if name.endsw...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_key`

Occurrences: 3

Context: ...s.\1.feed_forward", name)         # time_mix_k -> time_mix_key and reshape         if name.endswith(".time_mix_k...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_r`

Occurrences: 3

Context: ...place(".time_mix_v", ".time_mix_value")         # time_mix_r -> time_mix_key and reshape         if name.endsw...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_receptance`

Occurrences: 1

Context: ...             name = name.replace(".time_mix_r", ".time_mix_receptance")          if name != "head.weight":             ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_v`

Occurrences: 3

Context: ...replace(".time_mix_k", ".time_mix_key")         # time_mix_v -> time_mix_value and reshape         if name.end...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `time_mix_value`

Occurrences: 2

Context: ..._mix_k", ".time_mix_key")         # time_mix_v -> time_mix_value and reshape         if name.endswith(".time_mix_v...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 8

Context: ... repo_id, checkpoint_file, output_dir, size=None, tokenizer_file=None, push_to_hub=False, model_name=None ):     #...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...import gc import json import os import re  import torch from huggingface_hub import hf_hub_download, spli...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ownload, split_torch_state_dict_into_shards  from transformers import AutoModelForCausalLM, AutoTokenizer, PreTr...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ...kenizer, PreTrainedTokenizerFast, RwkvConfig from transformers.modeling_utils import WEIGHTS_INDEX_NAME   NUM_HIDDEN_LAYERS_MAP...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ded, we will use the default tokenizer.")         vocab_size = 50277         tokenizer = AutoTokenizer.from_pr...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...etadata": state_dict_split.metadata,             "weight_map": state_dict_split.tensor_to_filename,         } ...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...dict = torch.load(model_file, map_location="cpu", weights_only=True)     state_dict = convert_state_dict(state_d...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

### `which`

Occurrences: 1

Context: ...None, type=str, required=True, help="Repo ID from which to pull the checkpoint."     )     parser.add_arg...

[View in documentation](convert_rwkv_checkpoint_to_hf.py_docs.md)

