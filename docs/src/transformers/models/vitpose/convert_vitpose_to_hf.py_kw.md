# Keywords: convert_vitpose_to_hf.py

**File**: `src/transformers/models/vitpose/convert_vitpose_to_hf.py`
**Keywords extracted**: 93

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...model_name}")   def main():     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import VitPoseBackboneConfig, ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...t argparse import os import re from typing import Optional  import requests import torch from huggingface_hu...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ut_indices = [32]         else:             raise ValueError(f"Model {model_name} not supported")     else:   ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `VitPose`

Occurrences: 7

Context: ...s and # limitations under the License. """Convert VitPose checkpoints from the original repository.  URL: h...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import VitPoseBackboneConfig, VitPoseConfig, VitPoseForPoseEstimation, VitPose...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `VitPoseConfig`

Occurrences: 2

Context: ...  from transformers import VitPoseBackboneConfig, VitPoseConfig, VitPoseForPoseEstimation, VitPoseImageProcessor ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `VitPoseForPoseEstimation`

Occurrences: 2

Context: ...mers import VitPoseBackboneConfig, VitPoseConfig, VitPoseForPoseEstimation, VitPoseImageProcessor   ORIGINAL_TO_CONVERTED_KE...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `VitPoseImageProcessor`

Occurrences: 2

Context: ...eConfig, VitPoseConfig, VitPoseForPoseEstimation, VitPoseImageProcessor   ORIGINAL_TO_CONVERTED_KEY_MAPPING = {     r"pat...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="vitpose...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...ation="cpu", weights_only=True)["state_dict"]     all_keys = list(original_state_dict.keys())     new_keys =...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...pl6JaZAV2WIFjuiqDsDwiqMZ?usp=sharing. """  import argparse import os import re from typing import Optional  ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `associate_heads`

Occurrences: 1

Context: ...= original_state_dict[key]          if re.search("associate_heads", new_key) or re.search("backbone.cls_token", new...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `associated_heads`

Occurrences: 1

Context: ...backbone.cls_token", new_key):             # This associated_heads is concept of auxiliary head so does not require ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...layers = 32         num_attention_heads = 16      backbone_config = VitPoseBackboneConfig(         out_indices=out_...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `bn_num`

Occurrences: 2

Context: ...earch(pattern, key).group(1))                     bn_num = layer_num // 3 + 1                     new_key ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `bn_patterns`

Occurrences: 2

Context: ...attern for batch normalization layers             bn_patterns = [                 (r"deconv_layers\.(\d+)\.weig...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `check_logits`

Occurrences: 5

Context: ... write_model(model_name, model_path, push_to_hub, check_logits=True):     # ------------------------------------...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...eters from the checkpoint at {filename}...")      checkpoint_path = hf_hub_download(         repo_id="nielsr/vitpos...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...associate_heads", new_key) or re.search("backbone.cls_token", new_key):             # This associated_heads i...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `config`

Occurrences: 9

Context: ...bel2id = {v: k for k, v in id2label.items()}      config = VitPoseConfig(         backbone_config=backbone...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...label2id=label2id,     )      return config   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `dataset_index`

Occurrences: 5

Context: ...el_values, original_pixel_values, atol=1e-1)      dataset_index = torch.tensor([0])      with torch.no_grad():   ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `deconv_layers`

Occurrences: 6

Context: ...convolution layers             deconv_pattern = r"deconv_layers\.(0|3)\.weight"             new_key = re.sub(deco...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `deconv_pattern`

Occurrences: 2

Context: ...   # Pattern for deconvolution layers             deconv_pattern = r"deconv_layers\.(0|3)\.weight"             new...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...path is not None:         os.makedirs(model_path, exist_ok=True)         model.save_pretrained(model_path)  ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `final_layer`

Occurrences: 1

Context: ... "layernorm",     r"keypoint_head": "head",     r"final_layer": "conv", }  MODEL_TO_FILE_NAME_MAPPING = {     #...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `flip_pairs`

Occurrences: 1

Context: ...         dataset_index=dataset_index,             flip_pairs=torch.tensor([[1, 2], [3, 4], [5, 6], [7, 8], [9,...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `flip_test`

Occurrences: 1

Context: ...ped)         # this is done since the model uses `flip_test=True` in its test config         original_pixel_v...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ..."vitpose-plus-huge": "vitpose+_huge.pth", }   def get_config(model_name):     if "plus" in model_name:        ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import V...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...rchitecture     if "small" in model_name:         hidden_size = 384         num_hidden_layers = 12         num_...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...mport Optional  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...successfully.")      # create image processor     image_processor = VitPoseImageProcessor()      # verify image pro...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `keypoint_head`

Occurrences: 1

Context: ...norm_after",     r"last_norm": "layernorm",     r"keypoint_head": "head",     r"final_layer": "conv", }  MODEL_TO...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `last_norm`

Occurrences: 1

Context: ...m_before",     r"norm2": "layernorm_after",     r"last_norm": "layernorm",     r"keypoint_head": "head",     ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `layer_num`

Occurrences: 2

Context: ... the correct batch norm index                     layer_num = int(re.search(pattern, key).group(1))          ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...     r"norm1": "layernorm_before",     r"norm2": "layernorm_after",     r"last_norm": "layernorm",     r"keypoint_h...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...e",     r"attn": "attention.self",     r"norm1": "layernorm_before",     r"norm2": "layernorm_after",     r"last_nor...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...PoseEstimation(config)     model.eval()     model.load_state_dict(state_dict)     print("Checkpoint loaded successf...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...original_state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["state_dict"]     all_k...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `model_name`

Occurrences: 27

Context: ...us-huge": "vitpose+_huge.pth", }   def get_config(model_name):     if "plus" in model_name:         num_expert...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...ge   @torch.no_grad() def write_model(model_name, model_path, push_to_hub, check_logits=True):     # ---------...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `new_key`

Occurrences: 15

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         value = original_state_di...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...  all_keys = list(original_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      dim...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...(url, stream=True).raw)     return image   @torch.no_grad() def write_model(model_name, model_path, push_to...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...size = 384         num_hidden_layers = 12         num_attention_heads = 12     elif "large" in model_name:         hidd...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `num_batches_tracked`

Occurrences: 2

Context: ...g_var"),                 (r"deconv_layers\.(\d+)\.num_batches_tracked", r"batchnorm\1.num_batches_tracked"),           ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `num_experts`

Occurrences: 4

Context: ...model_name):     if "plus" in model_name:         num_experts = 6         if "small" in model_name:            ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... in model_name:         hidden_size = 384         num_hidden_layers = 12         num_attention_heads = 12     elif "l...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...         backbone_config=backbone_config,         num_labels=17,         use_simple_decoder=use_simple_decoder...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 8

Context: ..."vitpose_batch_data.pt", repo_type="dataset")     original_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `original_pixel_values_flipped`

Occurrences: 2

Context: ... uses `flip_test=True` in its test config         original_pixel_values_flipped = torch.flip(original_pixel_values, [3])         ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...odel"     )      print("Converting model...")     original_state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ..._name:             part_features = 96             out_indices = [12]         elif "base" in model_name:        ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `output_flipped_heatmap`

Occurrences: 2

Context: ...[11, 12], [13, 14], [15, 16]]),         )         output_flipped_heatmap = outputs_flipped.heatmaps      outputs.heatmaps ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `output_heatmap`

Occurrences: 5

Context: ...ixel_values, dataset_index=dataset_index)         output_heatmap = outputs.heatmaps          print("Shape of outpu...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `outputs_flipped`

Occurrences: 2

Context: ... = torch.flip(original_pixel_values, [3])         outputs_flipped = model(             original_pixel_values_flippe...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...of the converted model."     )      args = parser.parse_args()     write_model(         model_path=args.pytorc...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `part_features`

Occurrences: 7

Context: ...= 6         if "small" in model_name:             part_features = 96             out_indices = [12]         elif ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ...sor   ORIGINAL_TO_CONVERTED_KEY_MAPPING = {     r"patch_embed.proj": "embeddings.patch_embeddings.projection", ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ..._MAPPING = {     r"patch_embed.proj": "embeddings.patch_embeddings.projection",     r"pos_embed": "embeddings.positi...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...05, 138.01], [384.43, 172.21, 15.12, 35.74]]]     pixel_values = image_processor(images=image, boxes=boxes, retu...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...: "embeddings.patch_embeddings.projection",     r"pos_embed": "embeddings.position_embeddings",     r"blocks"...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `pose_results`

Occurrences: 16

Context: ...map + output_flipped_heatmap) * 0.5      # Verify pose_results     pose_results = image_processor.post_process_p...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ddings.projection",     r"pos_embed": "embeddings.position_embeddings",     r"blocks": "encoder.layer",     r"attn.proj...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `post_process_pose_estimation`

Occurrences: 1

Context: ...y pose_results     pose_results = image_processor.post_process_pose_estimation(outputs, boxes=boxes)[0]      if check_logits:   ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ... # We will verify our results on a COCO image def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...no_grad() def write_model(model_name, model_path, push_to_hub, check_logits=True):     # ----------------------...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...vert.",     )     parser.add_argument(         "--pytorch_dump_folder_path", default=None, type=str, help="Path to store the...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...)      checkpoint_path = hf_hub_download(         repo_id="nielsr/vitpose-original-checkpoints", filename=f...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...vitpose-original-checkpoints", filename=filename, repo_type="model"     )      print("Converting model...")  ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ... os import re from typing import Optional  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lues = image_processor(images=image, boxes=boxes, return_tensors="pt").pixel_values      filepath = hf_hub_downloa...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `running_mean`

Occurrences: 2

Context: ....bias"),                 (r"deconv_layers\.(\d+)\.running_mean", r"batchnorm\1.running_mean"),                 (...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `running_var`

Occurrences: 2

Context: ..._mean"),                 (r"deconv_layers\.(\d+)\.running_var", r"batchnorm\1.running_var"),                 (r...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...makedirs(model_path, exist_ok=True)         model.save_pretrained(model_path)         image_processor.save_pretrain...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...----------------------------      # load original state_dict     filename = MODEL_TO_FILE_NAME_MAPPING[model_n...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ... return config   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...r.add_argument(         "--check_logits", action="store_false", help="Whether or not to verify the logits of th...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `torch`

Occurrences: 37

Context: ...om typing import Optional  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import VitPoseBackboneConfig, VitPoseConfig, VitP...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ng. """  import argparse import os import re from typing import Optional  import requests import torch fro...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `use_simple_decoder`

Occurrences: 4

Context: ...,         part_features=part_features,     )      use_simple_decoder = "simple" in model_name      edges = [         [...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `vitpose_base_coco_aic_mpii`

Occurrences: 1

Context: ... COCO-AIC-MPII     "vitpose-base-coco-aic-mpii": "vitpose_base_coco_aic_mpii.pth",     # VitPose+ models     "vitpose-plus-sma...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `vitpose_batch_data`

Occurrences: 1

Context: ...b_download(repo_id="nielsr/test-image", filename="vitpose_batch_data.pt", repo_type="dataset")     original_pixel_valu...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["state_dict"]     all_keys = list(original_...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...rue).raw)     return image   @torch.no_grad() def write_model(model_name, model_path, push_to_hub, check_logits...

[View in documentation](convert_vitpose_to_hf.py_docs.md)

