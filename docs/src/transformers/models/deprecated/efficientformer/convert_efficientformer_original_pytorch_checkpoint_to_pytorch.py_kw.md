# Keywords: convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/efficientformer/convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 72

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `CenterCrop`

Occurrences: 2

Context: ...L import Image from torchvision.transforms import CenterCrop, Compose, Normalize, Resize, ToTensor  from trans...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `EfficientFormer`

Occurrences: 4

Context: ... and # limitations under the License.  """Convert EfficientFormer checkpoints from the original repository.  URL: h...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `EfficientFormerConfig`

Occurrences: 2

Context: ... Resize, ToTensor  from transformers import (     EfficientFormerConfig,     EfficientFormerForImageClassificationWithTea...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `EfficientFormerForImageClassificationWithTeacher`

Occurrences: 2

Context: ...nsformers import (     EfficientFormerConfig,     EfficientFormerForImageClassificationWithTeacher,     EfficientFormerImageProcessor, ) from transf...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `EfficientFormerImageProcessor`

Occurrences: 2

Context: ...cientFormerForImageClassificationWithTeacher,     EfficientFormerImageProcessor, ) from transformers.image_utils import IMAGENET_...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...Processor, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD, PILImageResampling   def r...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image from torchvision.transforms import CenterCrop, Co...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 7

Context: ...""  import argparse import re from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...type=str, required=True, help="Path to the output PyTorch model."     )      parser.add_argument("--push_to...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...ms import CenterCrop, Compose, Normalize, Resize, ToTensor  from transformers import (     EfficientFormerCo...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...s.shape == expected_shape     else:         raise ValueError(             f"Unknown model checkpoint: {checkpo...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pytorch_model_path",         default=...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...hub.com/snap-research/EfficientFormer """  import argparse import re from pathlib import Path  import reques...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batchnorm_after`

Occurrences: 2

Context: ...se:             new_name = old_name.replace("4", "batchnorm_after")      if "network" in old_name and re.search(r"\...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `batchnorm_before`

Occurrences: 2

Context: ...1":             new_name = old_name.replace("1", "batchnorm_before")         elif layer == "3":             new_name...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...age   def convert_efficientformer_checkpoint(     checkpoint_path: Path, efficientformer_config_file: Path, pytorch...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ..._id=f"Bearnardd/{pytorch_dump_path}",             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 2

Context: ...oint.",     )     parser.add_argument(         "--config_file",         default=None,         type=str,        ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_efficientformer_checkpoint`

Occurrences: 2

Context: ...et(url, stream=True).raw)      return image   def convert_efficientformer_checkpoint(     checkpoint_path: Path, efficientformer_confi...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_torch_checkpoint`

Occurrences: 2

Context: ...r.encoder." + new_name      return new_name   def convert_torch_checkpoint(checkpoint, num_meta4D_last_stage):     for key i...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 5

Context: ...   image = prepare_img()     image_size = 256     crop_size = 224     processor = EfficientFormerImageProcess...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dist_head`

Occurrences: 2

Context: ... = new_name.replace("proj", "projection")     if "dist_head" in new_name:         new_name = new_name.replace...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `distillation_classifier`

Occurrences: 1

Context: ...        new_name = new_name.replace("dist_head", "distillation_classifier")     elif "head" in new_name:         new_name =...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `efficientformer_config_file`

Occurrences: 3

Context: ...ientformer_checkpoint(     checkpoint_path: Path, efficientformer_config_file: Path, pytorch_dump_path: Path, push_to_hub: bool...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ave Checkpoints     Path(pytorch_dump_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_path...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 5

Context: ...e = (1, 1000)      if "l1" in model_name:         expected_logits = torch.Tensor(             [-0.1312, 0.4353, -1....

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 4

Context: ...el(pixel_values)     logits = outputs.logits      expected_shape = (1, 1000)      if "l1" in model_name:         e...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...True)["model"]     config = EfficientFormerConfig.from_json_file(efficientformer_config_file)     model = Efficien...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...    # prepare image     image = prepare_img()     image_size = 256     crop_size = 224     processor = Efficie...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...el_values      # original processing pipeline     image_transforms = Compose(         [             Resize(image_siz...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...fficientFormerImageProcessor, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_stages`

Occurrences: 2

Context: ...s.blocks." + match[2:-1])             new_name = "intermediate_stages." + trimmed_name         else:             trimme...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `last_stage`

Occurrences: 1

Context: ...ace("fc2", "linear_out")              new_name = "last_stage." + trimmed_name      elif "network" in old_name ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...s." + match[2])             else:                 layer_index = str(int(match[2]) - num_meta4D_last_stage)     ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_in`

Occurrences: 1

Context: ...      trimmed_name = trimmed_name.replace("fc1", "linear_in")                 elif "fc2" in old_name:        ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `linear_out`

Occurrences: 1

Context: ...      trimmed_name = trimmed_name.replace("fc2", "linear_out")              new_name = "last_stage." + trimmed...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...rig_state_dict, num_meta4D_last_stage)      model.load_state_dict(new_state_dict)     model.eval()      pillow_resa...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...    orig_state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     config = E...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...rmerForImageClassificationWithTeacher(config)     model_name = "_".join(checkpoint_path.split("/")[-1].split("...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_name`

Occurrences: 40

Context: ... rename_key(old_name, num_meta4D_last_stage):     new_name = old_name      if "patch_embed" in old_name:    ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...fig.depths[-1] - config.num_meta3d_blocks + 1     new_state_dict = convert_torch_checkpoint(orig_state_dict, num_m...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `old_name`

Occurrences: 22

Context: ..._DEFAULT_STD, PILImageResampling   def rename_key(old_name, num_meta4D_last_stage):     new_name = old_name ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 2

Context: ...pytorch_dump_path: Path, push_to_hub: bool ):     orig_state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ..._MEAN, IMAGENET_DEFAULT_STD),         ]     )     original_pixel_values = image_transforms(image).unsqueeze(0)      asser...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...set_defaults(push_to_hub=True)      args = parser.parse_args()     convert_efficientformer_checkpoint(        ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...a4D_last_stage):     new_name = old_name      if "patch_embed" in old_name:         _, layer, param = old_name....

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ficientFormer """  import argparse import re from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pillow_resamplings`

Occurrences: 3

Context: ..._state_dict(new_state_dict)     model.eval()      pillow_resamplings = {         "bilinear": PILImageResampling.BILINE...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...resample=pillow_resamplings["bicubic"],     )     pixel_values = processor(images=image, return_tensors="pt").pi...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ... # We will verify our results on a COCO image def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 10

Context: ...ormer_config_file: Path, pytorch_dump_path: Path, push_to_hub: bool ):     orig_state_dict = torch.load(checkpo...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 11

Context: ...nt_path: Path, efficientformer_config_file: Path, pytorch_dump_path: Path, push_to_hub: bool ):     orig_state_dict =...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model_path`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--pytorch_model_path",         default=None,         type=str,        ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...N, IMAGENET_DEFAULT_STD, PILImageResampling   def rename_key(old_name, num_meta4D_last_stage):     new_name = ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... hub...")          model.push_to_hub(             repo_id=f"Bearnardd/{pytorch_dump_path}",             com...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...gparse import re from pathlib import Path  import requests import torch from PIL import Image from torchvisi...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     )     pixel_values = processor(images=image, return_tensors="pt").pixel_values      # original processing pip...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...pytorch_dump_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_path)     print(f"Checkpoint success...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_defaults`

Occurrences: 1

Context: ...and image processor to the hub",     )     parser.set_defaults(push_to_hub=True)      args = parser.parse_args()...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...r = EfficientFormerImageProcessor(         size={"shortest_edge": image_size},         crop_size={"height": crop_...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...hub",         dest="push_to_hub",         action="store_false",         help="Do not push model and image proce...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Push model and image processor to the hub...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ... from pathlib import Path  import requests import torch from PIL import Image from torchvision.transforms...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ... requests import torch from PIL import Image from torchvision.transforms import CenterCrop, Compose, Normalize, Resize, To...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rCrop, Compose, Normalize, Resize, ToTensor  from transformers import (     EfficientFormerConfig,     Efficient...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...eacher,     EfficientFormerImageProcessor, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `trimmed_name`

Occurrences: 18

Context: ...group()         if int(match[0]) < 6:             trimmed_name = old_name.replace(match, "")             trimmed...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `two_digit_num`

Occurrences: 2

Context: ..._name and re.search(r"\d\.\d", old_name):         two_digit_num = r"\b\d{2}\b"         if bool(re.search(two_digi...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )         processor.push_to_hub(   ...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     config = EfficientFormerConfig...

[View in documentation](convert_efficientformer_original_pytorch_checkpoint_to_pytorch.py_docs.md)

