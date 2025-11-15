# Keywords: convert_van_to_pytorch.py

**File**: `src/transformers/models/deprecated/van/convert_van_to_pytorch.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...rom torch import Tensor  from transformers import AutoImageProcessor, VanConfig, VanForImageClassification from transf...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... University), TKLNDST (Nankai University) and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `ImageNetPreTrainedConfig`

Occurrences: 5

Context: ...bel2id = {v: k for k, v in id2label.items()}      ImageNetPreTrainedConfig = partial(VanConfig, num_labels=num_labels, id2la...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `ModuleTransfer`

Occurrences: 2

Context: ...().keys())) > 0, self.traced))   @dataclass class ModuleTransfer:     src: nn.Module     dest: nn.Module     verbo...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rtial from pathlib import Path from typing import Optional  import torch import torch.nn as nn from huggingf...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `Path`

Occurrences: 7

Context: ...from functools import partial from pathlib import Path from typing import Optional  import torch import ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 5

Context: ...ached_download, hf_hub_download from torch import Tensor  from transformers import AutoImageProcessor, Van...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rom_model(x), our_model(x).logits):         raise ValueError("The model logits don't match the original one.")...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `VanConfig`

Occurrences: 3

Context: ...sor  from transformers import AutoImageProcessor, VanConfig, VanForImageClassification from transformers.mode...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `VanForImageClassification`

Occurrences: 2

Context: ...ransformers import AutoImageProcessor, VanConfig, VanForImageClassification from transformers.models.deprecated.van.modeling_...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `VanLayerScaling`

Occurrences: 2

Context: ...formers.models.deprecated.van.modeling_van import VanLayerScaling from transformers.utils import logging   logging....

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...):                 self.traced.append(m)      def __call__(self, x: Tensor):         for m in self.module.mo...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `_forward_hook`

Occurrences: 2

Context: ...dles: list = field(default_factory=list)      def _forward_hook(self, m, inputs: Tensor, outputs: Tensor):       ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model-name",         default=None,   ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `all_keys`

Occurrences: 4

Context: ...el.state_dict()     config = our_model.config     all_keys = []     for stage_idx in range(len(config.hidden...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...l-Attention-Network/VAN-Classification"""  import argparse import json import sys from dataclasses import da...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `attention_scaling`

Occurrences: 1

Context: ..."van.encoder.stages.{stage_idx}.layers.{block_id}.attention_scaling.weight"              all_keys.append((from_key, t...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `block_id`

Occurrences: 5

Context: ...x in range(len(config.hidden_sizes)):         for block_id in range(config.depths[stage_idx]):             f...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `cached_download`

Occurrences: 2

Context: ...import torch.nn as nn from huggingface_hub import cached_download, hf_hub_download from torch import Tensor  from t...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `checkpoint_name`

Occurrences: 5

Context: ...model logits don't match the original one.")      checkpoint_name = name     print(checkpoint_name)      if push_to...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...  print(f"Downloading weights for {name}...")     checkpoint_path = cached_download(checkpoint)     print(f"Convert...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `class`

Occurrences: 2

Context: ...ogger = logging.get_logger(__name__)   @dataclass class Tracker:     module: nn.Module     traced: list[n...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...ame=save_directory / checkpoint_name,             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `convert_weight_and_push`

Occurrences: 3

Context: ...e_dict(our_state_dict)     return our_model   def convert_weight_and_push(     name: str,     config: VanConfig,     checkp...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `convert_weights_and_push`

Occurrences: 2

Context: ...         print(f"Pushed {checkpoint_name}")   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] =...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `copy_parameters`

Occurrences: 2

Context: ...nt(f"Transferred from={src_m} to={dest_m}")   def copy_parameters(from_model: nn.Module, our_model: nn.Module) -> n...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...se import json import sys from dataclasses import dataclass, field from functools import partial from pathlib...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...n"""  import argparse import json import sys from dataclasses import dataclass, field from functools import par...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `default_factory`

Occurrences: 4

Context: ...le: nn.Module     traced: list[nn.Module] = field(default_factory=list)     handles: list = field(default_factory=l...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `dest_m`

Occurrences: 3

Context: ...s {len(dest_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):          ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `dest_skip`

Occurrences: 2

Context: ... src_skip: list = field(default_factory=list)     dest_skip: list = field(default_factory=list)      def __ca...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `dest_traced`

Occurrences: 6

Context: ...e operations in both modules.         """         dest_traced = Tracker(self.dest)(x).parametrized         src_...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...mp_folder_path     pytorch_dump_folder_path.mkdir(exist_ok=True, parents=True)     van_dir = args.van_dir   ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `from_key`

Occurrences: 6

Context: ...d in range(config.depths[stage_idx]):             from_key = f"block{stage_idx + 1}.{block_id}.layer_scale_1...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `from_model`

Occurrences: 10

Context: ... from={src_m} to={dest_m}")   def copy_parameters(from_model: nn.Module, our_model: nn.Module) -> nn.Module:  ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... one         image_processor = AutoImageProcessor.from_pretrained("facebook/convnext-base-224-22k-1k")         imag...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `from_state_dict`

Occurrences: 4

Context: ...racker, thus we need to manually convert them     from_state_dict = from_model.state_dict()     our_state_dict = ou...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from functools import partial from pathlib import Path from typi...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   @dataclass class Tracker:     module:...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `has_not_submodules`

Occurrences: 2

Context: ...elf, m, inputs: Tensor, outputs: Tensor):         has_not_submodules = len(list(m.modules())) == 1 or isinstance(m, (n...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `here`

Occurrences: 1

Context: ...l implementation directory. You can download from here:"             " https://github.com/Visual-Attenti...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s nn from huggingface_hub import cached_download, hf_hub_download from torch import Tensor  from transformers impor...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...l_keys = []     for stage_idx in range(len(config.hidden_sizes)):         for block_id in range(config.depths[st...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...Optional  import torch import torch.nn as nn from huggingface_hub import cached_download, hf_hub_download from torc...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ... )          # we can use the convnext one         image_processor = AutoImageProcessor.from_pretrained("facebook/co...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ork/VAN-Classification"""  import argparse import json import sys from dataclasses import dataclass, fie...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ... zip(dest_traced, src_traced):             dest_m.load_state_dict(src_m.state_dict())             if self.verbose =...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rt VanLayerScaling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `mlp_ratios`

Occurrences: 4

Context: ...56],             depths=[3, 3, 5, 2],             mlp_ratios=[8, 8, 4, 4],         ),         "van-small": Ima...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `mlp_scaling`

Occurrences: 1

Context: ..."van.encoder.stages.{stage_idx}.layers.{block_id}.mlp_scaling.weight"              all_keys.append((from_key, t...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...ef convert_weights_and_push(save_directory: Path, model_name: Optional[str] = None, push_to_hub: bool = True):...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `modeling_van`

Occurrences: 1

Context: ...ification from transformers.models.deprecated.van.modeling_van import VanLayerScaling from transformers.utils im...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `module_transfer`

Occurrences: 2

Context: ... VanForImageClassification(config).eval()         module_transfer = ModuleTransfer(src=from_model, dest=our_model) ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `names_to_config`

Occurrences: 3

Context: ...abels, id2label=id2label, label2id=label2id)      names_to_config = {         "van-tiny": ImageNetPreTrainedConfig(...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `names_to_original_checkpoints`

Occurrences: 3

Context: ..._base,         "van-large": van_large,     }      names_to_original_checkpoints = {         "van-tiny": (             "https://hu...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `names_to_original_models`

Occurrences: 3

Context: ...   mlp_ratios=[8, 8, 4, 4],         ),     }      names_to_original_models = {         "van-tiny": van_tiny,         "van-sm...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._state_dict)     from_model.eval()     with torch.no_grad():         our_model = VanForImageClassification(...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...):     filename = "imagenet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"  ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 11

Context: ...m}")   def copy_parameters(from_model: nn.Module, our_model: nn.Module) -> nn.Module:     # nn.Parameter cann...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `our_state_dict`

Occurrences: 3

Context: ...    from_state_dict = from_model.state_dict()     our_state_dict = our_model.state_dict()     config = our_model.c...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `parametrized`

Occurrences: 3

Context: ...ndles]         return self      @property     def parametrized(self):         # check the len of the state_dict ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... processor to the hub.",     )      args = parser.parse_args()     pytorch_dump_folder_path: Path = args.pytor...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `partial`

Occurrences: 2

Context: ...ses import dataclass, field from functools import partial from pathlib import Path from typing import Optio...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...taclass, field from functools import partial from pathlib import Path from typing import Optional  import t...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 11

Context: ...m_model: nn.Module,     save_directory: Path,     push_to_hub: bool = True, ):     print(f"Downloading weights ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=Path,       ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...dule.modules():             self.handles.append(m.register_forward_hook(self._forward_hook))         self.module(x)      ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...enet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...o_hub:         our_model.push_to_hub(             repo_path_or_name=save_directory / checkpoint_name,             com...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 8

Context: ...  checkpoint: str,     from_model: nn.Module,     save_directory: Path,     push_to_hub: bool = True, ):     print...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   @datacl...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `src_m`

Occurrences: 3

Context: ...est_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):             dest...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `src_skip`

Occurrences: 2

Context: ...dule     dest: nn.Module     verbose: int = 0     src_skip: list = field(default_factory=list)     dest_skip...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `src_traced`

Occurrences: 6

Context: ...aced = Tracker(self.dest)(x).parametrized         src_traced = Tracker(self.src)(x).parametrized          src_...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `stage_idx`

Occurrences: 6

Context: ...nfig = our_model.config     all_keys = []     for stage_idx in range(len(config.hidden_sizes)):         for b...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...arametrized(self):         # check the len of the state_dict keys to see if we have learnable params         r...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `to_key`

Occurrences: 6

Context: ...ge_idx + 1}.{block_id}.layer_scale_1"             to_key = f"van.encoder.stages.{stage_idx}.layers.{block_...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...b import Path from typing import Optional  import torch import torch.nn as nn from huggingface_hub import...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn from huggingface_hub import cached_download...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...d, hf_hub_download from torch import Tensor  from transformers import AutoImageProcessor, VanConfig, VanForImage...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `transformers.models.deprecated.van.modeling_van`

Occurrences: 1

Context: ...cessor, VanConfig, VanForImageClassification from transformers.models.deprecated.van.modeling_van import VanLayerScaling from transformers.utils im...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ated.van.modeling_van import VanLayerScaling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Optional  import torch import torch.nn as ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )          # we can use the convnex...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van.models.van`

Occurrences: 1

Context: ...    sys.path.append(str(van_dir.parent))     from van.models.van import van_base, van_large, van_small, van_tiny  ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van_base`

Occurrences: 2

Context: ...      "van-small": van_small,         "van-base": van_base,         "van-large": van_large,     }      names...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van_dir`

Occurrences: 4

Context: ...tory.",     )     parser.add_argument(         "--van_dir",         required=True,         type=Path,      ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van_large`

Occurrences: 2

Context: ...       "van-base": van_base,         "van-large": van_large,     }      names_to_original_checkpoints = {    ...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van_small`

Occurrences: 2

Context: ...       "van-tiny": van_tiny,         "van-small": van_small,         "van-base": van_base,         "van-large...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `van_tiny`

Occurrences: 2

Context: ... names_to_original_models = {         "van-tiny": van_tiny,         "van-small": van_small,         "van-bas...

[View in documentation](convert_van_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...    from_state_dict = torch.load(checkpoint_path, weights_only=True)["state_dict"]     from_model.load_state_dic...

[View in documentation](convert_van_to_pytorch.py_docs.md)

