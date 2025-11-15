# Keywords: convert_yoso_pytorch_to_pytorch.py

**File**: `src/transformers/models/yoso/convert_yoso_pytorch_to_pytorch.py`
**Keywords extracted**: 32

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...key = orig_key.replace("norm1", "attention.output.LayerNorm")     if "norm2" in orig_key:         orig_key = ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...type=str, required=True, help="Path to the output PyTorch model."     )     args = parser.parse_args()     ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `YosoConfig`

Occurrences: 2

Context: ... argparse  import torch  from transformers import YosoConfig, YosoForMaskedLM   def rename_key(orig_key):     ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pytorch_model_path", default=None, ty...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ry. URL: https://github.com/mlpen/YOSO"""  import argparse  import torch  from transformers import YosoConfi...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...urn orig_state_dict   def convert_yoso_checkpoint(checkpoint_path, yoso_config_file, pytorch_dump_path):     orig_s...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 2

Context: ...point."     )     parser.add_argument(         "--config_file",         default=None,         type=str,        ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `convert_checkpoint_helper`

Occurrences: 2

Context: ...y = "yoso." + orig_key      return orig_key   def convert_checkpoint_helper(max_position_embeddings, orig_state_dict):     fo...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `convert_yoso_checkpoint`

Occurrences: 2

Context: ...nd((1, -1)) + 2      return orig_state_dict   def convert_yoso_checkpoint(checkpoint_path, yoso_config_file, pytorch_dump_p...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...True)["model_state_dict"]     config = YosoConfig.from_json_file(yoso_config_file)     model = YosoForMaskedLM(con...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...rNorm")     if "transformer" in orig_key:         layer_num = orig_key.split(".")[0].split("_")[-1]         o...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ion_embeddings, orig_state_dict)      print(model.load_state_dict(new_state_dict))     model.eval()     model.save_...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...    orig_state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model_state_dict"]    ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...  return orig_key   def convert_checkpoint_helper(max_position_embeddings, orig_state_dict):     for key in orig_state_dict...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `mlm_class`

Occurrences: 2

Context: ... = orig_key.replace("ff", "output.dense")     if "mlm_class" in orig_key:         orig_key = orig_key.replace...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `model_state_dict`

Occurrences: 1

Context: ...int_path, map_location="cpu", weights_only=True)["model_state_dict"]     config = YosoConfig.from_json_file(yoso_con...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...ig_file)     model = YosoForMaskedLM(config)      new_state_dict = convert_checkpoint_helper(config.max_position_e...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `orig_key`

Occurrences: 51

Context: ...port YosoConfig, YosoForMaskedLM   def rename_key(orig_key):     if "model" in orig_key:         orig_key = ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 10

Context: ...onvert_checkpoint_helper(max_position_embeddings, orig_state_dict):     for key in orig_state_dict.copy():         ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_yoso_checkpoint(args.pytorch_model_...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...coder.bias"]     orig_state_dict["yoso.embeddings.position_ids"] = torch.arange(max_position_embeddings).expand(...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...oso_checkpoint(checkpoint_path, yoso_config_file, pytorch_dump_path):     orig_state_dict = torch.load(checkpoint_pat...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `pytorch_model_path`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--pytorch_model_path", default=None, type=str, required=True, help="Pa...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...sformers import YosoConfig, YosoForMaskedLM   def rename_key(orig_key):     if "model" in orig_key:         or...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._dict(new_state_dict))     model.eval()     model.save_pretrained(pytorch_dump_path)      print(f"Checkpoint succes...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `sen_class`

Occurrences: 1

Context: ..._dict.pop(key)          if ("pooler" in key) or ("sen_class" in key):             continue         else:     ...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...github.com/mlpen/YOSO"""  import argparse  import torch  from transformers import YosoConfig, YosoForMask...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...lpen/YOSO"""  import argparse  import torch  from transformers import YosoConfig, YosoForMaskedLM   def rename_k...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model_state_dict"]     config = YosoConfig...

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

### `yoso_config_file`

Occurrences: 2

Context: ...ct   def convert_yoso_checkpoint(checkpoint_path, yoso_config_file, pytorch_dump_path):     orig_state_dict = torch....

[View in documentation](convert_yoso_pytorch_to_pytorch.py_docs.md)

