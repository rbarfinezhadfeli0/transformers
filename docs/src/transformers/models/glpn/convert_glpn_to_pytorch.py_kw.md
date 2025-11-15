# Keywords: convert_glpn_to_pytorch.py

**File**: `src/transformers/models/glpn/convert_glpn_to_pytorch.py`
**Keywords extracted**: 59

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `GLPNConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import GLPNConfig, GLPNForDepthEstimation, GLPNImageProcessor from ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ath  import requests import torch from PIL import Image  from transformers import GLPNConfig, GLPNForDept...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...ints."""  import argparse from collections import OrderedDict from pathlib import Path  import requests import ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `Path`

Occurrences: 5

Context: ...ollections import OrderedDict from pathlib import Path  import requests import torch from PIL import Ima...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...     type=str,         help="Path to the original PyTorch checkpoint (.pth file).",     )     parser.add_ar...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...1]]             )         else:             raise ValueError(f"Unknown model name: {model_name}")          exp...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_path",         default=Non...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert GLPN checkpoints."""  import argparse from collections import OrderedDict from pathlib ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...             key = key.replace("linear_fuse.bn", "batch_norm")         if "linear_c" in key:             # rep...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `bot_conv`

Occurrences: 2

Context: ..._c{idx}", f"linear_c.{int(idx) - 1}")         if "bot_conv" in key:             key = key.replace("bot_conv"...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ge   @torch.no_grad() def convert_glpn_checkpoint(checkpoint_path, pytorch_dump_folder_path, push_to_hub=False, mod...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...onvert GLPN checkpoints."""  import argparse from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...),             organization="nielsr",             commit_message="Add model",             use_temp_dir=True,      ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `convert_glpn_checkpoint`

Occurrences: 2

Context: ...ue).raw)      return image   @torch.no_grad() def convert_glpn_checkpoint(checkpoint_path, pytorch_dump_folder_path, push_t...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `convolutional_layer`

Occurrences: 1

Context: ...v" in key:             key = key.replace("conv", "convolutional_layer")         if key.startswith("module.last_layer_de...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...ig = GLPNConfig(hidden_sizes=[64, 128, 320, 512], decoder_hidden_size=64, depths=[3, 8, 27, 3])      # load image proce...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...ror(f"Unknown model name: {model_name}")          expected_shape = torch.Size([1, 480, 640])          assert predi...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 3

Context: ...None:         if "nyu" in model_name:             expected_slice = torch.tensor(                 [[4.4147, 4.0873,...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def rename_keys(state_dict):     new_...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...ey.weight"] = kv_weight[                 : config.hidden_sizes[i], :             ]             state_dict[f"glpn...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ... load image processor (only resize + rescale)     image_processor = GLPNImageProcessor()      # prepare image     i...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `kv_bias`

Occurrences: 3

Context: ...ck.{i}.{j}.attention.self.kv.weight")             kv_bias = state_dict.pop(f"glpn.encoder.block.{i}.{j}.att...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `kv_weight`

Occurrences: 3

Context: ...atrix in the original implementation)             kv_weight = state_dict.pop(f"glpn.encoder.block.{i}.{j}.att...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `last_layer_depth`

Occurrences: 2

Context: ...utional_layer")         if key.startswith("module.last_layer_depth"):             key = key.replace("module.last_lay...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...m" in key:             key = key.replace("norm", "layer_norm")         if "glpn.encoder.layer_norm" in key:   ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `linear_c`

Occurrences: 6

Context: ...place("linear_fuse.bn", "batch_norm")         if "linear_c" in key:             # replace for example linear...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `linear_fuse`

Occurrences: 4

Context: ....replace("linear_pred", "classifier")         if "linear_fuse" in key:             key = key.replace("linear_fu...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `linear_pred`

Occurrences: 2

Context: ...   key = key.replace("fc2", "dense2")         if "linear_pred" in key:             key = key.replace("linear_pr...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... model = GLPNForDepthEstimation(config)     model.load_state_dict(state_dict)     model.eval()      # forward pass ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...GLPNImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...dict     state_dict = torch.load(checkpoint_path, map_location=torch.device("cpu"), weights_only=True)      # re...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...ath, pytorch_dump_folder_path, push_to_hub=False, model_name=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...gger(__name__)   def rename_keys(state_dict):     new_state_dict = OrderedDict()     for key, value in state_dict....

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...url, stream=True).raw)      return image   @torch.no_grad() def convert_glpn_checkpoint(checkpoint_path, py...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `num_encoder_blocks`

Occurrences: 1

Context: ... of the encoder blocks:     for i in range(config.num_encoder_blocks):         for j in range(config.depths[i]):      ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...'re pushing to the hub.",     )     args = parser.parse_args()     convert_glpn_checkpoint(args.checkpoint_pat...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...e("module.decoder", "decoder.stages")         if "patch_embed" in key:             # replace for example patch_...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...            # replace for example patch_embed1 by patch_embeddings.0             idx = key[key.find("patch_embed") +...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import OrderedDict from pathlib import Path  import requests import torch from PI...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...    # prepare image     image = prepare_img()     pixel_values = image_processor(images=image, return_tensors="p...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `predicted_depth`

Occurrences: 4

Context: ...orward pass     outputs = model(pixel_values)     predicted_depth = outputs.predicted_depth      # verify output   ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ... # We will verify our results on a COCO image def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, push_to_hub=False, model_name=None):     """     Copy/paste/t...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ad() def convert_glpn_checkpoint(checkpoint_path, pytorch_dump_folder_path, push_to_hub=False, model_name=None):     """    ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `read_in_k_v`

Occurrences: 2

Context: ...ict[key] = value      return new_state_dict   def read_in_k_v(state_dict, config):     # for each of the encode...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def rename_keys(state_dict):     new_state_dict = OrderedDict()  ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `repo_path_or_name`

Occurrences: 2

Context: ...e hub...")         model.push_to_hub(             repo_path_or_name=Path(pytorch_dump_folder_path, model_name),      ...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port OrderedDict from pathlib import Path  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     pixel_values = image_processor(images=image, return_tensors="pt").pixel_values      logger.info("Converting m...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def ren...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ... = logging.get_logger(__name__)   def rename_keys(state_dict):     new_state_dict = OrderedDict()     for key,...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...er.add_argument(         "--push_to_hub", action="store_true", help="Whether to upload the model to the Huggin...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ... from pathlib import Path  import requests import torch from PIL import Image  from transformers import G...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import GLPNConfig, GLPNForDepthEstimation, GLPNIm...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., GLPNForDepthEstimation, GLPNImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `use_temp_dir`

Occurrences: 2

Context: ...          commit_message="Add model",             use_temp_dir=True,         )         image_processor.push_to_h...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...heckpoint_path, map_location=torch.device("cpu"), weights_only=True)      # rename keys     state_dict = rename_...

[View in documentation](convert_glpn_to_pytorch.py_docs.md)

