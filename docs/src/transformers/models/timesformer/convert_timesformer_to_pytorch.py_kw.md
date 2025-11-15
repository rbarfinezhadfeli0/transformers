# Keywords: convert_timesformer_to_pytorch.py

**File**: `src/transformers/models/timesformer/convert_timesformer_to_pytorch.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...,         help=(             "URL of the original PyTorch checkpoint (on Google Drive) you'd like to conver...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `TimeSformer`

Occurrences: 2

Context: ...s and # limitations under the License. """Convert TimeSformer checkpoints from the original repository: https:/...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `TimesformerConfig`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import TimesformerConfig, TimesformerForVideoClassification, VideoMAEImage...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `TimesformerForVideoClassification`

Occurrences: 2

Context: ...load  from transformers import TimesformerConfig, TimesformerForVideoClassification, VideoMAEImageProcessor   def get_timesformer_con...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mething-v2-id2label.json"     else:         raise ValueError("Model name should either contain 'k400', 'k600' ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...https://github.com/MCG-NJU/TimeSformer"""  import argparse import json  import gdown import numpy as np impo...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `cached_download`

Occurrences: 1

Context: ... Drive     output = "pytorch_model.bin"     gdown.cached_download(checkpoint_url, output, quiet=False)     files = ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 4

Context: ... list(video)   def convert_timesformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_name, push_to_hu...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...      name = name.replace("encoder.", "")     if "cls_token" in name:         name = name.replace("cls_token"...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...lace("head", "classifier")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `convert_timesformer_checkpoint`

Occurrences: 2

Context: ...ideo = np.load(file)     return list(video)   def convert_timesformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_n...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...="hf-internal-testing/spaghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.lo...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 10

Context: ...ame == "timesformer-base-finetuned-k400":         expected_shape = torch.Size([1, 400])         expected_slice = t...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 10

Context: ...    expected_shape = torch.Size([1, 400])         expected_slice = torch.tensor([-0.3016, -0.7713, -0.4205])     e...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `gdown`

Occurrences: 2

Context: ...meSformer"""  import argparse import json  import gdown import numpy as np import torch from huggingface_...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `get_timesformer_config`

Occurrences: 2

Context: ...VideoClassification, VideoMAEImageProcessor   def get_timesformer_config(model_name):     config = TimesformerConfig()    ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...py as np import torch from huggingface_hub import hf_hub_download  from transformers import TimesformerConfig, Time...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...nput     image_processor = VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])     v...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...del.eval()      # verify model on basic input     image_processor = VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0....

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...me:         config.num_frames = 16         config.image_size = 448      repo_id = "huggingface/label-files"   ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...ideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])     video = prepare_video()     ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ...om/MCG-NJU/TimeSformer"""  import argparse import json  import gdown import numpy as np import torch fro...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 2

Context: ...odel.", "")          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...           key_split = key.split(".")             layer_num = int(key_split[1])             prefix = "timesfo...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...ot in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...convert_state_dict(state_dict, config)      model.load_state_dict(new_state_dict)     model.eval()      # verify mo...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...tput, quiet=False)     files = torch.load(output, map_location="cpu", weights_only=True)     if "model" in files...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 20

Context: ...deoMAEImageProcessor   def get_timesformer_config(model_name):     config = TimesformerConfig()      if "large...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `model_names`

Occurrences: 2

Context: ... model(**inputs)     logits = outputs.logits      model_names = [         # Kinetics-400 checkpoints (hr = high...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `model_state`

Occurrences: 1

Context: ...s["module"]     else:         state_dict = files["model_state"]     new_state_dict = convert_state_dict(state_d...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...se:         state_dict = files["model_state"]     new_state_dict = convert_state_dict(state_dict, config)      mod...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...g()      if "large" in model_name:         config.num_frames = 96      if "hr" in model_name:         config.n...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...iles"     if "k400" in model_name:         config.num_labels = 400         filename = "kinetics400-id2label.js...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... import argparse import json  import gdown import numpy as np import torch from huggingface_hub import hf...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 7

Context: ...ifier")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_timesformer_checkpoint(         arg...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ..."timesformer.embeddings.time_embeddings")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...place("patch_embed.proj", "timesformer.embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...ken", "timesformer.embeddings.cls_token")     if "pos_embed" in name:         name = name.replace("pos_embed"...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...name.replace("pos_embed", "timesformer.embeddings.position_embeddings")     if "time_embed" in name:         name = nam...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ... 185 189 193 198 202 206 210 215 219 223 227] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...kpoint_url, pytorch_dump_folder_path, model_name, push_to_hub):     config = get_timesformer_config(model_name)...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...ef convert_timesformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_name, push_to_hub):     config = get_times...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... checkpoint, hosted on Google Drive     output = "pytorch_model.bin"     gdown.cached_download(checkpoint_url, ou...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..., v in id2label.items()}      return config   def rename_key(name):     if "encoder." in name:         name = ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ..._frames = 16         config.image_size = 448      repo_id = "huggingface/label-files"     if "k400" in mode...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...e_video()     inputs = image_processor(video[:8], return_tensors="pt")      outputs = model(**inputs)     logits =...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path}")         image_processor.save_pretrained(pytorch_dump_folder_path)         model.save_pret...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...ights_only=True)     if "model" in files:         state_dict = files["model"]     elif "module" in files:     ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `temporal_attention`

Occurrences: 2

Context: ...me:         name = name.replace("temporal_attn", "temporal_attention.output.dense")     if "temporal_fc" in name:     ...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `temporal_attn`

Occurrences: 2

Context: ...e("temporal_norm1", "temporal_layernorm")     if "temporal_attn.proj" in name:         name = name.replace("tempo...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `temporal_dense`

Occurrences: 1

Context: ...name:         name = name.replace("temporal_fc", "temporal_dense")     if "norm1" in name and "temporal" not in na...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `temporal_fc`

Occurrences: 2

Context: ...attn", "temporal_attention.output.dense")     if "temporal_fc" in name:         name = name.replace("temporal_f...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `temporal_layernorm`

Occurrences: 1

Context: ...e:         name = name.replace("temporal_norm1", "temporal_layernorm")     if "temporal_attn.proj" in name:         na...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `time_embed`

Occurrences: 2

Context: ...esformer.embeddings.position_embeddings")     if "time_embed" in name:         name = name.replace("time_embed...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `time_embeddings`

Occurrences: 1

Context: ...ame.replace("time_embed", "timesformer.embeddings.time_embeddings")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `torch`

Occurrences: 21

Context: ...port json  import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import TimesformerConfig, TimesformerForVideoClas...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...   files = torch.load(output, map_location="cpu", weights_only=True)     if "model" in files:         state_dict...

[View in documentation](convert_timesformer_to_pytorch.py_docs.md)

