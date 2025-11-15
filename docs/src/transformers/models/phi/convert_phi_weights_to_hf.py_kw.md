# Keywords: convert_phi_weights_to_hf.py

**File**: `src/transformers/models/phi/convert_phi_weights_to_hf.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # # Required parameters     parser.add_argu...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `HugfgingFace`

Occurrences: 1

Context: ...checkpoint_path" and then converts the weights to HugfgingFace model's format and saves them in "pytorch_dump_fo...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `PhiConfig`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import PhiConfig, PhiForCausalLM   _MODELS = {     "microsoft/phi-...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model. (Please enter full path)",     )     parse...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `_download`

Occurrences: 2

Context: ..._weights_key)      return converted_weights   def _download(url: str, root: str):     repo_id = f"{url.split(...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...ntParser()     # # Required parameters     parser.add_argument(         "--model_name",         type=str,       ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...older/ --checkpoint_path ./ckpt_path/ """  import argparse import gc import os  import safetensors import to...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `bias_shape`

Occurrences: 2

Context: ... bias = original_weights[new_key]                 bias_shape = bias.shape                 bias = bias.view(3, ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ... downloads both Phi-1 and Phi-1.5 checkpoints to "checkpoint_path" and then converts the weights to HugfgingFace mo...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `ckpt_path`

Occurrences: 1

Context: ...ch_dump_folder ./dump_folder/ --checkpoint_path ./ckpt_path/ """  import argparse import gc import os  import...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `convert_phi_weights`

Occurrences: 2

Context: ...        local_dir_use_symlinks=False,     )   def convert_phi_weights(     model_name, checkpoint_path, pytorch_dump_fo...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `convert_phi_weights_to_hf`

Occurrences: 1

Context: ... "pytorch_dump_folder_path".  Example : $python ./convert_phi_weights_to_hf.py --model_name "microsoft/phi-2" --pytorch_dump_...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `convert_weights`

Occurrences: 2

Context: ...uery_key_value",     "out_proj": "dense", }   def convert_weights(original_weights, mapping, config):     converted...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `converted_checkpoint`

Occurrences: 5

Context: ...model_name, model_url in _MODELS.items():         converted_checkpoint = {}         model_checkpoint = {}          # for...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `converted_weights`

Occurrences: 3

Context: ...t_weights(original_weights, mapping, config):     converted_weights = {}     original_weights_keys = sorted(original_...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `dump_folder`

Occurrences: 1

Context: ...el_name "microsoft/phi-2" --pytorch_dump_folder ./dump_folder/ --checkpoint_path ./ckpt_path/ """  import argpa...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ING = {     "transformer.embd.wte.weight": "model.embed_tokens.weight",     "lm_head.linear": "lm_head",     "lm...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...point         if use_cuda:             torch.cuda.empty_cache()         gc.collect()   if __name__ == "__main__...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...head.linear": "lm_head",     "lm_head.ln": "model.final_layernorm",     "layers": "model.layers",     "transformer"...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `force_filename`

Occurrences: 1

Context: ...po_id=repo_id,         filename=filename,         force_filename=root,         local_dir_use_symlinks=False,     )...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...etensors import torch from huggingface_hub import hf_hub_download  from transformers import PhiConfig, PhiForCausal...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...ht.view(3, config.num_attention_heads, -1, config.hidden_size)                     .transpose(0, 1)            ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...c import os  import safetensors import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...rmer": "model",     ".h.": ".layers.",     "ln": "input_layernorm",     "mixer": "self_attn",     "Wqkv": "query_ke...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...     config.hidden_size = 2560             config.intermediate_size = 10240             config.num_hidden_layers = 32...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...et(model_name)}     device = "cuda" if torch.cuda.is_available() and use_cuda else "cpu"     for model_name, mod...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...bd.wte.weight": "model.embed_tokens.weight",     "lm_head.linear": "lm_head",     "lm_head.ln": "model.fina...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...               loaded_weights = safetensors.torch.load_file(model_path, device=device)             else:     ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...iForCausalLM(config).to(device)             model.load_state_dict(converted_checkpoint, strict=True)             sa...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `loaded_weights`

Occurrences: 3

Context: ...del_path.endswith("safetensors"):                 loaded_weights = safetensors.torch.load_file(model_path, device=...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `local_dir_use_symlinks`

Occurrences: 1

Context: ...me=filename,         force_filename=root,         local_dir_use_symlinks=False,     )   def convert_phi_weights(     model...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...          loaded_weights = torch.load(model_path, map_location=device, weights_only=True)             model_chec...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_checkpoint`

Occurrences: 4

Context: ...tems():         converted_checkpoint = {}         model_checkpoint = {}          # for phi-2 the weights are stored ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_each_url`

Occurrences: 3

Context: ... that list and download one at a time         for model_each_url in model_url:             model_path = os.path.jo...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...xample : $python ./convert_phi_weights_to_hf.py --model_name "microsoft/phi-2" --pytorch_dump_folder ./dump_fo...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 7

Context: ...     for model_each_url in model_url:             model_path = os.path.join(checkpoint_path, model_name + "_" ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...odel_checkpoint.update(**loaded_weights)          model_type = model_name.split("/")[1]  # phi-1 or phi-1_5 or...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `model_url`

Occurrences: 2

Context: ...ble() and use_cuda else "cpu"     for model_name, model_url in _MODELS.items():         converted_checkpoint ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 13

Context: ...nal_weights_key in original_weights_keys:         new_key = original_weights_key          if "rotary_emb" i...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...ght = (                     weight.view(3, config.num_attention_heads, -1, config.hidden_size)                     .tra...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...nfig.intermediate_size = 10240             config.num_hidden_layers = 32             config.resid_pdrop = 0.1        ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `original_weights`

Occurrences: 7

Context: ...     "out_proj": "dense", }   def convert_weights(original_weights, mapping, config):     converted_weights = {}    ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `original_weights_key`

Occurrences: 3

Context: ...s_keys = sorted(original_weights.keys())      for original_weights_key in original_weights_keys:         new_key = origi...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `original_weights_keys`

Occurrences: 2

Context: ... mapping, config):     converted_weights = {}     original_weights_keys = sorted(original_weights.keys())      for origin...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ... "self_attn",     "Wqkv": "query_key_value",     "out_proj": "dense", }   def convert_weights(original_weigh...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ights. True by default",     )      args = parser.parse_args()     convert_phi_weights(         args.model_nam...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...      config.resid_pdrop = 0.1             config.partial_rotary_factor = 0.4             config.num_hidden_layers = 32  ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 1

Context: ...weights_to_hf.py --model_name "microsoft/phi-2" --pytorch_dump_folder ./dump_folder/ --checkpoint_path ./ckpt_path/ """...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...to HugfgingFace model's format and saves them in "pytorch_dump_folder_path".  Example : $python ./convert_phi_weights_to_hf....

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ..."https://huggingface.co/microsoft/phi-1/blob/main/pytorch_model.bin"],     "microsoft/phi-1_5": ["https://hugging...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `query_key_value`

Occurrences: 1

Context: ...ayernorm",     "mixer": "self_attn",     "Wqkv": "query_key_value",     "out_proj": "dense", }   def convert_weight...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...weights   def _download(url: str, root: str):     repo_id = f"{url.split('/')[3]}/{url.split('/')[4]}"     ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ... config.num_hidden_layers = 32             config.resid_pdrop = 0.1             config.partial_rotary_factor = ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...      new_key = original_weights_key          if "rotary_emb" in new_key:             continue          if "Wq...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 6

Context: ... """  import argparse import gc import os  import safetensors import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `save_model_path`

Occurrences: 3

Context: ...ct(converted_checkpoint, strict=True)             save_model_path = os.path.join(pytorch_dump_folder_path, model_ty...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...h_dump_folder_path, model_type)             model.save_pretrained(save_model_path)             print(f"Model saved ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `save_weights_directly`

Occurrences: 4

Context: ...ckpoint_path, pytorch_dump_folder_path, use_cuda, save_weights_directly, _MODELS ):     _MODELS = _MODELS if model_name n...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `save_weights_path`

Occurrences: 3

Context: ...hts         if save_weights_directly:             save_weights_path = os.path.join(pytorch_dump_folder_path, model_ty...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...ers.",     "ln": "input_layernorm",     "mixer": "self_attn",     "Wqkv": "query_key_value",     "out_proj": ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...se import gc import os  import safetensors import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import PhiConfig, PhiForCausalLM   _MODELS = {   ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `use_cuda`

Occurrences: 5

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, use_cuda, save_weights_directly, _MODELS ):     _MODELS = ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...hts = torch.load(model_path, map_location=device, weights_only=True)             model_checkpoint.update(**loade...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

### `weights_shape`

Occurrences: 2

Context: ...eight = original_weights[new_key]                 weights_shape = weight.shape                 weight = (        ...

[View in documentation](convert_phi_weights_to_hf.py_docs.md)

