# Keywords: convert_bit_to_pytorch.py

**File**: `src/transformers/models/bit/convert_bit_to_pytorch.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `BitConfig`

Occurrences: 2

Context: ...import create_transform  from transformers import BitConfig, BitForImageClassification, BitImageProcessor fro...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `BitForImageClassification`

Occurrences: 2

Context: ...te_transform  from transformers import BitConfig, BitForImageClassification, BitImageProcessor from transformers.image_utils ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `BitImageProcessor`

Occurrences: 2

Context: ...mers import BitConfig, BitForImageClassification, BitImageProcessor from transformers.image_utils import PILImageResa...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from timm import create_model from timm.data impo...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 4

Context: ...ageProcessor from transformers.image_utils import PILImageResampling from transformers.utils import logging   logging....

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="resnetv...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...BiT checkpoints from the timm library."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `conv_layer`

Occurrences: 4

Context: ...bel2id = {v: k for k, v in id2label.items()}      conv_layer = "std_conv" if "bit" in model_name else False   ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `convert_bit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_bit_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 2

Context: ...b_download from PIL import Image from timm import create_model from timm.data import resolve_data_config from ti...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `create_transform`

Occurrences: 2

Context: ...a_config from timm.data.transforms_factory import create_transform  from transformers import BitConfig, BitForImageC...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...tion.value],         do_center_crop=True,         crop_size={"height": timm_transforms[1].size[0], "width": t...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...[timm_transforms[0].interpolation.value],         do_center_crop=True,         crop_size={"height": timm_transform...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...0], "width": timm_transforms[1].size[1]},         do_normalize=True,         image_mean=timm_transforms[-1].mean...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    }      processor = BitImageProcessor(         do_resize=True,         size={"shortest_edge": timm_transfo...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} a...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_config(model_name):     repo_id = "huggingface/label-fil...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_config(model_name):     repo_...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from timm import create_mod...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...s[1].size[1]},         do_normalize=True,         image_mean=timm_transforms[-1].mean.tolist(),         image_...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...e_mean=timm_transforms[-1].mean.tolist(),         image_std=timm_transforms[-1].std.tolist(),     )      imag...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...assification, BitImageProcessor from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...from the timm library."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...oints,     # one needs to additionally set config.layer_type = "bottleneck", config.stem_type = "same",     # ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...Classification(config)     model.eval()     model.load_state_dict(state_dict)      # create image processor     tra...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...r = logging.get_logger(__name__)   def get_config(model_name):     repo_id = "huggingface/label-files"     fil...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_bit_checkpoint(model_name, pytorch_...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...BitConfig(         conv_layer=conv_layer,         num_labels=1000,         id2label=id2label,         label2id...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the model to the hub.",     )      args = parser.parse_args()     convert_bit_checkpoint(args.model_name, arg...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...imm library."""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `pillow_resamplings`

Occurrences: 2

Context: ...)     timm_transforms = transform.transforms      pillow_resamplings = {         "bilinear": PILImageResampling.BILINE...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ..._pixel_values = transform(image).unsqueeze(0)     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_bit_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...label2id=label2id,     )      return config   def rename_key(name):     if "stem.conv" in name:         name =...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...ogger(__name__)   def get_config(model_name):     repo_id = "huggingface/label-files"     filename = "image...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `resolve_data_config`

Occurrences: 2

Context: ...om timm import create_model from timm.data import resolve_data_config from timm.data.transforms_factory import create_t...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ....unsqueeze(0)     pixel_values = processor(image, return_tensors="pt").pixel_values      # verify pixel values    ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...Processor(         do_resize=True,         size={"shortest_edge": timm_transforms[0].size},         resample=pill...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...retrained=True)     timm_model.eval()      # load state_dict of original model     state_dict = timm_model.sta...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `std_conv`

Occurrences: 1

Context: ... for k, v in id2label.items()}      conv_layer = "std_conv" if "bit" in model_name else False      # note th...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `std_conv_same`

Occurrences: 1

Context: ...ig.stem_type = "same",     # config.conv_layer = "std_conv_same"     config = BitConfig(         conv_layer=conv_...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `stem_type`

Occurrences: 1

Context: ...ally set config.layer_type = "bottleneck", config.stem_type = "same",     # config.conv_layer = "std_conv_sam...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm`

Occurrences: 6

Context: ... the License. """Convert BiT checkpoints from the timm library."""  import argparse import json from pat...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm.data`

Occurrences: 2

Context: ...L import Image from timm import create_model from timm.data import resolve_data_config from timm.data.transfo...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm.data.transforms_factory`

Occurrences: 1

Context: ...el from timm.data import resolve_data_config from timm.data.transforms_factory import create_transform  from transformers import...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm_logits`

Occurrences: 3

Context: ...el.config.id2label[logits.argmax(-1).item()])     timm_logits = timm_model(pixel_values)     assert timm_logits...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm_model`

Occurrences: 5

Context: ...el_name)      # load original model from timm     timm_model = create_model(model_name, pretrained=True)     t...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm_pixel_values`

Occurrences: 2

Context: ...td.tolist(),     )      image = prepare_img()     timm_pixel_values = transform(image).unsqueeze(0)     pixel_values ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `timm_transforms`

Occurrences: 7

Context: ...(**resolve_data_config({}, model=timm_model))     timm_transforms = transform.transforms      pillow_resamplings = ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ....transforms_factory import create_transform  from transformers import BitConfig, BitForImageClassification, BitI...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...BitForImageClassification, BitImageProcessor from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

### `transforms_factory`

Occurrences: 1

Context: ...mm.data import resolve_data_config from timm.data.transforms_factory import create_transform  from transformers import...

[View in documentation](convert_bit_to_pytorch.py_docs.md)

