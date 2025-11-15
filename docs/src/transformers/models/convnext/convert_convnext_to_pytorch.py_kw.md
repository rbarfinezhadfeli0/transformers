# Keywords: convert_convnext_to_pytorch.py

**File**: `src/transformers/models/convnext/convert_convnext_to_pytorch.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ...sitory.  URL: https://github.com/facebookresearch/ConvNeXt"""  import argparse import json from pathlib impo...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ConvNext`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert ConvNext checkpoints from the original repository.  URL: h...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ConvNextConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import ConvNextConfig, ConvNextForImageClassification, ConvNextImagePro...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ConvNextForImageClassification`

Occurrences: 2

Context: ...t Image  from transformers import ConvNextConfig, ConvNextForImageClassification, ConvNextImageProcessor from transformers.utils i...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ConvNextImageProcessor`

Occurrences: 3

Context: ...t ConvNextConfig, ConvNextForImageClassification, ConvNextImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import ConvNextConfig, ConvNex...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )      args = parser.parse...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....7749, -0.2967, -0.6444])     else:         raise ValueError(f"Unknown URL: {checkpoint_url}")      assert tor...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...//github.com/facebookresearch/ConvNeXt"""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `big_transfer`

Occurrences: 1

Context: ...s mentioned in https://github.com/google-research/big_transfer/issues/18         del id2label[9205]         del ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 41

Context: ...ng.get_logger(__name__)   def get_convnext_config(checkpoint_url):     config = ConvNextConfig()      if "tiny" in...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 1

Context: ...del_name),         organization="nielsr",         commit_message="Add model",     )   if __name__ == "__main__":  ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `convert_convnext_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_convnext_checkpoint(checkpoint_url, pytorch_dump_folder_path):     ""...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `downsample_layers`

Occurrences: 16

Context: ...g, expected_shape   def rename_key(name):     if "downsample_layers.0.0" in name:         name = name.replace("downsa...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `downsampling_layer`

Occurrences: 7

Context: ...= name.replace("downsample_layers.1.0", "stages.1.downsampling_layer.0")     if "downsample_layers.1.1" in name:      ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...d_shape      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 16

Context: ...m/convnext/convnext_tiny_1k_224_ema.pth":         expected_logits = torch.tensor([-0.1210, -0.6605, 0.1918])     el...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 5

Context: ...   filename = "imagenet-1k-id2label.json"         expected_shape = (1, 1000)     else:         num_labels = 21841 ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `get_convnext_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_convnext_config(checkpoint_url):     config = ConvNextConfig()   ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_convnext_config(checkpoint_ur...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import C...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...kpoint_url:         depths = [3, 3, 9, 3]         hidden_sizes = [96, 192, 384, 768]     if "small" in checkpoin...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ize = 224 if "224" in checkpoint_url else 384     image_processor = ConvNextImageProcessor(size=size)     pixel_val...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...ebookresearch/ConvNeXt"""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `layer_scale_parameter`

Occurrences: 1

Context: ...a" in name:         name = name.replace("gamma", "layer_scale_parameter")     if "head" in name:         name = name.repl...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... ConvNextForImageClassification(config)     model.load_state_dict(state_dict)     model.eval()      # Check outputs...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...al state_dict from URL     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)["model"]     # rename keys     fo...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...NextImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...th)      print("Pushing model to the hub...")     model_name = "convnext"     if "tiny" in checkpoint_url:    ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_convnext_checkpoint(checkpoint_url,...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...24, 2048]      if "1k" in checkpoint_url:         num_labels = 1000         filename = "imagenet-1k-id2label.j...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...Torch model directory.",     )      args = parser.parse_args()     convert_convnext_checkpoint(args.checkpoint...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...name.replace("downsample_layers.0.0", "embeddings.patch_embeddings")     if "downsample_layers.0.1" in name:        ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rch/ConvNeXt"""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...processor = ConvNextImageProcessor(size=size)     pixel_values = image_processor(images=prepare_img(), return_te...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...t_url:         model_name += "-22k-1k"      model.push_to_hub(         repo_path_or_name=Path(pytorch_dump_fold...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...) def convert_convnext_checkpoint(checkpoint_url, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...= depths      return config, expected_shape   def rename_key(name):     if "downsample_layers.0.0" in name:   ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...el.json"         expected_shape = (1, 21841)      repo_id = "huggingface/label-files"     config.num_labels...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 1

Context: ...name += "-22k-1k"      model.push_to_hub(         repo_path_or_name=Path(pytorch_dump_folder_path, model_name),      ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...el_values = image_processor(images=prepare_img(), return_tensors="pt").pixel_values      logits = model(pixel_valu...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...nvnext_config(checkpoint_url)     # load original state_dict from URL     state_dict = torch.hub.load_state_di...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `torch`

Occurrences: 19

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import ConvNextConfig, ConvNextForImageClassifica...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rImageClassification, ConvNextImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_convnext_to_pytorch.py_docs.md)

