# Keywords: convert_regnet_seer_10b_to_pytorch.py

**File**: `src/transformers/models/regnet/convert_regnet_seer_10b_to_pytorch.py`
**Keywords extracted**: 131

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...t_trunk_forward_outputs  from transformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegN...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `ClassyVision`

Occurrences: 1

Context: ...git+https://github.com/FrancescoSaverioZuppichini/ClassyVision.git@convert_weights  import argparse import json ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `FakeRegNetParams`

Occurrences: 2

Context: ...re_blocks=self._feature_blocks,         )   class FakeRegNetParams(RegNetParams):     """     Used to instantiace a ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `FakeRegNetVisslWrapper`

Occurrences: 2

Context: ... if len(list(v.state_dict().keys())) > 0}   class FakeRegNetVisslWrapper(nn.Module):     """     Fake wrapper for RegNet t...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `FrancescoSaverioZuppichini`

Occurrences: 1

Context: ...lassy vision # pip install git+https://github.com/FrancescoSaverioZuppichini/ClassyVision.git@convert_weights  import argparse...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `ImageNetPreTrainedConfig`

Occurrences: 3

Context: ...bel2id = {v: k for k, v in id2label.items()}      ImageNetPreTrainedConfig = partial(RegNetConfig, num_labels=num_labels, id...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...k_index}", v))          self._feature_blocks = nn.ModuleDict(feature_blocks)      def forward(self, x: Tensor)...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...Path from pprint import pprint from typing import Optional  import torch import torch.nn as nn from classy_v...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ... json import os import re from collections import OrderedDict from dataclasses import dataclass, field from fun...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `Path`

Occurrences: 6

Context: ...from functools import partial from pathlib import Path from pprint import pprint from typing import Opti...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `RegNet`

Occurrences: 5

Context: ...s and # limitations under the License. """Convert RegNet 10B checkpoints vissl.""" # You need to install a...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `RegNetConfig`

Occurrences: 3

Context: ...uts  from transformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegNetModel from t...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `RegNetForImageClassification`

Occurrences: 3

Context: ...sformers import AutoImageProcessor, RegNetConfig, RegNetForImageClassification, RegNetModel from transformers.modeling_utils imp...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `RegNetModel`

Occurrences: 3

Context: ...ssor, RegNetConfig, RegNetForImageClassification, RegNetModel from transformers.modeling_utils import _load_sta...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `RegNetParams`

Occurrences: 2

Context: ...n from classy_vision.models.regnet import RegNet, RegNetParams from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `Tensor`

Occurrences: 5

Context: ...face_hub import hf_hub_download from torch import Tensor from vissl.models.model_helpers import get_trunk_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...)             self.name2module[name] = m      def __call__(self, x: Tensor):         for name, m in self.mod...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... the need to pass a config file.     """      def __init__(self, model: nn.Module):         super().__init__...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `_forward_hook`

Occurrences: 2

Context: ...le] = field(default_factory=OrderedDict)      def _forward_hook(self, m, inputs: Tensor, outputs: Tensor, name: s...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `_load_state_dict_into_meta_model`

Occurrences: 2

Context: ...gNetModel from transformers.modeling_utils import _load_state_dict_into_meta_model, load_state_dict from transformers.utils import l...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default=None,   ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ppichini/ClassyVision.git@convert_weights  import argparse import json import os import re from collections ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...   model_state_dict = files["classy_state_dict"]["base_model"]["model"]         return model_state_dict["trunk...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `block_index`

Occurrences: 2

Context: ...block"), f"Unexpected layer name {k}"             block_index = len(feature_blocks) + 1             feature_blo...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...er weights logic     def load_using_classy_vision(checkpoint_url: str) -> tuple[dict, dict]:         files = torch...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `class`

Occurrences: 3

Context: ...info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Module     traced: list[n...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `classy`

Occurrences: 2

Context: ...l.""" # You need to install a specific version of classy vision # pip install git+https://github.com/Franc...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `classy_state_dict`

Occurrences: 1

Context: ..., if yes add it         model_state_dict = files["classy_state_dict"]["base_model"]["model"]         return model_sta...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `classy_vision`

Occurrences: 1

Context: ...Optional  import torch import torch.nn as nn from classy_vision.models.regnet import RegNet, RegNetParams from hu...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `classy_vision.models.regnet`

Occurrences: 1

Context: ...Optional  import torch import torch.nn as nn from classy_vision.models.regnet import RegNet, RegNetParams from huggingface_hub ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...ort argparse import json import os import re from collections import OrderedDict from dataclasses import datacl...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ..._or_name=save_directory / model_name,             commit_message="Add model",             output_dir=save_director...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `convert_weights`

Occurrences: 1

Context: ...b.com/FrancescoSaverioZuppichini/ClassyVision.git@convert_weights  import argparse import json import os import re ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `convert_weights_and_push`

Occurrences: 2

Context: ...ifier.1.bias"      return from_to_ours_keys   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] =...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `converted_state_dict`

Occurrences: 4

Context: ..._dict_head}         logger.info("Done!")          converted_state_dict = {}          not_used_keys = list(from_state_dic...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ctions import OrderedDict from dataclasses import dataclass, field from functools import partial from pathlib...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mport re from collections import OrderedDict from dataclasses import dataclass, field from functools import par...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `default_factory`

Occurrences: 3

Context: ...le: nn.Module     traced: list[nn.Module] = field(default_factory=list)     handles: list = field(default_factory=l...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dest_key`

Occurrences: 5

Context: ...dict(dest_traced)      for (src_key, src_param), (dest_key, dest_param) in zip(src_state_dict.items(), dst_s...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dest_param`

Occurrences: 1

Context: ...traced)      for (src_key, src_param), (dest_key, dest_param) in zip(src_state_dict.items(), dst_state_dict.it...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dest_traced`

Occurrences: 2

Context: ...        dest_tracker = Tracker(our_model)         dest_traced = dest_tracker(x).parametrized          pprint(de...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dest_tracker`

Occurrences: 3

Context: ...andn((1, 3, 32, 32))         # trace both         dest_tracker = Tracker(our_model)         dest_traced = dest_t...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dict_with_modules`

Occurrences: 2

Context: ...ule dict to keys -> params     def to_params_dict(dict_with_modules):         params_dict = OrderedDict()         for...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `dst_state_dict`

Occurrences: 2

Context: ...  src_state_dict = to_params_dict(src_traced)     dst_state_dict = to_params_dict(dest_traced)      for (src_key, ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...mp_folder_path     pytorch_dump_folder_path.mkdir(exist_ok=True, parents=True)     convert_weights_and_push(...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `expected_keys`

Occurrences: 1

Context: ...te_dict,             start_prefix="",             expected_keys=state_dict_keys,         )         logger.info("F...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `feature_blocks`

Occurrences: 6

Context: ...: nn.Module):         super().__init__()          feature_blocks: list[tuple[str, nn.Module]] = []         # - get...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `fixed_state_dict`

Occurrences: 2

Context: .../ f"{model_name}.pth", weights_only=True)         fixed_state_dict = state_dict = {our_model._fix_state_dict_key_on_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `forward`

Occurrences: 1

Context: ...e_blocks = nn.ModuleDict(feature_blocks)      def forward(self, x: Tensor):         return get_trunk_forwar...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_model`

Occurrences: 4

Context: ...     # create from model (with small weights)     from_model = FakeRegNetVisslWrapper(         RegNet(FakeRegN...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... one         image_processor = AutoImageProcessor.from_pretrained("facebook/convnext-base-224-22k-1k", size=size)  ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_state_dict`

Occurrences: 5

Context: ..._head = names_to_from_model[model_name]()         from_state_dict = from_state_dict_trunk         if "in1k" in mode...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_state_dict_head`

Occurrences: 2

Context: ...inal state_dict.")         from_state_dict_trunk, from_state_dict_head = names_to_from_model[model_name]()         from_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_state_dict_trunk`

Occurrences: 3

Context: ...gger.info("Loading original state_dict.")         from_state_dict_trunk, from_state_dict_head = names_to_from_model[model...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `from_to_ours_keys`

Occurrences: 7

Context: ...m_name}"] = param         return params_dict      from_to_ours_keys = {}      src_state_dict = to_params_dict(src_tra...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ict from dataclasses import dataclass, field from functools import partial from pathlib import Path from ppri...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `get_expanded_params`

Occurrences: 1

Context: ...s, so we can trace it in memory.     """      def get_expanded_params(self):         return [(8, 2, 2, 8, 1.0), (8, 2, ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `get_from_to_our_keys`

Occurrences: 2

Context: ....0), (8, 2, 17, 8, 1.0), (8, 2, 1, 8, 1.0)]   def get_from_to_our_keys(model_name: str) -> dict[str, str]:     """     R...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass class Tracker:     module: nn.Modu...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `get_trunk_forward_outputs`

Occurrences: 2

Context: ...ort Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transformers import AutoImageProcessor, Reg...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `group_width`

Occurrences: 1

Context: ...rapper(         RegNet(FakeRegNetParams(depth=27, group_width=1010, w_0=1744, w_a=620.83, w_m=2.52))     )     ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `groups_width`

Occurrences: 3

Context: ...(depths=[2, 7, 17, 1], hidden_sizes=[8, 8, 8, 8], groups_width=8)     if "in1k" in model_name:         our_model...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `has_not_submodules`

Occurrences: 2

Context: ...uts: Tensor, outputs: Tensor, name: str):         has_not_submodules = len(list(m.modules())) == 1 or isinstance(m, (n...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ... RegNet, RegNetParams from huggingface_hub import hf_hub_download from torch import Tensor from vissl.models.model_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...  our_config = RegNetConfig(depths=[2, 7, 17, 1], hidden_sizes=[8, 8, 8, 8], groups_width=8)     if "in1k" in mo...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...on.models.regnet import RegNet, RegNetParams from huggingface_hub import hf_hub_download from torch import Tensor f...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...384         # we can use the convnext one         image_processor = AutoImageProcessor.from_pretrained("facebook/co...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ision.git@convert_weights  import argparse import json import os import re from collections import Order...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 2

Context: ...ng_utils import _load_state_dict_into_meta_model, load_state_dict from transformers.utils import logging   logging....

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...) -> tuple[dict, dict]:         files = torch.hub.load_state_dict_from_url(checkpoint_url, model_dir=str(save_directory), ma...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `load_using_classy_vision`

Occurrences: 3

Context: ...   ),     }      # add seer weights logic     def load_using_classy_vision(checkpoint_url: str) -> tuple[dict, dict]:       ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...l, load_state_dict from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...rl(checkpoint_url, model_dir=str(save_directory), map_location="cpu")         # check if we have a head, if yes ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model`

Occurrences: 17

Context: ...ss a config file.     """      def __init__(self, model: nn.Module):         super().__init__()          ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model_dir`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, model_dir=str(save_directory), map_location="cpu")         ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model_helpers`

Occurrences: 1

Context: ...wnload from torch import Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transforme...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...0), (8, 2, 1, 8, 1.0)]   def get_from_to_our_keys(model_name: str) -> dict[str, str]:     """     Returns a di...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model_state_dict`

Occurrences: 3

Context: ... # check if we have a head, if yes add it         model_state_dict = files["classy_state_dict"]["base_model"]["model...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `model_zoo`

Occurrences: 2

Context: ...            "https://dl.fbaipublicfiles.com/vissl/model_zoo/seer_regnet10B/model_iteration124500_conso.torch"...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...mageClassification, RegNetModel from transformers.modeling_utils import _load_state_dict_into_meta_model, load_sta...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...ure blocks         for k, v in model.trunk_output.named_children():             assert k.startswith("block"), f"Un...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...f, x: Tensor):         for name, m in self.module.named_modules():             self.handles.append(m.register_for...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `names_to_config`

Occurrences: 2

Context: ...abels, id2label=id2label, label2id=label2id)      names_to_config = {         "regnet-y-10b-seer": ImageNetPreTrain...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `names_to_from_model`

Occurrences: 2

Context: ...ate_dict["trunk"], model_state_dict["heads"]      names_to_from_model = {         "regnet-y-10b-seer": partial(        ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...744, w_a=620.83, w_m=2.52))     )      with torch.no_grad():         from_model = from_model.eval()        ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `not_used_keys`

Occurrences: 5

Context: ...ne!")          converted_state_dict = {}          not_used_keys = list(from_state_dict.keys())         regex = r"...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...):     filename = "imagenet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"  ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `original`

Occurrences: 4

Context: ...:     """     Returns a dictionary that maps from original model's key -> our implementation's keys     """ ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `our_config`

Occurrences: 5

Context: ...      # create our model (with small weights)     our_config = RegNetConfig(depths=[2, 7, 17, 1], hidden_sizes...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 10

Context: ...ups_width=8)     if "in1k" in model_name:         our_model = RegNetForImageClassification(our_config)     el...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `our_model_func`

Occurrences: 3

Context: ... our_config = names_to_config[model_name]         our_model_func = RegNetModel         if "in1k" in model_name:   ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `out_feat_keys`

Occurrences: 1

Context: ...trunk_forward_outputs(             x,             out_feat_keys=None,             feature_blocks=self._feature_bl...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             output_dir=save_directory / model_name,         )         si...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...ule in dict_with_modules.items():             for param_name, param in module.state_dict().items():           ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `parametrized`

Occurrences: 3

Context: ...ndles]         return self      @property     def parametrized(self):         # check the len of the state_dict ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `params_dict`

Occurrences: 3

Context: ...   def to_params_dict(dict_with_modules):         params_dict = OrderedDict()         for name, module in dict_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... processor to the hub.",     )      args = parser.parse_args()      pytorch_dump_folder_path: Path = args.pyto...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `partial`

Occurrences: 5

Context: ...ses import dataclass, field from functools import partial from pathlib import Path from pprint import pprin...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...taclass, field from functools import partial from pathlib import Path from pprint import pprint from typing...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `pprint`

Occurrences: 3

Context: ...ools import partial from pathlib import Path from pprint import pprint from typing import Optional  import...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...irectory: Path, model_name: Optional[str] = None, push_to_hub: bool = True):     filename = "imagenet-1k-id2lab...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=Path,       ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): v for k, v in id2label...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ...amed_modules():             self.handles.append(m.register_forward_hook(partial(self._forward_hook, name=name)))         ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...enet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...to hub         our_model.push_to_hub(             repo_path_or_name=save_directory / model_name,             commit_m...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...son.loads(Path(hf_hub_download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 9

Context: ... from_to_ours_keys   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] = None, push_to_...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `seer_finetuned`

Occurrences: 1

Context: ...  "https://dl.fbaipublicfiles.com/vissl/model_zoo/seer_finetuned/seer_10b_finetuned_in1k_model_phase28_conso.torch...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger()   @dataclass clas...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `src_key`

Occurrences: 6

Context: ...tate_dict = to_params_dict(dest_traced)      for (src_key, src_param), (dest_key, dest_param) in zip(src_st...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `src_param`

Occurrences: 1

Context: ... = to_params_dict(dest_traced)      for (src_key, src_param), (dest_key, dest_param) in zip(src_state_dict.it...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `src_state_dict`

Occurrences: 2

Context: ...turn params_dict      from_to_ours_keys = {}      src_state_dict = to_params_dict(src_traced)     dst_state_dict =...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `src_traced`

Occurrences: 2

Context: ...        src_tracker = Tracker(from_model)         src_traced = src_tracker(x).parametrized      # convert the ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `src_tracker`

Occurrences: 2

Context: ...         pprint(dest_tracker.name2module)         src_tracker = Tracker(from_model)         src_traced = src_tr...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `start_prefix`

Occurrences: 1

Context: ..._model,             fixed_state_dict,             start_prefix="",             expected_keys=state_dict_keys,   ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...arametrized(self):         # check the len of the state_dict keys to see if we have learnable params         r...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `state_dict_keys`

Occurrences: 2

Context: ...in our model.")         # load state dict         state_dict_keys = our_model.state_dict().keys()         state_dic...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `to_params_dict`

Occurrences: 3

Context: ...the keys -> module dict to keys -> params     def to_params_dict(dict_with_modules):         params_dict = Ordered...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ...import pprint from typing import Optional  import torch import torch.nn as nn from classy_vision.models.r...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn from classy_vision.models.regnet import Reg...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...el_helpers import get_trunk_forward_outputs  from transformers import AutoImageProcessor, RegNetConfig, RegNetFo...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ...g, RegNetForImageClassification, RegNetModel from transformers.modeling_utils import _load_state_dict_into_meta_model, load_sta...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..._state_dict_into_meta_model, load_state_dict from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `trunk_output`

Occurrences: 1

Context: ... all the feature blocks         for k, v in model.trunk_output.named_children():             assert k.startswith...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...athlib import Path from pprint import pprint from typing import Optional  import torch import torch.nn as ...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `vissl.models.model_helpers`

Occurrences: 1

Context: ...ort hf_hub_download from torch import Tensor from vissl.models.model_helpers import get_trunk_forward_outputs  from transforme...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ..._state_dict(save_directory / f"{model_name}.pth", weights_only=True)         fixed_state_dict = state_dict = {ou...

[View in documentation](convert_regnet_seer_10b_to_pytorch.py_docs.md)

