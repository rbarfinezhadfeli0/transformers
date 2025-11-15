# Keywords: convert_edgetam_video_to_hf.py

**File**: `src/transformers/models/edgetam_video/convert_edgetam_video_to_hf.py`
**Keywords extracted**: 143

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = ["EdgeTAM"]     parser.add_argume...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `EdgeTamVideoConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     EdgeTamVideoConfig,     EdgeTamVideoMaskDecoderConfig,     EdgeTamVi...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `EdgeTamVideoMaskDecoderConfig`

Occurrences: 2

Context: ...transformers import (     EdgeTamVideoConfig,     EdgeTamVideoMaskDecoderConfig,     EdgeTamVideoModel,     EdgeTamVideoPromptEnc...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `EdgeTamVideoModel`

Occurrences: 2

Context: ...deoConfig,     EdgeTamVideoMaskDecoderConfig,     EdgeTamVideoModel,     EdgeTamVideoPromptEncoderConfig,     EdgeTam...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `EdgeTamVideoPromptEncoderConfig`

Occurrences: 2

Context: ...ideoMaskDecoderConfig,     EdgeTamVideoModel,     EdgeTamVideoPromptEncoderConfig,     EdgeTamVisionConfig,     Sam2ImageProcessorF...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 2

Context: ...eoModel,     EdgeTamVideoPromptEncoderConfig,     EdgeTamVisionConfig,     Sam2ImageProcessorFast,     Sam2VideoProcess...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     EdgeTamVideoConfi...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...", default="", type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `TimmWrapperConfig`

Occurrences: 2

Context: ...2VideoProcessor,     Sam2VideoVideoProcessor,     TimmWrapperConfig, )   def get_config(model_name):     backbone_con...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     choices = ["EdgeTAM"]     parser.add_argument(         "--model_name",         default="EdgeTAM...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../facebookresearch/segment-anything-2. """  import argparse import re  import numpy as np import requests imp...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ...rapperConfig, )   def get_config(model_name):     backbone_config = TimmWrapperConfig.from_pretrained(         "tim...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 7

Context: ...dict   def convert_edgetam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, run_sanity_che...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `convert_edgetam_checkpoint`

Occurrences: 2

Context: ...  dim=0,     )      return model_state_dict   def convert_edgetam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder,...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 4

Context: ...s.(\d+).attn.to_q": r"spatial_perceiver.layers.\1.cross_attention.q_proj",         r"spatial_perceiver.layers.(\d+)...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `depthwise_conv`

Occurrences: 1

Context: ...ownscaling.6": "mask_embed.conv3",     "dwconv": "depthwise_conv",     "pwconv": "pointwise_conv",     "fuser": "m...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...orm",     "ff.1": "mlp.up_proj",     "ff.3": "mlp.down_proj", }   def replace_keys(state_dict):     model_sta...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 3

Context: ...oral_pos_encoding_for_object_pointers = False     enable_occlusion_spatial_embedding = False      config = EdgeTamVideoConfig(        ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 3

Context: ...oder_config = EdgeTamVideoMaskDecoderConfig()     enable_temporal_pos_encoding_for_object_pointers = False     enable_occlusion_spatial_embedding = ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `feature_projection`

Occurrences: 1

Context: ...eck.3": "neck.layer_norm2",     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "patch_embed.projection...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...1.dist_in1k",         model_args={"in_chans": 3, "features_only": True, "out_indices": (0, 1, 2, 3)},     )     v...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `final_conv`

Occurrences: 1

Context: ...        key = key.replace(f"encoder.{layer_nb}", "final_conv")             elif layer_nb % 3 == 0:            ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...el_name):     backbone_config = TimmWrapperConfig.from_pretrained(         "timm/repvit_m1.dist_in1k",         mode...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...deoVideoProcessor,     TimmWrapperConfig, )   def get_config(model_name):     backbone_config = TimmWrapperCon...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `hf_model`

Occurrences: 8

Context: ...e_processor, video_processor=video_processor)     hf_model = EdgeTamVideoModel(config)     hf_model.eval()  ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `hf_model_name`

Occurrences: 2

Context: ...ting",     )      args = parser.parse_args()      hf_model_name = args.model_name.replace("_", "-")     checkpoin...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 2

Context: ..._positional_encoding",     "gamma": "scale",     "image_encoder.neck": "vision_encoder.neck",     "image_encoder"...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ..."]     state_dict = replace_keys(state_dict)      image_processor = Sam2ImageProcessorFast()     video_processor = ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...nexpected_keys)      if run_sanity_check:         img_url = "https://huggingface.co/ybelkada/segment-anythi...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `in_chans`

Occurrences: 1

Context: ... "timm/repvit_m1.dist_in1k",         model_args={"in_chans": 3, "features_only": True, "out_indices": (0, 1,...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `input_labels`

Occurrences: 3

Context: ...         input_points = [[[[1000, 600]]]]         input_labels = [[[1]]]          inputs = processor(           ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `input_points`

Occurrences: 3

Context: ...mg_url, stream=True).raw).convert("RGB")          input_points = [[[[1000, 600]]]]         input_labels = [[[1]]...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `iou_prediction_head`

Occurrences: 6

Context: ...  return config   KEYS_TO_MODIFY_MAPPING = {     "iou_prediction_head.layers.0": "iou_prediction_head.proj_in",     "io...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `iou_scores`

Occurrences: 1

Context: ...e_frame_forward(**inputs)         scores = output.iou_scores.squeeze()          assert torch.allclose(scores, ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...f_model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"      missing_keys, unexpected_keys =...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `k_key`

Occurrences: 2

Context: ...  # Create the k_proj and v_proj keys             k_key = key.replace("kv_proj_combined", "k_proj")      ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...h.chunk(value, 2, dim=0)             # Create the k_proj and v_proj keys             k_key = key.replace("...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `k_weight`

Occurrences: 2

Context: ... along dimension 0 (output dimension)             k_weight, v_weight = torch.chunk(value, 2, dim=0)         ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...for key, value in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `kv_proj_combined`

Occurrences: 5

Context: ...v": r"spatial_perceiver.layers.\1.cross_attention.kv_proj_combined",         r"spatial_perceiver.layers.(\d+).attn.t...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_nb`

Occurrences: 27

Context: ...ut_vision_encoder_mlps_pattern, key):             layer_nb = int(re.match(output_vision_encoder_mlps_pattern...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...,     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",     "trunk.": "",     "out_proj": "o_proj",    ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_norm_input`

Occurrences: 1

Context: ...attn.layer_norm_x": r"spatial_perceiver.layers.\1.layer_norm_input",         r"spatial_perceiver.layers.(\d+).attn.l...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_norm_latents`

Occurrences: 2

Context: ...t",         r"spatial_perceiver.layers.(\d+).attn.layer_norm_latents": r"spatial_perceiver.layers.\1.layer_norm_latent...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_norm_self`

Occurrences: 1

Context: ...f_attn.layer_norm": r"spatial_perceiver.layers.\1.layer_norm_self",         r"spatial_perceiver.layers.(\d+).attn.t...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `layer_norm_x`

Occurrences: 1

Context: ...d",         r"spatial_perceiver.layers.(\d+).attn.layer_norm_x": r"spatial_perceiver.layers.\1.layer_norm_input"...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...pu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=True)     hf_model = hf_model....

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...me)      state_dict = torch.load(checkpoint_path, map_location="cpu")["model"]     state_dict = replace_keys(sta...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `mask_decoder`

Occurrences: 13

Context: ...d.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1"...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `mask_decoder_config`

Occurrences: 3

Context: ...er_config = EdgeTamVideoPromptEncoderConfig()     mask_decoder_config = EdgeTamVideoMaskDecoderConfig()     enable_temp...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `mask_downsampler`

Occurrences: 1

Context: ...coder_mask_downsampler_pattern = r"memory_encoder.mask_downsampler.encoder.(\d+).*"     perceiver_resampler_patterns...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `mask_downscaling`

Occurrences: 5

Context: ..._upscaling.3": "mask_decoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1":...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `mask_embed`

Occurrences: 5

Context: ...ecoder.upscale_conv2",     "mask_downscaling.0": "mask_embed.conv1",     "mask_downscaling.1": "mask_embed.lay...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `maskmem_tpos_enc`

Occurrences: 1

Context: ...er",     "sam_mask_decoder": "mask_decoder",     "maskmem_tpos_enc": "memory_temporal_positional_encoding",     "gam...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `memory_attention`

Occurrences: 1

Context: ...ncoder.o_proj.*"     memory_attention_pattern = r"memory_attention.*"     output_object_pointer_proj_pattern = r"obj...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `memory_attention_pattern`

Occurrences: 2

Context: ...ojection_pattern = r"memory_encoder.o_proj.*"     memory_attention_pattern = r"memory_attention.*"     output_object_pointer...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `memory_encoder`

Occurrences: 4

Context: ...     output_memory_encoder_projection_pattern = r"memory_encoder.o_proj.*"     memory_attention_pattern = r"memory...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `memory_fuser`

Occurrences: 1

Context: ...v",     "pwconv": "pointwise_conv",     "fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `memory_temporal_positional_encoding`

Occurrences: 1

Context: ...ecoder": "mask_decoder",     "maskmem_tpos_enc": "memory_temporal_positional_encoding",     "gamma": "scale",     "image_encoder.neck":...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...uda" if torch.cuda.is_available() else "cpu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...ined(         "timm/repvit_m1.dist_in1k",         model_args={"in_chans": 3, "features_only": True, "out_indic...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `model_name`

Occurrences: 7

Context: ...cessor,     TimmWrapperConfig, )   def get_config(model_name):     backbone_config = TimmWrapperConfig.from_pr...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 9

Context: ...down_proj", }   def replace_keys(state_dict):     model_state_dict = {}     output_hypernetworks_mlps_pattern = r".*...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ors="pt"         ).to(device)          with torch.no_grad():             output = hf_model._single_frame_fo...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_mem_embed`

Occurrences: 1

Context: ...patch_embed.proj": "patch_embed.projection",     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "n...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_mem_pos_enc`

Occurrences: 1

Context: ...,     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_encoding",     "obj_ptr":...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_memory_embedding`

Occurrences: 1

Context: ...": "patch_embed.projection",     "no_mem_embed": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_enc...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 1

Context: ...d": "no_memory_embedding",     "no_mem_pos_enc": "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": "...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `no_obj_embed_spatial`

Occurrences: 1

Context: ...poral_positional_encoding_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_embedding_parameter",     "s...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nything-2. """  import argparse import re  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `o_proj`

Occurrences: 6

Context: ...".layer_norm",     "trunk.": "",     "out_proj": "o_proj",     "body.": "timm_model.",     "ff.0": "mlp.la...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `obj_ptr`

Occurrences: 1

Context: ...m_pos_enc": "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",  ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `obj_ptr_tpos_proj`

Occurrences: 1

Context: ...x": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_encoding_projection_layer"...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `object_pointer`

Occurrences: 1

Context: ... "no_memory_positional_encoding",     "obj_ptr": "object_pointer",     ".norm": ".layer_norm",     "trunk.": "",  ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `object_pointer_proj`

Occurrences: 1

Context: ...ion.*"     output_object_pointer_proj_pattern = r"object_pointer_proj.layers.(\d+).*"     output_memory_encoder_mask_do...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 1

Context: ...g_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",    ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...odel_args={"in_chans": 3, "features_only": True, "out_indices": (0, 1, 2, 3)},     )     vision_config = EdgeTa...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...   ".norm": ".layer_norm",     "trunk.": "",     "out_proj": "o_proj",     "body.": "timm_model.",     "ff.0...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 1

Context: ...= {}     output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d+).*"     output_mask_decoder_mlp...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_hypernetworks_mlps_pattern`

Occurrences: 3

Context: ...e_keys(state_dict):     model_state_dict = {}     output_hypernetworks_mlps_pattern = r".*.output_hypernetworks_mlps.(\d+).layers.(\d...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_mask_decoder_mlps_pattern`

Occurrences: 3

Context: ...tput_hypernetworks_mlps.(\d+).layers.(\d+).*"     output_mask_decoder_mlps_pattern = r"mask_decoder.transformer.layers.(\d+).mlp.lay...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_mask_decoder_score_head_pattern`

Occurrences: 3

Context: ....transformer.layers.(\d+).mlp.layers.(\d+).*"     output_mask_decoder_score_head_pattern = r"mask_decoder.pred_obj_score_head.layers.(\d+)...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_memory_encoder_mask_downsampler_pattern`

Occurrences: 3

Context: ...ttern = r"object_pointer_proj.layers.(\d+).*"     output_memory_encoder_mask_downsampler_pattern = r"memory_encoder.mask_downsampler.encoder.(\d+)...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_memory_encoder_projection_pattern`

Occurrences: 2

Context: ...ern = r"vision_encoder.neck.convs.(\d+).conv"     output_memory_encoder_projection_pattern = r"memory_encoder.o_proj.*"     memory_attention...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_object_pointer_proj_pattern`

Occurrences: 3

Context: ...ory_attention_pattern = r"memory_attention.*"     output_object_pointer_proj_pattern = r"object_pointer_proj.layers.(\d+).*"     outpu...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_upscaling`

Occurrences: 3

Context: ..."iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_decoder.upscale_conv1",     "mask_decod...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_vision_encoder_mlps_pattern`

Occurrences: 3

Context: ...k_decoder.pred_obj_score_head.layers.(\d+).*"     output_vision_encoder_mlps_pattern = r"vision_encoder.backbone.blocks.(\d+).mlp.laye...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `output_vision_encoder_neck_pattern`

Occurrences: 2

Context: ...der.backbone.blocks.(\d+).mlp.layers.(\d+).*"     output_vision_encoder_neck_pattern = r"vision_encoder.neck.convs.(\d+).conv"     out...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...check after converting",     )      args = parser.parse_args()      hf_model_name = args.model_name.replace("_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...,     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "patch_embed.projection",     "no_mem_embe...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pe_layer`

Occurrences: 1

Context: ...ser",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_emb...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `perceiver_resampler_patterns`

Occurrences: 2

Context: ...ory_encoder.mask_downsampler.encoder.(\d+).*"     perceiver_resampler_patterns = {         r"spatial_perceiver.latents": r"spati...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pix_feat_proj`

Occurrences: 1

Context: ...ck.conv2",     "neck.3": "neck.layer_norm2",     "pix_feat_proj": "feature_projection",     "patch_embed.proj": "...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `point_embed`

Occurrences: 3

Context: ..."fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matr...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `point_embeddings`

Occurrences: 1

Context: ...ointwise_conv",     "fuser": "memory_fuser",     "point_embeddings": "point_embed",     "pe_layer.positional_encodin...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pointwise_conv`

Occurrences: 1

Context: ...",     "dwconv": "depthwise_conv",     "pwconv": "pointwise_conv",     "fuser": "memory_fuser",     "point_embeddi...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...onal_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_e...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `positional_encoding_gaussian_matrix`

Occurrences: 1

Context: ... "point_embeddings": "point_embed",     "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "o...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pred_obj_score_head`

Occurrences: 3

Context: ..._mask_decoder_score_head_pattern = r"mask_decoder.pred_obj_score_head.layers.(\d+).*"     output_vision_encoder_mlps_pa...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `proj_in`

Occurrences: 7

Context: ...u_prediction_head.layers.0": "iou_prediction_head.proj_in",     "iou_prediction_head.layers.1": "iou_predic...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `proj_out`

Occurrences: 9

Context: ...u_prediction_head.layers.2": "iou_prediction_head.proj_out",     "mask_decoder.output_upscaling.0": "mask_de...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `prompt_encoder`

Occurrences: 4

Context: ..._embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask_decoder",     "ma...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `prompt_encoder_config`

Occurrences: 3

Context: ...isionConfig(backbone_config=backbone_config)      prompt_encoder_config = EdgeTamVideoPromptEncoderConfig()     mask_deco...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, run_sanity_check):     config = get_config(model...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 5

Context: ...t_edgetam_checkpoint(model_name, checkpoint_path, pytorch_dump_folder, push_to_hub, run_sanity_check):     config = get...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...nal checkpoint",     )     parser.add_argument("--pytorch_dump_folder_path", default="", type=str, help="Path to the output ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...q": r"spatial_perceiver.layers.\1.cross_attention.q_proj",         r"spatial_perceiver.layers.(\d+).attn.t...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...ent-anything/resolve/main/assets/car.png"         raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `replace_keys`

Occurrences: 2

Context: ...lp.up_proj",     "ff.3": "mlp.down_proj", }   def replace_keys(state_dict):     model_state_dict = {}     output...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...pytorch_dump_folder)      if push_to_hub:         repo_id = f"yonigozlan/{pytorch_dump_folder.split('/')[-1...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ort argparse import re  import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t_points=input_points, input_labels=input_labels, return_tensors="pt"         ).to(device)          with torch.no_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `run_sanity_check`

Occurrences: 4

Context: ...heckpoint_path, pytorch_dump_folder, push_to_hub, run_sanity_check):     config = get_config(model_name)      state_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `sam_mask_decoder`

Occurrences: 1

Context: ...     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask_decoder",     "maskmem_tpos_enc": "memory...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `sam_prompt_encoder`

Occurrences: 1

Context: ...l": "occlusion_spatial_embedding_parameter",     "sam_prompt_encoder": "prompt_encoder",     "sam_mask_decoder": "mask...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ytorch_dump_folder is not None:         processor.save_pretrained(pytorch_dump_folder)         hf_model.save_pretra...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...+).self_attn.to_q": r"spatial_perceiver.layers.\1.self_attention.q_proj",         r"spatial_perceiver.layers.(\d+)...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...atents",         r"spatial_perceiver.layers.(\d+).self_attn.layer_norm": r"spatial_perceiver.layers.\1.layer_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `shared_embedding`

Occurrences: 2

Context: ... "pe_layer.positional_encoding_gaussian_matrix": "shared_embedding.positional_embedding",     "obj_ptr_tpos_proj": "...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ...el_state_dict[key] = value      model_state_dict["shared_image_embedding.positional_embedding"] = model_state_dict[       ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `spatial_perceiver`

Occurrences: 26

Context: ...*"     perceiver_resampler_patterns = {         r"spatial_perceiver.latents": r"spatial_perceiver.latents_1d",       ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...    "ff.3": "mlp.down_proj", }   def replace_keys(state_dict):     model_state_dict = {}     output_hypernetwo...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 1

Context: ....positional_embedding",     "obj_ptr_tpos_proj": "temporal_positional_encoding_projection_layer",     "no_obj_embed_spatial": "occlusion_spatial_...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `timm_model`

Occurrences: 1

Context: ...nk.": "",     "out_proj": "o_proj",     "body.": "timm_model.",     "ff.0": "mlp.layer_norm",     "ff.1": "mlp...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `to_kv`

Occurrences: 2

Context: ...j",         r"spatial_perceiver.layers.(\d+).attn.to_kv": r"spatial_perceiver.layers.\1.cross_attention.k...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `to_out`

Occurrences: 2

Context: ...d",         r"spatial_perceiver.layers.(\d+).attn.to_out": r"spatial_perceiver.layers.\1.cross_attention.o...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `to_q`

Occurrences: 2

Context: ...f",         r"spatial_perceiver.layers.(\d+).attn.to_q": r"spatial_perceiver.layers.\1.cross_attention.q...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...ort re  import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     EdgeTamVideoConfig,     EdgeTamVideo...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...cuda.is_available() else "cpu"      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=Tru...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...",     "ff.0": "mlp.layer_norm",     "ff.1": "mlp.up_proj",     "ff.3": "mlp.down_proj", }   def replace_ke...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `upscale_layer_norm`

Occurrences: 1

Context: ... "mask_decoder.output_upscaling.1": "mask_decoder.upscale_layer_norm",     "mask_decoder.output_upscaling.3": "mask_de...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `v_key`

Occurrences: 2

Context: ...replace("kv_proj_combined", "k_proj")             v_key = key.replace("kv_proj_combined", "v_proj")      ...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue, 2, dim=0)             # Create the k_proj and v_proj keys             k_key = key.replace("kv_proj_com...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `v_weight`

Occurrences: 2

Context: ...ension 0 (output dimension)             k_weight, v_weight = torch.chunk(value, 2, dim=0)             # Crea...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ...   image_processor = Sam2ImageProcessorFast()     video_processor = Sam2VideoVideoProcessor()     processor = Sam2V...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...y": True, "out_indices": (0, 1, 2, 3)},     )     vision_config = EdgeTamVisionConfig(backbone_config=backbone_co...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

### `vision_encoder`

Occurrences: 8

Context: ...     "gamma": "scale",     "image_encoder.neck": "vision_encoder.neck",     "image_encoder": "vision_encoder.backb...

[View in documentation](convert_edgetam_video_to_hf.py_docs.md)

