# Keywords: convert_efficientnet_to_pytorch.py

**File**: `src/transformers/models/efficientnet/convert_efficientnet_to_pytorch.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `EfficientNet`

Occurrences: 3

Context: ...s and # limitations under the License. """Convert EfficientNet checkpoints from the original repository.  URL: h...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `EfficientNetConfig`

Occurrences: 2

Context: ...sing import image  from transformers import (     EfficientNetConfig,     EfficientNetForImageClassification,     Effi...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `EfficientNetForImageClassification`

Occurrences: 2

Context: ...transformers import (     EfficientNetConfig,     EfficientNetForImageClassification,     EfficientNetImageProcessor, ) from transform...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 2

Context: ...nfig,     EfficientNetForImageClassification,     EfficientNetImageProcessor, ) from transformers.utils import logging   loggi...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image from tensorflow.keras.preprocessing import image ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="b0",   ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...1.0/keras/applications/efficientnet.py"""  import argparse import json import os  import numpy as np import ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `block_name_mapping`

Occurrences: 2

Context: ...ock_names))     num_blocks = len(block_names)     block_name_mapping = {b: str(i) for b, i in zip(block_names, range(n...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `block_names`

Occurrences: 6

Context: ...right) def rename_keys(original_param_names):     block_names = [v.split("_")[0].split("block")[1] for v in ori...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `classifier_activation`

Occurrences: 1

Context: ...      pooling=None,         classes=1000,         classifier_activation="softmax",     )      tf_params = original_model....

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `convert_efficientnet_checkpoint`

Occurrences: 2

Context: ...f_key].copy_(new_hf_value)   @torch.no_grad() def convert_efficientnet_checkpoint(model_name, pytorch_dump_folder_path, save_model,...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `convert_image_processor`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def convert_image_processor(model_name):     size = CONFIG_MAP[model_name]["i...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depth_coef`

Occurrences: 9

Context: ...n_dim": 1280,         "width_coef": 1.0,         "depth_coef": 1.0,         "image_size": 224,         "dropou...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depth_coefficient`

Occurrences: 1

Context: ...= CONFIG_MAP[model_name]["width_coef"]     config.depth_coefficient = CONFIG_MAP[model_name]["depth_coef"]     config...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depthwise_conv`

Occurrences: 6

Context: ...conv/depthwise_kernel:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthwise_conv.weight")         )         rename_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depthwise_kernel`

Occurrences: 2

Context: ...ename_keys.append(             (f"block{b}_dwconv/depthwise_kernel:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthw...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depthwise_norm`

Occurrences: 4

Context: .../gamma:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthwise_norm.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `depthwise_padding`

Occurrences: 1

Context: ...CONFIG_MAP[model_name]["dropout_rate"]     config.depthwise_padding = CONFIG_MAP[model_name]["dw_padding"]      repo_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ..._std=[0.47853944, 0.4732864, 0.47434163],         do_center_crop=False,     )     return preprocessor   # here we ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `dropout_rate`

Occurrences: 10

Context: ...h_coef": 1.0,         "image_size": 224,         "dropout_rate": 0.2,         "dw_padding": [],     },     "b1":...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `dw_padding`

Occurrences: 9

Context: ...size": 224,         "dropout_rate": 0.2,         "dw_padding": [],     },     "b1": {         "hidden_dim": 12...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `expand_bn`

Occurrences: 4

Context: ...nd_bn/gamma:0", f"encoder.blocks.{hf_b}.expansion.expand_bn.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `expand_conv`

Occurrences: 1

Context: ...conv/kernel:0", f"encoder.blocks.{hf_b}.expansion.expand_conv.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `expand_dims`

Occurrences: 1

Context: ...AREST)     x = image.img_to_array(img)     x = np.expand_dims(x, axis=0)     original_logits = original_model.p...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 4

Context: ..."kernel" in key:             new_hf_value = torch.from_numpy(value).permute(3, 2, 0, 1)         elif "depthwis...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `get_efficientnet_config`

Occurrences: 2

Context: ...: 0.5,         "dw_padding": [18],     }, }   def get_efficientnet_config(model_name):     config = EfficientNetConfig()   ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  model_classes = {     "b0": efficientn...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_b`

Occurrences: 20

Context: ...running_var"))      for b in block_names:         hf_b = block_name_mapping[b]         rename_keys.appen...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...cientnet import torch from huggingface_hub import hf_hub_download from PIL import Image from tensorflow.keras.prepr...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_key`

Occurrences: 3

Context: ...malization" in key:             continue          hf_key = key_mapping[key]         if "_conv" in key and ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_logits`

Occurrences: 2

Context: ..._grad():         outputs = hf_model(**inputs)     hf_logits = outputs.logits.detach().numpy()      # Original...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ... config = get_efficientnet_config(model_name)     hf_model = EfficientNetForImageClassification(config).eval...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hf_params`

Occurrences: 5

Context: ...bias"     return key_mapping   def replace_params(hf_params, tf_params, key_mapping):     for key, value in t...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `hidden_dim`

Occurrences: 10

Context: ...ientNetB7, }  CONFIG_MAP = {     "b0": {         "hidden_dim": 1280,         "width_coef": 1.0,         "depth...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ns.efficientnet as efficientnet import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `image`

Occurrences: 7

Context: ... Image from tensorflow.keras.preprocessing import image  from transformers import (     EfficientNetConfi...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...    size={"height": size, "width": size},         image_mean=[0.485, 0.456, 0.406],         image_std=[0.47853...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...h_coef": 1.0,         "depth_coef": 1.0,         "image_size": 224,         "dropout_rate": 0.2,         "dw_p...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...        image_mean=[0.485, 0.456, 0.406],         image_std=[0.47853944, 0.4732864, 0.47434163],         do_c...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `img_to_array`

Occurrences: 1

Context: ..._size), resample=PIL.Image.NEAREST)     x = image.img_to_array(img)     x = np.expand_dims(x, axis=0)     origin...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `include_top`

Occurrences: 1

Context: ...iginal_model = model_classes[model_name](         include_top=True,         weights="imagenet",         input_t...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `input_shape`

Occurrences: 1

Context: ...ts="imagenet",         input_tensor=None,         input_shape=None,         pooling=None,         classes=1000,...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `input_tensor`

Occurrences: 1

Context: ...ude_top=True,         weights="imagenet",         input_tensor=None,         input_shape=None,         pooling=N...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...ations/efficientnet.py"""  import argparse import json import os  import numpy as np import PIL import r...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `key_mapping`

Occurrences: 9

Context: ..._variance:0", "encoder.top_bn.running_var"))      key_mapping = {}     for item in rename_keys:         if item...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...tImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `model_classes`

Occurrences: 2

Context: ...ity_info() logger = logging.get_logger(__name__)  model_classes = {     "b0": efficientnet.EfficientNetB0,     "b...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 21

Context: ...ng": [18],     }, }   def get_efficientnet_config(model_name):     config = EfficientNetConfig()     config.hi...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `moving_mean`

Occurrences: 5

Context: ...atchnorm.bias"))     rename_keys.append(("stem_bn/moving_mean:0", "embeddings.batchnorm.running_mean"))     ren...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `moving_variance`

Occurrences: 5

Context: ....running_mean"))     rename_keys.append(("stem_bn/moving_variance:0", "embeddings.batchnorm.running_var"))      for...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `new_hf_value`

Occurrences: 6

Context: ...f "_conv" in key and "kernel" in key:             new_hf_value = torch.from_numpy(value).permute(3, 2, 0, 1)    ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   hf_params[hf_key].copy_(new_hf_value)   @torch.no_grad() def convert_efficientnet_checkpoint(model_name,...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `non_trainable_variables`

Occurrences: 1

Context: ...ariables     tf_non_train_params = original_model.non_trainable_variables     tf_params = {param.name: param.numpy() for pa...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...)]     block_names = sorted(set(block_names))     num_blocks = len(block_names)     block_name_mapping = {b: s...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...filename = "imagenet-1k-id2label.json"     config.num_labels = 1000     id2label = json.load(open(hf_hub_downl...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...""  import argparse import json import os  import numpy as np import PIL import requests import tensorflo...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `original_logits`

Occurrences: 2

Context: ..._array(img)     x = np.expand_dims(x, axis=0)     original_logits = original_model.predict(x)      # Check whether ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 5

Context: ... structure.     """     # Load original model     original_model = model_classes[model_name](         include_top=...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `original_param_names`

Occurrences: 3

Context: ... the left, our name on the right) def rename_keys(original_param_names):     block_names = [v.split("_")[0].split("block...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...d image processor to the hub")      args = parser.parse_args()     convert_efficientnet_checkpoint(args.model_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `project_bn`

Occurrences: 4

Context: ...t_bn/gamma:0", f"encoder.blocks.{hf_b}.projection.project_bn.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `project_conv`

Occurrences: 1

Context: ...onv/kernel:0", f"encoder.blocks.{hf_b}.projection.project_conv.weight")         )         rename_keys.append((f"...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model_name, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...) def convert_efficientnet_checkpoint(model_name, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 33

Context: ...inal name on the left, our name on the right) def rename_keys(original_param_names):     block_names = [v.split...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `replace_params`

Occurrences: 2

Context: ... = "classifier.bias"     return key_mapping   def replace_params(hf_params, tf_params, key_mapping):     for key, ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...dding = CONFIG_MAP[model_name]["dw_padding"]      repo_id = "huggingface/label-files"     filename = "image...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...n import os  import numpy as np import PIL import requests import tensorflow.keras.applications.efficientnet...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...)     inputs = preprocessor(images=prepare_img(), return_tensors="pt")      # HF model inference     hf_model.eval...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 5

Context: ...d(("stem_bn/moving_mean:0", "embeddings.batchnorm.running_mean"))     rename_keys.append(("stem_bn/moving_varian...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 5

Context: ...stem_bn/moving_variance:0", "embeddings.batchnorm.running_var"))      for b in block_names:         hf_b = bloc...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `save_model`

Occurrences: 4

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...verted model and image processor         hf_model.save_pretrained(pytorch_dump_folder_path)         preprocessor.sa...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  model_cl...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `squeeze_excite`

Occurrences: 4

Context: ...k{b}_se_reduce/kernel:0", f"encoder.blocks.{hf_b}.squeeze_excite.reduce.weight"))         rename_keys.append((f"bl...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ification(config).eval()     hf_params = hf_model.state_dict()      # Create src-to-dst parameter name mapping...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `stem_bn`

Occurrences: 4

Context: ...gs.convolution.weight"))     rename_keys.append(("stem_bn/gamma:0", "embeddings.batchnorm.weight"))     ren...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `stem_conv`

Occurrences: 1

Context: ...)}      rename_keys = []     rename_keys.append(("stem_conv/kernel:0", "embeddings.convolution.weight"))     ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `tensorflow.keras.applications.efficientnet`

Occurrences: 1

Context: ...ort numpy as np import PIL import requests import tensorflow.keras.applications.efficientnet as efficientnet import torch from huggingface_hub...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `tensorflow.keras.preprocessing`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from tensorflow.keras.preprocessing import image  from transformers import (     Effi...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `tf_non_train_params`

Occurrences: 2

Context: ...f_params = original_model.trainable_variables     tf_non_train_params = original_model.non_trainable_variables     tf_p...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `tf_param_names`

Occurrences: 2

Context: ...        tf_params[param.name] = param.numpy()     tf_param_names = list(tf_params.keys())      # Load HuggingFace ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `tf_params`

Occurrences: 8

Context: ...eturn key_mapping   def replace_params(hf_params, tf_params, key_mapping):     for key, value in tf_params.it...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `top_bn`

Occurrences: 8

Context: ...coder.top_conv.weight"))     rename_keys.append(("top_bn/gamma:0", "encoder.top_bn.weight"))     rename_ke...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `top_conv`

Occurrences: 2

Context: ...running_var")         )      rename_keys.append(("top_conv/kernel:0", "encoder.top_conv.weight"))     rename...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ....applications.efficientnet as efficientnet import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `trainable_variables`

Occurrences: 1

Context: ...="softmax",     )      tf_params = original_model.trainable_variables     tf_non_train_params = original_model.non_trai...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...tensorflow.keras.preprocessing import image  from transformers import (     EfficientNetConfig,     EfficientNet...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ification,     EfficientNetImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `width_coef`

Occurrences: 9

Context: ...     "b0": {         "hidden_dim": 1280,         "width_coef": 1.0,         "depth_coef": 1.0,         "image_...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

### `width_coefficient`

Occurrences: 1

Context: ...= CONFIG_MAP[model_name]["hidden_dim"]     config.width_coefficient = CONFIG_MAP[model_name]["width_coef"]     config...

[View in documentation](convert_efficientnet_to_pytorch.py_docs.md)

