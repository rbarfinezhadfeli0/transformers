# Keywords: convert_samhq_to_hf.py

**File**: `src/transformers/models/sam_hq/convert_samhq_to_hf.py`
**Keywords extracted**: 87

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = ["sam_hq_vit_b", "sam_hq_vit_h", ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import SamHQConfig, SamHQModel...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `KEYS_TO_MODIFY_MAPPING`

Occurrences: 3

Context: ...g=mask_decoder_config,     )      return config   KEYS_TO_MODIFY_MAPPING = {     "iou_prediction_head.layers.0": "iou_pred...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `SamHQConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import SamHQConfig, SamHQModel, SamHQProcessor, SamHQVisionConfig, S...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `SamImageProcessor`

Occurrences: 2

Context: ...g, SamHQModel, SamHQProcessor, SamHQVisionConfig, SamImageProcessor   def get_config(model_name):     if "sam_hq_vit_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...it_b", "sam_hq_vit_h", "sam_hq_vit_l"]     parser.add_argument(         "--model_name",         choices=choices,...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...URL: https://github.com/SysCV/sam-hq  """  import argparse  import numpy as np import requests import torch ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 8

Context: ..._dict   def convert_sam_hq_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, hub_path):    ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `compress_vit_feat`

Occurrences: 3

Context: ...oken": "mask_decoder.hq_token",     "mask_decoder.compress_vit_feat.0": "mask_decoder.compress_vit_conv1",     "mask_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `compress_vit_norm`

Occurrences: 1

Context: ..."mask_decoder.compress_vit_feat.1": "mask_decoder.compress_vit_norm",     "mask_decoder.compress_vit_feat.3": "mask_d...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `convert_sam_hq_checkpoint`

Occurrences: 2

Context: ...ias"         ]      return model_state_dict   def convert_sam_hq_checkpoint(model_name, checkpoint_path, pytorch_dump_folder,...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `embedding_encoder`

Occurrences: 3

Context: ...sk_decoder.compress_vit_conv2",     "mask_decoder.embedding_encoder.0": "mask_decoder.encoder_conv1",     "mask_decod...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `embedding_maskfeature`

Occurrences: 3

Context: ...: "mask_decoder.encoder_conv2",     "mask_decoder.embedding_maskfeature.0": "mask_decoder.mask_conv1",     "mask_decoder....

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ..."mask_decoder.embedding_encoder.1": "mask_decoder.encoder_norm",     "mask_decoder.embedding_encoder.3": "mask_d...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...essor, SamHQVisionConfig, SamImageProcessor   def get_config(model_name):     if "sam_hq_vit_b" in model_name:...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `global_attn_indexes`

Occurrences: 2

Context: ...,             num_attention_heads=16,             global_attn_indexes=[5, 11, 17, 23],         )         vit_dim = 1024...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import S...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hf_mlp`

Occurrences: 1

Context: ....3": "mask_decoder.mask_conv2",     "mask_decoder.hf_mlp": "mask_decoder.hq_mask_mlp",     # Add patterns ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hf_model`

Occurrences: 12

Context: ...mHQProcessor(image_processor=image_processor)     hf_model = SamHQModel(config)     hf_model.eval()      dev...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hf_token`

Occurrences: 1

Context: ...rs",     # HQ-specific mappings     "mask_decoder.hf_token": "mask_decoder.hq_token",     "mask_decoder.comp...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...   vision_config = SamHQVisionConfig(             hidden_size=1024,             num_hidden_layers=24,          ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hq_mask_mlp`

Occurrences: 8

Context: ..._conv2",     "mask_decoder.hf_mlp": "mask_decoder.hq_mask_mlp",     # Add patterns for the output_hypernetworks...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hq_token`

Occurrences: 1

Context: ...ppings     "mask_decoder.hf_token": "mask_decoder.hq_token",     "mask_decoder.compress_vit_feat.0": "mask_d...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `hub_path`

Occurrences: 4

Context: ...heckpoint_path, pytorch_dump_folder, push_to_hub, hub_path):     config = get_config(model_name)      state_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 1

Context: ...x": "shared_embedding.positional_embedding",     "image_encoder": "vision_encoder",     "neck.0": "neck.conv1",  ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...e)     state_dict = replace_keys(state_dict)      image_processor = SamImageProcessor()     processor = SamHQProces...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...ce)      # Test the model with a sample image     img_url = "https://huggingface.co/ybelkada/segment-anythi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `input_boxes`

Occurrences: 3

Context: ...o_grad():             hf_model(**inputs)          input_boxes = [[[75.0, 275.0, 1725.0, 850.0]]]          input...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `input_labels`

Occurrences: 8

Context: ...ert("RGB")      input_points = [[[500, 375]]]     input_labels = [[1]]      # Basic test without prompts     inp...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `input_points`

Occurrences: 8

Context: ...et(img_url, stream=True).raw).convert("RGB")      input_points = [[[500, 375]]]     input_labels = [[1]]      # ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `iou_prediction_head`

Occurrences: 12

Context: ...  return config   KEYS_TO_MODIFY_MAPPING = {     "iou_prediction_head.layers.0": "iou_prediction_head.proj_in",     "io...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...f_model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"      hf_model.load_state_dict(state_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ... mappings from KEYS_TO_MODIFY_MAPPING         for key_to_modify, replacement in KEYS_TO_MODIFY_MAPPING.items():  ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...d.proj": "patch_embed.projection",     ".norm": ".layer_norm",     "blocks": "layers",     # HQ-specific mappi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orch.cuda.is_available() else "cpu"      hf_model.load_state_dict(state_dict)      hf_model = hf_model.to(device)  ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...me)      state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     state_dict = replac...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `mask_decoder`

Occurrences: 34

Context: ...d.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1"...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `mask_decoder_config`

Occurrences: 3

Context: ... mask decoder config with appropriate vit_dim     mask_decoder_config = {"vit_dim": vit_dim}      config = SamHQConfig(...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `mask_downscaling`

Occurrences: 5

Context: ..._upscaling.3": "mask_decoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1":...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `mask_embed`

Occurrences: 5

Context: ...ecoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1": "mask_embed.lay...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `mask_norm`

Occurrences: 1

Context: ...k_decoder.embedding_maskfeature.1": "mask_decoder.mask_norm",     "mask_decoder.embedding_maskfeature.3": "ma...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `model_name`

Occurrences: 12

Context: ...QVisionConfig, SamImageProcessor   def get_config(model_name):     if "sam_hq_vit_b" in model_name:         vi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 12

Context: ....proj_out", }   def replace_keys(state_dict):     model_state_dict = {}     state_dict.pop("pixel_mean", None)     s...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ...    for key, value in state_dict.items():         new_key = key          # Apply static mappings from KEYS_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ..., return_tensors="pt").to(device)      with torch.no_grad():         hf_model(**inputs)      if model_name ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...24,             num_hidden_layers=24,             num_attention_heads=16,             global_attn_indexes=[5, 11, 17, 2...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...Config(             hidden_size=1024,             num_hidden_layers=24,             num_attention_heads=16,          ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ub.com/SysCV/sam-hq  """  import argparse  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 25

Context: ..._decoder.hq_mask_mlp",     # Add patterns for the output_hypernetworks_mlps and hq_mask_mlp     "output_hypernetworks_mlps.0....

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `output_upscaling`

Occurrences: 3

Context: ..."iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1",     "mask_decod...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...model will be uploaded",     )      args = parser.parse_args()      checkpoint_path = args.checkpoint_path    ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ck.conv2",     "neck.3": "neck.layer_norm2",     "patch_embed.proj": "patch_embed.projection",     ".norm": ".l...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `pe_layer`

Occurrences: 1

Context: ...nv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_emb...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `pixel_mean`

Occurrences: 1

Context: ...t):     model_state_dict = {}     state_dict.pop("pixel_mean", None)     state_dict.pop("pixel_std", None)    ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `pixel_std`

Occurrences: 1

Context: ..._dict.pop("pixel_mean", None)     state_dict.pop("pixel_std", None)      # Process each key in the state dict...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `point_embed`

Occurrences: 1

Context: ....6": "mask_embed.conv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matr...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `point_embeddings`

Occurrences: 1

Context: ...   "mask_downscaling.6": "mask_embed.conv3",     "point_embeddings": "point_embed",     "pe_layer.positional_encodin...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ...onal_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "image_encoder": "vision_encoder",     "nec...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `positional_encoding_gaussian_matrix`

Occurrences: 1

Context: ... "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "i...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `proj_in`

Occurrences: 9

Context: ...u_prediction_head.layers.0": "iou_prediction_head.proj_in",     "iou_prediction_head.layers.1": "iou_predic...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `proj_out`

Occurrences: 6

Context: ...u_prediction_head.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_de...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `prompt_encoder`

Occurrences: 2

Context: ...shared embedding for positional embedding     if "prompt_encoder.shared_embedding.positional_embedding" in model_s...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, hub_path):     config = get_config(model_name)  ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 4

Context: ...rt_sam_hq_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, hub_path):     config = get_config(...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...file)",     )     parser.add_argument(         "--pytorch_dump_folder_path",         type=str,         default=None,        ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `raw_image`

Occurrences: 6

Context: ...segment-anything/resolve/main/assets/car.png"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `replace_keys`

Occurrences: 2

Context: ...sk_mlp.layers.2": "hq_mask_mlp.proj_out", }   def replace_keys(state_dict):     model_state_dict = {}     state_...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...pytorch_dump_folder)      if push_to_hub:         repo_id = f"{hub_path}/{model_name}"         processor.pu...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...  """  import argparse  import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...   inputs = processor(images=np.array(raw_image), return_tensors="pt").to(device)      with torch.no_grad():      ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `sam_hq_vit_b`

Occurrences: 3

Context: ...geProcessor   def get_config(model_name):     if "sam_hq_vit_b" in model_name:         vision_config = SamHQVisi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `sam_hq_vit_h`

Occurrences: 3

Context: ...vit_dim = 1024  # Large model dimension     elif "sam_hq_vit_h" in model_name:         vision_config = SamHQVisi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `sam_hq_vit_l`

Occurrences: 2

Context: ...  vit_dim = 768  # Base model dimension     elif "sam_hq_vit_l" in model_name:         vision_config = SamHQVisi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ytorch_dump_folder is not None:         processor.save_pretrained(pytorch_dump_folder)         hf_model.save_pretra...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `shared_embedding`

Occurrences: 3

Context: ... "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "image_encoder": "visi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ...g" in model_state_dict:         model_state_dict["shared_image_embedding.positional_embedding"] = model_state_dict[       ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ....2": "hq_mask_mlp.proj_out", }   def replace_keys(state_dict):     model_state_dict = {}     state_dict.pop("p...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the converted mod...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...gparse  import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import SamHQConfig, SamHQModel, SamHQProcessor, S...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `upscale_layer_norm`

Occurrences: 1

Context: ... "mask_decoder.output_upscaling.1": "mask_decoder.upscale_layer_norm",     "mask_decoder.output_upscaling.3": "mask_de...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...me):     if "sam_hq_vit_b" in model_name:         vision_config = SamHQVisionConfig()         vit_dim = 768  # Ba...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 1

Context: ...ding.positional_embedding",     "image_encoder": "vision_encoder",     "neck.0": "neck.conv1",     "neck.1": "neck...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `vit_dim`

Occurrences: 6

Context: ...      vision_config = SamHQVisionConfig()         vit_dim = 768  # Base model dimension     elif "sam_hq_vi...

[View in documentation](convert_samhq_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     state_dict = replace_keys(state_dict)  ...

[View in documentation](convert_samhq_to_hf.py_docs.md)

