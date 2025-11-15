# Keywords: convert_audio_spectrogram_transformer_original_to_pytorch.py

**File**: `src/transformers/models/audio_spectrogram_transformer/convert_audio_spectrogram_transformer_original_to_pytorch.py`
**Keywords extracted**: 70

---

## Keyword Index

### `ASTConfig`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import ASTConfig, ASTFeatureExtractor, ASTForAudioClassification f...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import torch import torchaudio from datasets imp...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...fig.frequency_stride = 16     else:         raise ValueError("Model not supported")      repo_id = "huggingfac...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="ast-fin...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...URL: https://github.com/YuanGongND/ast"""  import argparse import json from pathlib import Path  import torc...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `audio_spectrogram_transformer`

Occurrences: 10

Context: ...in name:         name = name.replace("module.v", "audio_spectrogram_transformer")     if "cls_token" in name:         name = name...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...     ),     }      # load original state_dict     checkpoint_url = model_name_to_url[model_name]     state_dict = ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...dule.v", "audio_spectrogram_transformer")     if "cls_token" in name:         name = name.replace("cls_token"...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `convert_audio_spectrogram_transformer_checkpoint`

Occurrences: 2

Context: ...   state_dict.pop(k, None)   @torch.no_grad() def convert_audio_spectrogram_transformer_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...ad.1", "classifier.dense")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import Path  import torch import torchaudio from datasets import load_dataset from huggingface_hub import h...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `dist_token`

Occurrences: 2

Context: ...lace("cls_token", "embeddings.cls_token")     if "dist_token" in name:         name = name.replace("dist_token...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `distillation_token`

Occurrences: 1

Context: ...    name = name.replace("dist_token", "embeddings.distillation_token")     if "pos_embed" in name:         name = name...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 9

Context: ...== "ast-finetuned-audioset-10-10-0.4593":         expected_slice = torch.tensor([-0.8760, -7.0042, -8.6602])     e...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ... "speech-commands" not in model_name else 128     feature_extractor = ASTFeatureExtractor(mean=mean, std=std, max_len...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `frequency_stride`

Occurrences: 3

Context: ...e:         config.time_stride = 12         config.frequency_stride = 12     elif "14-14" in model_name:         conf...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `get_audio_spectrogram_transformer_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_audio_spectrogram_transformer_config(model_name):     config = ASTConfig()      if "10...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_audio_spectrogram_transformer...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `head_dist`

Occurrences: 2

Context: ...,         "module.v.head.bias",         "module.v.head_dist.weight",         "module.v.head_dist.bias",     ]...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...s import load_dataset from huggingface_hub import hf_hub_download  from transformers import ASTConfig, ASTFeatureEx...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..._num = int(key_split[3])             dim = config.hidden_size             if "weight" in key:                 o...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...torchaudio from datasets import load_dataset from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...rig_state_dict   def remove_keys(state_dict):     ignore_keys = [         "module.v.head.weight",         "modu...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...hub.com/YuanGongND/ast"""  import argparse import json from pathlib import Path  import torch import tor...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 2

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 7

Context: ...           key_split = key.split(".")             layer_num = int(key_split[3])             dim = config.hidd...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...port torch import torchaudio from datasets import load_dataset from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...lassification(config)     model.eval()      model.load_state_dict(new_state_dict)      # verify outputs on dummy in...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ame_to_url[model_name]     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # remove ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...udioClassification from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # remove some keys     remove_keys(sta...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...f "speech-commands" in model_name:         config.max_length = 128     elif "12-12" in model_name:         con...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `mlp_head`

Occurrences: 4

Context: ....layernorm")     # classifier head     if "module.mlp_head.0" in name:         name = name.replace("module.m...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 27

Context: ..._)   def get_audio_spectrogram_transformer_config(model_name):     config = ASTConfig()      if "10-10" in mod...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `model_name_to_url`

Occurrences: 2

Context: ...o_spectrogram_transformer_config(model_name)      model_name_to_url = {         "ast-finetuned-audioset-10-10-0.4593"...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...emove_keys(state_dict)     # rename some keys     new_state_dict = convert_state_dict(state_dict, config)      # l...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...re_keys:         state_dict.pop(k, None)   @torch.no_grad() def convert_audio_spectrogram_transformer_check...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...f "speech-commands" in model_name:         config.num_labels = 35         filename = "speech-commands-v2-id2la...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ...dense")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_audio_spectrogram_transformer_check...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...embed", "embeddings.position_embeddings")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     # transformer blocks     if "blo...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...anGongND/ast"""  import argparse import json from pathlib import Path  import torch import torchaudio from ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ..._token", "embeddings.distillation_token")     if "pos_embed" in name:         name = name.replace("pos_embed"...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...     name = name.replace("pos_embed", "embeddings.position_embeddings")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...io_spectrogram_transformer_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `remove_keys`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def remove_keys(state_dict):     ignore_keys = [         "module....

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..., v in id2label.items()}      return config   def rename_key(name):     if "module.v" in name:         name = ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...     raise ValueError("Model not supported")      repo_id = "huggingface/label-files"     if "speech-comman...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... feature_extractor(waveform, sampling_rate=16000, return_tensors="pt")      # forward pass     outputs = model(**i...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `sample_audio`

Occurrences: 1

Context: ...am-transformer-checkpoint",             filename="sample_audio.flac",             repo_type="dataset",         )...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...numpy()      inputs = feature_extractor(waveform, sampling_rate=16000, return_tensors="pt")      # forward pass  ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `speech_commands`

Occurrences: 1

Context: ...to Parquet         dataset = load_dataset("google/speech_commands", "v0.02", split="validation")         waveform =...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...val      return orig_state_dict   def remove_keys(state_dict):     ignore_keys = [         "module.v.head.weig...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `time_stride`

Occurrences: 3

Context: ...28     elif "12-12" in model_name:         config.time_stride = 12         config.frequency_stride = 12     eli...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 12

Context: ...arse import json from pathlib import Path  import torch import torchaudio from datasets import load_datas...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `torchaudio`

Occurrences: 2

Context: ...son from pathlib import Path  import torch import torchaudio from datasets import load_dataset from huggingfac...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import ASTConfig, ASTFeatureExtractor, ASTForAudi...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...TFeatureExtractor, ASTForAudioClassification from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_audio_spectrogram_transformer_original_to_pytorch.py_docs.md)

