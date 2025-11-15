# Keywords: convert_opt_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/opt/convert_opt_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 50

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OPTConfig`

Occurrences: 3

Context: ...port Path  import torch  from transformers import OPTConfig, OPTModel from transformers.utils import logging ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...eckpoint."""  import argparse from pathlib import Path  import torch  from transformers import OPTConfig...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--hf_config", d...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `SequeuceParallelTransformerBlock`

Occurrences: 1

Context: ...             assert depth % 3 == 0             # `SequeuceParallelTransformerBlock` has QKV weight is separated in K,V,Q despite the...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--fairseq_path",         type=str,     ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...he License. """Convert OPT checkpoint."""  import argparse from pathlib import Path  import torch  from tran...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...ogging.get_logger(__name__)   def load_checkpoint(checkpoint_path):     """Checkpoint path should end in model.pt""...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_opt_checkpoint`

Occurrences: 2

Context: ...del sd[key]      return sd   @torch.no_grad() def convert_opt_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ... results     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq_path`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--fairseq_path",         type=str,         help=(             "p...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...t",         "decoder.layer_norm.weight": "decoder.final_layer_norm.weight",         "decoder.layer_norm.bias": "deco...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...if config is not None:         config = OPTConfig.from_pretrained(config)     else:         config = OPTConfig()   ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_checkpoint(checkpoint_path):...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...utput PyTorch model.")     parser.add_argument("--hf_config", default=None, type=str, help="Define HF config....

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_name`

Occurrences: 2

Context: ...key.replace(".qkv_proj.", ".q_proj.")             k_name = key.replace(".qkv_proj.", ".k_proj.")          ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...             k_name = key.replace(".qkv_proj.", ".k_proj.")             v_name = key.replace(".qkv_proj.",...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `keys_to_delete`

Occurrences: 2

Context: ...True)["model"]      # pop unnecessary weights     keys_to_delete = [         "decoder.version",         "decoder.o...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `keys_to_rename`

Occurrences: 2

Context: ...       if key in sd:             sd.pop(key)      keys_to_rename = {         "decoder.project_in_dim.weight": "dec...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...": "decoder.project_out.weight",         "decoder.layer_norm.weight": "decoder.final_layer_norm.weight",      ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_checkpoint`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_checkpoint(checkpoint_path):     """Checkpoint path should e...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... model = OPTModel(config).half().eval()     model.load_state_dict(state_dict)      # Check results     Path(pytorch...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PTConfig, OPTModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 2

Context: ... model.pt"""     sd = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     if "model" in sd:  ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...er.final_layer_norm.bias",     }     for old_key, new_key in keys_to_rename.items():         if old_key in ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...v             del sd[key]      return sd   @torch.no_grad() def convert_opt_checkpoint(checkpoint_path, pyt...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...": "decoder.final_layer_norm.bias",     }     for old_key, new_key in keys_to_rename.items():         if ol...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `opt_metasq`

Occurrences: 1

Context: ...            " https://huggingface.co/models?other=opt_metasq"         ),     )     parser.add_argument("--pyto...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...e = [         "decoder.version",         "decoder.output_projection.weight",     ]     for key in keys_to_delete:    ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...=str, help="Define HF config.")     args = parser.parse_args()     convert_opt_checkpoint(args.fairseq_path, a...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ..."Convert OPT checkpoint."""  import argparse from pathlib import Path  import torch  from transformers impo...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_in`

Occurrences: 1

Context: ...        "decoder.project_in_dim.weight": "decoder.project_in.weight",         "decoder.project_out_dim.weight"...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_in_dim`

Occurrences: 1

Context: ...pop(key)      keys_to_rename = {         "decoder.project_in_dim.weight": "decoder.project_in.weight",         "de...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_out`

Occurrences: 1

Context: ...       "decoder.project_out_dim.weight": "decoder.project_out.weight",         "decoder.layer_norm.weight": "de...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `project_out_dim`

Occurrences: 1

Context: ...t": "decoder.project_in.weight",         "decoder.project_out_dim.weight": "decoder.project_out.weight",         "d...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...rad() def convert_opt_checkpoint(checkpoint_path, pytorch_dump_folder_path, config=None):     """     Copy/paste/tweak model...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_name`

Occurrences: 2

Context: ...    # We split QKV in separate Q,K,V              q_name = key.replace(".qkv_proj.", ".q_proj.")          ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...             q_name = key.replace(".qkv_proj.", ".q_proj.")             k_name = key.replace(".qkv_proj.",...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `qkv_proj`

Occurrences: 4

Context: ...list(sd.keys())     for key in keys:         if ".qkv_proj." in key:             value = sd[key]            ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sequence_parallel_transformer_layer`

Occurrences: 1

Context: ...73cd04c038f239ea2a26db1d7f6b37927/metaseq/modules/sequence_parallel_transformer_layer.py#L97             k, v, q = torch.split(value, d...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...odel's weights to our BERT structure.     """     state_dict = load_checkpoint(checkpoint_path)      if config...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ... import argparse from pathlib import Path  import torch  from transformers import OPTConfig, OPTModel fro...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...arse from pathlib import Path  import torch  from transformers import OPTConfig, OPTModel from transformers.util...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...from transformers import OPTConfig, OPTModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_name`

Occurrences: 2

Context: ...key.replace(".qkv_proj.", ".k_proj.")             v_name = key.replace(".qkv_proj.", ".v_proj.")          ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...             v_name = key.replace(".qkv_proj.", ".v_proj.")              depth = value.shape[0]           ...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     if "model" in sd:         sd = torch.lo...

[View in documentation](convert_opt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

