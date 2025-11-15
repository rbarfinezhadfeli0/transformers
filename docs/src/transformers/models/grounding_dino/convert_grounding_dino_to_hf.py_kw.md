# Keywords: convert_grounding_dino_to_hf.py

**File**: `src/transformers/models/grounding_dino/convert_grounding_dino_to_hf.py`
**Keywords extracted**: 146

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t transforms as T  from transformers import (     AutoTokenizer,     GroundingDinoConfig,     GroundingDinoForObj...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `EduardoPacheco`

Occurrences: 2

Context: ...      if push_to_hub:         model.push_to_hub(f"EduardoPacheco/{model_name}")         processor.push_to_hub(f"Ed...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `GroundingDino`

Occurrences: 4

Context: ...ng-dino-tiny": "https://huggingface.co/ShilongLiu/GroundingDino/resolve/main/groundingdino_swint_ogc.pth",       ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoConfig`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     GroundingDinoConfig,     GroundingDinoForObjectDetection,     Groundi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 2

Context: ...(     AutoTokenizer,     GroundingDinoConfig,     GroundingDinoForObjectDetection,     GroundingDinoImageProcessor,     GroundingDi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoImageProcessor`

Occurrences: 2

Context: ...oConfig,     GroundingDinoForObjectDetection,     GroundingDinoImageProcessor,     GroundingDinoProcessor,     SwinConfig, )   ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoProcessor`

Occurrences: 2

Context: ...ctDetection,     GroundingDinoImageProcessor,     GroundingDinoProcessor,     SwinConfig, )   IMAGENET_MEAN = [0.485, 0.45...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image from torchvision import transforms as T  from tra...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `ShilongLiu`

Occurrences: 2

Context: ...   "grounding-dino-tiny": "https://huggingface.co/ShilongLiu/GroundingDino/resolve/main/groundingdino_swint_og...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...noImageProcessor,     GroundingDinoProcessor,     SwinConfig, )   IMAGENET_MEAN = [0.485, 0.456, 0.406] IMAGEN...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...= T.Compose([T.Resize(size=800, max_size=1333), T.ToTensor(), T.Normalize(IMAGENET_MEAN, IMAGENET_STD)])    ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         image_size = 384     else:         raise ValueError("Model not supported, only supports base and larg...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="groundi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...github.com/IDEA-Research/GroundingDINO"""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `attention_weights`

Occurrences: 8

Context: ...f_attn.sampling_offsets.bias',         'self_attn.attention_weights.weight': 'deformable_layer.self_attn.attention_we...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 8

Context: ...ted, only supports base and large variants")      backbone_config = SwinConfig(         window_size=window_size,   ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 3

Context: ...ECODER BBOX EMBED         if "transformer.decoder.bbox_embed" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `ca_text`

Occurrences: 4

Context: ...1.bias': 'encoder_attn_layer_norm.bias',         'ca_text.in_proj_weight': 'encoder_attn_text.in_proj_weigh...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `catext_norm`

Occurrences: 2

Context: ...ias': 'encoder_attn_text.out_proj.bias',         'catext_norm.weight': 'encoder_attn_text_layer_norm.weight',  ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `checkpoint_mapping`

Occurrences: 2

Context: ...o_hub     verify_logits = args.verify_logits      checkpoint_mapping = {         "grounding-dino-tiny": "https://huggi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...g(model_name)      # Load original checkpoint     checkpoint_url = checkpoint_mapping[model_name]     original_sta...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `conv_encoder`

Occurrences: 26

Context: ....weight",                         "model.backbone.conv_encoder.model.embeddings.patch_embeddings.projection.weig...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `convert_grounding_dino_checkpoint`

Occurrences: 2

Context: ...lt     return result + "."   @torch.no_grad() def convert_grounding_dino_checkpoint(args):     model_name = args.model_name     pytor...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ..._config=backbone_config)      return config   def create_rename_keys(state_dict, config):     rename_keys = []     # f...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 8

Context: ...DER - START     key_mappings_decoder = {         'cross_attn.sampling_offsets.weight': 'encoder_attn.sampling_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...rm.bias',     }     for layer_num in range(config.decoder_layers):         source_prefix_decoder = f'transformer.d...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `deformable_key_mappings`

Occurrences: 2

Context: ...############################# ENCODER - START     deformable_key_mappings = {         'self_attn.sampling_offsets.weight': ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `deformable_layer`

Occurrences: 16

Context: ...= {         'self_attn.sampling_offsets.weight': 'deformable_layer.self_attn.sampling_offsets.weight',         'self...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ...y" in model_name:         window_size = 7         embed_dim = 96         depths = (2, 2, 6, 2)         num_he...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `enc_out_bbox_embed`

Occurrences: 2

Context: ...transformer", "model")))          if "transformer.enc_out_bbox_embed" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `enc_output`

Occurrences: 1

Context: ...el.decoder.bbox_embed")))         if "transformer.enc_output" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ... {         'cross_attn.sampling_offsets.weight': 'encoder_attn.sampling_offsets.weight',         'cross_attn.sam...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ..._attn.output_proj.bias',         'norm1.weight': 'encoder_attn_layer_norm.weight',         'norm1.bias': 'encoder_attn_laye...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_text`

Occurrences: 12

Context: ...er_norm.bias',         'ca_text.in_proj_weight': 'encoder_attn_text.in_proj_weight',         'ca_text.in_proj_bias': ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_text_layer_norm`

Occurrences: 2

Context: ...xt.out_proj.bias',         'catext_norm.weight': 'encoder_attn_text_layer_norm.weight',         'catext_norm.bias': 'encoder_att...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...t_proj.bias',     }     for layer in range(config.encoder_layers):         # deformable         for src, dest in d...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `encoder_output_bbox_embed`

Occurrences: 1

Context: ...                                           "model.encoder_output_bbox_embed")))      rename_keys.append(("transformer.level_e...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ...        print(outputs.logits[0, :3, :3])          expected_slice = torch.tensor(             [[-4.8913, -0.1900, -...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `feat_map`

Occurrences: 2

Context: ...CT OUTPUT FEATURES FROM TEXT BACKBONE         if "feat_map" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ....bias',         'norm2.weight': 'deformable_layer.final_layer_norm.weight',         'norm2.bias': 'deformable_layer....

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...inoImageProcessor()     tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")     processor = GroundingDin...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `fusion_key_mappings`

Occurrences: 2

Context: ..._enhancer_layer.layer_norm_after.bias',     }     fusion_key_mappings = {         'gamma_v': 'fusion_layer.vision_param...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `fusion_layer`

Occurrences: 18

Context: ...}     fusion_key_mappings = {         'gamma_v': 'fusion_layer.vision_param',         'gamma_l': 'fusion_layer.t...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `fusion_layers`

Occurrences: 1

Context: ...        rename_keys.append((f"transformer.encoder.fusion_layers.{layer}.{src}",                                 f...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `gamma_l`

Occurrences: 1

Context: ... 'gamma_v': 'fusion_layer.vision_param',         'gamma_l': 'fusion_layer.text_param',         'layer_norm_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `gamma_v`

Occurrences: 1

Context: ...bias',     }     fusion_key_mappings = {         'gamma_v': 'fusion_layer.vision_param',         'gamma_l':...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `get_grounding_dino_config`

Occurrences: 2

Context: ...0.406] IMAGENET_STD = [0.229, 0.224, 0.225]   def get_grounding_dino_config(model_name):     if "tiny" in model_name:        ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `groundingdino_swinb_cogcoor`

Occurrences: 1

Context: ...gingface.co/ShilongLiu/GroundingDino/resolve/main/groundingdino_swinb_cogcoor.pth",     }     # Define default GroundingDino co...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `groundingdino_swint_ogc`

Occurrences: 1

Context: ...gingface.co/ShilongLiu/GroundingDino/resolve/main/groundingdino_swint_ogc.pth",         "grounding-dino-base": "https://hug...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 37

Context: ...enumerate(config.backbone_config.depths):         hidden_size = embed_dim * 2**layer         for block in range...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ...              f"model.backbone.conv_encoder.model.hidden_states_norms.stage{out_indice}.weight"))         rename_keys.a...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ixel_values = transforms(image).unsqueeze(0)      image_processor = GroundingDinoImageProcessor()     tokenizer = A...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `image_size`

Occurrences: 4

Context: ... 6, 2)         num_heads = (3, 6, 12, 24)         image_size = 224     elif "base" in model_name:         wind...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 25

Context: ...yer.self_attn.in_proj_weight',         'self_attn.in_proj_bias': 'text_enhancer_layer.self_attn.in_proj_bias',  ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 25

Context: ...text_enhancer_key_mappings = {         'self_attn.in_proj_weight': 'text_enhancer_layer.self_attn.in_proj_weight',...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ... OUTPUT FEATURES FROM VISION BACKBONE         if "input_proj" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `input_proj_vision`

Occurrences: 1

Context: ...yer_name, layer_name.replace("input_proj", "model.input_proj_vision")))         #### INPUT PROJ - PROJECT OUTPUT FEAT...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `key_mappings_decoder`

Occurrences: 2

Context: ...############################# DECODER - START     key_mappings_decoder = {         'cross_attn.sampling_offsets.weight':...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `l_proj`

Occurrences: 2

Context: ...usion_layer.attn.vision_proj.bias',         'attn.l_proj.weight': 'fusion_layer.attn.text_proj.weight',   ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_name`

Occurrences: 22

Context: ...###################### Additional - START     for layer_name in state_dict:         #### TEXT BACKBONE        ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ..."transformer.decoder.norm.weight", "model.decoder.layer_norm.weight"))     rename_keys.append(("transformer.de...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_after`

Occurrences: 2

Context: ...as',         'norm2.weight': 'text_enhancer_layer.layer_norm_after.weight',         'norm2.bias': 'text_enhancer_lay...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_before`

Occurrences: 2

Context: ...as',         'norm1.weight': 'text_enhancer_layer.layer_norm_before.weight',         'norm1.bias': 'text_enhancer_lay...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_l`

Occurrences: 2

Context: ...: 'fusion_layer.layer_norm_vision.bias',         'layer_norm_l.weight': 'fusion_layer.layer_norm_text.weight',  ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_text`

Occurrences: 2

Context: ...as',         'layer_norm_l.weight': 'fusion_layer.layer_norm_text.weight',         'layer_norm_l.bias': 'fusion_lay...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_v`

Occurrences: 2

Context: ...   'gamma_l': 'fusion_layer.text_param',         'layer_norm_v.weight': 'fusion_layer.layer_norm_vision.weight',...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_norm_vision`

Occurrences: 2

Context: ...am',         'layer_norm_v.weight': 'fusion_layer.layer_norm_vision.weight',         'layer_norm_v.bias': 'fusion_lay...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...rm3.bias': 'final_layer_norm.bias',     }     for layer_num in range(config.decoder_layers):         source_p...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...coder.model.encoder.layers.{layer}.blocks.{block}.layernorm_after.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...coder.model.encoder.layers.{layer}.blocks.{block}.layernorm_before.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `level_embed`

Occurrences: 2

Context: ...x_embed")))      rename_keys.append(("transformer.level_embed", "model.level_embed"))     rename_keys.append(("...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ....eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)     print("Missing ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...g[model_name]     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     original_state_dict = {k.repl...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...()     transforms = T.Compose([T.Resize(size=800, max_size=1333), T.ToTensor(), T.Normalize(IMAGENET_MEAN, I...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...noForObjectDetection(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...29, 0.224, 0.225]   def get_grounding_dino_config(model_name):     if "tiny" in model_name:         window_siz...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 6

Context: ...  print(name, param.shape)      # Rename keys     new_state_dict = original_state_dict.copy()     rename_keys = cr...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   return result     return result + "."   @torch.no_grad() def convert_grounding_dino_checkpoint(args):   ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...ed_dim = 96         depths = (2, 2, 6, 2)         num_heads = (3, 6, 12, 24)         image_size = 224     eli...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...), T.Normalize(IMAGENET_MEAN, IMAGENET_STD)])     original_pixel_values = transforms(image).unsqueeze(0)      image_proce...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 6

Context: ...eckpoint_url = checkpoint_mapping[model_name]     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_indice`

Occurrences: 5

Context: ...r.layers.{layer}.downsample.norm.bias"))      for out_indice in config.backbone_config.out_indices:         # ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_indices`

Occurrences: 3

Context: ...pths=depths,         num_heads=num_heads,         out_indices=[2, 3, 4],     )      config = GroundingDinoConfi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_l_proj`

Occurrences: 2

Context: ...n_layer.attn.out_vision_proj.bias',         'attn.out_l_proj.weight': 'fusion_layer.attn.out_text_proj.weight'...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_proj`

Occurrences: 12

Context: ...layer.self_attn.in_proj_bias',         'self_attn.out_proj.weight': 'text_enhancer_layer.self_attn.out_proj....

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_text_proj`

Occurrences: 2

Context: ...     'attn.out_l_proj.weight': 'fusion_layer.attn.out_text_proj.weight',         'attn.out_l_proj.bias': 'fusion_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_v_proj`

Occurrences: 2

Context: ..._layer.attn.values_text_proj.bias',         'attn.out_v_proj.weight': 'fusion_layer.attn.out_vision_proj.weigh...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `out_vision_proj`

Occurrences: 2

Context: ...     'attn.out_v_proj.weight': 'fusion_layer.attn.out_vision_proj.weight',         'attn.out_v_proj.bias': 'fusion_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `output_proj`

Occurrences: 8

Context: ...er.self_attn.value_proj.bias',         'self_attn.output_proj.weight': 'deformable_layer.self_attn.output_proj....

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ogits after conversion."     )      args = parser.parse_args()     convert_grounding_dino_checkpoint(args) ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...bedding layer     rename_keys.append(("backbone.0.patch_embed.proj.weight",                         "model.back...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...    "model.backbone.conv_encoder.model.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("bac...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...sert torch.allclose(original_pixel_values, inputs.pixel_values, atol=1e-4)      if verify_logits:         # Runn...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `preprocess_caption`

Occurrences: 2

Context: ...=True).raw).convert("RGB")     return image   def preprocess_caption(caption: str) -> str:     result = caption.lower(...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...p_folder_path = args.pytorch_dump_folder_path     push_to_hub = args.push_to_hub     verify_logits = args.verif...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...point(args):     model_name = args.model_name     pytorch_dump_folder_path = args.pytorch_dump_folder_path     push_to_hub =...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...ys.append(("transformer.tgt_embed.weight", "model.query_position_embeddings.weight"))     ###################################...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `read_in_q_k_v_decoder`

Occurrences: 2

Context: ...j_bias[             -hidden_size:         ]   def read_in_q_k_v_decoder(state_dict, config):     hidden_size = config.hid...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `read_in_q_k_v_encoder`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v_encoder(state_dict, config):     ########################...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `read_in_q_k_v_text_enhancer`

Occurrences: 2

Context: ...##################### VISION BACKBONE - END   def read_in_q_k_v_text_enhancer(state_dict, config):     hidden_size = config.hid...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `ref_point_head`

Occurrences: 2

Context: ...ERENCE POINT HEAD         if "transformer.decoder.ref_point_head" in layer_name:             rename_keys.append((l...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `reference_points_head`

Occurrences: 1

Context: ...                                   "model.decoder.reference_points_head")))         #### DECODER BBOX EMBED         if "t...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...((f"backbone.0.layers.{layer}.blocks.{block}.attn.relative_position_bias_table",                                 f"model.backbon...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...- END      # fmt: on     return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 39

Context: ...  def create_rename_keys(state_dict, config):     rename_keys = []     # fmt: off     #########################...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...esearch/GroundingDINO"""  import argparse  import requests import torch from PIL import Image from torchvisi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ssor(images=image, text=preprocess_caption(text), return_tensors="pt")      assert torch.allclose(original_pixel_v...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `sampling_offsets`

Occurrences: 8

Context: ...   deformable_key_mappings = {         'self_attn.sampling_offsets.weight': 'deformable_layer.self_attn.sampling_off...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path is not None:         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `self_attn`

Occurrences: 48

Context: ... - START     deformable_key_mappings = {         'self_attn.sampling_offsets.weight': 'deformable_layer.self_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ....bias',         'norm1.weight': 'deformable_layer.self_attn_layer_norm.weight',         'norm1.bias': 'deformable_layer....

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `source_name`

Occurrences: 2

Context: ...f'model.decoder.layers.{layer_num}.'          for source_name, target_name in key_mappings_decoder.items():    ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `source_prefix_decoder`

Occurrences: 2

Context: ...ayer_num in range(config.decoder_layers):         source_prefix_decoder = f'transformer.decoder.layers.{layer_num}.'     ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `state_dict`

Occurrences: 37

Context: ...nfig)      return config   def create_rename_keys(state_dict, config):     rename_keys = []     # fmt: off    ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ....add_argument(         "--verify_logits", action="store_false", help="Whether or not to verify logits after con...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `target_name`

Occurrences: 2

Context: ...er.layers.{layer_num}.'          for source_name, target_name in key_mappings_decoder.items():             rena...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `target_prefix_decoder`

Occurrences: 2

Context: ...'transformer.decoder.layers.{layer_num}.'         target_prefix_decoder = f'model.decoder.layers.{layer_num}.'          f...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_backbone`

Occurrences: 1

Context: ...nd((layer_name, layer_name.replace("bert", "model.text_backbone")))         #### INPUT PROJ - PROJECT OUTPUT FEAT...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_enhancer_key_mappings`

Occurrences: 2

Context: ...eformable_layer.final_layer_norm.bias',     }     text_enhancer_key_mappings = {         'self_attn.in_proj_weight': 'text_enh...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_enhancer_layer`

Occurrences: 20

Context: ...mappings = {         'self_attn.in_proj_weight': 'text_enhancer_layer.self_attn.in_proj_weight',         'self_attn.in_...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_layers`

Occurrences: 1

Context: ...        rename_keys.append((f"transformer.encoder.text_layers.{layer}.{src}",                                 f...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_param`

Occurrences: 1

Context: ...r.vision_param',         'gamma_l': 'fusion_layer.text_param',         'layer_norm_v.weight': 'fusion_layer.la...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_proj`

Occurrences: 2

Context: ...         'attn.l_proj.weight': 'fusion_layer.attn.text_proj.weight',         'attn.l_proj.bias': 'fusion_laye...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...layer_name, layer_name.replace("feat_map", "model.text_projection")))         #### DECODER REFERENCE POINT HEAD    ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `tgt_embed`

Occurrences: 1

Context: ...norm.bias"))     rename_keys.append(("transformer.tgt_embed.weight", "model.query_position_embeddings.weight"...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `torch`

Occurrences: 7

Context: ...gDINO"""  import argparse  import requests import torch from PIL import Image from torchvision import tra...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ... requests import torch from PIL import Image from torchvision import transforms as T  from transformers import ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...age from torchvision import transforms as T  from transformers import (     AutoTokenizer,     GroundingDinoConf...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `transforms`

Occurrences: 3

Context: ...rch from PIL import Image from torchvision import transforms as T  from transformers import (     AutoTokenize...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ection(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...fusion_layer.layer_norm_text.bias',         'attn.v_proj.weight': 'fusion_layer.attn.vision_proj.weight', ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `value_proj`

Occurrences: 8

Context: ..._attn.attention_weights.bias',         'self_attn.value_proj.weight': 'deformable_layer.self_attn.value_proj.w...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `values_l_proj`

Occurrences: 2

Context: ...ayer.attn.values_vision_proj.bias',         'attn.values_l_proj.weight': 'fusion_layer.attn.values_text_proj.weig...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `values_text_proj`

Occurrences: 2

Context: ...  'attn.values_l_proj.weight': 'fusion_layer.attn.values_text_proj.weight',         'attn.values_l_proj.bias': 'fusi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `values_v_proj`

Occurrences: 2

Context: ...'fusion_layer.attn.text_proj.bias',         'attn.values_v_proj.weight': 'fusion_layer.attn.values_vision_proj.we...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `values_vision_proj`

Occurrences: 2

Context: ...  'attn.values_v_proj.weight': 'fusion_layer.attn.values_vision_proj.weight',         'attn.values_v_proj.bias': 'fusi...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...older_path     push_to_hub = args.push_to_hub     verify_logits = args.verify_logits      checkpoint_mapping = { ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `vision_param`

Occurrences: 1

Context: ...key_mappings = {         'gamma_v': 'fusion_layer.vision_param',         'gamma_l': 'fusion_layer.text_param',  ...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `vision_proj`

Occurrences: 2

Context: ...         'attn.v_proj.weight': 'fusion_layer.attn.vision_proj.weight',         'attn.v_proj.bias': 'fusion_laye...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...model_name):     if "tiny" in model_name:         window_size = 7         embed_dim = 96         depths = (2, 2...

[View in documentation](convert_grounding_dino_to_hf.py_docs.md)

