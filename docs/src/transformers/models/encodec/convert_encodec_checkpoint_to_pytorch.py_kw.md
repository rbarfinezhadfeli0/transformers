# Keywords: convert_encodec_checkpoint_to_pytorch.py

**File**: `src/transformers/models/encodec/convert_encodec_checkpoint_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model",    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `EnCodec`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert EnCodec checkpoints."""  import argparse  import torch  f...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `EncodecConfig`

Occurrences: 3

Context: ...rse  import torch  from transformers import (     EncodecConfig,     EncodecFeatureExtractor,     EncodecModel,  ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ...from transformers import (     EncodecConfig,     EncodecFeatureExtractor,     EncodecModel,     logging, )   # checkpoints...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `EncodecModel`

Occurrences: 2

Context: ...  EncodecConfig,     EncodecFeatureExtractor,     EncodecModel,     logging, )   # checkpoints downloaded from: ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model."     )     parser.add_argument(         "-...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...pe      if hf_shape != value.shape:         raise ValueError(             f"Shape of hf {key + '.' + weight_ty...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model",         default="encodec_24kh...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert EnCodec checkpoints."""  import argparse  import torch  from transformers import (     Enc...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `audio_channels`

Occurrences: 2

Context: ...     config.sampling_rate = 48_000         config.audio_channels = 2         config.use_causal_conv = False       ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `best_state`

Occurrences: 2

Context: ....load(checkpoint_path, weights_only=True)     if "best_state" in original_checkpoint:         # we might have ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rad() def convert_checkpoint(     model_name,     checkpoint_path,     pytorch_dump_folder_path,     config_path=No...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `chunk_length_s`

Occurrences: 3

Context: ...m"         config.normalize = True         config.chunk_length_s = 1.0         config.overlap = 0.01     else:    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `cluster_size`

Occurrences: 2

Context: ...ook.inited",     "quantizer.vq.layers.*._codebook.cluster_size": "quantizer.layers.*.codebook.cluster_size",    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `codebook_size`

Occurrences: 1

Context: ...     config.sampling_rate = 32_000         config.codebook_size = 2048         config.use_causal_conv = False    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `compression_state_dict`

Occurrences: 1

Context: ...ggingface.co/facebook/musicgen-small/resolve/main/compression_state_dict.bin # https://dl.fbaipublicfiles.com/encodec/v0/e...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...heckpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `convert_checkpoint`

Occurrences: 2

Context: ...eights: {unused_weights}")   @torch.no_grad() def convert_checkpoint(     model_name,     checkpoint_path,     pytorch...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `embed_avg`

Occurrences: 4

Context: ...book.embed",     "quantizer.vq.layers.*._codebook.embed_avg": "quantizer.layers.*.codebook.embed_avg", } MAPP...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...el_name}")      model = EncodecModel(config)      feature_extractor = EncodecFeatureExtractor(         feature_size=c...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ture_extractor = EncodecFeatureExtractor(         feature_size=config.audio_channels,         sampling_rate=conf...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ..._path is not None:         config = EncodecConfig.from_pretrained(config_path)     else:         config = EncodecCo...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 3

Context: ... []   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h   logging.set_verbosity_info() logger = logging.get_logger("transformers.models.encodec")  MAPPING_QUANTIZER...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 2

Context: ...n False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []      if mod...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `hf_pointer`

Occurrences: 21

Context: ..._KEYS = [] IGNORE_KEYS = []   def set_recursively(hf_pointer, key, value, full_name, weight_type):     for att...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `hf_shape`

Occurrences: 4

Context: ...tribute)      if weight_type is not None:         hf_shape = getattr(hf_pointer, weight_type).shape     else...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...zed from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:         if key.ends...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `is_used`

Occurrences: 3

Context: ...name} was ignored")             continue          is_used = False         for key, mapped_key in MAPPING.it...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...        if "*" in mapped_key:                     layer_index = name.split(key)[0].split(".")[-2]              ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `mapped_key`

Occurrences: 5

Context: ...ontinue          is_used = False         for key, mapped_key in MAPPING.items():             if "*" in key:   ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []      if model_name in [...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ing(f"Unused weights: {unused_weights}")   @torch.no_grad() def convert_checkpoint(     model_name,     che...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `norm_type`

Occurrences: 1

Context: ...    config.use_causal_conv = False         config.norm_type = "time_group_norm"         config.normalize = Tr...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 4

Context: ...running_var.data = value     elif weight_type == "num_batches_tracked":         hf_pointer.num_batches_tracked.data = v...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `num_filters`

Occurrences: 1

Context: ...  config.target_bandwidths = [2.2]         config.num_filters = 64         config.sampling_rate = 32_000       ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `orig_dict`

Occurrences: 2

Context: ...e     return False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weights = []  ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `original_checkpoint`

Occurrences: 5

Context: ...or.save_pretrained(pytorch_dump_folder_path)      original_checkpoint = torch.load(checkpoint_path, weights_only=True) ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...n the Hugging Face hub."     )      args = parser.parse_args()     convert_checkpoint(         args.model,    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...Pushing to the hub...")         feature_extractor.push_to_hub(repo_id)         model.push_to_hub(repo_id)   if ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ckpoint(     model_name,     checkpoint_path,     pytorch_dump_folder_path,     config_path=None,     repo_id=None, ):     "...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `recursively_load_weights`

Occurrences: 2

Context: ...e:             return True     return False   def recursively_load_weights(orig_dict, hf_model, model_name):     unused_weig...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...torch_dump_folder_path,     config_path=None,     repo_id=None, ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...ointer.bias.data = value     elif weight_type == "running_mean":         hf_pointer.running_mean.data = value   ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...unning_mean.data = value     elif weight_type == "running_var":         hf_pointer.running_var.data = value    ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...2]         config.num_filters = 64         config.sampling_rate = 32_000         config.codebook_size = 2048     ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...erlap=config.overlap,     )     feature_extractor.save_pretrained(pytorch_dump_folder_path)      original_checkpoin...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `set_recursively`

Occurrences: 2

Context: ...48K, } TOP_LEVEL_KEYS = [] IGNORE_KEYS = []   def set_recursively(hf_pointer, key, value, full_name, weight_type): ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...om/encodec/v0/encodec_48khz-7e698e3e.th   logging.set_verbosity_info() logger = logging.get_logger("transformers.model...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `should_ignore`

Occurrences: 2

Context: ...se '')} was initialized from {full_name}.")   def should_ignore(name, ignore_keys):     for key in ignore_keys:  ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `target_bandwidths`

Occurrences: 2

Context: ...g.upsampling_ratios = [8, 5, 4, 4]         config.target_bandwidths = [2.2]         config.num_filters = 64         c...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `time_group_norm`

Occurrences: 1

Context: ...e_causal_conv = False         config.norm_type = "time_group_norm"         config.normalize = True         config.c...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ... EnCodec checkpoints."""  import argparse  import torch  from transformers import (     EncodecConfig,   ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ckpoints."""  import argparse  import torch  from transformers import (     EncodecConfig,     EncodecFeatureExt...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `unused_weights`

Occurrences: 3

Context: ...oad_weights(orig_dict, hf_model, model_name):     unused_weights = []      if model_name in ["encodec_24khz", "enc...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `upsampling_ratios`

Occurrences: 2

Context: ...lif model_name == "encodec_32khz":         config.upsampling_ratios = [8, 5, 4, 4]         config.target_bandwidths =...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `use_causal_conv`

Occurrences: 2

Context: ...       config.codebook_size = 2048         config.use_causal_conv = False         config.normalize = False         ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...e         config.normalize = False         config.use_conv_shortcut = False     elif model_name == "encodec_48khz":  ...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...nter.weight.data = value     elif weight_type == "weight_g":         hf_pointer.weight_g.data = value     el...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `weight_type`

Occurrences: 39

Context: ...et_recursively(hf_pointer, key, value, full_name, weight_type):     for attribute in key.split("."):         hf...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...er.weight_g.data = value     elif weight_type == "weight_v":         hf_pointer.weight_v.data = value     el...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...original_checkpoint = torch.load(checkpoint_path, weights_only=True)     if "best_state" in original_checkpoint:...

[View in documentation](convert_encodec_checkpoint_to_pytorch.py_docs.md)

