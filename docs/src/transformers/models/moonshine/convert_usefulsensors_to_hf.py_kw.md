# Keywords: convert_usefulsensors_to_hf.py

**File**: `src/transformers/models/moonshine/convert_usefulsensors_to_hf.py`
**Keywords extracted**: 74

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # # Required parameters     parser.add_argu...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Useful Sensors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `MoonshineConfig`

Occurrences: 3

Context: ...ormers.models.moonshine.modeling_moonshine import MoonshineConfig, MoonshineForConditionalGeneration   # Copied fro...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `MoonshineForConditionalGeneration`

Occurrences: 2

Context: ...nshine.modeling_moonshine import MoonshineConfig, MoonshineForConditionalGeneration   # Copied from https://github.com/usefulsensors/...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     args = parser.parse_args()      conv...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...den_size, hidden_size)                     except RuntimeError:                         # meaning its a conv lay...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `UsefulSensors`

Occurrences: 1

Context: ...odel.py def _get_weights(model_name):     repo = "UsefulSensors/moonshine"      return (         hf_hub_download(...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ry_factor=0.62,         )     else:         raise ValueError(f"Unknown model name {model_name}")      final_we...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `_convert_layer_names`

Occurrences: 3

Context: ...key], full_key, weights)     return weights   def _convert_layer_names(name, gated_mlp=False):     name = re.sub(       ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `_convert_weights`

Occurrences: 3

Context: ...ng", "embed_tokens", name)      return name   def _convert_weights(weights, encoder=True):     if "layers.rotary_emb...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `_get_weights`

Occurrences: 2

Context: ...1ac4602b86f67b3f48d67df1a9/moonshine/model.py def _get_weights(model_name):     repo = "UsefulSensors/moonshine"...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `_read_h5_weights`

Occurrences: 5

Context: ..."preprocessor", "encoder", "decoder")     )   def _read_h5_weights(group, current_key="", weights={}):     for key i...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...ntParser()     # # Required parameters     parser.add_argument("--model_name", type=str, help="Path to the downl...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import re  import h5py import numpy as np import ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `convert_usefulsensors_moonshine_to_hf`

Occurrences: 2

Context: ...new_name] = w      return converted_weights   def convert_usefulsensors_moonshine_to_hf(model_name, pytorch_dump_folder_path):     prepro...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `converted_decoder_state_dict`

Occurrences: 5

Context: ..._dict = _convert_weights(encoder_state_dict)      converted_decoder_state_dict = _convert_weights(loaded_decoder_weights, encode...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `converted_encoder_state_dict`

Occurrences: 2

Context: ...coder_weights, **loaded_preprocessor_weights}     converted_encoder_state_dict = _convert_weights(encoder_state_dict)      conve...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `converted_weights`

Occurrences: 5

Context: ...eights.pop("layers.rotary_embedding.vars.0")      converted_weights = {}     if encoder:         converted_weights["l...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `current_key`

Occurrences: 3

Context: ...", "decoder")     )   def _read_h5_weights(group, current_key="", weights={}):     for key in group:         fu...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...       encoder_num_attention_heads=8,             decoder_num_attention_heads=8,             partial_rotary_factor=0.62,       ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 1

Context: ...         encoder_num_hidden_layers=8,             decoder_num_hidden_layers=8,             encoder_num_attention_heads=8,    ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `decoder_weights_path`

Occurrences: 2

Context: ... preprocessor_weights_path, encoder_weights_path, decoder_weights_path = _get_weights(model_name)      with h5py.File(pr...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...  name = re.sub(r"layers\.reversible_embedding", "embed_tokens", name)      return name   def _convert_weights(w...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 4

Context: ... name = re.sub(r"mha_precomputed_kv\.key_dense", "encoder_attn.k_proj", name)     name = re.sub(r"mha_precompute...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 1

Context: ...         decoder_num_hidden_layers=8,             encoder_num_attention_heads=8,             decoder_num_attention_heads=8,    ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `encoder_num_hidden_layers`

Occurrences: 1

Context: ...,             intermediate_size=1664,             encoder_num_hidden_layers=8,             decoder_num_hidden_layers=8,      ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `encoder_state_dict`

Occurrences: 2

Context: ...er_weights = _read_h5_weights(f, weights={})      encoder_state_dict = {**loaded_encoder_weights, **loaded_preprocesso...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `encoder_weights_path`

Occurrences: 2

Context: ...dump_folder_path):     preprocessor_weights_path, encoder_weights_path, decoder_weights_path = _get_weights(model_name) ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...e)     name = re.sub(r"layer_normalization_2\.", "final_layernorm.", name)     name = re.sub(r"vars\.0", "weight", ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `final_weights`

Occurrences: 5

Context: ..._decoder_state_dict["embed_tokens.weight"].T      final_weights = {}     for k, v in converted_encoder_state_dict...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...   w = np.array(group[key])             w = torch.from_numpy(w)             if len(w.shape) > 1:              ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `full_key`

Occurrences: 3

Context: ...ey="", weights={}):     for key in group:         full_key = f"{current_key}.{key}" if current_key else key ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `gated_mlp`

Occurrences: 3

Context: ...  return weights   def _convert_layer_names(name, gated_mlp=False):     name = re.sub(         r"layers\.func...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `group_normalization`

Occurrences: 1

Context: ...)     name = re.sub(r"layers\.sequential\.layers\.group_normalization\.", "groupnorm.", name)     name = re.sub(r"mha_w...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `h5py`

Occurrences: 5

Context: ...r the License.  import argparse import re  import h5py import numpy as np import torch from huggingface_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...py as np import torch from huggingface_hub import hf_hub_download  from transformers.models.moonshine.modeling_moon...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...        if len(w.shape) == 3:                     hidden_size = max(list(w.shape))                     try:    ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `https`

Occurrences: 1

Context: ...MoonshineForConditionalGeneration   # Copied from https://github.com/usefulsensors/moonshine/blob/a1d77cc...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... import h5py import numpy as np import torch from huggingface_hub import hf_hub_download  from transformers.models....

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...ame)     name = re.sub(r"layer_normalization\.", "input_layernorm.", name)     name = re.sub(r"layer_normalization_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...eConfig(             hidden_size=416,             intermediate_size=1664,             encoder_num_hidden_layers=8,   ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... = re.sub(r"mha_with_rope\.key_dense", "self_attn.k_proj", name)     name = re.sub(r"mha_with_rope\.query_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `key_dense`

Occurrences: 3

Context: ...pnorm.", name)     name = re.sub(r"mha_with_rope\.key_dense", "self_attn.k_proj", name)     name = re.sub(r"m...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...s = {}     if encoder:         converted_weights["layer_norm.weight"] = weights.pop("layers.layer_normalizatio...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `layer_normalization`

Occurrences: 3

Context: ...e", "self_attn.o_proj", name)     name = re.sub(r"layer_normalization\.", "input_layernorm.", name)     name = re.sub(r...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...onshineForConditionalGeneration(config)     model.load_state_dict(final_weights)     model.save_pretrained(pytorch_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `loaded_decoder_weights`

Occurrences: 2

Context: ...5py.File(decoder_weights_path, "r") as f:         loaded_decoder_weights = _read_h5_weights(f, weights={})      encoder_st...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `loaded_encoder_weights`

Occurrences: 2

Context: ...5py.File(encoder_weights_path, "r") as f:         loaded_encoder_weights = _read_h5_weights(f, weights={})      with h5py....

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `loaded_preprocessor_weights`

Occurrences: 2

Context: ...ile(preprocessor_weights_path, "r") as f:         loaded_preprocessor_weights = _read_h5_weights(f, weights={})      with h5py....

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `mha_causal_with_rope`

Occurrences: 4

Context: ... "encoder_attn.o_proj", name)     name = re.sub(r"mha_causal_with_rope\.key_dense", "self_attn.k_proj", name)     name =...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `mha_precomputed_kv`

Occurrences: 4

Context: ...e", "self_attn.o_proj", name)     name = re.sub(r"mha_precomputed_kv\.key_dense", "encoder_attn.k_proj", name)     nam...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `mha_with_rope`

Occurrences: 4

Context: ...ation\.", "groupnorm.", name)     name = re.sub(r"mha_with_rope\.key_dense", "self_attn.k_proj", name)     name =...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...b3f48d67df1a9/moonshine/model.py def _get_weights(model_name):     repo = "UsefulSensors/moonshine"      retur...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `modeling_moonshine`

Occurrences: 1

Context: ..._hub_download  from transformers.models.moonshine.modeling_moonshine import MoonshineConfig, MoonshineForConditionalGe...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `new_name`

Occurrences: 3

Context: ... weights.items():         if encoder:             new_name = _convert_layer_names(name)         else:       ...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e.  import argparse import re  import h5py import numpy as np import torch from huggingface_hub import hf...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...re.sub(r"mha_with_rope\.output_dense", "self_attn.o_proj", name)     name = re.sub(r"mha_precomputed_kv\.k...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `output_dense`

Occurrences: 3

Context: ...v_proj", name)     name = re.sub(r"mha_with_rope\.output_dense", "self_attn.o_proj", name)     name = re.sub(r"m...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to the output PyTorch model.")     args = parser.parse_args()      convert_usefulsensors_moonshine_to_hf(args...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...       decoder_num_attention_heads=8,             partial_rotary_factor=0.62,         )     else:         raise ValueErro...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...e)     name = re.sub(r"layer_normalization_1\.", "post_attention_layernorm.", name)     name = re.sub(r"layer_normalization_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `preprocessor_weights_path`

Occurrences: 2

Context: ..._to_hf(model_name, pytorch_dump_folder_path):     preprocessor_weights_path, encoder_weights_path, decoder_weights_path = _ge...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `proj_out`

Occurrences: 1

Context: ...own model name {model_name}")      final_weights["proj_out.weight"] = converted_decoder_state_dict["embed_to...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...convert_usefulsensors_moonshine_to_hf(model_name, pytorch_dump_folder_path):     preprocessor_weights_path, encoder_weights_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ... re.sub(r"mha_with_rope\.query_dense", "self_attn.q_proj", name)     name = re.sub(r"mha_with_rope\.value_...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `query_dense`

Occurrences: 3

Context: ...k_proj", name)     name = re.sub(r"mha_with_rope\.query_dense", "self_attn.q_proj", name)     name = re.sub(r"m...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `reversible_embedding`

Occurrences: 1

Context: ...rs\.1", "bias", name)     name = re.sub(r"layers\.reversible_embedding", "embed_tokens", name)      return name   def _c...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `rotary_embedding`

Occurrences: 2

Context: ...rt_weights(weights, encoder=True):     if "layers.rotary_embedding.vars.0" in weights:         weights.pop("layers.r...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...   model.load_state_dict(final_weights)     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...)     name = re.sub(r"mha_with_rope\.key_dense", "self_attn.k_proj", name)     name = re.sub(r"mha_with_rope\...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `torch`

Occurrences: 2

Context: ... import re  import h5py import numpy as np import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `transformers.models.moonshine.modeling_moonshine`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers.models.moonshine.modeling_moonshine import MoonshineConfig, MoonshineForConditionalGe...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ... re.sub(r"mha_with_rope\.value_dense", "self_attn.v_proj", name)     name = re.sub(r"mha_with_rope\.output...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

### `value_dense`

Occurrences: 3

Context: ...q_proj", name)     name = re.sub(r"mha_with_rope\.value_dense", "self_attn.v_proj", name)     name = re.sub(r"m...

[View in documentation](convert_usefulsensors_to_hf.py_docs.md)

