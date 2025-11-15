# Keywords: convert_bros_to_pytorch.py

**File**: `src/transformers/models/bros/convert_bros_to_pytorch.py`
**Keywords extracted**: 48

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      # Required parameters     parser.add_argum...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `BrosConfig`

Occurrences: 2

Context: ...ginal repo import torch  from transformers import BrosConfig, BrosModel, BrosProcessor from transformers.utils...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `BrosModel`

Occurrences: 3

Context: ...mport torch  from transformers import BrosConfig, BrosModel, BrosProcessor from transformers.utils import log...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `BrosProcessor`

Occurrences: 2

Context: ...  from transformers import BrosConfig, BrosModel, BrosProcessor from transformers.utils import logging   logging....

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...entParser()      # Required parameters     parser.add_argument(         "--model_name",         default="jinho83...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert Bros checkpoints."""  import argparse  import bros  # original repo import torch  from ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...8 float values) for each bbox, prepare bbox with [batch_size, seq_len, 8] shape     bbox = torch.tensor(      ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `bbox_embeddings`

Occurrences: 3

Context: ...beddings.bbox_projection.weight":         name = "bbox_embeddings.bbox_projection.weight"      if name == "embeddin...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `bbox_projection`

Occurrences: 2

Context: ... def rename_key(name):     if name == "embeddings.bbox_projection.weight":         name = "bbox_embeddings.bbox_pro...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `bbox_sinusoid_emb`

Occurrences: 5

Context: ...te_dict):     ignore_keys = [         "embeddings.bbox_sinusoid_emb.inv_freq",     ]     for k in ignore_keys:       ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `bros`

Occurrences: 3

Context: ...ert Bros checkpoints."""  import argparse  import bros  # original repo import torch  from transformers ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `bros_config`

Occurrences: 4

Context: ...gger(__name__)   def get_configs(model_name):     bros_config = BrosConfig.from_pretrained(model_name)     retu...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ..._to_hub("jinho8345/" + model_name.split("/")[-1], commit_message="Update model")         processor.push_to_hub("ji...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `convert_bros_checkpoint`

Occurrences: 2

Context: ...rig_state_dict)      return orig_state_dict   def convert_bros_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...id_emb.y_pos_emb.inv_freq"      return name   def convert_state_dict(orig_state_dict, model):     # rename keys     fo...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...configs(model_name):     bros_config = BrosConfig.from_pretrained(model_name)     return bros_config   def remove_i...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `get_configs`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_configs(model_name):     bros_config = BrosConfig.from_pr...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_configs(model_name):     bros...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...config   def remove_ignore_keys_(state_dict):     ignore_keys = [         "embeddings.bbox_sinusoid_emb.inv_fre...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...re_keys = [         "embeddings.bbox_sinusoid_emb.inv_freq",     ]     for k in ignore_keys:         state_d...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...iginal_hidden_states = original_model(**encoding).last_hidden_state     # pixel_values = processor(image, return_tens...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...sor(image, return_tensors="pt").pixel_values      last_hidden_states = model(**encoding).last_hidden_state      assert...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      # verify results      # orig...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...del, BrosProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ... = logging.get_logger(__name__)   def get_configs(model_name):     bros_config = BrosConfig.from_pretrained(mo...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...     state_dict = original_model.state_dict()     new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 6

Context: ...v_freq"      return name   def convert_state_dict(orig_state_dict, model):     # rename keys     for key in orig_st...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `original_hidden_states`

Occurrences: 2

Context: ...rn_tensors="pt")     encoding["bbox"] = bbox      original_hidden_states = original_model(**encoding).last_hidden_state   ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 3

Context: ...push_to_hub=False):     # load original model     original_model = bros.BrosModel.from_pretrained(model_name).eval...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_bros_checkpoint(args.model_name, ar...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...riginal_model(**encoding).last_hidden_state     # pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # load original model     original_mo...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...te_dict   def convert_bros_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # load original mod...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...etrained(model_name)     return bros_config   def remove_ignore_keys_(state_dict):     ignore_keys = [         "embeddi...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(name):     if name == "embeddings.bbox_projection...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...)      encoding = processor("His name is Rocco.", return_tensors="pt")     encoding["bbox"] = bbox      original_h...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...es) for each bbox, prepare bbox with [batch_size, seq_len, 8] shape     bbox = torch.tensor(         [     ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...     return bros_config   def remove_ignore_keys_(state_dict):     ignore_keys = [         "embeddings.bbox_si...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ort argparse  import bros  # original repo import torch  from transformers import BrosConfig, BrosModel, ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...  import bros  # original repo import torch  from transformers import BrosConfig, BrosModel, BrosProcessor from ...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... import BrosConfig, BrosModel, BrosProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `x_pos_emb`

Occurrences: 2

Context: ...ht"      if name == "embeddings.bbox_sinusoid_emb.x_pos_emb.inv_freq":         name = "bbox_embeddings.bbox_s...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

### `y_pos_emb`

Occurrences: 2

Context: ...eq"      if name == "embeddings.bbox_sinusoid_emb.y_pos_emb.inv_freq":         name = "bbox_embeddings.bbox_s...

[View in documentation](convert_bros_to_pytorch.py_docs.md)

