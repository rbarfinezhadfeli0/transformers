# Keywords: convert_resnet_to_pytorch.py

**File**: `src/transformers/models/resnet/convert_resnet_to_pytorch.py`
**Keywords extracted**: 73

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...rom torch import Tensor  from transformers import AutoImageProcessor, ResNetConfig, ResNetForImageClassification from ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `ImageNetPreTrainedConfig`

Occurrences: 7

Context: ...bel2id = {v: k for k, v in id2label.items()}      ImageNetPreTrainedConfig = partial(ResNetConfig, num_labels=num_labels, id...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `ModuleTransfer`

Occurrences: 2

Context: ...().keys())) > 0, self.traced))   @dataclass class ModuleTransfer:     src: nn.Module     dest: nn.Module     verbo...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rtial from pathlib import Path from typing import Optional  import timm import torch import torch.nn as nn f...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `Path`

Occurrences: 6

Context: ...from functools import partial from pathlib import Path from typing import Optional  import timm import t...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert ResNet checkpoints from timm."""  import argparse import...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `ResNetConfig`

Occurrences: 3

Context: ...sor  from transformers import AutoImageProcessor, ResNetConfig, ResNetForImageClassification from transformers.u...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `ResNetForImageClassification`

Occurrences: 2

Context: ...sformers import AutoImageProcessor, ResNetConfig, ResNetForImageClassification from transformers.utils import logging   logging....

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 5

Context: ...face_hub import hf_hub_download from torch import Tensor  from transformers import AutoImageProcessor, Res...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...dules:             self.traced.append(m)      def __call__(self, x: Tensor):         for m in self.module.mo...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `_forward_hook`

Occurrences: 2

Context: ...dles: list = field(default_factory=list)      def _forward_hook(self, m, inputs: Tensor, outputs: Tensor):       ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default=None,   ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."Convert ResNet checkpoints from timm."""  import argparse import json from dataclasses import dataclass, fi...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `checkpoint_name`

Occurrences: 5

Context: ... model logits don't match the original one."      checkpoint_name = f"resnet{'-'.join(name.split('resnet'))}"     p...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `class`

Occurrences: 2

Context: ...info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Module     traced: list[n...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...ame=save_directory / checkpoint_name,             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `convert_weight_and_push`

Occurrences: 3

Context: ...nt(f"Transferred from={src_m} to={dest_m}")   def convert_weight_and_push(name: str, config: ResNetConfig, save_directory: ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `convert_weights_and_push`

Occurrences: 2

Context: ...         print(f"Pushed {checkpoint_name}")   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] =...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...  with torch.no_grad():         from_model = timm.create_model(name, pretrained=True).eval()         our_model =...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...port argparse import json from dataclasses import dataclass, field from functools import partial from pathlib...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...s from timm."""  import argparse import json from dataclasses import dataclass, field from functools import par...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `default_factory`

Occurrences: 4

Context: ...le: nn.Module     traced: list[nn.Module] = field(default_factory=list)     handles: list = field(default_factory=l...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `dest_m`

Occurrences: 3

Context: ...s {len(dest_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):          ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `dest_skip`

Occurrences: 2

Context: ... src_skip: list = field(default_factory=list)     dest_skip: list = field(default_factory=list)      def __ca...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `dest_traced`

Occurrences: 6

Context: ...e operations in both modules.         """         dest_traced = Tracker(self.dest)(x).parametrized         src_...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...mp_folder_path     pytorch_dump_folder_path.mkdir(exist_ok=True, parents=True)     convert_weights_and_push(...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...genet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/lab...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `from_model`

Occurrences: 3

Context: ...ing {name}...")     with torch.no_grad():         from_model = timm.create_model(name, pretrained=True).eval()...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... one         image_processor = AutoImageProcessor.from_pretrained("facebook/convnext-base-224-22k-1k")         imag...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...son from dataclasses import dataclass, field from functools import partial from pathlib import Path from typi...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Modu...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `has_not_submodules`

Occurrences: 2

Context: ...elf, m, inputs: Tensor, outputs: Tensor):         has_not_submodules = len(list(m.modules())) == 1 or isinstance(m, (n...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...import torch.nn as nn from huggingface_hub import hf_hub_download from torch import Tensor  from transformers impor...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 6

Context: ...reTrainedConfig(             depths=[2, 2, 2, 2], hidden_sizes=[64, 128, 256, 512], layer_type="basic"         )...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...port timm import torch import torch.nn as nn from huggingface_hub import hf_hub_download from torch import Tensor  ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ... )          # we can use the convnext one         image_processor = AutoImageProcessor.from_pretrained("facebook/co...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...checkpoints from timm."""  import argparse import json from dataclasses import dataclass, field from fun...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `layer_type`

Occurrences: 6

Context: ...s=[2, 2, 2, 2], hidden_sizes=[64, 128, 256, 512], layer_type="basic"         ),         "resnet26": ImageNetPr...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... zip(dest_traced, src_traced):             dest_m.load_state_dict(src_m.state_dict())             if self.verbose =...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...mageClassification from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...ef convert_weights_and_push(save_directory: Path, model_name: Optional[str] = None, push_to_hub: bool = True):...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `module_transfer`

Occurrences: 2

Context: ...sNetForImageClassification(config).eval()         module_transfer = ModuleTransfer(src=from_model, dest=our_model) ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `names_to_config`

Occurrences: 3

Context: ...abels, id2label=id2label, label2id=label2id)      names_to_config = {         "resnet18": ImageNetPreTrainedConfig(...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    print(f"Converting {name}...")     with torch.no_grad():         from_model = timm.create_model(name, p...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...):     filename = "imagenet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 4

Context: ...reate_model(name, pretrained=True).eval()         our_model = ResNetForImageClassification(config).eval()    ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `parametrized`

Occurrences: 3

Context: ...ndles]         return self      @property     def parametrized(self):         # check the len of the state_dict ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... processor to the hub.",     )      args = parser.parse_args()     pytorch_dump_folder_path: Path = args.pytor...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ses import dataclass, field from functools import partial from pathlib import Path from typing import Optio...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...taclass, field from functools import partial from pathlib import Path from typing import Optional  import t...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ... str, config: ResNetConfig, save_directory: Path, push_to_hub: bool = True):     print(f"Converting {name}...")...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=Path,       ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...dule.modules():             self.handles.append(m.register_forward_hook(self._forward_hook))         self.module(x)      ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...o_hub:         our_model.push_to_hub(             repo_path_or_name=save_directory / checkpoint_name,             com...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ..._weight_and_push(name: str, config: ResNetConfig, save_directory: Path, push_to_hub: bool = True):     print(f"Con...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass clas...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `src_m`

Occurrences: 3

Context: ...est_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):             dest...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `src_skip`

Occurrences: 2

Context: ...dule     dest: nn.Module     verbose: int = 0     src_skip: list = field(default_factory=list)     dest_skip...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `src_traced`

Occurrences: 6

Context: ...aced = Tracker(self.dest)(x).parametrized         src_traced = Tracker(self.src)(x).parametrized          src_...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...arametrized(self):         # check the len of the state_dict keys to see if we have learnable params         r...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `timm`

Occurrences: 3

Context: ...r the License. """Convert ResNet checkpoints from timm."""  import argparse import json from dataclasses...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `timm.`

Occurrences: 1

Context: ...")     with torch.no_grad():         from_model = timm.create_model(name, pretrained=True).eval()        ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ...h from typing import Optional  import timm import torch import torch.nn as nn from huggingface_hub import...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Optional  import timm import torch import torch.nn as nn from huggingface_hub import hf_hub_download...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt hf_hub_download from torch import Tensor  from transformers import AutoImageProcessor, ResNetConfig, ResNetFo...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., ResNetConfig, ResNetForImageClassification from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Optional  import timm import torch import ...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )          # we can use the convnex...

[View in documentation](convert_resnet_to_pytorch.py_docs.md)

