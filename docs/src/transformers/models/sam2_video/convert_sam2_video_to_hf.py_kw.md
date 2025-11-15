# Keywords: convert_sam2_video_to_hf.py

**File**: `src/transformers/models/sam2_video/convert_sam2_video_to_hf.py`
**Keywords extracted**: 120

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = [         "sam2.1_hiera_tiny",   ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     Sam2HieraDetConfi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...", default="", type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...1787]).cuda(), atol=1e-2)     else:         raise ValueError(f"Model {model_name} not supported")      if pyto...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...us",         "sam2_hiera_large",     ]     parser.add_argument(         "--model_name",         default="sam2.1_...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../facebookresearch/segment-anything-2. """  import argparse import re  import numpy as np import requests imp...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `backbone_channel_list`

Occurrences: 2

Context: ...    backbone_config=hiera_det_config,             backbone_channel_list=[896, 448, 224, 112],         )     elif "hiera_l...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...Config()         vision_config = Sam2VisionConfig(backbone_config=hiera_det_config)     elif "hiera_small" in model...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `blocks_per_stage`

Occurrences: 3

Context: ...me:         hiera_det_config = Sam2HieraDetConfig(blocks_per_stage=[1, 2, 11, 2], global_attention_blocks=[7, 10, 13...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 7

Context: ...te_dict   def convert_sam2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `convert_sam2_checkpoint`

Occurrences: 2

Context: ...   dim=0,     )     return model_state_dict   def convert_sam2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder,...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `depthwise_conv`

Occurrences: 1

Context: ...ownscaling.6": "mask_embed.conv3",     "dwconv": "depthwise_conv",     "pwconv": "pointwise_conv",     "fuser": "m...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `embed_dim_per_stage`

Occurrences: 2

Context: ...tConfig(             hidden_size=112,             embed_dim_per_stage=[112, 224, 448, 896],             num_attention_h...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 4

Context: ...l_pos_encoding_for_object_pointers = True         enable_occlusion_spatial_embedding = True     else:         enable_temporal_pos_enco...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 4

Context: ...rConfig()      if "sam2.1" in model_name:         enable_temporal_pos_encoding_for_object_pointers = True         enable_occlusion_spatial_embedding...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...eck.3": "neck.layer_norm2",     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "patch_embed.projection...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `final_conv`

Occurrences: 1

Context: ...        key = key.replace(f"encoder.{layer_nb}", "final_conv")             elif layer_nb % 3 == 0:            ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...ideoVideoProcessor,     Sam2VisionConfig, )   def get_config(model_name):     if "hiera_tiny" in model_name:  ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `global_attention_blocks`

Occurrences: 3

Context: ...am2HieraDetConfig(blocks_per_stage=[1, 2, 11, 2], global_attention_blocks=[7, 10, 13])         vision_config = Sam2VisionCo...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hf_model`

Occurrences: 8

Context: ...e_processor, video_processor=video_processor)     hf_model = Sam2VideoModel(config)     hf_model.eval()     ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hf_model_name`

Occurrences: 2

Context: ...ting",     )      args = parser.parse_args()      hf_model_name = args.model_name.replace("_", "-")     checkpoin...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...iera_det_config = Sam2HieraDetConfig(             hidden_size=112,             embed_dim_per_stage=[112, 224, 4...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hiera_base_plus`

Occurrences: 1

Context: ...onfig(backbone_config=hiera_det_config)     elif "hiera_base_plus" in model_name:         hiera_det_config = Sam2Hi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hiera_det_config`

Occurrences: 8

Context: ...name):     if "hiera_tiny" in model_name:         hiera_det_config = Sam2HieraDetConfig()         vision_config = Sa...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hiera_large`

Occurrences: 1

Context: ...el_list=[896, 448, 224, 112],         )     elif "hiera_large" in model_name:         hiera_det_config = Sam2Hi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hiera_small`

Occurrences: 1

Context: ...onfig(backbone_config=hiera_det_config)     elif "hiera_small" in model_name:         hiera_det_config = Sam2Hi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `hiera_tiny`

Occurrences: 1

Context: ...onConfig, )   def get_config(model_name):     if "hiera_tiny" in model_name:         hiera_det_config = Sam2Hi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 2

Context: ..._positional_encoding",     "gamma": "scale",     "image_encoder.neck": "vision_encoder.neck",     "image_encoder"...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...tate_dict = replace_keys(state_dict, config)      image_processor = Sam2ImageProcessorFast()     video_processor = ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...  print("Unexpected keys:", unexpected_keys)      img_url = "https://huggingface.co/ybelkada/segment-anythi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `input_labels`

Occurrences: 3

Context: ...("RGB")      input_points = [[[[1000, 600]]]]     input_labels = [[[1]]]      inputs = processor(         images...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `input_points`

Occurrences: 3

Context: ...et(img_url, stream=True).raw).convert("RGB")      input_points = [[[[1000, 600]]]]     input_labels = [[[1]]]   ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `iou_prediction_head`

Occurrences: 6

Context: ...  return config   KEYS_TO_MODIFY_MAPPING = {     "iou_prediction_head.layers.0": "iou_prediction_head.proj_in",     "io...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `iou_scores`

Occurrences: 1

Context: ...ingle_frame_forward(**inputs)     scores = output.iou_scores.squeeze()      if model_name == "sam2.1_hiera_tin...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...f_model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"      missing_keys, unexpected_keys =...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...for key, value in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `layer_nb`

Occurrences: 27

Context: ...ut_vision_encoder_mlps_pattern, key):             layer_nb = int(re.match(output_vision_encoder_mlps_pattern...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...,     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",     "trunk.": "",     "out_proj": "o_proj", }  ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...pu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=True)     hf_model = hf_model....

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...me)      state_dict = torch.load(checkpoint_path, map_location="cpu")["model"]     state_dict = replace_keys(sta...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `mask_decoder`

Occurrences: 13

Context: ...d.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1"...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `mask_decoder_config`

Occurrences: 3

Context: ...coder_config = Sam2VideoPromptEncoderConfig()     mask_decoder_config = Sam2VideoMaskDecoderConfig()      if "sam2.1" i...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `mask_downsampler`

Occurrences: 1

Context: ...coder_mask_downsampler_pattern = r"memory_encoder.mask_downsampler.encoder.(\d+).*"      for key, value in state_dic...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `mask_downscaling`

Occurrences: 5

Context: ..._upscaling.3": "mask_decoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1":...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `mask_embed`

Occurrences: 5

Context: ...ecoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1": "mask_embed.lay...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `maskmem_tpos_enc`

Occurrences: 1

Context: ...er",     "sam_mask_decoder": "mask_decoder",     "maskmem_tpos_enc": "memory_temporal_positional_encoding",     "gam...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `memory_encoder`

Occurrences: 4

Context: ...     output_memory_encoder_projection_pattern = r"memory_encoder.o_proj.*"     output_object_pointer_proj_pattern ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `memory_fuser`

Occurrences: 1

Context: ...v",     "pwconv": "pointwise_conv",     "fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `memory_temporal_positional_encoding`

Occurrences: 1

Context: ...ecoder": "mask_decoder",     "maskmem_tpos_enc": "memory_temporal_positional_encoding",     "gamma": "scale",     "image_encoder.neck":...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...uda" if torch.cuda.is_available() else "cpu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `model_name`

Occurrences: 21

Context: ...ocessor,     Sam2VisionConfig, )   def get_config(model_name):     if "hiera_tiny" in model_name:         hier...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 7

Context: ...j", }   def replace_keys(state_dict, config):     model_state_dict = {}     output_hypernetworks_mlps_pattern = r".*...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn_tensors="pt"     ).to(device)      with torch.no_grad():         output = hf_model._single_frame_forwar...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_mem_embed`

Occurrences: 1

Context: ...patch_embed.proj": "patch_embed.projection",     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "n...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_mem_pos_enc`

Occurrences: 1

Context: ...,     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_encoding",     "obj_ptr":...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_memory_embedding`

Occurrences: 1

Context: ...": "patch_embed.projection",     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_enc...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 1

Context: ...d": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": "...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `no_obj_embed_spatial`

Occurrences: 1

Context: ...poral_positional_encoding_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_embedding_parameter",     "s...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `num_attention_heads_per_stage`

Occurrences: 2

Context: ...d_dim_per_stage=[112, 224, 448, 896],             num_attention_heads_per_stage=[2, 4, 8, 16],             blocks_per_stage=[2, 3...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nything-2. """  import argparse import re  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...".layer_norm",     "trunk.": "",     "out_proj": "o_proj", }   def replace_keys(state_dict, config):     m...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `obj_ptr`

Occurrences: 1

Context: ...m_pos_enc": "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",  ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `obj_ptr_tpos_proj`

Occurrences: 1

Context: ...x": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_encoding_projection_layer"...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `object_pointer`

Occurrences: 1

Context: ... "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",     "trunk.": "",  ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `object_pointer_proj`

Occurrences: 1

Context: ...roj.*"     output_object_pointer_proj_pattern = r"object_pointer_proj.layers.(\d+).*"     output_memory_encoder_mask_do...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 1

Context: ...g_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",    ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...   ".norm": ".layer_norm",     "trunk.": "",     "out_proj": "o_proj", }   def replace_keys(state_dict, conf...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 1

Context: ...= {}     output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d+).*"     output_mask_decoder_mlp...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_hypernetworks_mlps_pattern`

Occurrences: 3

Context: ...tate_dict, config):     model_state_dict = {}     output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_mask_decoder_mlps_pattern`

Occurrences: 3

Context: ...tput_hypernetworks_mlps.(\d+).layers.(\d+).*"     output_mask_decoder_mlps_pattern = r"mask_decoder.transformer.layers.(\d+).mlp.lay...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_mask_decoder_score_head_pattern`

Occurrences: 3

Context: ....transformer.layers.(\d+).mlp.layers.(\d+).*"     output_mask_decoder_score_head_pattern = r"mask_decoder.pred_obj_score_head.layers.(\d+)...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_memory_encoder_mask_downsampler_pattern`

Occurrences: 3

Context: ...ttern = r"object_pointer_proj.layers.(\d+).*"     output_memory_encoder_mask_downsampler_pattern = r"memory_encoder.mask_downsampler.encoder.(\d+)...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_memory_encoder_projection_pattern`

Occurrences: 2

Context: ...ern = r"vision_encoder.neck.convs.(\d+).conv"     output_memory_encoder_projection_pattern = r"memory_encoder.o_proj.*"     output_object_po...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_object_pointer_proj_pattern`

Occurrences: 3

Context: ...ojection_pattern = r"memory_encoder.o_proj.*"     output_object_pointer_proj_pattern = r"object_pointer_proj.layers.(\d+).*"     outpu...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_upscaling`

Occurrences: 3

Context: ..."iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1",     "mask_decod...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_vision_encoder_mlps_pattern`

Occurrences: 3

Context: ...k_decoder.pred_obj_score_head.layers.(\d+).*"     output_vision_encoder_mlps_pattern = r"vision_encoder.backbone.blocks.(\d+).mlp.laye...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `output_vision_encoder_neck_pattern`

Occurrences: 2

Context: ...der.backbone.blocks.(\d+).mlp.layers.(\d+).*"     output_vision_encoder_neck_pattern = r"vision_encoder.neck.convs.(\d+).conv"     out...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e hub after converting",     )      args = parser.parse_args()      hf_model_name = args.model_name.replace("_...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...,     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "patch_embed.projection",     "no_mem_embe...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pe_layer`

Occurrences: 1

Context: ...ser",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_emb...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pix_feat_proj`

Occurrences: 1

Context: ...ck.conv2",     "neck.3": "neck.layer_norm2",     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `point_embed`

Occurrences: 3

Context: ..."fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matr...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `point_embeddings`

Occurrences: 1

Context: ...ointwise_conv",     "fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_layer.positional_encodin...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pointwise_conv`

Occurrences: 1

Context: ...",     "dwconv": "depthwise_conv",     "pwconv": "pointwise_conv",     "fuser": "memory_fuser",     "point_embeddi...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...onal_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_e...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `positional_encoding_gaussian_matrix`

Occurrences: 1

Context: ... "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "o...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pred_obj_score_head`

Occurrences: 3

Context: ..._mask_decoder_score_head_pattern = r"mask_decoder.pred_obj_score_head.layers.(\d+).*"     output_vision_encoder_mlps_pa...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `proj_in`

Occurrences: 7

Context: ...u_prediction_head.layers.0": "iou_prediction_head.proj_in",     "iou_prediction_head.layers.1": "iou_predic...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `proj_out`

Occurrences: 8

Context: ...u_prediction_head.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_de...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `prompt_encoder`

Occurrences: 4

Context: ..._embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask_decoder",     "ma...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `prompt_encoder_config`

Occurrences: 3

Context: ...channel_list=[1152, 576, 288, 144],         )     prompt_encoder_config = Sam2VideoPromptEncoderConfig()     mask_decoder...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = get_config(model_name)      state_...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 5

Context: ...vert_sam2_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub):     config = get_config(model_name...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...nal checkpoint",     )     parser.add_argument("--pytorch_dump_folder_path", default="", type=str, help="Path to the output ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...segment-anything/resolve/main/assets/car.png"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `replace_keys`

Occurrences: 2

Context: ...  "trunk.": "",     "out_proj": "o_proj", }   def replace_keys(state_dict, config):     model_state_dict = {}   ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...pytorch_dump_folder)      if push_to_hub:         repo_id = f"yonigozlan/{pytorch_dump_folder.split('/')[-1...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ort argparse import re  import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t_points=input_points, input_labels=input_labels, return_tensors="pt"     ).to(device)      with torch.no_grad(): ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `sam_mask_decoder`

Occurrences: 1

Context: ...     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask_decoder",     "maskmem_tpos_enc": "memory...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `sam_prompt_encoder`

Occurrences: 1

Context: ...l": "occlusion_spatial_embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ytorch_dump_folder is not None:         processor.save_pretrained(pytorch_dump_folder)         hf_model.save_pretra...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `shared_embedding`

Occurrences: 2

Context: ... "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ...el_state_dict[key] = value      model_state_dict["shared_image_embedding.positional_embedding"] = model_state_dict[       ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...",     "out_proj": "o_proj", }   def replace_keys(state_dict, config):     model_state_dict = {}     output_hy...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 1

Context: ....positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_encoding_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `torch`

Occurrences: 21

Context: ...ort re  import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     Sam2HieraDetConfig,     Sam2ImagePro...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...cuda.is_available() else "cpu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=Tru...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `upscale_layer_norm`

Occurrences: 1

Context: ... "mask_decoder.output_upscaling.1": "mask_decoder.upscale_layer_norm",     "mask_decoder.output_upscaling.3": "mask_de...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ...   image_processor = Sam2ImageProcessorFast()     video_processor = Sam2VideoVideoProcessor()     processor = Sam2V...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...  hiera_det_config = Sam2HieraDetConfig()         vision_config = Sam2VisionConfig(backbone_config=hiera_det_conf...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 8

Context: ...     "gamma": "scale",     "image_encoder.neck": "vision_encoder.neck",     "image_encoder": "vision_encoder.backb...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `window_positional_embedding_background_size`

Occurrences: 2

Context: ...global_attention_blocks=[12, 16, 20],             window_positional_embedding_background_size=(14, 14),         )         vision_config = Sam2V...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

### `window_size_per_stage`

Occurrences: 1

Context: ...nal_embedding_background_size=(7, 7),             window_size_per_stage=[8, 4, 16, 8],         )         vision_config = ...

[View in documentation](convert_sam2_video_to_hf.py_docs.md)

