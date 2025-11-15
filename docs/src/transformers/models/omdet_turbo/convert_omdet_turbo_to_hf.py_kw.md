# Keywords: convert_omdet_turbo_to_hf.py

**File**: `src/transformers/models/omdet_turbo/convert_omdet_turbo_to_hf.py`
**Keywords extracted**: 128

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ...from transformers import (     CLIPTokenizer,     DetrImageProcessor,     OmDetTurboConfig,     OmDetTurboForObjectDet...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image  from transformers import (     CLIPTokenizer,   ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `OmDet`

Occurrences: 5

Context: ...s and # limitations under the License. """Convert OmDet-Turbo checkpoints from the original repository.  ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `OmDetTurbo`

Occurrences: 2

Context: ...T-B-16.pt",         ],     }     # Define default OmDetTurbo configuration     config = get_omdet_turbo_config...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `OmDetTurboConfig`

Occurrences: 2

Context: ... (     CLIPTokenizer,     DetrImageProcessor,     OmDetTurboConfig,     OmDetTurboForObjectDetection,     OmDetTurbo...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `OmDetTurboForObjectDetection`

Occurrences: 2

Context: ...    DetrImageProcessor,     OmDetTurboConfig,     OmDetTurboForObjectDetection,     OmDetTurboProcessor, )   IMAGE_MEAN = [123.6...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `OmDetTurboProcessor`

Occurrences: 2

Context: ...urboConfig,     OmDetTurboForObjectDetection,     OmDetTurboProcessor, )   IMAGE_MEAN = [123.675, 116.28, 103.53] IMAGE...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         image_size = 640     else:         raise ValueError("Model not supported, only supports tiny variant....

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="omdet-t...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `apply_layernorm_after_vision_backbone`

Occurrences: 1

Context: ...dow7_224" if use_timm_backbone else None,         apply_layernorm_after_vision_backbone=bool(use_timm_backbone),         use_pretrained_b...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...RL: https://github.com/om-ai-lab/OmDet"""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...n.split(".")[4])             hidden_size = config.backbone_config.embed_dim * 2**layer_num             if "weight" ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_depths`

Occurrences: 1

Context: ...ze,         backbone_embed_dim=embed_dim,         backbone_depths=depths,         backbone_num_heads=num_heads,    ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_embed_dim`

Occurrences: 1

Context: ...,         backbone_image_size=image_size,         backbone_embed_dim=embed_dim,         backbone_depths=depths,       ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_image_size`

Occurrences: 3

Context: ...        backbone_window_size=window_size,         backbone_image_size=image_size,         backbone_embed_dim=embed_dim,...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_num_heads`

Occurrences: 1

Context: ...mbed_dim,         backbone_depths=depths,         backbone_num_heads=num_heads,         backbone_out_indices=(1, 2, 3)...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_out_indices`

Occurrences: 1

Context: ...hs,         backbone_num_heads=num_heads,         backbone_out_indices=(1, 2, 3),         text_config={"model_type": "cl...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `backbone_window_size`

Occurrences: 1

Context: ...ariant.")      config = OmDetTurboConfig(         backbone_window_size=window_size,         backbone_image_size=image_si...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...r_name_replace = layer_name_replace.replace(".mlp.c_fc", ".mlp.fc1")             layer_name_replace = la...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...r_name_replace = layer_name_replace.replace(".mlp.c_proj", ".mlp.fc2")             layer_name_replace = la...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `channel_projection_layers`

Occurrences: 2

Context: ...place = layer_name_replace.replace("input_proj", "channel_projection_layers")             if "fpn_blocks" in layer_name or "p...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `checkpoint_mapping`

Occurrences: 2

Context: ...  use_timm_backbone = args.use_timm_backbone      checkpoint_mapping = {         "omdet-turbo-tiny": [             "ht...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...imm_backbone)      # Load original checkpoint     checkpoint_url = checkpoint_mapping[model_name]     original_sta...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `clip_text_model`

Occurrences: 1

Context: ...es=(1, 2, 3),         text_config={"model_type": "clip_text_model"},         use_timm_backbone=use_timm_backbone,  ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `convert_omdet_turbo_checkpoint`

Occurrences: 2

Context: ...-4)     print("Looks ok!")   @torch.no_grad() def convert_omdet_turbo_checkpoint(args):     model_name = args.model_name     pytor...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `create_rename_keys_language`

Occurrences: 2

Context: ... - END     # fmt: on     return rename_keys   def create_rename_keys_language(state_dict):     rename_keys = []     # fmt: off ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `create_rename_keys_vision`

Occurrences: 2

Context: ...ed_backbone=False,     )      return config   def create_rename_keys_vision(state_dict, config):     rename_keys = []     # f...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `dec_bbox_head`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("dec_bbox_head", "decoder_bbox_head")             layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `dec_score_head`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("dec_score_head", "decoder_class_head")             layer_name_re...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `decoder_bbox_head`

Occurrences: 1

Context: ...ce = layer_name_replace.replace("dec_bbox_head", "decoder_bbox_head")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `decoder_class_head`

Occurrences: 1

Context: ...e = layer_name_replace.replace("dec_score_head", "decoder_class_head")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `decoder_hidden_dim`

Occurrences: 1

Context: ...g.decoder_num_layers):         embed_dim = config.decoder_hidden_dim         # read in weights + bias of input project...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `decoder_num_layers`

Occurrences: 1

Context: ..._dict, config):     for layer_num in range(config.decoder_num_layers):         embed_dim = config.decoder_hidden_dim  ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...=IMAGE_MEAN,         image_std=IMAGE_STD,         do_pad=False,     )     tokenizer = CLIPTokenizer.from_p...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...ze, "width": config.backbone_image_size},         do_rescale=False,         image_mean=IMAGE_MEAN,         ima...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `downsample_convs`

Occurrences: 1

Context: ...n layer_name or "lateral_convs" in layer_name or "downsample_convs" in layer_name:                 layer_name_replac...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 21

Context: ...y" in model_name:         window_size = 7         embed_dim = 96         depths = (2, 2, 6, 2)         num_he...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `enc_bbox_head`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("enc_bbox_head", "encoder_bbox_head")             layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `enc_output`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("enc_output", "encoder_vision_features")             layer_na...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `enc_score_head`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("enc_score_head", "encoder_class_head")             rename_keys.a...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `encoder_bbox_head`

Occurrences: 1

Context: ...ce = layer_name_replace.replace("enc_bbox_head", "encoder_bbox_head")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `encoder_class_head`

Occurrences: 1

Context: ...e = layer_name_replace.replace("enc_score_head", "encoder_class_head")             rename_keys.append((layer_name, lay...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `encoder_hidden_dim`

Occurrences: 1

Context: ...coder(state_dict, config):     embed_dim = config.encoder_hidden_dim     # read in weights + bias of input projection ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...e_replace.replace(".bn", ".norm")             if "encoder_layer" in layer_name:                 layer_name_replac...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `encoder_vision_features`

Occurrences: 1

Context: ...place = layer_name_replace.replace("enc_output", "encoder_vision_features")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...puts[1][0, :3, :3]     print(predicted_slice)     expected_slice = torch.tensor([[0.9427, -2.5958], [0.2105, -3.45...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...me_replace = layer_name_replace.replace("norm2", "final_layer_norm")             rename_keys.append((layer_name, lay...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `fpn_blocks`

Occurrences: 1

Context: ...oj", "channel_projection_layers")             if "fpn_blocks" in layer_name or "pan_blocks" in layer_name or "...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...do_pad=False,     )     tokenizer = CLIPTokenizer.from_pretrained("openai/clip-vit-base-patch32")     processor = O...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `get_omdet_turbo_config`

Occurrences: 2

Context: ...103.53] IMAGE_STD = [58.395, 57.12, 57.375]   def get_omdet_turbo_config(model_name, use_timm_backbone):     if "tiny" in ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ... int(layer_name_vision.split(".")[4])             hidden_size = config.backbone_config.embed_dim * 2**layer_num...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `hidden_states_norms`

Occurrences: 1

Context: ...rm{layer_num}", f"vision_backbone.vision_backbone.hidden_states_norms.stage{layer_num+1}")         else:             co...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...ne_image_size},         do_rescale=False,         image_mean=IMAGE_MEAN,         image_std=IMAGE_STD,         ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...  print("Unexpected keys:", unexpected_keys)      image_processor = DetrImageProcessor(         size={"height": con...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `image_size`

Occurrences: 2

Context: ... 6, 2)         num_heads = (3, 6, 12, 24)         image_size = 640     else:         raise ValueError("Model n...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ale=False,         image_mean=IMAGE_MEAN,         image_std=IMAGE_STD,         do_pad=False,     )     tokeni...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...er_name_text.startswith("language_backbone") and "in_proj" in layer_name_text:             if "weight" in l...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 21

Context: ...elif "bias" in layer_name_vision:                 in_proj_bias = state_dict.pop(layer_name_vision)              ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 21

Context: ...if "weight" in layer_name_vision:                 in_proj_weight = state_dict.pop(layer_name_vision)              ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ... layer_name_replace = layer_name_replace.replace("input_proj", "channel_projection_layers")             if "fp...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...e_dict[layer_name_text.replace("in_proj_weight", "k_proj.weight")] = in_proj_weight[                     h...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `language_backbone`

Occurrences: 5

Context: ... in state_dict:         if layer_name.startswith("language_backbone") and not layer_name.startswith("language_backbon...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `lateral_convs`

Occurrences: 1

Context: ..." in layer_name or "pan_blocks" in layer_name or "lateral_convs" in layer_name or "downsample_convs" in layer_nam...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_name`

Occurrences: 31

Context: ...################# VISION BACKBONE - START     for layer_name in state_dict:         if layer_name.startswith("...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_name_replace`

Occurrences: 81

Context: ...     if config.use_timm_backbone:                 layer_name_replace = layer_name.replace("backbone", "vision_backbone...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_name_text`

Occurrences: 13

Context: ..._size = config.text_config.projection_dim     for layer_name_text in state_dict_keys:         if layer_name_text.st...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_name_vision`

Occurrences: 14

Context: ...state_dict_keys = list(state_dict.keys())     for layer_name_vision in state_dict_keys:         if layer_name_vision....

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...me_replace = layer_name_replace.replace(".ln_", ".layer_norm")             rename_keys.append((layer_name, lay...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_norms`

Occurrences: 1

Context: ... layer_name_replace.replace(f"norm{layer_num}", f"layer_norms.{layer_num-1}")             else:                ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layer_num`

Occurrences: 19

Context: ...           # get layer number                     layer_num = int(layer_name.split(".")[2])                  ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...me_replace = layer_name_replace.replace("norm2", "layernorm_after")                     layer_name_replace = layer_...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...me_replace = layer_name_replace.replace("norm1", "layernorm_before")                     layer_name_replace = layer_...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `ln_final`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("ln_final", "final_layer_norm")             layer_name_repl...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ....eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)     print("Missing ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ..._name]     original_state_dict_vision = torch.hub.load_state_dict_from_url(checkpoint_url[0], map_location="cpu")["model"]  ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...h.hub.load_state_dict_from_url(checkpoint_url[0], map_location="cpu")["model"]     original_state_dict_vision = ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...boForObjectDetection(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `model_name`

Occurrences: 9

Context: ....395, 57.12, 57.375]   def get_omdet_turbo_config(model_name, use_timm_backbone):     if "tiny" in model_name:...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...bone_out_indices=(1, 2, 3),         text_config={"model_type": "clip_text_model"},         use_timm_backbone=u...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 12

Context: ...state_dict_vision.items()}      # Rename keys     new_state_dict = original_state_dict_vision.copy()     rename_ke...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...nsors="pt")      # Running forward     with torch.no_grad():         outputs = model(**inputs)      predict...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ed_dim = 96         depths = (2, 2, 6, 2)         num_heads = (3, 6, 12, 24)         image_size = 640     els...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `original_state_dict_vision`

Occurrences: 4

Context: ...eckpoint_url = checkpoint_mapping[model_name]     original_state_dict_vision = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `pan_blocks`

Occurrences: 1

Context: ...s")             if "fpn_blocks" in layer_name or "pan_blocks" in layer_name or "lateral_convs" in layer_name o...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ne for vision backbone."     )      args = parser.parse_args()     convert_omdet_turbo_checkpoint(args) ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ... layer_name_replace = layer_name_replace.replace("patch_embed.proj", "embeddings.patch_embeddings.projection") ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...e_replace.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")                 layer_name_replace =...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...place.replace("positional_embedding", "embeddings.position_embedding.weight")             layer_name_replace = layer_n...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("positional_embedding", "embeddings.position_embedding.weight")        ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `predicted_slice`

Occurrences: 3

Context: ...no_grad():         outputs = model(**inputs)      predicted_slice = outputs[1][0, :3, :3]     print(predicted_slice...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...dict.keys())     hidden_size = config.text_config.projection_dim     for layer_name_text in state_dict_keys:      ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...p_folder_path = args.pytorch_dump_folder_path     push_to_hub = args.push_to_hub     use_timm_backbone = args.u...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...point(args):     model_name = args.model_name     pytorch_dump_folder_path = args.pytorch_dump_folder_path     push_to_hub =...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...e_dict[layer_name_text.replace("in_proj_weight", "q_proj.weight")] = in_proj_weight[                     :...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `query_pos_head`

Occurrences: 1

Context: ... layer_name_replace = layer_name_replace.replace("query_pos_head", "query_position_head")             layer_name_r...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `query_position_head`

Occurrences: 1

Context: ...e = layer_name_replace.replace("query_pos_head", "query_position_head")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `read_in_q_k_v_decoder`

Occurrences: 2

Context: ...tn.value.bias"] = in_proj_bias[-embed_dim:]   def read_in_q_k_v_decoder(state_dict, config):     for layer_num in range(c...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `read_in_q_k_v_encoder`

Occurrences: 2

Context: ..._proj.bias")] = in_proj_bias[-hidden_size:]   def read_in_q_k_v_encoder(state_dict, config):     embed_dim = config.encod...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `read_in_q_k_v_text`

Occurrences: 2

Context: ...value.bias")] = in_proj_bias[-hidden_size:]   def read_in_q_k_v_text(state_dict, config):     state_dict_keys = list(s...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `read_in_q_k_v_vision`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v_vision(state_dict, config):     state_dict_keys = list(s...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `rename_key`

Occurrences: 3

Context: ...lace))     # fmt: on     return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 8

Context: ...reate_rename_keys_vision(state_dict, config):     rename_keys = []     # fmt: off     #########################...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `rename_keys_language`

Occurrences: 2

Context: ...e_rename_keys_vision(new_state_dict, config)      rename_keys_language = create_rename_keys_language(new_state_dict)    ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `rename_keys_vision`

Occurrences: 2

Context: ...tate_dict = original_state_dict_vision.copy()     rename_keys_vision = create_rename_keys_vision(new_state_dict, confi...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...b.com/om-ai-lab/OmDet"""  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nputs = processor(image, text=classes, task=task, return_tensors="pt")      # Running forward     with torch.no_gr...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `run_test`

Occurrences: 2

Context: ...tn.value.bias"] = in_proj_bias[-embed_dim:]   def run_test(model, processor):     # We will verify our resul...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path is not None:         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `self_attn`

Occurrences: 17

Context: ...e_replace = layer_name_replace.replace(".attn", ".self_attn")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...me_replace = layer_name_replace.replace("norm1", "self_attn_layer_norm")                 layer_name_replace = layer_name...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `state_dict`

Occurrences: 44

Context: ...    return config   def create_rename_keys_vision(state_dict, config):     rename_keys = []     # fmt: off    ...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 4

Context: ...def read_in_q_k_v_vision(state_dict, config):     state_dict_keys = list(state_dict.keys())     for layer_name_visi...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...,         backbone_out_indices=(1, 2, 3),         text_config={"model_type": "clip_text_model"},         use_ti...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...ace("language_backbone", "language_backbone.model.text_model")             layer_name_replace = layer_name_rep...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ... and not layer_name.startswith("language_backbone.text_projection"):             layer_name_replace = layer_name.re...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ... layer_name_replace = layer_name_replace.replace("token_embedding", "embeddings.token_embedding")             layer...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...OmDet"""  import argparse  import requests import torch from PIL import Image  from transformers import (...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import (     CLIPTokenizer,     DetrImageProcesso...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ection(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ..._vision_backbone=bool(use_timm_backbone),         use_pretrained_backbone=False,     )      return config   def create_rena...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `use_timm_backbone`

Occurrences: 12

Context: ... 57.375]   def get_omdet_turbo_config(model_name, use_timm_backbone):     if "tiny" in model_name:         window_siz...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_dict[layer_name_text.replace("in_proj_weight", "v_proj.weight")] = in_proj_weight[                     -...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `vision_backbone`

Occurrences: 8

Context: ...er_name_replace = layer_name.replace("backbone", "vision_backbone.vision_backbone._backbone")                 layer...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...m_backbone):     if "tiny" in model_name:         window_size = 7         embed_dim = 96         depths = (2, 2...

[View in documentation](convert_omdet_turbo_to_hf.py_docs.md)

