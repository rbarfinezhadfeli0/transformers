# Keywords: convert_sam_to_hf.py

**File**: `src/transformers/models/sam/convert_sam_to_hf.py`
**Keywords extracted**: 83

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = ["sam_vit_b_01ec64", "sam_vit_h_4...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     SamConfig,     Sa...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `SamConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     SamConfig,     SamImageProcessor,     SamModel,     SamProc...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `SamImageProcessor`

Occurrences: 2

Context: ...ge  from transformers import (     SamConfig,     SamImageProcessor,     SamModel,     SamProcessor,     SamVisionCon...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `SamModel`

Occurrences: 2

Context: ...mport (     SamConfig,     SamImageProcessor,     SamModel,     SamProcessor,     SamVisionConfig, )   def g...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `SamProcessor`

Occurrences: 2

Context: ...mConfig,     SamImageProcessor,     SamModel,     SamProcessor,     SamVisionConfig, )   def get_config(model_na...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `SamVisionConfig`

Occurrences: 6

Context: ...ageProcessor,     SamModel,     SamProcessor,     SamVisionConfig, )   def get_config(model_name):     if "slimsam-...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...    if checkpoint_path is None:             raise ValueError("You need to provide a checkpoint path for SlimSA...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...sam-50-uniform", "slimsam-77-uniform"]     parser.add_argument(         "--model_name",         default="sam_vit...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...thub.com/czg1225/SlimSAM/tree/master. """  import argparse import re  import numpy as np import requests imp...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 8

Context: ...ate_dict   def convert_sam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `convert_sam_checkpoint`

Occurrences: 2

Context: ...bedding"     ]      return model_state_dict   def convert_sam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder,...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...l,     SamProcessor,     SamVisionConfig, )   def get_config(model_name):     if "slimsam-50" in model_name:  ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `global_attn_indexes`

Occurrences: 4

Context: ...,             num_attention_heads=12,             global_attn_indexes=[2, 5, 8, 11],         )     elif "slimsam-77" in...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `hf_model`

Occurrences: 12

Context: ...SamProcessor(image_processor=image_processor)     hf_model = SamModel(config)     hf_model.eval()      devic...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...     vision_config = SamVisionConfig(             hidden_size=384,             mlp_dim=1536,             num_hi...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `https`

Occurrences: 3

Context: ...M checkpoints from the original repository.  URL: https://github.com/facebookresearch/segment-anything.  ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 1

Context: ...x": "shared_embedding.positional_embedding",     "image_encoder": "vision_encoder",     "neck.0": "neck.conv1",  ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...e)     state_dict = replace_keys(state_dict)      image_processor = SamImageProcessor()     processor = SamProcesso...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...ate_dict)     hf_model = hf_model.to(device)      img_url = "https://huggingface.co/ybelkada/segment-anythi...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `input_boxes`

Occurrences: 3

Context: ... scores[-1].item() == 0.9712603092193604          input_boxes = ((75, 275, 1725, 850),)          inputs = proce...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `input_labels`

Occurrences: 8

Context: ...ert("RGB")      input_points = [[[500, 375]]]     input_labels = [[1]]      inputs = processor(images=np.array(r...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `input_points`

Occurrences: 8

Context: ...et(img_url, stream=True).raw).convert("RGB")      input_points = [[[500, 375]]]     input_labels = [[1]]      in...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `iou_prediction_head`

Occurrences: 6

Context: ...  return config   KEYS_TO_MODIFY_MAPPING = {     "iou_prediction_head.layers.0": "iou_prediction_head.proj_in",     "io...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `iou_scores`

Occurrences: 5

Context: ...  output = hf_model(**inputs)     scores = output.iou_scores.squeeze()      if model_name == "sam_vit_b_01ec64...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...f_model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"      hf_model.load_state_dict(state_...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...for key, value in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `layer_nb`

Occurrences: 4

Context: ...put_hypernetworks_mlps_pattern, key):             layer_nb = int(re.match(output_hypernetworks_mlps_pattern,...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...d.proj": "patch_embed.projection",     ".norm": ".layer_norm",     "blocks": "layers", }   def replace_keys(st...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orch.cuda.is_available() else "cpu"      hf_model.load_state_dict(state_dict)     hf_model = hf_model.to(device)   ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...me)      state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     state_dict = replac...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `mask_decoder`

Occurrences: 6

Context: ...d.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1"...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `mask_downscaling`

Occurrences: 5

Context: ..._upscaling.3": "mask_decoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1":...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `mask_embed`

Occurrences: 5

Context: ...ecoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1": "mask_embed.lay...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `mlp_dim`

Occurrences: 2

Context: ...nConfig(             hidden_size=384,             mlp_dim=1536,             num_hidden_layers=12,          ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `model_name`

Occurrences: 17

Context: ...rocessor,     SamVisionConfig, )   def get_config(model_name):     if "slimsam-50" in model_name:         visi...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 5

Context: ...: "layers", }   def replace_keys(state_dict):     model_state_dict = {}     state_dict.pop("pixel_mean", None)     s...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ..., return_tensors="pt").to(device)      with torch.no_grad():         output = hf_model(**inputs)     scores...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...36,             num_hidden_layers=12,             num_attention_heads=12,             global_attn_indexes=[2, 5, 8, 11]...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...n_size=384,             mlp_dim=1536,             num_hidden_layers=12,             num_attention_heads=12,          ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ee/master. """  import argparse import re  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 1

Context: ...ne)      output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d+).*"      for key, value in stat...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `output_hypernetworks_mlps_pattern`

Occurrences: 3

Context: ... None)     state_dict.pop("pixel_std", None)      output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `output_upscaling`

Occurrences: 3

Context: ..."iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1",     "mask_decod...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e hub after converting",     )      args = parser.parse_args()      if "slimsam" in args.model_name:         c...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ck.conv2",     "neck.3": "neck.layer_norm2",     "patch_embed.proj": "patch_embed.projection",     ".norm": ".l...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `pe_layer`

Occurrences: 1

Context: ...nv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_emb...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `pixel_mean`

Occurrences: 1

Context: ...t):     model_state_dict = {}     state_dict.pop("pixel_mean", None)     state_dict.pop("pixel_std", None)    ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `pixel_std`

Occurrences: 1

Context: ..._dict.pop("pixel_mean", None)     state_dict.pop("pixel_std", None)      output_hypernetworks_mlps_pattern = ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `point_embed`

Occurrences: 1

Context: ....6": "mask_embed.conv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matr...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `point_embeddings`

Occurrences: 1

Context: ...   "mask_downscaling.6": "mask_embed.conv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encodin...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...onal_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "image_encoder": "vision_encoder",     "nec...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `positional_encoding_gaussian_matrix`

Occurrences: 1

Context: ... "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "i...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `proj_in`

Occurrences: 2

Context: ...u_prediction_head.layers.0": "iou_prediction_head.proj_in",     "iou_prediction_head.layers.1": "iou_predic...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...u_prediction_head.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_de...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `prompt_encoder`

Occurrences: 1

Context: ...sitional_embedding"] = model_state_dict[         "prompt_encoder.shared_embedding.positional_embedding"     ]     ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = get_config(model_name)      state_...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 4

Context: ...nvert_sam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = get_config(model_name...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...nal checkpoint",     )     parser.add_argument("--pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `raw_image`

Occurrences: 6

Context: ...segment-anything/resolve/main/assets/car.png"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `replace_keys`

Occurrences: 2

Context: ...": ".layer_norm",     "blocks": "layers", }   def replace_keys(state_dict):     model_state_dict = {}     state_...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...pytorch_dump_folder)      if push_to_hub:         repo_id = f"nielsr/{model_name}" if "slimsam" in model_na...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ort argparse import re  import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...   inputs = processor(images=np.array(raw_image), return_tensors="pt").to(device)      with torch.no_grad():      ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `sam_vit_b`

Occurrences: 1

Context: ...l_attn_indexes=[2, 5, 8, 11],         )     elif "sam_vit_b" in model_name:         vision_config = SamVision...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `sam_vit_h`

Occurrences: 1

Context: ...attn_indexes=[5, 11, 17, 23],         )     elif "sam_vit_h" in model_name:         vision_config = SamVision...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `sam_vit_l`

Occurrences: 1

Context: ...      vision_config = SamVisionConfig()     elif "sam_vit_l" in model_name:         vision_config = SamVision...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ytorch_dump_folder is not None:         processor.save_pretrained(pytorch_dump_folder)         hf_model.save_pretra...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `shared_embedding`

Occurrences: 2

Context: ... "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "image_encoder": "visi...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ...el_state_dict[key] = value      model_state_dict["shared_image_embedding.positional_embedding"] = model_state_dict[       ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...rm",     "blocks": "layers", }   def replace_keys(state_dict):     model_state_dict = {}     state_dict.pop("p...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...ort re  import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     SamConfig,     SamImageProcessor,   ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `upscale_layer_norm`

Occurrences: 1

Context: ... "mask_decoder.output_upscaling.1": "mask_decoder.upscale_layer_norm",     "mask_decoder.output_upscaling.3": "mask_de...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...name):     if "slimsam-50" in model_name:         vision_config = SamVisionConfig(             hidden_size=384,  ...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 1

Context: ...ding.positional_embedding",     "image_encoder": "vision_encoder",     "neck.0": "neck.conv1",     "neck.1": "neck...

[View in documentation](convert_sam_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     state_dict = replace_keys(state_dict)  ...

[View in documentation](convert_sam_to_hf.py_docs.md)

