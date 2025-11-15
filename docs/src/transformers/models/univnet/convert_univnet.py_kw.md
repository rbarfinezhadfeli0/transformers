# Keywords: convert_univnet.py

**File**: `src/transformers/models/univnet/convert_univnet.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ..._hub(repo_id)   def main():     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_univnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_univnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_univnet.py_docs.md)

### `UnivNetConfig`

Occurrences: 5

Context: ... argparse  import torch  from transformers import UnivNetConfig, UnivNetModel, logging   logging.set_verbosity_in...

[View in documentation](convert_univnet.py_docs.md)

### `UnivNetModel`

Occurrences: 2

Context: ...rt torch  from transformers import UnivNetConfig, UnivNetModel, logging   logging.set_verbosity_info() logger = ...

[View in documentation](convert_univnet.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_univnet.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...inal checkpoint has weight norm applied     model.apply_weight_norm()     model.load_state_dict(hf_state_dict)     # ...

[View in documentation](convert_univnet.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch  from transformers import UnivNetCo...

[View in documentation](convert_univnet.py_docs.md)

### `bias_conv`

Occurrences: 6

Context: ...    # Bias output conv     mapping[f"{old_prefix}.bias_conv.weight_g"] = f"{new_prefix}.bias_conv.weight_g"  ...

[View in documentation](convert_univnet.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ..._state_dict   def convert_univnet_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_univnet.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None,     safe_serialization=Fa...

[View in documentation](convert_univnet.py_docs.md)

### `conv_blocks`

Occurrences: 3

Context: ...n_sizes[i])):             mapping[f"res_stack.{i}.conv_blocks.{j}.1.weight_g"] = f"resblocks.{i}.resblocks.{j}....

[View in documentation](convert_univnet.py_docs.md)

### `conv_post`

Occurrences: 6

Context: ....conv.bias"      # Output conv layer     mapping["conv_post.1.weight_g"] = "conv_post.weight_g"     mapping["...

[View in documentation](convert_univnet.py_docs.md)

### `convert_univnet_checkpoint`

Occurrences: 2

Context: ...ct[key] = value     return model_state_dict   def convert_univnet_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_univnet.py_docs.md)

### `convt_pre`

Occurrences: 6

Context: ...itial convt layer         mapping[f"res_stack.{i}.convt_pre.1.weight_g"] = f"resblocks.{i}.convt_pre.weight_g...

[View in documentation](convert_univnet.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._path is not None:         config = UnivNetConfig.from_pretrained(config_path)     else:         config = UnivNetCo...

[View in documentation](convert_univnet.py_docs.md)

### `get_kernel_predictor_key_mapping`

Occurrences: 2

Context: ...g.get_logger("transformers.models.univnet")   def get_kernel_predictor_key_mapping(config: UnivNetConfig, old_prefix: str = "", new_...

[View in documentation](convert_univnet.py_docs.md)

### `get_key_mapping`

Occurrences: 2

Context: ...prefix}.bias_conv.bias"      return mapping   def get_key_mapping(config: UnivNetConfig):     mapping = {}      # N...

[View in documentation](convert_univnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.univnet")   def get_kernel_p...

[View in documentation](convert_univnet.py_docs.md)

### `hf_state_dict`

Occurrences: 2

Context: ...ey_mapping(config)     keys_to_remove = set()     hf_state_dict = rename_state_dict(state_dict, keys_to_modify, k...

[View in documentation](convert_univnet.py_docs.md)

### `input_conv`

Occurrences: 6

Context: ...  # Initial conv layer     mapping[f"{old_prefix}.input_conv.0.weight_g"] = f"{new_prefix}.input_conv.weight_g...

[View in documentation](convert_univnet.py_docs.md)

### `kernel_conv`

Occurrences: 6

Context: ...  # Kernel output conv     mapping[f"{old_prefix}.kernel_conv.weight_g"] = f"{new_prefix}.kernel_conv.weight_g"...

[View in documentation](convert_univnet.py_docs.md)

### `kernel_predictor`

Occurrences: 2

Context: ...g(             config, old_prefix=f"res_stack.{i}.kernel_predictor", new_prefix=f"resblocks.{i}.kernel_predictor"   ...

[View in documentation](convert_univnet.py_docs.md)

### `kernel_predictor_mapping`

Occurrences: 2

Context: ...nvt_pre.bias"          # Kernel predictor         kernel_predictor_mapping = get_kernel_predictor_key_mapping(             c...

[View in documentation](convert_univnet.py_docs.md)

### `kernel_predictor_num_blocks`

Occurrences: 1

Context: ...predictor resnet blocks     for i in range(config.kernel_predictor_num_blocks):         mapping[f"{old_prefix}.residual_convs.{...

[View in documentation](convert_univnet.py_docs.md)

### `keys_to_modify`

Occurrences: 5

Context: ...eturn mapping   def rename_state_dict(state_dict, keys_to_modify, keys_to_remove):     model_state_dict = {}     f...

[View in documentation](convert_univnet.py_docs.md)

### `keys_to_remove`

Occurrences: 4

Context: ...def rename_state_dict(state_dict, keys_to_modify, keys_to_remove):     model_state_dict = {}     for key, value in...

[View in documentation](convert_univnet.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...m applied     model.apply_weight_norm()     model.load_state_dict(hf_state_dict)     # Remove weight norm in prepar...

[View in documentation](convert_univnet.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...del_state_dict_base = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     # Get the generator...

[View in documentation](convert_univnet.py_docs.md)

### `model_g`

Occurrences: 1

Context: ...tate dict     state_dict = model_state_dict_base["model_g"]      if config_path is not None:         config...

[View in documentation](convert_univnet.py_docs.md)

### `model_state_dict`

Occurrences: 4

Context: ...(state_dict, keys_to_modify, keys_to_remove):     model_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_univnet.py_docs.md)

### `model_state_dict_base`

Occurrences: 2

Context: ...epo_id=None,     safe_serialization=False, ):     model_state_dict_base = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_univnet.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...ue          if key in keys_to_modify:             new_key = keys_to_modify[key]             model_state_dic...

[View in documentation](convert_univnet.py_docs.md)

### `new_prefix`

Occurrences: 17

Context: ...ping(config: UnivNetConfig, old_prefix: str = "", new_prefix: str = ""):     mapping = {}     # Initial conv l...

[View in documentation](convert_univnet.py_docs.md)

### `old_prefix`

Occurrences: 17

Context: ...rnel_predictor_key_mapping(config: UnivNetConfig, old_prefix: str = "", new_prefix: str = ""):     mapping = {...

[View in documentation](convert_univnet.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...el using `safetensors`."     )      args = parser.parse_args()      convert_univnet_checkpoint(         args.c...

[View in documentation](convert_univnet.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...     print("Pushing to the hub...")         model.push_to_hub(repo_id)   def main():     parser = argparse.Argu...

[View in documentation](convert_univnet.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...vert_univnet_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None,     safe...

[View in documentation](convert_univnet.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ...eight norm in preparation for inference     model.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_...

[View in documentation](convert_univnet.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ...as"] = "conv_post.bias"      return mapping   def rename_state_dict(state_dict, keys_to_modify, keys_to_remove):     ...

[View in documentation](convert_univnet.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...torch_dump_folder_path,     config_path=None,     repo_id=None,     safe_serialization=False, ):     model_...

[View in documentation](convert_univnet.py_docs.md)

### `res_stack`

Occurrences: 7

Context: ... # LVCBlock initial convt layer         mapping[f"res_stack.{i}.convt_pre.1.weight_g"] = f"resblocks.{i}.conv...

[View in documentation](convert_univnet.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...Residual blocks         for j in range(len(config.resblock_dilation_sizes[i])):             mapping[f"res_stack.{i}.conv_bl...

[View in documentation](convert_univnet.py_docs.md)

### `resblock_stride_sizes`

Occurrences: 1

Context: ...LVC Residual blocks     for i in range(len(config.resblock_stride_sizes)):         # LVCBlock initial convt layer        ...

[View in documentation](convert_univnet.py_docs.md)

### `residual_convs`

Occurrences: 6

Context: ...ictor_num_blocks):         mapping[f"{old_prefix}.residual_convs.{i}.1.weight_g"] = f"{new_prefix}.resblocks.{i}.c...

[View in documentation](convert_univnet.py_docs.md)

### `safe_serialization`

Occurrences: 5

Context: ...path,     config_path=None,     repo_id=None,     safe_serialization=False, ):     model_state_dict_base = torch.load(...

[View in documentation](convert_univnet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ference     model.remove_weight_norm()      model.save_pretrained(pytorch_dump_folder_path, safe_serialization=safe...

[View in documentation](convert_univnet.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rt UnivNetConfig, UnivNetModel, logging   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_univnet.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...bias"      return mapping   def rename_state_dict(state_dict, keys_to_modify, keys_to_remove):     model_state...

[View in documentation](convert_univnet.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--safe_serialization", action="store_true", help="Whether to save the model using `safetens...

[View in documentation](convert_univnet.py_docs.md)

### `torch`

Occurrences: 2

Context: ...tions under the License.  import argparse  import torch  from transformers import UnivNetConfig, UnivNetM...

[View in documentation](convert_univnet.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...the License.  import argparse  import torch  from transformers import UnivNetConfig, UnivNetModel, logging   log...

[View in documentation](convert_univnet.py_docs.md)

### `weight_g`

Occurrences: 16

Context: ...onv layer     mapping[f"{old_prefix}.input_conv.0.weight_g"] = f"{new_prefix}.input_conv.weight_g"     mappi...

[View in documentation](convert_univnet.py_docs.md)

### `weight_v`

Occurrences: 16

Context: ...weight_g"     mapping[f"{old_prefix}.input_conv.0.weight_v"] = f"{new_prefix}.input_conv.weight_v"     mappi...

[View in documentation](convert_univnet.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     # Get the generator's state dict     st...

[View in documentation](convert_univnet.py_docs.md)

