# Keywords: convert_videomae_to_pytorch.py

**File**: `src/transformers/models/videomae/convert_videomae_to_pytorch.py`
**Keywords extracted**: 72

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...,         help=(             "URL of the original PyTorch checkpoint (on Google Drive) you'd like to conver...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...v2-id2label.json"         else:             raise ValueError("Model name should either contain 'kinetics' or '...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...y: https://github.com/MCG-NJU/VideoMAE"""  import argparse import json  import gdown import numpy as np impo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `bool_masked_pos`

Occurrences: 2

Context: ...="hf-internal-testing/bool-masked-pos", filename="bool_masked_pos.pt")         inputs["bool_masked_pos"] = torch.lo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `cached_download`

Occurrences: 1

Context: ... Drive     output = "pytorch_model.bin"     gdown.cached_download(checkpoint_url, output, quiet=False)     files = ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 4

Context: ...urn list(video)   def convert_videomae_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_name, push_to_hu...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...      name = name.replace("encoder.", "")     if "cls_token" in name:         name = name.replace("cls_token"...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...lace("head", "classifier")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `convert_videomae_checkpoint`

Occurrences: 2

Context: ...ideo = np.load(file)     return list(video)   def convert_videomae_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_n...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_embed`

Occurrences: 3

Context: ...= name.replace("mlp.fc2", "output.dense")     if "decoder_embed" in name:         name = name.replace("decoder_em...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...ig.decoder_num_attention_heads = 3         config.decoder_hidden_size = 192         config.decoder_intermediate_size = ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 3

Context: ...  config.decoder_hidden_size = 192         config.decoder_intermediate_size = 768     elif "large" in model_name:         con...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...   name = name.replace("decoder.blocks", "decoder.decoder_layers")     if "blocks" in name:         name = name.re...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_norm`

Occurrences: 3

Context: ..."decoder_embed", "decoder.decoder_embed")     if "decoder_norm" in name:         name = name.replace("decoder_no...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 3

Context: ...fig.decoder_num_hidden_layers = 12         config.decoder_num_attention_heads = 3         config.decoder_hidden_size = 192     ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 3

Context: ...   config.num_attention_heads = 16         config.decoder_num_hidden_layers = 12         config.decoder_num_attention_heads =...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_pos_embed`

Occurrences: 3

Context: ..._token", "videomae.embeddings.cls_token")     if "decoder_pos_embed" in name:         name = name.replace("decoder_po...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `decoder_pred`

Occurrences: 3

Context: ...e("decoder_norm", "decoder.decoder_norm")     if "decoder_pred" in name:         name = name.replace("decoder_pr...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...="hf-internal-testing/spaghetti-video", filename="eating_spaghetti.npy", repo_type="dataset"     )     video = np.lo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `expected_loss`

Occurrences: 2

Context: ...zed and unnormalized targets for this one         expected_loss = torch.tensor([0.5142]) if config.norm_pix_loss ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 14

Context: ...e == "videomae-small-finetuned-kinetics":         expected_shape = torch.Size([1, 400])         expected_slice = t...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 15

Context: ...    expected_shape = torch.Size([1, 400])         expected_slice = torch.tensor([-0.9291, -0.4061, -0.9307])     e...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `gdown`

Occurrences: 2

Context: .../VideoMAE"""  import argparse import json  import gdown import numpy as np import torch from huggingface_...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `get_videomae_config`

Occurrences: 2

Context: ...assification,     VideoMAEImageProcessor, )   def get_videomae_config(model_name):     config = VideoMAEConfig()      s...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...py as np import torch from huggingface_hub import hf_hub_download  from transformers import (     VideoMAEConfig,  ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ig):     if "small" in model_name:         config.hidden_size = 384         config.intermediate_size = 1536    ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...nput     image_processor = VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])     v...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...del.eval()      # verify model on basic input     image_processor = VideoMAEImageProcessor(image_mean=[0.5, 0.5, 0....

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...ideoMAEImageProcessor(image_mean=[0.5, 0.5, 0.5], image_std=[0.5, 0.5, 0.5])     video = prepare_video()     ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...:         config.hidden_size = 384         config.intermediate_size = 1536         config.num_hidden_layers = 12     ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...b.com/MCG-NJU/VideoMAE"""  import argparse import json  import gdown import numpy as np import torch fro...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...oder.", "")          if "qkv" in key:             key_split = key.split(".")             if key.startswith("d...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ... dim = config.decoder_hidden_size                 layer_num = int(key_split[2])                 prefix = "dec...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...convert_state_dict(state_dict, config)      model.load_state_dict(new_state_dict)     model.eval()      # verify mo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `local_path`

Occurrences: 2

Context: ...")      if "finetuned" not in model_name:         local_path = hf_hub_download(repo_id="hf-internal-testing/bo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...tput, quiet=False)     files = torch.load(output, map_location="cpu", weights_only=True)     if "model" in files...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 33

Context: ...deoMAEImageProcessor, )   def get_videomae_config(model_name):     config = VideoMAEConfig()      set_architec...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `model_names`

Occurrences: 2

Context: ... model(**inputs)     logits = outputs.logits      model_names = [         "videomae-small-finetuned-kinetics", ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...   else:         state_dict = files["module"]     new_state_dict = convert_state_dict(state_dict, config)      mod...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `norm_pix_loss`

Occurrences: 1

Context: ... expected_loss = torch.tensor([0.5142]) if config.norm_pix_loss else torch.tensor([0.6469])     elif model_name =...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...     config.num_hidden_layers = 12         config.num_attention_heads = 16         config.decoder_num_hidden_layers = 1...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...   config.intermediate_size = 1536         config.num_hidden_layers = 12         config.num_attention_heads = 16     ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...  if "kinetics" in model_name:             config.num_labels = 400             filename = "kinetics400-id2labe...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... import argparse import json  import gdown import numpy as np import torch from huggingface_hub import hf...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ...ifier")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_videomae_checkpoint(args.checkpoint...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...videomae.embeddings.position_embeddings")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ....replace("patch_embed.proj", "videomae.embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ..._pos_embed", "decoder.decoder_pos_embed")     if "pos_embed" in name and "decoder" not in name:         name ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ... = name.replace("pos_embed", "videomae.embeddings.position_embeddings")     if "patch_embed.proj" in name:         name...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ... 185 189 193 198 202 206 210 215 219 223 227] def prepare_video():     file = hf_hub_download(         repo_id="h...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...kpoint_url, pytorch_dump_folder_path, model_name, push_to_hub):     config = get_videomae_config(model_name)   ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...  def convert_videomae_checkpoint(checkpoint_url, pytorch_dump_folder_path, model_name, push_to_hub):     config = get_video...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... checkpoint, hosted on Google Drive     output = "pytorch_model.bin"     gdown.cached_download(checkpoint_url, ou...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...ither "small", "base", "large", or "huge"')   def rename_key(name):     if "encoder." in name:         name = ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ... False      if "finetuned" in model_name:         repo_id = "huggingface/label-files"         if "kinetics"...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...epare_video()     inputs = image_processor(video, return_tensors="pt")      if "finetuned" not in model_name:     ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path}")         image_processor.save_pretrained(pytorch_dump_folder_path)         model.save_pret...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `set_architecture_configs`

Occurrences: 2

Context: ...g(model_name):     config = VideoMAEConfig()      set_architecture_configs(model_name, config)      if "finetuned" not in mo...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...ights_only=True)     if "model" in files:         state_dict = files["model"]     else:         state_dict = f...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `torch`

Occurrences: 34

Context: ...port json  import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     VideoMAEConfig,     VideoMAEForPreTr...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `use_mean_pooling`

Occurrences: 1

Context: ... if "finetuned" not in model_name:         config.use_mean_pooling = False      if "finetuned" in model_name:       ...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...   files = torch.load(output, map_location="cpu", weights_only=True)     if "model" in files:         state_dict...

[View in documentation](convert_videomae_to_pytorch.py_docs.md)

