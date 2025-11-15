# Keywords: convert_regnet_to_pytorch.py

**File**: `src/transformers/models/regnet/convert_regnet_to_pytorch.py`
**Keywords extracted**: 125

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...t_trunk_forward_outputs  from transformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegN...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `Callable`

Occurrences: 6

Context: ... argparse import json from collections.abc import Callable from dataclasses import dataclass, field from fun...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `FakeRegNetVisslWrapper`

Occurrences: 9

Context: ...(f"Transferred from={src_m} to={dest_m}")   class FakeRegNetVisslWrapper(nn.Module):     """     Fake wrapper for RegNet t...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `ImageNetPreTrainedConfig`

Occurrences: 31

Context: ...bel2id = {v: k for k, v in id2label.items()}      ImageNetPreTrainedConfig = partial(RegNetConfig, num_labels=num_labels, id...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...k_index}", v))          self._feature_blocks = nn.ModuleDict(feature_blocks)      def forward(self, x: Tensor)...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `ModuleTransfer`

Occurrences: 2

Context: ...().keys())) > 0, self.traced))   @dataclass class ModuleTransfer:     src: nn.Module     dest: nn.Module     verbo...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `NameToFromModelFuncMap`

Occurrences: 2

Context: ...re_blocks=self._feature_blocks,         )   class NameToFromModelFuncMap(dict):     """     A Dictionary with some additio...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `NameToOurModelFuncMap`

Occurrences: 2

Context: ...uper().__getitem__(x)          return val   class NameToOurModelFuncMap(dict):     """     A Dictionary with some additio...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rtial from pathlib import Path from typing import Optional  import timm import torch import torch.nn as nn f...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `Path`

Occurrences: 7

Context: ...from functools import partial from pathlib import Path from typing import Optional  import timm import t...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `RegNet`

Occurrences: 6

Context: ...s and # limitations under the License. """Convert RegNet checkpoints from timm and vissl."""  import argpa...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `RegNetConfig`

Occurrences: 7

Context: ...uts  from transformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegNetModel from t...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `RegNetForImageClassification`

Occurrences: 3

Context: ...sformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegNetModel from transformers.utils import loggi...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `RegNetModel`

Occurrences: 2

Context: ...ssor, RegNetConfig, RegNetForImageClassification, RegNetModel from transformers.utils import logging   logging....

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `RegNetParams`

Occurrences: 3

Context: ...n from classy_vision.models.regnet import RegNet, RegNetParams, RegNetY32gf, RegNetY64gf, RegNetY128gf from hugg...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 6

Context: ...face_hub import hf_hub_download from torch import Tensor from vissl.models.model_helpers import get_trunk_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...dules:             self.traced.append(m)      def __call__(self, x: Tensor):         for m in self.module.mo...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `__getitem__`

Occurrences: 3

Context: ... x_split[1] + "_" + "".join(x_split[2:])      def __getitem__(self, x: str) -> Callable[[], tuple[nn.Module, di...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... the need to pass a config file.     """      def __init__(self, model: nn.Module):         super().__init__...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `_forward_hook`

Occurrences: 2

Context: ...dles: list = field(default_factory=list)      def _forward_hook(self, m, inputs: Tensor, outputs: Tensor):       ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default=None,   ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...egNet checkpoints from timm and vissl."""  import argparse import json from collections.abc import Callable ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...   model_state_dict = files["classy_state_dict"]["base_model"]["model"]         state_dict = model_state_dict[...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `block_index`

Occurrences: 2

Context: ...block"), f"Unexpected layer name {k}"             block_index = len(feature_blocks) + 1             feature_blo...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...r weights logic      def load_using_classy_vision(checkpoint_url: str, model_func: Callable[[], nn.Module]) -> tup...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `class`

Occurrences: 6

Context: ...info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Module     traced: list[n...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `classy_state_dict`

Occurrences: 1

Context: ..., if yes add it         model_state_dict = files["classy_state_dict"]["base_model"]["model"]         state_dict = mod...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `classy_vision`

Occurrences: 1

Context: ...port timm import torch import torch.nn as nn from classy_vision.models.regnet import RegNet, RegNetParams, RegNet...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `classy_vision.models.regnet`

Occurrences: 1

Context: ...port timm import torch import torch.nn as nn from classy_vision.models.regnet import RegNet, RegNetParams, RegNetY32gf, RegNetY...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...m and vissl."""  import argparse import json from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...o_path_or_name=save_directory / name,             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `convert_name_to_timm`

Occurrences: 2

Context: ...ates the correct original model.     """      def convert_name_to_timm(self, x: str) -> str:         x_split = x.split("...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `convert_weight_and_push`

Occurrences: 3

Context: ...key} to={to_key}")     return to_state_dict   def convert_weight_and_push(     name: str,     from_model_func: Callable[[],...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `convert_weights_and_push`

Occurrences: 2

Context: ...         )          print(f"Pushed {name}")   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] =...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...o_timm(x)             val = partial(lambda: (timm.create_model(x, pretrained=True).eval(), None))          else:...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass, field from functools import partial from pathlib...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt json from collections.abc import Callable from dataclasses import dataclass, field from functools import par...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `default_factory`

Occurrences: 4

Context: ...le: nn.Module     traced: list[nn.Module] = field(default_factory=list)     handles: list = field(default_factory=l...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `dest_m`

Occurrences: 3

Context: ...s {len(dest_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):          ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `dest_skip`

Occurrences: 2

Context: ... src_skip: list = field(default_factory=list)     dest_skip: list = field(default_factory=list)     raise_if_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `dest_traced`

Occurrences: 6

Context: ...e operations in both modules.         """         dest_traced = Tracker(self.dest)(x).parametrized         src_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...mp_folder_path     pytorch_dump_folder_path.mkdir(exist_ok=True, parents=True)     convert_weights_and_push(...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...genet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/lab...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `feature_blocks`

Occurrences: 6

Context: ...: nn.Module):         super().__init__()          feature_blocks: list[tuple[str, nn.Module]] = []         # - get...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `forward`

Occurrences: 2

Context: ...ghts of `self.src` to `self.dest` by performing a forward pass using `x` as input. Under the         hood w...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_key`

Occurrences: 3

Context: ...state_dict, keys: list[tuple[str, str]]):     for from_key, to_key in keys:         to_state_dict[to_key] = ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_model`

Occurrences: 3

Context: ...ing {name}...")     with torch.no_grad():         from_model, from_state_dict = from_model_func()         our_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_model_func`

Occurrences: 2

Context: ...  def convert_weight_and_push(     name: str,     from_model_func: Callable[[], nn.Module],     our_model_func: Cal...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_output`

Occurrences: 6

Context: ...on) else our_outputs.last_hidden_state     )      from_output = from_model(x)     from_output = from_output[-1]...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... one         image_processor = AutoImageProcessor.from_pretrained("facebook/convnext-base-224-22k-1k", size=size)  ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `from_state_dict`

Occurrences: 5

Context: ...        return val   def manually_copy_vissl_head(from_state_dict, to_state_dict, keys: list[tuple[str, str]]):    ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ble from dataclasses import dataclass, field from functools import partial from pathlib import Path from typi...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Modu...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `get_trunk_forward_outputs`

Occurrences: 2

Context: ...ort Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transformers import AutoImageProcessor, Reg...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `group_width`

Occurrences: 2

Context: ...rapper(             RegNet(RegNetParams(depth=27, group_width=1010, w_0=1744, w_a=620.83, w_m=2.52))         ),...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `groups_width`

Occurrences: 34

Context: ...hs=[1, 1, 4, 7], hidden_sizes=[24, 56, 152, 368], groups_width=8, layer_type="x"         ),         "regnet-x-00...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `has_not_submodules`

Occurrences: 2

Context: ...elf, m, inputs: Tensor, outputs: Tensor):         has_not_submodules = len(list(m.modules())) == 1 or isinstance(m, (n...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...etY64gf, RegNetY128gf from huggingface_hub import hf_hub_download from torch import Tensor from vissl.models.model_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 34

Context: ...reTrainedConfig(             depths=[1, 1, 4, 7], hidden_sizes=[24, 56, 152, 368], groups_width=8, layer_type="x...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ... "in1k" in name:         our_output = our_outputs.hidden_states[-1]      assert torch.allclose(from_output, our_o...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rams, RegNetY32gf, RegNetY64gf, RegNetY128gf from huggingface_hub import hf_hub_download from torch import Tensor f...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...384         # we can use the convnext one         image_processor = AutoImageProcessor.from_pretrained("facebook/co...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...s from timm and vissl."""  import argparse import json from collections.abc import Callable from datacla...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...l, RegNetForImageClassification) else our_outputs.last_hidden_state     )      from_output = from_model(x)     from_o...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `layer_type`

Occurrences: 12

Context: ... hidden_sizes=[24, 56, 152, 368], groups_width=8, layer_type="x"         ),         "regnet-x-004": ImageNetPr...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ... zip(dest_traced, src_traced):             dest_m.load_state_dict(src_m.state_dict())             if self.verbose =...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...tuple[nn.Module, dict]:         files = torch.hub.load_state_dict_from_url(checkpoint_url, model_dir=str(save_directory), ma...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `load_using_classy_vision`

Occurrences: 9

Context: ...elFuncMap()     # add seer weights logic      def load_using_classy_vision(checkpoint_url: str, model_func: Callable[[], nn....

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ation, RegNetModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `manually_copy_vissl_head`

Occurrences: 2

Context: ...etForImageClassification         return val   def manually_copy_vissl_head(from_state_dict, to_state_dict, keys: list[tuple[...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...rl(checkpoint_url, model_dir=str(save_directory), map_location="cpu")         model = model_func()         # che...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_dir`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, model_dir=str(save_directory), map_location="cpu")         ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_func`

Occurrences: 2

Context: ...def load_using_classy_vision(checkpoint_url: str, model_func: Callable[[], nn.Module]) -> tuple[nn.Module, dic...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_helpers`

Occurrences: 1

Context: ...wnload from torch import Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transforme...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...ef convert_weights_and_push(save_directory: Path, model_name: Optional[str] = None, push_to_hub: bool = True):...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_state_dict`

Occurrences: 3

Context: ... # check if we have a head, if yes add it         model_state_dict = files["classy_state_dict"]["base_model"]["model...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `model_zoo`

Occurrences: 8

Context: ...on,         "https://dl.fbaipublicfiles.com/vissl/model_zoo/seer_regnet32d/seer_regnet32gf_model_iteration244...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `module_transfer`

Occurrences: 2

Context: ...our_model = our_model_func(config).eval()         module_transfer = ModuleTransfer(src=from_model, dest=our_model, ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...ure blocks         for k, v in model.trunk_output.named_children():             assert k.startswith("block"), f"Un...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `names_to_config`

Occurrences: 3

Context: ...abels, id2label=id2label, label2id=label2id)      names_to_config = {         "regnet-x-002": ImageNetPreTrainedCon...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `names_to_from_model_map`

Occurrences: 11

Context: ...s_to_ours_model_map = NameToOurModelFuncMap()     names_to_from_model_map = NameToFromModelFuncMap()     # add seer weights...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `names_to_ours_model_map`

Occurrences: 3

Context: ..., 28280], groups_width=1010         ),     }      names_to_ours_model_map = NameToOurModelFuncMap()     names_to_from_model...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    print(f"Converting {name}...")     with torch.no_grad():         from_model, from_state_dict = from_mod...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...):     filename = "imagenet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 7

Context: ...odel, from_state_dict = from_model_func()         our_model = our_model_func(config).eval()         module_tr...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `our_model_func`

Occurrences: 2

Context: ...    from_model_func: Callable[[], nn.Module],     our_model_func: Callable[[], nn.Module],     config: RegNetConfi...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `our_output`

Occurrences: 3

Context: ...uts = our_model(x, output_hidden_states=True)     our_output = (         our_outputs.logits if isinstance(our_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `our_outputs`

Occurrences: 4

Context: ...    our_model.load_state_dict(to_state_dict)      our_outputs = our_model(x, output_hidden_states=True)     our...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `out_feat_keys`

Occurrences: 1

Context: ...trunk_forward_outputs(             x,             out_feat_keys=None,             feature_blocks=self._feature_bl...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...ct(to_state_dict)      our_outputs = our_model(x, output_hidden_states=True)     our_output = (         our_outputs.logi...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `parametrized`

Occurrences: 3

Context: ...ndles]         return self      @property     def parametrized(self):         # check the len of the state_dict ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... processor to the hub.",     )      args = parser.parse_args()      pytorch_dump_folder_path: Path = args.pyto...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `partial`

Occurrences: 11

Context: ...ses import dataclass, field from functools import partial from pathlib import Path from typing import Optio...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...taclass, field from functools import partial from pathlib import Path from typing import Optional  import t...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...nfig: RegNetConfig,     save_directory: Path,     push_to_hub: bool = True, ):     print(f"Converting {name}......

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=Path,       ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `raise_if_mismatch`

Occurrences: 3

Context: ...dest_skip: list = field(default_factory=list)     raise_if_mismatch: bool = True      def __call__(self, x: Tensor): ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): v for k, v in id2label...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `reference`

Occurrences: 1

Context: ...c to return the correct hugging face RegNet class reference.     """      def __getitem__(self, x: str) -> Ca...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...dule.modules():             self.handles.append(m.register_forward_hook(self._forward_hook))         self.module(x)      ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...o_hub:         our_model.push_to_hub(             repo_path_or_name=save_directory / name,             commit_message...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...son.loads(Path(hf_hub_download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 7

Context: ...ble[[], nn.Module],     config: RegNetConfig,     save_directory: Path,     push_to_hub: bool = True, ):     print...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `seer_finetuned`

Occurrences: 4

Context: ...  "https://dl.fbaipublicfiles.com/vissl/model_zoo/seer_finetuned/seer_regnet32_finetuned_in1k_model_final_checkpoi...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass clas...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `src_m`

Occurrences: 3

Context: ...est_traced)}."             )          for dest_m, src_m in zip(dest_traced, src_traced):             dest...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `src_skip`

Occurrences: 2

Context: ...dule     dest: nn.Module     verbose: int = 1     src_skip: list = field(default_factory=list)     dest_skip...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `src_traced`

Occurrences: 6

Context: ...aced = Tracker(self.dest)(x).parametrized         src_traced = Tracker(self.src)(x).parametrized          src_...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...arametrized(self):         # check the len of the state_dict keys to see if we have learnable params         r...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `timm`

Occurrences: 4

Context: ...r the License. """Convert RegNet checkpoints from timm and vissl."""  import argparse import json from c...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `to_key`

Occurrences: 3

Context: ..., keys: list[tuple[str, str]]):     for from_key, to_key in keys:         to_state_dict[to_key] = from_sta...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `to_state_dict`

Occurrences: 5

Context: ...l   def manually_copy_vissl_head(from_state_dict, to_state_dict, keys: list[tuple[str, str]]):     for from_key, ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `torch`

Occurrences: 15

Context: ...h from typing import Optional  import timm import torch import torch.nn as nn from classy_vision.models.r...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Optional  import timm import torch import torch.nn as nn from classy_vision.models.regnet import Reg...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...el_helpers import get_trunk_forward_outputs  from transformers import AutoImageProcessor, RegNetConfig, RegNetFo...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g, RegNetForImageClassification, RegNetModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `trunk_output`

Occurrences: 1

Context: ... all the feature blocks         for k, v in model.trunk_output.named_children():             assert k.startswith...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Optional  import timm import torch import ...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )          size = 224 if "seer" not...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `vissl.models.model_helpers`

Occurrences: 1

Context: ...ort hf_hub_download from torch import Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transforme...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

### `x_split`

Occurrences: 4

Context: ...onvert_name_to_timm(self, x: str) -> str:         x_split = x.split("-")         return x_split[0] + x_spli...

[View in documentation](convert_regnet_to_pytorch.py_docs.md)

