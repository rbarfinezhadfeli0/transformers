# Keywords: convert_clap_original_pytorch_to_hf.py

**File**: `src/transformers/models/clap/convert_clap_original_pytorch_to_hf.py`
**Keywords extracted**: 60

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...clap import CLAP_Module  from transformers import AutoFeatureExtractor, ClapConfig, ClapModel   KEYS_TO_MODIFY_MAPPING =...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `CLAP_Module`

Occurrences: 2

Context: ...import argparse import re  from laion_clap import CLAP_Module  from transformers import AutoFeatureExtractor, C...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `ClapConfig`

Occurrences: 2

Context: ...e  from transformers import AutoFeatureExtractor, ClapConfig, ClapModel   KEYS_TO_MODIFY_MAPPING = {     "text...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `ClapModel`

Occurrences: 2

Context: ...sformers import AutoFeatureExtractor, ClapConfig, ClapModel   KEYS_TO_MODIFY_MAPPING = {     "text_branch": "...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import re  from laion_clap import CLAP_Module  fr...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...roj": "output.dense",     "attention.self_mask": "attn_mask",     "mlp.fc1": "intermediate.dense",     "mlp.f...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `audio_branch`

Occurrences: 3

Context: ...MAPPING = {     "text_branch": "text_model",     "audio_branch": "audio_model.audio_encoder",     "attn": "atten...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `audio_config`

Occurrences: 4

Context: ...l   def get_config_from_original(clap_model):     audio_config = {         "patch_embeds_hidden_size": clap_mode...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `audio_encoder`

Occurrences: 1

Context: ...": "text_model",     "audio_branch": "audio_model.audio_encoder",     "attn": "attention.self",     "self.proj": ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `audio_model`

Occurrences: 1

Context: ..."text_branch": "text_model",     "audio_branch": "audio_model.audio_encoder",     "attn": "attention.self",    ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `audio_projection`

Occurrences: 1

Context: ...h.depths,         "hidden_size": clap_model.model.audio_projection[0].in_features,     }      text_config = {"hidden...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...ore",     "norm2": "layernorm_after",     "bn0": "batch_norm", }  processor = AutoFeatureExtractor.from_pretra...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...nfused", truncation="rand_trunc")   def init_clap(checkpoint_path, model_type, enable_fusion=False):     model = CL...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `clap_model`

Occurrences: 9

Context: ...)     return model   def get_config_from_original(clap_model):     audio_config = {         "patch_embeds_hidd...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `config_path`

Occurrences: 3

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_path, model_type, enable_fusion=False):     clap_model...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `convert_clap_checkpoint`

Occurrences: 2

Context: ...t[key] = value      return model_state_dict   def convert_clap_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...mbeds_hidden_size": clap_model.model.audio_branch.embed_dim,         "depths": clap_model.model.audio_branch....

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `enable_fusion`

Occurrences: 10

Context: ...nc")   def init_clap(checkpoint_path, model_type, enable_fusion=False):     model = CLAP_Module(         amodel=m...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..."batch_norm", }  processor = AutoFeatureExtractor.from_pretrained("laion/clap-htsat-unfused", truncation="rand_trun...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `get_config_from_original`

Occurrences: 2

Context: ...load_ckpt(checkpoint_path)     return model   def get_config_from_original(clap_model):     audio_config = {         "patch_...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...": clap_model.model.audio_branch.depths,         "hidden_size": clap_model.model.audio_projection[0].in_feature...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...idden_size": clap_model.model.audio_projection[0].in_features,     }      text_config = {"hidden_size": clap_mo...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `init_clap`

Occurrences: 2

Context: ...ap-htsat-unfused", truncation="rand_trunc")   def init_clap(checkpoint_path, model_type, enable_fusion=False)...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...    query_layer = mixed_qkv[:qkv_dim]             key_layer = mixed_qkv[qkv_dim : qkv_dim * 2]             va...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...check if any key needs to be modified         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `laion_clap`

Occurrences: 1

Context: ...der the License.  import argparse import re  from laion_clap import CLAP_Module  from transformers import Auto...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...",     "norm1": "layernorm_before",     "norm2": "layernorm_after",     "bn0": "batch_norm", }  processor = AutoFea...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...se",     "mlp.fc2": "output.dense",     "norm1": "layernorm_before",     "norm2": "layernorm_after",     "bn0": "bat...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `load_ckpt`

Occurrences: 1

Context: ...     enable_fusion=enable_fusion,     )     model.load_ckpt(checkpoint_path)     return model   def get_confi...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... ignore the spectrogram embedding layer     model.load_state_dict(state_dict, strict=False)      model.save_pretrai...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `mixed_qkv`

Occurrences: 5

Context: ... # split qkv into query key and value             mixed_qkv = value             qkv_dim = mixed_qkv.size(0) /...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 6

Context: ..._config)   def rename_state_dict(state_dict):     model_state_dict = {}      sequential_layers_pattern = r".*sequent...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `model_type`

Occurrences: 6

Context: ...on="rand_trunc")   def init_clap(checkpoint_path, model_type, enable_fusion=False):     model = CLAP_Module(  ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...y needs to be modified         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ether to enable fusion or not")     args = parser.parse_args()      convert_clap_checkpoint(         args.chec...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `patch_embeds_hidden_size`

Occurrences: 1

Context: ...iginal(clap_model):     audio_config = {         "patch_embeds_hidden_size": clap_model.model.audio_branch.embed_dim,       ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `projecton_layer`

Occurrences: 3

Context: ....match(text_projection_pattern, key):             projecton_layer = int(re.match(text_projection_pattern, key).grou...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ct   def convert_clap_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path, model_type, enable_fusion=False):  ...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `qkv_dim`

Occurrences: 5

Context: ...d value             mixed_qkv = value             qkv_dim = mixed_qkv.size(0) // 3              query_layer...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...    qkv_dim = mixed_qkv.size(0) // 3              query_layer = mixed_qkv[:qkv_dim]             key_layer = mix...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `rand_trunc`

Occurrences: 1

Context: ...retrained("laion/clap-htsat-unfused", truncation="rand_trunc")   def init_clap(checkpoint_path, model_type, en...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ...nfig=audio_config, text_config=text_config)   def rename_state_dict(state_dict):     model_state_dict = {}      seque...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...d_state_dict(state_dict, strict=False)      model.save_pretrained(pytorch_dump_folder_path)     transformers_config...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `self_mask`

Occurrences: 1

Context: ...,     "self.proj": "output.dense",     "attention.self_mask": "attn_mask",     "mlp.fc1": "intermediate.dense...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `sequential_layer`

Occurrences: 3

Context: ...# replace sequential layers with list             sequential_layer = re.match(sequential_layers_pattern, key).group(...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `sequential_layers_pattern`

Occurrences: 3

Context: ..._dict(state_dict):     model_state_dict = {}      sequential_layers_pattern = r".*sequential.(\d+).*"     text_projection_pat...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ... text_config=text_config)   def rename_state_dict(state_dict):     model_state_dict = {}      sequential_layer...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...   parser.add_argument("--enable_fusion", action="store_true", help="Whether to enable fusion or not")     par...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `text_branch`

Occurrences: 2

Context: ...nfig, ClapModel   KEYS_TO_MODIFY_MAPPING = {     "text_branch": "text_model",     "audio_branch": "audio_model....

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...model.audio_projection[0].in_features,     }      text_config = {"hidden_size": clap_model.model.text_branch.po...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...   KEYS_TO_MODIFY_MAPPING = {     "text_branch": "text_model",     "audio_branch": "audio_model.audio_encoder"...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `text_projection_pattern`

Occurrences: 3

Context: ...tial_layers_pattern = r".*sequential.(\d+).*"     text_projection_pattern = r".*_projection.(\d+).*"      for key, value in...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...port re  from laion_clap import CLAP_Module  from transformers import AutoFeatureExtractor, ClapConfig, ClapMode...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `transformers_config`

Occurrences: 4

Context: ...  state_dict = rename_state_dict(state_dict)      transformers_config = get_config_from_original(clap_model)     transf...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `transformers_projection_layer`

Occurrences: 2

Context: ...e in CLAP they use `nn.Sequential`...             transformers_projection_layer = 1 if projecton_layer == 0 else 2              k...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...er = mixed_qkv[qkv_dim : qkv_dim * 2]             value_layer = mixed_qkv[qkv_dim * 2 :]              model_sta...

[View in documentation](convert_clap_original_pytorch_to_hf.py_docs.md)

