# Keywords: convert_superpoint_to_pytorch.py

**File**: `src/transformers/models/superpoint/convert_superpoint_to_pytorch.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 3

Context: ... os  import requests import torch from PIL import Image  from transformers import SuperPointConfig, Super...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `SuperPoint`

Occurrences: 2

Context: ...  """     Copy/paste/tweak model's weights to our SuperPoint structure.     """      print("Downloading origin...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `SuperPointConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import SuperPointConfig, SuperPointForKeypointDetection, SuperPointImageP...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `SuperPointForKeypointDetection`

Occurrences: 2

Context: ...Image  from transformers import SuperPointConfig, SuperPointForKeypointDetection, SuperPointImageProcessor   def get_superpoint_co...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `SuperPointImageProcessor`

Occurrences: 2

Context: ...SuperPointConfig, SuperPointForKeypointDetection, SuperPointImageProcessor   def get_superpoint_config():     config = Super...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `SuperPointPretrainedNetwork`

Occurrences: 1

Context: ...l",         default="https://github.com/magicleap/SuperPointPretrainedNetwork/raw/master/superpoint_v1.pth",         type=str, ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os  import requests import torch from PIL ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `border_removal_distance`

Occurrences: 1

Context: ...  max_keypoints=-1,         nms_radius=4,         border_removal_distance=4,         initializer_range=0.02,     )      ret...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 4

Context: ...torch.no_grad() def convert_superpoint_checkpoint(checkpoint_url, pytorch_dump_folder_path, save_model, push_to_hu...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_a`

Occurrences: 8

Context: ...s.append(("conv1a.weight", "encoder.conv_blocks.0.conv_a.weight"))     rename_keys.append(("conv1b.weight"...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_b`

Occurrences: 8

Context: ...s.append(("conv1b.weight", "encoder.conv_blocks.0.conv_b.weight"))     rename_keys.append(("conv2a.weight"...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_blocks`

Occurrences: 16

Context: ...    rename_keys.append(("conv1a.weight", "encoder.conv_blocks.0.conv_a.weight"))     rename_keys.append(("conv1...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_descriptor_a`

Occurrences: 2

Context: ...keys.append(("convDa.weight", "descriptor_decoder.conv_descriptor_a.weight"))     rename_keys.append(("convDb.weight"...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_descriptor_b`

Occurrences: 2

Context: ...keys.append(("convDb.weight", "descriptor_decoder.conv_descriptor_b.weight"))     rename_keys.append(("convDa.bias", ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_score_a`

Occurrences: 2

Context: ...e_keys.append(("convPa.weight", "keypoint_decoder.conv_score_a.weight"))     rename_keys.append(("convPb.weight"...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `conv_score_b`

Occurrences: 2

Context: ...e_keys.append(("convPb.weight", "keypoint_decoder.conv_score_b.weight"))     rename_keys.append(("convPa.bias", ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `convert_superpoint_checkpoint`

Occurrences: 2

Context: ...raw)     return [im1, im2]   @torch.no_grad() def convert_superpoint_checkpoint(checkpoint_url, pytorch_dump_folder_path, save_mo...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `count_nonzero`

Occurrences: 1

Context: ... original results     if test_mode:         torch.count_nonzero(outputs.mask[0])         expected_keypoints_shape...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...alizer_range=0.02,     )      return config   def create_rename_keys(config, state_dict):     rename_keys = []      # ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ... encoder_hidden_sizes=[64, 64, 128, 128],         decoder_hidden_size=256,         keypoint_decoder_dim=65,         des...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `descriptor_decoder`

Occurrences: 4

Context: ...weights     rename_keys.append(("convDa.weight", "descriptor_decoder.conv_descriptor_a.weight"))     rename_keys.appen...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `descriptor_decoder_dim`

Occurrences: 1

Context: ...ize=256,         keypoint_decoder_dim=65,         descriptor_decoder_dim=256,         keypoint_threshold=0.005,         ma...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `encoder_hidden_sizes`

Occurrences: 1

Context: ..._config():     config = SuperPointConfig(         encoder_hidden_sizes=[64, 64, 128, 128],         decoder_hidden_size=2...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_descriptors_shape`

Occurrences: 2

Context: ...         expected_scores_shape = (2, 830)         expected_descriptors_shape = (2, 830, 256)          expected_keypoints_value...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_descriptors_value`

Occurrences: 2

Context: ... 0.5170, 0.0175, 0.1523, 0.2055, 0.0336])         expected_descriptors_value = torch.tensor(-0.1096)         assert outputs.ke...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_keypoints_shape`

Occurrences: 2

Context: ...     torch.count_nonzero(outputs.mask[0])         expected_keypoints_shape = (2, 830, 2)         expected_scores_shape = (2,...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_keypoints_values`

Occurrences: 2

Context: ...pected_descriptors_shape = (2, 830, 256)          expected_keypoints_values = torch.tensor([[480.0, 9.0], [494.0, 9.0], [489....

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_scores_shape`

Occurrences: 2

Context: ...   expected_keypoints_shape = (2, 830, 2)         expected_scores_shape = (2, 830)         expected_descriptors_shape = (...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `expected_scores_values`

Occurrences: 2

Context: ...80.0, 9.0], [494.0, 9.0], [489.0, 16.0]])         expected_scores_values = torch.tensor([0.0064, 0.0140, 0.0595, 0.0728, 0...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `get_superpoint_config`

Occurrences: 2

Context: ...KeypointDetection, SuperPointImageProcessor   def get_superpoint_config():     config = SuperPointConfig(         encoder...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ius=4,         border_removal_distance=4,         initializer_range=0.02,     )      return config   def create_renam...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `keypoint_decoder`

Occurrences: 4

Context: ...weights     rename_keys.append(("convPa.weight", "keypoint_decoder.conv_score_a.weight"))     rename_keys.append(("c...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `keypoint_decoder_dim`

Occurrences: 1

Context: ...8, 128],         decoder_hidden_size=256,         keypoint_decoder_dim=65,         descriptor_decoder_dim=256,         k...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `keypoint_threshold`

Occurrences: 1

Context: ...m=65,         descriptor_decoder_dim=256,         keypoint_threshold=0.005,         max_keypoints=-1,         nms_radi...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... SuperPointForKeypointDetection(config)     model.load_state_dict(new_state_dict)     model.eval()     print("Succe...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...dict from URL     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)      print("Converting model para...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `max_keypoints`

Occurrences: 1

Context: ...im=256,         keypoint_threshold=0.005,         max_keypoints=-1,         nms_radius=4,         border_removal_...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...ave_pretrained(pytorch_dump_folder_path)          model_name = "magic-leap-community/superpoint"         if pu...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...eate_rename_keys(config, original_state_dict)     new_state_dict = original_state_dict.copy()     for src, dest in...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `nms_radius`

Occurrences: 1

Context: ...hreshold=0.005,         max_keypoints=-1,         nms_radius=4,         border_removal_distance=4,         ini...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... stream=True).raw)     return [im1, im2]   @torch.no_grad() def convert_superpoint_checkpoint(checkpoint_ur...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...ig()      # load original state_dict from URL     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...mage preprocessor to the hub")      args = parser.parse_args()     convert_superpoint_checkpoint(         args...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def prepare_imgs():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint_url, pytorch_dump_folder_path, save_model, push_to_hub, test_mode=False):     """     Copy/paste/tweak m...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...def convert_superpoint_checkpoint(checkpoint_url, pytorch_dump_folder_path, save_model, push_to_hub, test_mode=False):     "...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...escriptor_b.bias"))      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 28

Context: ...  def create_rename_keys(config, state_dict):     rename_keys = []      # Encoder weights     rename_keys.appen...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `requests`

Occurrences: 3

Context: ...er the License. import argparse import os  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     inputs = preprocessor(images=prepare_imgs(), return_tensors="pt")     outputs = model(**inputs)      # If tes...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `save_model`

Occurrences: 4

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, save_model, push_to_hub, test_mode=False):     """     Copy/...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...os.mkdir(pytorch_dump_folder_path)          model.save_pretrained(pytorch_dump_folder_path)         preprocessor.sa...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...   return config   def create_rename_keys(config, state_dict):     rename_keys = []      # Encoder weights    ...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `test_mode`

Occurrences: 3

Context: ...ytorch_dump_folder_path, save_model, push_to_hub, test_mode=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ...import argparse import os  import requests import torch from PIL import Image  from transformers import S...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import SuperPointConfig, SuperPointForKeypointDet...

[View in documentation](convert_superpoint_to_pytorch.py_docs.md)

