# Keywords: convert_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mobilenet_v1/convert_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 65

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BatchNorm`

Occurrences: 12

Context: ...tem.convolution.weight     tf_to_pt_map[prefix + "BatchNorm/beta"] = backbone.conv_stem.normalization.bias   ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ExponentialMovingAverage`

Occurrences: 1

Context: ...RMSProp_1", None)         tf_weights.pop(name + "/ExponentialMovingAverage", None)      logger.info(f"Weights not copied to ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     MobileNetV1Config...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...rgparse import json import re from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...ts=None):     """     A map of modules from TF to PyTorch.     """      tf_to_pt_map = {}      if isinstanc...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 6

Context: ...1(model, config, tf_checkpoint_path):     """Load TensorFlow checkpoints in a PyTorch model."""     try:      ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...f pointer.shape != array.shape:             raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `_build_tf_to_pytorch_map`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def _build_tf_to_pytorch_map(model, config, tf_weights=None):     """     A ma...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="mobilen...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ts from the tensorflow/models library."""  import argparse import json import re from pathlib import Path  i...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ad() def convert_movilevit_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):   ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `conv_stem`

Occurrences: 5

Context: ..."     tf_to_pt_map[prefix + "weights"] = backbone.conv_stem.convolution.weight     tf_to_pt_map[prefix + "Bat...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_movilevit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_movilevit_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ge_processor = MobileNetV1ImageProcessor(         crop_size={"width": config.image_size, "height": config.ima...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `depth_multiplier`

Occurrences: 1

Context: ...]*)$", model_name)     if matches:         config.depth_multiplier = float(matches[1])         config.image_size = i...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `depthwise_weights`

Occurrences: 2

Context: ...index}_depthwise/"         tf_to_pt_map[prefix + "depthwise_weights"] = pointer.convolution.weight         tf_to_pt_m...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-4)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {model_name} to {p...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 5

Context: ... if model_name == "mobilenet_v1_1.0_224":         expected_logits = torch.tensor([-4.1739, -1.1233, 3.1205])     el...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ame} {array.shape}")         pointer.data = torch.from_numpy(array)          tf_weights.pop(name, None)       ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def _build_tf_to_pytorch_map(model, c...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_mobilenet_v1_config`

Occurrences: 2

Context: ...join(tf_weights.keys())}")     return model   def get_mobilenet_v1_config(model_name):     config = MobileNetV1Config(layer...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... image, prepared by MobileNetV1ImageProcessor     image_processor = MobileNetV1ImageProcessor(         crop_size={"...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...pth_multiplier = float(matches[1])         config.image_size = int(matches[2])      # The TensorFlow version o...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ...      raise      # Load weights from TF model     init_vars = tf.train.list_variables(tf_checkpoint_path)    ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...orflow/models library."""  import argparse import json import re from pathlib import Path  import reques...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...onfig(model_name):     config = MobileNetV1Config(layer_norm_eps=0.001)      if "_quant" in model_name:         ra...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_checkpoint_path)     tf_weights = {}     for n...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_mobilenet_v1`

Occurrences: 2

Context: ...el.classifier.bias      return tf_to_pt_map   def load_tf_weights_in_mobilenet_v1(model, config, tf_checkpoint_path):     """Load T...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_checkpoint_path, name)         tf_weights[name...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...1ImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...")     return model   def get_mobilenet_v1_config(model_name):     config = MobileNetV1Config(layer_norm_eps=0...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `moving_mean`

Occurrences: 3

Context: ...ation.weight     tf_to_pt_map[prefix + "BatchNorm/moving_mean"] = backbone.conv_stem.normalization.running_mean...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `moving_variance`

Occurrences: 3

Context: ...running_mean     tf_to_pt_map[prefix + "BatchNorm/moving_variance"] = backbone.conv_stem.normalization.running_var ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_movilevit_checkpoint(model_name, ch...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...first class (index 0) is "background".     config.num_labels = 1001     filename = "imagenet-1k-id2label.json"...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ts in a PyTorch model."""     try:         import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_movilevit_checkpoint(         args....

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...y."""  import argparse import json import re from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pt_index`

Occurrences: 3

Context: ... i in range(13):         tf_index = i + 1         pt_index = i * 2          pointer = backbone.layer[pt_inde...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...movilevit_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...01     filename = "imagenet-1k-id2label.json"     repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k) + 1: v f...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...t json import re from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     outputs = model(**encoding)     logits ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 3

Context: .../moving_mean"] = backbone.conv_stem.normalization.running_mean     tf_to_pt_map[prefix + "BatchNorm/moving_varia...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 3

Context: ...ing_variance"] = backbone.conv_stem.normalization.running_var      for i in range(13):         tf_index = i + 1...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...l_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def _bu...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...ize, "height": config.image_size},         size={"shortest_edge": config.image_size + 32},     )     encoding = i...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 3

Context: ...ense. """Convert MobileNetV1 checkpoints from the tensorflow/models library."""  import argparse import json i...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 3

Context: ...ef load_tf_weights_in_mobilenet_v1(model, config, tf_checkpoint_path):     """Load TensorFlow checkpoints in a PyTorch...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_index`

Occurrences: 3

Context: ...tion.running_var      for i in range(13):         tf_index = i + 1         pt_index = i * 2          pointer...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_to_pt_map`

Occurrences: 21

Context: ...A map of modules from TF to PyTorch.     """      tf_to_pt_map = {}      if isinstance(model, MobileNetV1ForImag...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 11

Context: ...__)   def _build_tf_to_pytorch_map(model, config, tf_weights=None):     """     A map of modules from TF to Py...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     MobileNetV1Config,     MobileNetV1Fo...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sification,     MobileNetV1ImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_original_tf_checkpoint_to_pytorch.py_docs.md)

