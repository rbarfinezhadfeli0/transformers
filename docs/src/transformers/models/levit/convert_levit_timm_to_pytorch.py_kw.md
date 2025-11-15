# Keywords: convert_levit_timm_to_pytorch.py

**File**: `src/transformers/models/levit/convert_levit_timm_to_pytorch.py`
**Keywords extracted**: 60

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `ImageNetPreTrainedConfig`

Occurrences: 6

Context: ...bel2id = {v: k for k, v in id2label.items()}      ImageNetPreTrainedConfig = partial(LevitConfig, num_labels=num_labels, id2...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `LevitConfig`

Occurrences: 3

Context: ... import hf_hub_download  from transformers import LevitConfig, LevitForImageClassificationWithTeacher, LevitIma...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `LevitForImageClassificationWithTeacher`

Occurrences: 2

Context: ...b_download  from transformers import LevitConfig, LevitForImageClassificationWithTeacher, LevitImageProcessor from transformers.utils impo...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `LevitImageProcessor`

Occurrences: 2

Context: ...itConfig, LevitForImageClassificationWithTeacher, LevitImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rtial from pathlib import Path from typing import Optional  import timm import torch from huggingface_hub im...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port argparse import json from collections import OrderedDict from functools import partial from pathlib import...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 6

Context: ...from functools import partial from pathlib import Path from typing import Optional  import timm import t...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... required=False,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default=None,   ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...""Convert LeViT checkpoints from timm."""  import argparse import json from collections import OrderedDict f...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `checkpoint_name`

Occurrences: 5

Context: ... model logits don't match the original one."      checkpoint_name = name     print(checkpoint_name)      if push_to...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...s from timm."""  import argparse import json from collections import OrderedDict from functools import partial ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `convert_weight_and_push`

Occurrences: 3

Context: ...bosity_info() logger = logging.get_logger()   def convert_weight_and_push(     hidden_sizes: int, name: str, config: LevitC...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `convert_weights_and_push`

Occurrences: 2

Context: ...         print(f"Pushed {checkpoint_name}")   def convert_weights_and_push(save_directory: Path, model_name: Optional[str] =...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 5

Context: ...ame[-1] == "S":                 from_model = timm.create_model("levit_128s", pretrained=True)             else: ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `drop_path_rate`

Occurrences: 5

Context: ...4],             key_dim=[16, 16, 16],             drop_path_rate=0,         ),         "levit-128": ImageNetPreTra...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...mp_folder_path     pytorch_dump_folder_path.mkdir(exist_ok=True, parents=True)     convert_weights_and_push(...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...genet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/lab...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `from_model`

Occurrences: 9

Context: ...:             if name[-1] == "S":                 from_model = timm.create_model("levit_128s", pretrained=True...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ort json from collections import OrderedDict from functools import partial from pathlib import Path from typi...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger()   def convert_weight_and_push(     hidden_sizes...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort timm import torch from huggingface_hub import hf_hub_download  from transformers import LevitConfig, LevitForIm...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 10

Context: ...g.get_logger()   def convert_weight_and_push(     hidden_sizes: int, name: str, config: LevitConfig, save_direct...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ng import Optional  import timm import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `huggingface_weights`

Occurrences: 3

Context: ...eClassificationWithTeacher(config).eval()         huggingface_weights = OrderedDict()          weights = from_model.sta...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...trained(save_directory / checkpoint_name)         image_processor = LevitImageProcessor()         image_processor.s...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...checkpoints from timm."""  import argparse import json from collections import OrderedDict from functool...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `key_dim`

Occurrences: 5

Context: ... 6, 8],             depths=[2, 3, 4],             key_dim=[16, 16, 16],             drop_path_rate=0,      ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._keys[i]] = weights[og_keys[i]]         our_model.load_state_dict(huggingface_weights)          x = torch.randn((2,...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...evitImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...ef convert_weights_and_push(save_directory: Path, model_name: Optional[str] = None, push_to_hub: bool = True):...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `names_to_config`

Occurrences: 3

Context: ...t-256": 256,         "levit-384": 384,     }      names_to_config = {         "levit-128S": ImageNetPreTrainedConfi...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `names_to_hidden_sizes`

Occurrences: 3

Context: ...abels, id2label=id2label, label2id=label2id)      names_to_hidden_sizes = {         "levit-128S": 128,         "levit-128...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `new_keys`

Occurrences: 3

Context: ...ys = list(from_model.state_dict().keys())         new_keys = list(our_model.state_dict().keys())         pri...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   print(f"Converting {name}...")      with torch.no_grad():         if hidden_sizes == 128:             if...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...        hidden_sizes=[128, 256, 384],             num_attention_heads=[4, 6, 8],             depths=[2, 3, 4],         ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...):     filename = "imagenet-1k-id2label.json"     num_labels = 1000     expected_shape = (1, num_labels)      ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `og_keys`

Occurrences: 4

Context: ...        weights = from_model.state_dict()         og_keys = list(from_model.state_dict().keys())         ne...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `our_model`

Occurrences: 5

Context: ...etrained=True)          from_model.eval()         our_model = LevitForImageClassificationWithTeacher(config)....

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e processor to the hub",     )      args = parser.parse_args()     pytorch_dump_folder_path: Path = args.pytor...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `partial`

Occurrences: 2

Context: ...lections import OrderedDict from functools import partial from pathlib import Path from typing import Optio...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rt OrderedDict from functools import partial from pathlib import Path from typing import Optional  import t...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...: str, config: LevitConfig, save_directory: Path, push_to_hub: bool = True ):     print(f"Converting {name}..."...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ture,",     )     parser.add_argument(         "--pytorch_dump_folder_path",         default="levit-dump-folder/",         t...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... = 1000     expected_shape = (1, num_labels)      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...idden_sizes: int, name: str, config: LevitConfig, save_directory: Path, push_to_hub: bool = True ):     print(f"Co...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...oint_name)      if push_to_hub:         our_model.save_pretrained(save_directory / checkpoint_name)         image_p...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger()   def convert_wei...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...hts = OrderedDict()          weights = from_model.state_dict()         og_keys = list(from_model.state_dict()....

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...hub",         dest="push_to_hub",         action="store_false",         help="Do not push model and image proce...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Push model and image processor to the hub...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `timm`

Occurrences: 7

Context: ...er the License. """Convert LeViT checkpoints from timm."""  import argparse import json from collections...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `timm.`

Occurrences: 5

Context: ... if name[-1] == "S":                 from_model = timm.create_model("levit_128s", pretrained=True)       ...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...h from typing import Optional  import timm import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import LevitConfig, LevitForImageClassificationWi...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...assificationWithTeacher, LevitImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Optional  import timm import torch from hu...

[View in documentation](convert_levit_timm_to_pytorch.py_docs.md)

