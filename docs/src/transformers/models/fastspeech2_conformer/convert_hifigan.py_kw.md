# Keywords: convert_hifigan.py

**File**: `src/transformers/models/fastspeech2_conformer/convert_hifigan.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", re...

[View in documentation](convert_hifigan.py_docs.md)

### `FastSpeech2ConformerHifiGan`

Occurrences: 2

Context: ...mport torch import yaml  from transformers import FastSpeech2ConformerHifiGan, FastSpeech2ConformerHifiGanConfig, logging   log...

[View in documentation](convert_hifigan.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...nder the License. """Convert FastSpeech2Conformer HiFi-GAN checkpoint."""  import argparse from pathlib ...

[View in documentation](convert_hifigan.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_hifigan.py_docs.md)

### `Path`

Occurrences: 5

Context: ...eckpoint."""  import argparse from pathlib import Path  import torch import yaml  from transformers impo...

[View in documentation](convert_hifigan.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_hifigan.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ocoder_type != "hifigan_generator":         raise TypeError(f"Vocoder config must be for `hifigan_generator`,...

[View in documentation](convert_hifigan.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--checkpoint_path", required=True, default=None,...

[View in documentation](convert_hifigan.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...items() if vocoder_key_prefix in k}      hf_model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoi...

[View in documentation](convert_hifigan.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...tSpeech2Conformer HiFi-GAN checkpoint."""  import argparse from pathlib import Path  import torch import yam...

[View in documentation](convert_hifigan.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rch.no_grad() def convert_hifigan_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     yaml_config_pa...

[View in documentation](convert_hifigan.py_docs.md)

### `config_kwargs`

Occurrences: 2

Context: ..., ):     if yaml_config_path is not None:         config_kwargs = remap_hifigan_yaml_config(yaml_config_path)    ...

[View in documentation](convert_hifigan.py_docs.md)

### `conv_post`

Occurrences: 3

Context: ...nt[f"blocks.{i}.convs2.{j}.1.bias"]      hf_model.conv_post.weight_g.data = checkpoint["output_conv.1.weight_...

[View in documentation](convert_hifigan.py_docs.md)

### `conv_pre`

Occurrences: 3

Context: ...}      hf_model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]...

[View in documentation](convert_hifigan.py_docs.md)

### `convert_hifigan_checkpoint`

Occurrences: 2

Context: ...      return remapped_dict   @torch.no_grad() def convert_hifigan_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_hifigan.py_docs.md)

### `espnet_config_key`

Occurrences: 3

Context: ...r_params = args.tts_conf["vocoder_params"]      # espnet_config_key -> hf_config_key     key_mappings = {         "ch...

[View in documentation](convert_hifigan.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.FastSpeech2Conformer")   def...

[View in documentation](convert_hifigan.py_docs.md)

### `hf_config_key`

Occurrences: 3

Context: ...onf["vocoder_params"]      # espnet_config_key -> hf_config_key     key_mappings = {         "channels": "upsampl...

[View in documentation](convert_hifigan.py_docs.md)

### `hf_model`

Occurrences: 18

Context: ...Speech2Conformer")   def load_weights(checkpoint, hf_model, config):     vocoder_key_prefix = "tts.generator...

[View in documentation](convert_hifigan.py_docs.md)

### `hifigan_generator`

Occurrences: 2

Context: ....tts_conf["vocoder_type"]     if vocoder_type != "hifigan_generator":         raise TypeError(f"Vocoder config must b...

[View in documentation](convert_hifigan.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ... "channels": "upsample_initial_channel",         "in_channels": "model_in_dim",         "resblock_dilations": "...

[View in documentation](convert_hifigan.py_docs.md)

### `input_conv`

Occurrences: 3

Context: ...    hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]     hf_model.conv_pre.weight_v.data = ...

[View in documentation](convert_hifigan.py_docs.md)

### `key_mappings`

Occurrences: 2

Context: ...s"]      # espnet_config_key -> hf_config_key     key_mappings = {         "channels": "upsample_initial_channel...

[View in documentation](convert_hifigan.py_docs.md)

### `leaky_relu_slope`

Occurrences: 1

Context: ...ct["normalize_before"] = False     remapped_dict["leaky_relu_slope"] = vocoder_params["nonlinear_activation_params"]...

[View in documentation](convert_hifigan.py_docs.md)

### `load_weights`

Occurrences: 2

Context: ..."transformers.models.FastSpeech2Conformer")   def load_weights(checkpoint, hf_model, config):     vocoder_key_pr...

[View in documentation](convert_hifigan.py_docs.md)

### `model_in_dim`

Occurrences: 1

Context: ...psample_initial_channel",         "in_channels": "model_in_dim",         "resblock_dilations": "resblock_dilatio...

[View in documentation](convert_hifigan.py_docs.md)

### `negative_slope`

Occurrences: 1

Context: ... = vocoder_params["nonlinear_activation_params"]["negative_slope"]      return remapped_dict   @torch.no_grad() de...

[View in documentation](convert_hifigan.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...gative_slope"]      return remapped_dict   @torch.no_grad() def convert_hifigan_checkpoint(     checkpoint_...

[View in documentation](convert_hifigan.py_docs.md)

### `nonlinear_activation_params`

Occurrences: 1

Context: ...mapped_dict["leaky_relu_slope"] = vocoder_params["nonlinear_activation_params"]["negative_slope"]      return remapped_dict   @...

[View in documentation](convert_hifigan.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ...args.tts_conf["sampling_rate"]     remapped_dict["normalize_before"] = False     remapped_dict["leaky_relu_slope"] =...

[View in documentation](convert_hifigan.py_docs.md)

### `orig_checkpoint`

Occurrences: 2

Context: ... model = FastSpeech2ConformerHifiGan(config)      orig_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_hifigan.py_docs.md)

### `output_conv`

Occurrences: 3

Context: ...   hf_model.conv_post.weight_g.data = checkpoint["output_conv.1.weight_g"]     hf_model.conv_post.weight_v.data...

[View in documentation](convert_hifigan.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_hifigan_checkpoint(         args.ch...

[View in documentation](convert_hifigan.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mer HiFi-GAN checkpoint."""  import argparse from pathlib import Path  import torch import yaml  from trans...

[View in documentation](convert_hifigan.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...     print("Pushing to the hub...")         model.push_to_hub(repo_id)   if __name__ == "__main__":     parser ...

[View in documentation](convert_hifigan.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...vert_hifigan_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     yaml_config_path=None,     repo_id=None, ): ...

[View in documentation](convert_hifigan.py_docs.md)

### `remap_hifigan_yaml_config`

Occurrences: 2

Context: ...1.bias"]      hf_model.remove_weight_norm()   def remap_hifigan_yaml_config(yaml_config_path):     with Path(yaml_config_path...

[View in documentation](convert_hifigan.py_docs.md)

### `remapped_dict`

Occurrences: 6

Context: ...hifigan_generator`, but got {vocoder_type}")      remapped_dict = {}     vocoder_params = args.tts_conf["vocoder_...

[View in documentation](convert_hifigan.py_docs.md)

### `remove_weight_norm`

Occurrences: 1

Context: ... = checkpoint["output_conv.1.bias"]      hf_model.remove_weight_norm()   def remap_hifigan_yaml_config(yaml_config_pat...

[View in documentation](convert_hifigan.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ..._dump_folder_path,     yaml_config_path=None,     repo_id=None, ):     if yaml_config_path is not None:    ...

[View in documentation](convert_hifigan.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 2

Context: ...kernel_sizes)):         for j in range(len(config.resblock_dilation_sizes)):             hf_model.resblocks[i].convs1[j].we...

[View in documentation](convert_hifigan.py_docs.md)

### `resblock_dilations`

Occurrences: 1

Context: ...,         "in_channels": "model_in_dim",         "resblock_dilations": "resblock_dilation_sizes",         "resblock_ke...

[View in documentation](convert_hifigan.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 3

Context: ... in range(len(config.upsample_rates) * len(config.resblock_kernel_sizes)):         for j in range(len(config.resblock_dil...

[View in documentation](convert_hifigan.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...("r", encoding="utf-8") as f:         args = yaml.safe_load(f)         args = argparse.Namespace(**args)     ...

[View in documentation](convert_hifigan.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...oder_params[espnet_config_key]     remapped_dict["sampling_rate"] = args.tts_conf["sampling_rate"]     remapped_d...

[View in documentation](convert_hifigan.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...eights(orig_checkpoint, model, config)      model.save_pretrained(pytorch_dump_folder_path)      if repo_id:       ...

[View in documentation](convert_hifigan.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...tSpeech2ConformerHifiGanConfig, logging   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_hifigan.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import argparse from pathlib import Path  import torch import yaml  from transformers import FastSpeech2...

[View in documentation](convert_hifigan.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...thlib import Path  import torch import yaml  from transformers import FastSpeech2ConformerHifiGan, FastSpeech2Co...

[View in documentation](convert_hifigan.py_docs.md)

### `tts_conf`

Occurrences: 3

Context: ...gparse.Namespace(**args)      vocoder_type = args.tts_conf["vocoder_type"]     if vocoder_type != "hifigan_g...

[View in documentation](convert_hifigan.py_docs.md)

### `upsample_initial_channel`

Occurrences: 1

Context: ...fig_key     key_mappings = {         "channels": "upsample_initial_channel",         "in_channels": "model_in_dim",         ...

[View in documentation](convert_hifigan.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 2

Context: ..._kernel_sizes": "resblock_kernel_sizes",         "upsample_kernel_sizes": "upsample_kernel_sizes",         "upsample_scal...

[View in documentation](convert_hifigan.py_docs.md)

### `upsample_rates`

Occurrences: 3

Context: ..."input_conv.bias"]      for i in range(len(config.upsample_rates)):         hf_model.upsampler[i].weight_g.data = ...

[View in documentation](convert_hifigan.py_docs.md)

### `upsample_scales`

Occurrences: 1

Context: ..._kernel_sizes": "upsample_kernel_sizes",         "upsample_scales": "upsample_rates",     }     for espnet_config_k...

[View in documentation](convert_hifigan.py_docs.md)

### `vocoder_key_prefix`

Occurrences: 3

Context: ...f load_weights(checkpoint, hf_model, config):     vocoder_key_prefix = "tts.generator.vocoder."     checkpoint = {k.re...

[View in documentation](convert_hifigan.py_docs.md)

### `vocoder_params`

Occurrences: 4

Context: ... got {vocoder_type}")      remapped_dict = {}     vocoder_params = args.tts_conf["vocoder_params"]      # espnet_c...

[View in documentation](convert_hifigan.py_docs.md)

### `vocoder_type`

Occurrences: 4

Context: ...f)         args = argparse.Namespace(**args)      vocoder_type = args.tts_conf["vocoder_type"]     if vocoder_ty...

[View in documentation](convert_hifigan.py_docs.md)

### `weight_g`

Occurrences: 10

Context: ..._model.apply_weight_norm()      hf_model.conv_pre.weight_g.data = checkpoint["input_conv.weight_g"]     hf_m...

[View in documentation](convert_hifigan.py_docs.md)

### `weight_v`

Occurrences: 10

Context: ...oint["input_conv.weight_g"]     hf_model.conv_pre.weight_v.data = checkpoint["input_conv.weight_v"]     hf_m...

[View in documentation](convert_hifigan.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...    orig_checkpoint = torch.load(checkpoint_path, weights_only=True)     load_weights(orig_checkpoint, model, co...

[View in documentation](convert_hifigan.py_docs.md)

### `yaml`

Occurrences: 3

Context: ...rse from pathlib import Path  import torch import yaml  from transformers import FastSpeech2ConformerHif...

[View in documentation](convert_hifigan.py_docs.md)

### `yaml_config_path`

Occurrences: 7

Context: ...ove_weight_norm()   def remap_hifigan_yaml_config(yaml_config_path):     with Path(yaml_config_path).open("r", encod...

[View in documentation](convert_hifigan.py_docs.md)

