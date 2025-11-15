# Keywords: convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py

**File**: `src/transformers/models/nllb_moe/convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py`
**Keywords extracted**: 58

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `NllbMoeConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import NllbMoeConfig, NllbMoeModel from transformers.utils import WEIG...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `NllbMoeModel`

Occurrences: 2

Context: ...mport nn  from transformers import NllbMoeConfig, NllbMoeModel from transformers.utils import WEIGHTS_INDEX_NAME...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `WEIGHTS_INDEX_NAME`

Occurrences: 2

Context: ...nfig, NllbMoeModel from transformers.utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME   def remove_ignore_keys_(state_dic...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--nllb_moe_checkpoint_path",         de...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os  import torch from torch im...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `arthur_huggingface_co`

Occurrences: 2

Context: ...nllb_moe_checkpoint_path",         default="/home/arthur_huggingface_co/fairseq/weights/checkpoints/model_moe_54b/checkpo...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `cross_attention`

Occurrences: 1

Context: ...            key = key.replace(".encoder_attn.", ".cross_attention.")         if "encoder_attn_layer_norm" in key:  ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `cross_attention_layer_norm`

Occurrences: 1

Context: ...    key = key.replace("encoder_attn_layer_norm", "cross_attention_layer_norm")         if "final_layer_norm" in key:          ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ... "facebook/nllb-200-3.3B", encoder_sparse_step=4, decoder_sparse_step=4, num_experts=128     )     config.save_pretrain...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `dump_path`

Occurrences: 8

Context: ...ct   def shard_on_the_fly(switch_checkpoint_path, dump_path, num_experts, dtype, weights_name: str = WEIGHTS_...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `element_size`

Occurrences: 1

Context: ...              expert_state[list(expert_state)[0]].element_size()             )      # Add the last block     sav...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...eight",         "_float_tensor",         "encoder.embed_positions._float_tensor",         "decoder.embed_positions....

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...eights["shared.weight"] = shared_weights["decoder.embed_tokens.weight"]     sharded_state_dicts.append(shared_we...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ... = key.replace(".fc1.", ".ffn.fc1.")         if ".encoder_attn." in key:             key = key.replace(".encoder...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ....encoder_attn.", ".cross_attention.")         if "encoder_attn_layer_norm" in key:             key = key.replace("encoder_a...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `encoder_sparse_step`

Occurrences: 1

Context: ...rom_pretrained(         "facebook/nllb-200-3.3B", encoder_sparse_step=4, decoder_sparse_step=4, num_experts=128     )  ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... []     total_size = 0     os.makedirs(dump_path, exist_ok=True)      for expert in range(num_experts):     ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `expert_idx`

Occurrences: 3

Context: ...n lin_layer   def rename_fairseq_keys(state_dict, expert_idx=None):     new_dict = {}     for old_key in state...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `expert_path`

Occurrences: 3

Context: ...e)      for expert in range(num_experts):         expert_path = switch_checkpoint_path + f"-rank-{expert}.pt"  ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `expert_state`

Occurrences: 9

Context: ...      if os.path.isfile(expert_path):             expert_state = torch.load(expert_path, weights_only=True)["mod...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `ff_layer_norm`

Occurrences: 1

Context: ...           key = key.replace("final_layer_norm", "ff_layer_norm")         new_dict[key] = state_dict[old_key]    ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ..._norm", "cross_attention_layer_norm")         if "final_layer_norm" in key:             key = key.replace("final_lay...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...    args.dtype,     )      config = NllbMoeConfig.from_pretrained(         "facebook/nllb-200-3.3B", encoder_sparse...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...S_NAME   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version",         "decoder.v...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 2

Context: ...tations under the License. import argparse import json import os  import torch from torch import nn  fro...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `make_linear_from_emb`

Occurrences: 1

Context: ...gnore_keys:         state_dict.pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `moe_layer`

Occurrences: 4

Context: ... in state_dict:         key = old_key         if "moe_layer.experts." in key:             if expert_idx is no...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `new_dict`

Occurrences: 3

Context: ...me_fairseq_keys(state_dict, expert_idx=None):     new_dict = {}     for old_key in state_dict:         key =...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `nllb_moe_checkpoint_path`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--nllb_moe_checkpoint_path",         default="/home/arthur_huggingface_co/fa...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...ard_on_the_fly(switch_checkpoint_path, dump_path, num_experts, dtype, weights_name: str = WEIGHTS_NAME):     sh...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...dict, expert_idx=None):     new_dict = {}     for old_key in state_dict:         key = old_key         if "...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...        "model.decoder.version",         "decoder.output_projection.weight",         "_float_tensor",         "encode...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e output pytorch model.",     )     args = parser.parse_args()     metadata, index = shard_on_the_fly(        ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...saved model")     parser.add_argument(         "--pytorch_dump_folder_path",         default="/home/arthur_huggingface_co/fa...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 3

Context: ...ils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `rename_fairseq_keys`

Occurrences: 3

Context: ...data = emb.weight.data     return lin_layer   def rename_fairseq_keys(state_dict, expert_idx=None):     new_dict = {}  ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `save_path`

Occurrences: 6

Context: ...me_fairseq_keys(expert_state, expert)             save_path = os.path.join(                 dump_path, weight...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...r_sparse_step=4, num_experts=128     )     config.save_pretrained(args.pytorch_dump_folder_path)     model = NllbMo...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `shard_file`

Occurrences: 3

Context: ... shard in enumerate(sharded_state_dicts):         shard_file = weights_name.replace(".bin", f"-{idx + 1:05d}-o...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `shard_on_the_fly`

Occurrences: 2

Context: ...] = state_dict[old_key]     return new_dict   def shard_on_the_fly(switch_checkpoint_path, dump_path, num_experts, d...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `sharded_state_dicts`

Occurrences: 9

Context: ...ts, dtype, weights_name: str = WEIGHTS_NAME):     sharded_state_dicts = []     total_size = 0     os.makedirs(dump_path...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `shared_weights`

Occurrences: 9

Context: ...rded_state_dicts) + 1:05d}-of-???.bin")     )     shared_weights = torch.load(switch_checkpoint_path + "-shared.pt...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ... f:         content = json.dumps(index, indent=2, sort_keys=True) + "\n"         f.write(content)      return...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...NDEX_NAME, WEIGHTS_NAME   def remove_ignore_keys_(state_dict):     ignore_keys = [         "encoder.version", ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `switch_checkpoint_path`

Occurrences: 3

Context: ...d_key]     return new_dict   def shard_on_the_fly(switch_checkpoint_path, dump_path, num_experts, dtype, weights_name: str...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `temp_filename`

Occurrences: 2

Context: ...}-of-{len(sharded_state_dicts):05d}.bin")         temp_filename = os.path.join(dump_path, weights_name.replace("....

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...se. import argparse import json import os  import torch from torch import nn  from transformers import Nl...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `total_size`

Occurrences: 4

Context: ...= WEIGHTS_NAME):     sharded_state_dicts = []     total_size = 0     os.makedirs(dump_path, exist_ok=True)    ...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport os  import torch from torch import nn  from transformers import NllbMoeConfig, NllbMoeModel from transform...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers import NllbMoeConfig, NllbMoeModel from transformers.utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME   def rem...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...pop(k, None)   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `weight_map`

Occurrences: 4

Context: ..._path)     # Otherwise, let's build the index     weight_map = {}     for idx, shard in enumerate(sharded_stat...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `weights_name`

Occurrences: 7

Context: ...h_checkpoint_path, dump_path, num_experts, dtype, weights_name: str = WEIGHTS_NAME):     sharded_state_dicts = [...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...           expert_state = torch.load(expert_path, weights_only=True)["model"]             remove_ignore_keys_(ex...

[View in documentation](convert_nllb_moe_sharded_original_checkpoint_to_pytorch.py_docs.md)

