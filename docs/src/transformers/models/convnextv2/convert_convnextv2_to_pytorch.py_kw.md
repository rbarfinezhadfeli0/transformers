# Keywords: convert_convnextv2_to_pytorch.py

**File**: `src/transformers/models/convnextv2/convert_convnextv2_to_pytorch.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ...sitory.  URL: https://github.com/facebookresearch/ConvNeXt"""  import argparse import json import os  import...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `ConvNextImageProcessor`

Occurrences: 3

Context: ...d from PIL import Image  from transformers import ConvNextImageProcessor, ConvNextV2Config, ConvNextV2ForImageClassificati...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import ConvNextImageProcessor,...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...assification from transformers.image_utils import PILImageResampling from transformers.utils import logging   logging....

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....0682, -0.1979, -0.2826])     else:         raise ValueError(f"Unknown URL: {checkpoint_url}")      assert tor...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...//github.com/facebookresearch/ConvNeXt"""  import argparse import json import os  import requests import tor...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 53

Context: ....get_logger(__name__)   def get_convnextv2_config(checkpoint_url):     config = ConvNextV2Config()      if "atto" ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `convert_convnextv2_checkpoint`

Occurrences: 2

Context: ...eResampling.BICUBIC,     )   @torch.no_grad() def convert_convnextv2_checkpoint(checkpoint_url, pytorch_dump_folder_path, save_mo...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `convert_preprocessor`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def convert_preprocessor(checkpoint_url):     if "224" in checkpoint_url: ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `crop_pct`

Occurrences: 5

Context: ...24" in checkpoint_url:         size = 224         crop_pct = 224 / 256     elif "384" in checkpoint_url:    ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `downsample_layers`

Occurrences: 16

Context: ...g, expected_shape   def rename_key(name):     if "downsample_layers.0.0" in name:         name = name.replace("downsa...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `downsampling_layer`

Occurrences: 7

Context: ...= name.replace("downsample_layers.1.0", "stages.1.downsampling_layer.0")     if "downsample_layers.1.1" in name:      ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 19

Context: ...xtv2/im1k/convnextv2_atto_1k_224_ema.pt":         expected_logits = torch.tensor([-0.3930, 0.1747, -0.5246, 0.4177,...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...00     filename = "imagenet-1k-id2label.json"     expected_shape = (1, 1000)      repo_id = "huggingface/label-fil...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `get_convnextv2_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_convnextv2_config(checkpoint_url):     config = ConvNextV2Config() ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_convnextv2_config(checkpoint_...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import C...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 10

Context: ...kpoint_url:         depths = [2, 2, 6, 2]         hidden_sizes = [40, 80, 160, 320]     if "femto" in checkpoint...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...json import os  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...    size=size,         crop_pct=crop_pct,         image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.229, 0.224, 0.225],         resample=PILImageR...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...onvNextV2ForImageClassification from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ebookresearch/ConvNeXt"""  import argparse import json import os  import requests import torch from hugg...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...onvNextV2ForImageClassification(config)     model.load_state_dict(state_dict)     model.eval()      # Check outputs...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...al state_dict from URL     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)["model"]      print("Converting m...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 18

Context: ...or.save_pretrained(pytorch_dump_folder_path)      model_name = "convnextv2"     if "atto" in checkpoint_url:  ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...sample=PILImageResampling.BICUBIC,     )   @torch.no_grad() def convert_convnextv2_checkpoint(checkpoint_ur...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...       hidden_sizes = [352, 704, 1408, 2816]      num_labels = 1000     filename = "imagenet-1k-id2label.json"...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...mage preprocessor to the hub")      args = parser.parse_args()     convert_convnextv2_checkpoint(         args...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...name.replace("downsample_layers.0.0", "embeddings.patch_embeddings")     if "downsample_layers.0.1" in name:        ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint_url, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...def convert_convnextv2_checkpoint(checkpoint_url, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...= depths      return config, expected_shape   def rename_key(name):     if "downsample_layers.0.0" in name:   ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...d2label.json"     expected_shape = (1, 1000)      repo_id = "huggingface/label-files"     config.num_labels...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...""  import argparse import json import os  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...)     inputs = preprocessor(images=prepare_img(), return_tensors="pt")     logits = model(**inputs).logits      # ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `save_model`

Occurrences: 4

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...os.mkdir(pytorch_dump_folder_path)          model.save_pretrained(pytorch_dump_folder_path)         preprocessor.sa...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...nextv2_config(checkpoint_url)     # load original state_dict from URL     state_dict = torch.hub.load_state_di...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `torch`

Occurrences: 22

Context: ...rse import json import os  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...mport hf_hub_download from PIL import Image  from transformers import ConvNextImageProcessor, ConvNextV2Config, ...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...xtV2Config, ConvNextV2ForImageClassification from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_convnextv2_to_pytorch.py_docs.md)

