# Keywords: convert_swin_timm_to_pytorch.py

**File**: `src/transformers/models/swin/convert_swin_timm_to_pytorch.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import AutoImageProcessor, SwinConfig, SwinForImageClassification   def get...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import AutoImageProcessor, Swi...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...age  from transformers import AutoImageProcessor, SwinConfig, SwinForImageClassification   def get_swin_config...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `SwinForImageClassification`

Occurrences: 2

Context: ...ansformers import AutoImageProcessor, SwinConfig, SwinForImageClassification   def get_swin_config(swin_name):     config = Sw...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--swin_name",         default="swin_tin...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...ayers[layer_num].blocks[block_num].attention.self.all_head_size              if "weight" in key:                 ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json  import requests import timm import t...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `block_num`

Occurrences: 8

Context: ...        layer_num = int(key_split[1])             block_num = int(key_split[3])             dim = model.swin....

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...     name = "swin." + name      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_stat...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `convert_swin_checkpoint`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def convert_swin_checkpoint(swin_name, pytorch_dump_folder_path):     timm_mo...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ... pytorch_dump_folder_path):     timm_model = timm.create_model(swin_name, pretrained=True)     timm_model.eval()...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...lit[3][-1])      if model_size == "tiny":         embed_dim = 96         depths = (2, 2, 6, 2)         num_he...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...69.jpg"      image_processor = AutoImageProcessor.from_pretrained("microsoft/{}".format(swin_name.replace("_", "-")...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `get_swin_config`

Occurrences: 2

Context: ...sor, SwinConfig, SwinForImageClassification   def get_swin_config(swin_name):     config = SwinConfig()     name_sp...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort timm import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import A...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `hf_outs`

Occurrences: 2

Context: ...imm_outs = timm_model(inputs["pixel_values"])     hf_outs = model(**inputs).logits      assert torch.allclo...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...on  import requests import timm import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...es.cocodataset.org/val2017/000000039769.jpg"      image_processor = AutoImageProcessor.from_pretrained("microsoft/{...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...= {v: k for k, v in id2label.items()}      config.image_size = img_size     config.num_labels = num_classes   ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `img_size`

Occurrences: 2

Context: ...me.split("_")      model_size = name_split[1]     img_size = int(name_split[4])     window_size = int(name_s...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...import argparse import json  import requests import timm import torch from hu...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...  continue         elif "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ...           key_split = key.split(".")             layer_num = int(key_split[1])             block_num = int(k...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...2" in name:         name = name.replace("norm2", "layernorm_after")     if "mlp.fc1" in name:         name = name.r...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...1" in name:         name = name.replace("norm1", "layernorm_before")     if "norm2" in name:         name = name.rep...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...te_dict(timm_model.state_dict(), model)     model.load_state_dict(new_state_dict)      url = "http://images.cocodat...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `model_size`

Occurrences: 4

Context: ...nfig()     name_split = swin_name.split("_")      model_size = name_split[1]     img_size = int(name_split[4])...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `name_split`

Occurrences: 4

Context: ..._config(swin_name):     config = SwinConfig()     name_split = swin_name.split("_")      model_size = name_spl...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...ImageClassification(config)     model.eval()      new_state_dict = convert_state_dict(timm_model.state_dict(), mod...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...12, 24, 48)      if "in22k" in swin_name:         num_classes = 21841     else:         num_classes = 1000     ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...ed_dim = 96         depths = (2, 2, 6, 2)         num_heads = (3, 6, 12, 24)     elif model_size == "small": ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...s()}      config.image_size = img_size     config.num_labels = num_classes     config.embed_dim = embed_dim   ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ... + name      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_state_dict.copy():  ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_swin_checkpoint(args.swin_name, arg...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...    return config   def rename_key(name):     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...tensors="pt")      timm_outs = timm_model(inputs["pixel_values"])     hf_outs = model(**inputs).logits      asse...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...ate_dict   def convert_swin_checkpoint(swin_name, pytorch_dump_folder_path):     timm_model = timm.create_model(swin_name, p...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...indow_size = window_size      return config   def rename_key(name):     if "patch_embed.proj" in name:        ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...1841     else:         num_classes = 1000         repo_id = "huggingface/label-files"         filename = "i...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...import argparse import json  import requests import timm import torch from huggingface_hub imp...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...).raw)     inputs = image_processor(images=image, return_tensors="pt")      timm_outs = timm_model(inputs["pixel_v...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...n_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)      print(f"Saving ima...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...   new_state_dict = convert_state_dict(timm_model.state_dict(), model)     model.load_state_dict(new_state_dic...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `swin_name`

Occurrences: 10

Context: ... SwinForImageClassification   def get_swin_config(swin_name):     config = SwinConfig()     name_split = swin...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `timm`

Occurrences: 3

Context: ...port argparse import json  import requests import timm import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `timm_model`

Occurrences: 4

Context: ...ckpoint(swin_name, pytorch_dump_folder_path):     timm_model = timm.create_model(swin_name, pretrained=True)  ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `timm_outs`

Occurrences: 2

Context: ...processor(images=image, return_tensors="pt")      timm_outs = timm_model(inputs["pixel_values"])     hf_outs ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...e import json  import requests import timm import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import AutoImageProcessor, SwinConfig, SwinForIma...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...me_split[1]     img_size = int(name_split[4])     window_size = int(name_split[3][-1])      if model_size == "t...

[View in documentation](convert_swin_timm_to_pytorch.py_docs.md)

