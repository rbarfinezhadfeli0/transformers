# Keywords: convert_mm_grounding_dino_to_hf.py

**File**: `src/transformers/models/mm_grounding_dino/convert_mm_grounding_dino_to_hf.py`
**Keywords extracted**: 194

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...f_state   def parse_args():     parser = argparse.ArgumentParser()     parser.add_argument(         "--model-name"...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.grounding_dino.image_pro...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoImageProcessor`

Occurrences: 2

Context: ...nding_dino.image_processing_grounding_dino import GroundingDinoImageProcessor from transformers.models.grounding_dino.processin...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `GroundingDinoProcessor`

Occurrences: 3

Context: ...s.grounding_dino.processing_grounding_dino import GroundingDinoProcessor from transformers.models.mm_grounding_dino.config...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ... re  import requests import torch from PIL import Image  from transformers.models.bert.tokenization_bert ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `MMGroundingDinoConfig`

Occurrences: 6

Context: ...nding_dino.configuration_mm_grounding_dino import MMGroundingDinoConfig from transformers.models.mm_grounding_dino.modeli...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `MMGroundingDinoForObjectDetection`

Occurrences: 2

Context: ..._grounding_dino.modeling_mm_grounding_dino import MMGroundingDinoForObjectDetection from transformers.models.swin.configuration_swin ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...ransformers.models.swin.configuration_swin import SwinConfig   MODEL_NAME_TO_CHECKPOINT_URL_MAPPING = {     "m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   num_feature_levels = 5     else:         raise ValueError(             f"Model name: {model_name} is not su...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model-name",         required=True,  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import re  import requests import torch from PIL ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...   for key in expected:             torch.testing.assert_close(result[key], expected[key], atol=1e-3, rtol=1e-3)...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `attention_weights`

Occurrences: 2

Context: ..."encoder.layers.(\d+).self_attn.(sampling_offsets|attention_weights|value_proj|output_proj).(weight|bias)":    r"mode...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `b_pretrain_all`

Occurrences: 2

Context: ...ection/v3.0/mm_grounding_dino/grounding_dino_swin-b_pretrain_all/grounding_dino_swin-b_pretrain_all-f9818a7c.pth",...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `backbone_config`

Occurrences: 4

Context: ...` models are currently supported."         )      backbone_config = SwinConfig(         image_size=swin_image_size,...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 6

Context: ...                                  r"model.decoder.bbox_embed.\1.layers.0.\2",     r"decoder.bbox_head.reg_bran...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `bbox_head`

Occurrences: 16

Context: ...nhancer_layer.layer_norm_after.\2",     r"encoder.bbox_head.cls_branch.bias":                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `box_threshold`

Occurrences: 1

Context: ...,             model_inputs.input_ids,             box_threshold=0.4,             text_threshold=0.3,         )   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 3

Context: ...gDinoConfig, dict]:     # Load original state     checkpoint_url = MODEL_NAME_TO_CHECKPOINT_URL_MAPPING[model_name...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...                                  r"model.decoder.class_embed.\1.bias",     r"decoder.bbox_head.reg_branches.(\...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `cls_branch`

Occurrences: 1

Context: ...yer.layer_norm_after.\2",     r"encoder.bbox_head.cls_branch.bias":                                           ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `cls_branches`

Occurrences: 2

Context: ....\1.final_layer_norm.\2",     r"decoder.bbox_head.cls_branches.(\d+).bias":                                     ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `cls_or_reg`

Occurrences: 3

Context: ...ad.(cls|reg)_branches.(\d+).(.*)", k)             cls_or_reg = match.group(1)             layer_idx = int(matc...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `configuration_mm_grounding_dino`

Occurrences: 1

Context: ...cessor from transformers.models.mm_grounding_dino.configuration_mm_grounding_dino import MMGroundingDinoConfig from transformers.mo...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `configuration_swin`

Occurrences: 1

Context: ...oForObjectDetection from transformers.models.swin.configuration_swin import SwinConfig   MODEL_NAME_TO_CHECKPOINT_URL_...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `conv_encoder`

Occurrences: 12

Context: ...                                 r"model.backbone.conv_encoder.model.embeddings.patch_embeddings.projection.\1",...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `convert_mm_grounding_dino_checkpoint`

Occurrences: 2

Context: ..."]]     return image, text   @torch.no_grad() def convert_mm_grounding_dino_checkpoint(     model_name: str,     verify_outputs: bool,  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `convert_mm_to_hf_state`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def convert_mm_to_hf_state(original_state: dict, hf_cfg: MMGroundingDinoConf...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...rmers/models/siglip2/convert_siglip2_to_hf.py def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `correct_unfold_norm_order`

Occurrences: 2

Context: ...del/mmdet2groundingdino_swint.py#L15C1-L20C13 def correct_unfold_norm_order(x: torch.Tensor) -> torch.Tensor:     in_channel ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `correct_unfold_reduction_order`

Occurrences: 2

Context: ...odel/mmdet2groundingdino_swint.py#L8C1-L13C13 def correct_unfold_reduction_order(x: torch.Tensor) -> torch.Tensor:     out_channel...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...n_text_layer_norm.\2",     r"decoder.layers.(\d+).cross_attn.(sampling_offsets|attention_weights|value_proj|ou...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `cross_attn_text`

Occurrences: 3

Context: ...f_attn_layer_norm.\2",     r"decoder.layers.(\d+).cross_attn_text.attn.(query|key|value)_proj_(weight|bias)":      ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...x_head"):             num_decoder_layers = config.decoder_layers             match = re.match(r"bbox_head.(cls|reg...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `deformable_layer`

Occurrences: 5

Context: ...roj).(weight|bias)":    r"model.encoder.layers.\1.deformable_layer.self_attn.\2.\3",     r"encoder.layers.(\d+).norm...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `dn_query_generator`

Occurrences: 1

Context: ...move unused params         if (             k == "dn_query_generator.label_embedding.weight"             or k == "lang...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ze,         window_size=swin_window_size,         embed_dim=swin_embed_dim,         depths=swin_depths,      ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `enc_output`

Occurrences: 1

Context: ...                                          r"model.enc_output.\1",     r"memory_trans_norm.(weight|bias)":     ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `enc_output_norm`

Occurrences: 1

Context: ...                                          r"model.enc_output_norm.\1",     r"bbox_head.cls_branches.(\d+).bias":   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...proj).(weight|bias)":   r"model.decoder.layers.\1.encoder_attn.\2.\3",     r"decoder.layers.(\d+).norms.2.(weigh...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...                        r"model.decoder.layers.\1.encoder_attn_layer_norm.\2",     r"decoder.layers.(\d+).ffn.layers.0.0.(w...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_text`

Occurrences: 2

Context: ...                        r"model.decoder.layers.\1.encoder_attn_text.\2.\3",     r"decoder.layers.(\d+).cross_attn_tex...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_attn_text_layer_norm`

Occurrences: 1

Context: ...                        r"model.decoder.layers.\1.encoder_attn_text_layer_norm.\2",     r"decoder.layers.(\d+).cross_attn.(sampl...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_output_bbox_embed`

Occurrences: 3

Context: ...                                          r"model.encoder_output_bbox_embed.layers.0.\1",     r"encoder.bbox_head.reg_branch....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `encoder_output_class_embed`

Occurrences: 1

Context: ...                                          r"model.encoder_output_class_embed.bias",     r"encoder.bbox_head.reg_branch.0.(weig...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `extra_convs`

Occurrences: 7

Context: ...   r"model.input_proj_vision.\1.1.\2",     r"neck.extra_convs.(\d+).conv.(weight|bias)":                       ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...       r"model.encoder.layers.\1.deformable_layer.final_layer_norm.\2",     r"encoder.text_layers.(\d+).self_attn.at...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...mageProcessor()     txt_processor = BertTokenizer.from_pretrained("bert-base-uncased")     processor = GroundingDin...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `fusion_layer`

Occurrences: 10

Context: ...                        r"model.encoder.layers.\1.fusion_layer.vision_param",     r"encoder.fusion_layers.(\d+)....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `fusion_layers`

Occurrences: 10

Context: ....text_projection.\1",     # encoder     r"encoder.fusion_layers.(\d+).gamma_v":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `gamma_l`

Occurrences: 1

Context: ....vision_param",     r"encoder.fusion_layers.(\d+).gamma_l":                                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `gamma_v`

Occurrences: 1

Context: ...,     # encoder     r"encoder.fusion_layers.(\d+).gamma_v":                                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `get_mm_grounding_dino_config`

Occurrences: 2

Context: ...  r"bbox_embed.\1.layers.2.\2", } # fmt: on   def get_mm_grounding_dino_config(model_name: str) -> MMGroundingDinoConfig:     if...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `get_mm_grounding_dino_processor`

Occurrences: 2

Context: ...ture_levels,     )      return model_config   def get_mm_grounding_dino_processor() -> GroundingDinoProcessor:     img_processor = ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `grounding_dino`

Occurrences: 2

Context: ...ert import BertTokenizer from transformers.models.grounding_dino.image_processing_grounding_dino import GroundingD...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `grounding_dino_swin`

Occurrences: 16

Context: ....openmmlab.com/mmdetection/v3.0/mm_grounding_dino/grounding_dino_swin-t_pretrain_obj365_goldg/grounding_dino_swin-t_pre...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hf_cfg`

Occurrences: 6

Context: ... def convert_mm_to_hf_state(original_state: dict, hf_cfg: MMGroundingDinoConfig) -> dict:     original_sta...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hf_key`

Occurrences: 2

Context: ... for original_key in original_state_keys:         hf_key = original_to_hf_key_map[original_key]         hf...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hf_model`

Occurrences: 6

Context: ...Det/blob/96ec8c82a9d97b170db759e043afd5b81445d0f1/hf_model/mmdet2groundingdino_swint.py#L8C1-L13C13 def corr...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hf_processor`

Occurrences: 4

Context: ...eval()     hf_model.load_state_dict(hf_state)     hf_processor = get_mm_grounding_dino_processor()      # Verify...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hf_state`

Occurrences: 6

Context: ...rt_old_keys_to_new_keys(original_state_keys)      hf_state = {}     for original_key in original_state_keys:...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hidden_states_norms`

Occurrences: 1

Context: ...              r"model.backbone.conv_encoder.model.hidden_states_norms.stage\1.\2",     r"neck.convs.(\d+).conv.(weight|...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hub_url`

Occurrences: 4

Context: ...o_hub:         print("Pushing to hub...")         hub_url = f"{hub_user_name}/{model_name}"         hf_mode...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `hub_user_name`

Occurrences: 3

Context: ... verify_outputs: bool,     push_to_hub: bool,     hub_user_name: str, ) -> tuple[MMGroundingDinoConfig, dict]:   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `image_processing_grounding_dino`

Occurrences: 1

Context: ...Tokenizer from transformers.models.grounding_dino.image_processing_grounding_dino import GroundingDinoImageProcessor from transform...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `image_seperate`

Occurrences: 1

Context: ...del.embeddings.position_ids"             or k == "image_seperate.weight"             or k.startswith("lmm")       ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...     )      backbone_config = SwinConfig(         image_size=swin_image_size,         window_size=swin_window_...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `image_url`

Occurrences: 2

Context: ... return hf_state   def prepare_test_inputs():     image_url = "http://images.cocodataset.org/val2017/00000003...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `img_processor`

Occurrences: 2

Context: ...g_dino_processor() -> GroundingDinoProcessor:     img_processor = GroundingDinoImageProcessor()     txt_processor...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `in_channel`

Occurrences: 6

Context: ...: torch.Tensor) -> torch.Tensor:     out_channel, in_channel = x.shape     x = x.reshape(out_channel, in_chann...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...tswith("encoder"):             if "self_attn.attn.in_proj" in k:                 q_param, k_param, v_param ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...          model_outputs,             model_inputs.input_ids,             box_threshold=0.4,             text_...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `input_proj_vision`

Occurrences: 4

Context: ...                                          r"model.input_proj_vision.\1.0.\2",     r"neck.convs.(\d+).gn.(weight|bias)...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `k_param`

Occurrences: 6

Context: ...  elif "w_msa.qkv" in k:                 q_param, k_param, v_param = new_state_dict.pop(k).chunk(3)        ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `l_pretrain_all`

Occurrences: 2

Context: ...ection/v3.0/mm_grounding_dino/grounding_dino_swin-l_pretrain_all/grounding_dino_swin-l_pretrain_all-56d69e78.pth",...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `l_proj`

Occurrences: 1

Context: ..._text.\2",     r"encoder.fusion_layers.(\d+).attn.l_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `label_embedding`

Occurrences: 1

Context: ...        if (             k == "dn_query_generator.label_embedding.weight"             or k == "language_model.langu...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `language_backbone`

Occurrences: 2

Context: ...1.1.\2",     # text backbone     r"language_model.language_backbone.body.model.(.*)":                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...t_proj_vision.\1.1.\2",     # text backbone     r"language_model.language_backbone.body.model.(.*)":              ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...          cls_or_reg = match.group(1)             layer_idx = int(match.group(2))             suffix = match....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...                                  r"model.decoder.layer_norm.\1",     r"decoder.ref_point_head.layers.(\d+).(w...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_after`

Occurrences: 1

Context: ...    r"model.encoder.layers.\1.text_enhancer_layer.layer_norm_after.\2",     r"encoder.bbox_head.cls_branch.bias":   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_before`

Occurrences: 1

Context: ...    r"model.encoder.layers.\1.text_enhancer_layer.layer_norm_before.\2",     r"encoder.text_layers.(\d+).ffn.layers.0...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_l`

Occurrences: 1

Context: ...ision_proj.\2",     r"encoder.fusion_layers.(\d+).layer_norm_l.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_text`

Occurrences: 1

Context: ...           r"model.encoder.layers.\1.fusion_layer.layer_norm_text.\2",     r"encoder.fusion_layers.(\d+).attn.l_pro...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_v`

Occurrences: 1

Context: ...er.text_param",     r"encoder.fusion_layers.(\d+).layer_norm_v.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layer_norm_vision`

Occurrences: 1

Context: ...           r"model.encoder.layers.\1.fusion_layer.layer_norm_vision.\2",     r"encoder.fusion_layers.(\d+).attn.v_pro...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...ne.conv_encoder.model.encoder.layers.\1.blocks.\2.layernorm_after.\3",     r"backbone.stages.(\d+).blocks.(\d+).ffn...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...ne.conv_encoder.model.encoder.layers.\1.blocks.\2.layernorm_before.\3",     r"backbone.stages.(\d+).blocks.(\d+).att...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `level_embed`

Occurrences: 2

Context: ...der.bbox_embed.\1.layers.2.\2",     # other     r"level_embed":                                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `llmdet_base`

Occurrences: 2

Context: ...LLMDet/resolve/main/tiny.pth?download=true",     "llmdet_base": "https://huggingface.co/fushh7/LLMDet/resolve/m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `llmdet_large`

Occurrences: 2

Context: ...LLMDet/resolve/main/base.pth?download=true",     "llmdet_large": "https://huggingface.co/fushh7/LLMDet/resolve/m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `llmdet_tiny`

Occurrences: 2

Context: ...ding_dino_swin-l_pretrain_all-56d69e78.pth",     "llmdet_tiny": "https://huggingface.co/fushh7/LLMDet/resolve/m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...inoForObjectDetection(hf_cfg).eval()     hf_model.load_state_dict(hf_state)     hf_processor = get_mm_grounding_din...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...int from: {checkpoint_url}")     ckpt = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     mm_state ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     mm_state = ckpt["state_dict"]      # C...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `memory_trans_fc`

Occurrences: 1

Context: ... r"model.query_position_embeddings.weight",     r"memory_trans_fc.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `memory_trans_norm`

Occurrences: 1

Context: ...                    r"model.enc_output.\1",     r"memory_trans_norm.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `mm_grounding_dino`

Occurrences: 10

Context: ...t GroundingDinoProcessor from transformers.models.mm_grounding_dino.configuration_mm_grounding_dino import MMGroundin...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `mm_grounding_dino_base_all`

Occurrences: 2

Context: ...-b_pretrain_obj365_goldg_v3de-f83eef00.pth",     "mm_grounding_dino_base_all": "https://download.openmmlab.com/mmdetection/v3....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `mm_grounding_dino_large_all`

Occurrences: 2

Context: ..._swin-l_pretrain_obj365_goldg-34dcdc53.pth",     "mm_grounding_dino_large_all": "https://download.openmmlab.com/mmdetection/v3....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `mm_state`

Occurrences: 2

Context: ..._from_url(checkpoint_url, map_location="cpu")     mm_state = ckpt["state_dict"]      # Create hf model and p...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...       out_features=swin_out_features,     )      model_config = MMGroundingDinoConfig(         backbone_config=...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...      image, text = prepare_test_inputs()         model_inputs = hf_processor(images=image, text=text, return_te...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...", } # fmt: on   def get_mm_grounding_dino_config(model_name: str) -> MMGroundingDinoConfig:     if "tiny" in ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...es=image, text=text, return_tensors="pt")         model_outputs = hf_model(**model_inputs)         results = hf_p...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `modeling_mm_grounding_dino`

Occurrences: 1

Context: ...Config from transformers.models.mm_grounding_dino.modeling_mm_grounding_dino import MMGroundingDinoForObjectDetection from tra...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `new_key`

Occurrences: 4

Context: ...f layer_idx < num_decoder_layers:                 new_key = f"decoder.bbox_head.{cls_or_reg}_branches.{laye...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 29

Context: ...ad parameters for decoder and encoder     """     new_state_dict = state_dict.copy()     for k in state_dict:     ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..."cat", "remote"]]     return image, text   @torch.no_grad() def convert_mm_grounding_dino_checkpoint(     m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `num_decoder_layers`

Occurrences: 2

Context: ...      elif k.startswith("bbox_head"):             num_decoder_layers = config.decoder_layers             match = re.ma...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `num_feature_levels`

Occurrences: 5

Context: ...features = ["stage2", "stage3", "stage4"]         num_feature_levels = 4     elif "base" in model_name:         swin_i...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...in_embed_dim,         depths=swin_depths,         num_heads=swin_num_heads,         out_features=swin_out_fea...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `num_normal_convs`

Occurrences: 3

Context: ...lif k.startswith("neck.extra_convs"):             num_normal_convs = len(config.backbone_config.out_indices)        ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `original_key`

Occurrences: 3

Context: ...s(original_state_keys)      hf_state = {}     for original_key in original_state_keys:         hf_key = original...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `original_state`

Occurrences: 5

Context: ...  return output_dict   def convert_mm_to_hf_state(original_state: dict, hf_cfg: MMGroundingDinoConfig) -> dict:   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `original_state_keys`

Occurrences: 3

Context: ... preprocess_old_state(original_state, hf_cfg)     original_state_keys = list(original_state.keys())     original_to_hf_...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `original_to_hf_key_map`

Occurrences: 2

Context: ...inal_state_keys = list(original_state.keys())     original_to_hf_key_map = convert_old_keys_to_new_keys(original_state_key...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_channel`

Occurrences: 3

Context: ...ction_order(x: torch.Tensor) -> torch.Tensor:     out_channel, in_channel = x.shape     x = x.reshape(out_chann...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...depths,         num_heads=swin_num_heads,         out_features=swin_out_features,     )      model_config = MMGr...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...    num_normal_convs = len(config.backbone_config.out_indices)             if "gn" in k:                 match ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_l_proj`

Occurrences: 1

Context: ..._proj.\2",     r"encoder.fusion_layers.(\d+).attn.out_l_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...",     r"encoder.text_layers.(\d+).self_attn.attn.out_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_text_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.out_text_proj.\2",     r"encoder.layers.(\d+).self_attn.(sampli...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_v_proj`

Occurrences: 1

Context: ..._proj.\2",     r"encoder.fusion_layers.(\d+).attn.out_v_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `out_vision_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.out_vision_proj.\2",     r"encoder.fusion_layers.(\d+).layer_norm...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...tn.(sampling_offsets|attention_weights|value_proj|output_proj).(weight|bias)":    r"model.encoder.layers.\1.def...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...: {hub_url}.")      return hf_cfg, hf_state   def parse_args():     parser = argparse.ArgumentParser()     par...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ..._MAPPING = {     # vision backbone     r"backbone.patch_embed.projection.(weight|bias)":                       ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...   r"model.backbone.conv_encoder.model.embeddings.patch_embeddings.projection.\1",     r"backbone.patch_embed.norm.(...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...age_model.language_backbone.body.model.embeddings.position_ids"             or k == "image_seperate.weight"     ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 1

Context: ...el(**model_inputs)         results = hf_processor.post_process_grounded_object_detection(             model_outputs,             model_inp...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `prepare_test_inputs`

Occurrences: 2

Context: ...tate.pop(original_key)      return hf_state   def prepare_test_inputs():     image_url = "http://images.cocodataset.org...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `preprocess_old_state`

Occurrences: 2

Context: ...     x = x.reshape(in_channel)     return x   def preprocess_old_state(state_dict: dict, config: MMGroundingDinoConfig) ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `processing_grounding_dino`

Occurrences: 1

Context: ...Processor from transformers.models.grounding_dino.processing_grounding_dino import GroundingDinoProcessor from transformers.m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...   model_name: str,     verify_outputs: bool,     push_to_hub: bool,     hub_user_name: str, ) -> tuple[MMGroun...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `q_param`

Occurrences: 6

Context: ...           elif "w_msa.qkv" in k:                 q_param, k_param, v_param = new_state_dict.pop(k).chunk(3...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `query_embedding`

Occurrences: 1

Context: ...                      r"model.level_embed",     r"query_embedding.weight":                                         ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...                                          r"model.query_position_embeddings.weight",     r"memory_trans_fc.(weight|bias)":   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `ref_point_head`

Occurrences: 2

Context: ...    r"model.decoder.layer_norm.\1",     r"decoder.ref_point_head.layers.(\d+).(weight|bias)":                     ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `reference_points_head`

Occurrences: 1

Context: ...                                  r"model.decoder.reference_points_head.layers.\1.\2",     r"decoder.layers.(\d+).self_at...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `reg_branch`

Occurrences: 3

Context: ...output_class_embed.bias",     r"encoder.bbox_head.reg_branch.0.(weight|bias)":                                ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `reg_branches`

Occurrences: 6

Context: ...der.class_embed.\1.bias",     r"decoder.bbox_head.reg_branches.(\d+).0.(weight|bias)":                          ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `region_connector`

Occurrences: 1

Context: ...rtswith("connector")             or k.startswith("region_connector")             or k.startswith("ref_point_head")  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `relative_position_bias_table`

Occurrences: 1

Context: ... r"backbone.stages.(\d+).blocks.(\d+).attn.w_msa.(relative_position_bias_table|relative_position_index)":        r"model.backbon...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `relative_position_index`

Occurrences: 1

Context: ...ks.(\d+).attn.w_msa.(relative_position_bias_table|relative_position_index)":        r"model.backbone.conv_encoder.model.enc...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...er the License. import argparse import re  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...el_inputs = hf_processor(images=image, text=text, return_tensors="pt")         model_outputs = hf_model(**model_in...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `sampling_offsets`

Occurrences: 2

Context: ...t_proj.\2",     r"encoder.layers.(\d+).self_attn.(sampling_offsets|attention_weights|value_proj|output_proj).(weight...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...ttn.out_text_proj.\2",     r"encoder.layers.(\d+).self_attn.(sampling_offsets|attention_weights|value_proj|ou...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...       r"model.encoder.layers.\1.deformable_layer.self_attn_layer_norm.\2",     r"encoder.layers.(\d+).ffn.layers.0.0.(w...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ..._channel)     return x   def preprocess_old_state(state_dict: dict, config: MMGroundingDinoConfig) -> dict:   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...siglip2_to_hf.py def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This function should ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...     parser.add_argument("--push-to-hub", action="store_true", help="Whether to push model to hub or not.")   ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_depths`

Occurrences: 4

Context: ...ndow_size = 7         swin_embed_dim = 96         swin_depths = (2, 2, 6, 2)         swin_num_heads = (3, 6, 12...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_embed_dim`

Occurrences: 4

Context: ...e_size = 224         swin_window_size = 7         swin_embed_dim = 96         swin_depths = (2, 2, 6, 2)         s...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_image_size`

Occurrences: 4

Context: ...gDinoConfig:     if "tiny" in model_name:         swin_image_size = 224         swin_window_size = 7         swin_e...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_num_heads`

Occurrences: 4

Context: ...m = 96         swin_depths = (2, 2, 6, 2)         swin_num_heads = (3, 6, 12, 24)         swin_out_features = ["st...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_out_features`

Occurrences: 4

Context: ...)         swin_num_heads = (3, 6, 12, 24)         swin_out_features = ["stage2", "stage3", "stage4"]         num_feat...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `swin_window_size`

Occurrences: 4

Context: ...model_name:         swin_image_size = 224         swin_window_size = 7         swin_embed_dim = 96         swin_dept...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_backbone`

Occurrences: 1

Context: ...                                          r"model.text_backbone.\1",     r"text_feat_map.(weight|bias)":         ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_enhancer_layer`

Occurrences: 6

Context: ...                        r"model.encoder.layers.\1.text_enhancer_layer.self_attn.\2.\3",     r"encoder.text_layers.(\d+)...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_feat_map`

Occurrences: 1

Context: ...                 r"model.text_backbone.\1",     r"text_feat_map.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_layers`

Occurrences: 6

Context: ...ormable_layer.final_layer_norm.\2",     r"encoder.text_layers.(\d+).self_attn.attn.(query|key|value)_proj_(weig...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_param`

Occurrences: 1

Context: ...           r"model.encoder.layers.\1.fusion_layer.text_param",     r"encoder.fusion_layers.(\d+).layer_norm_v....

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.text_proj.\2",     r"encoder.fusion_layers.(\d+).attn.value...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_projection`

Occurrences: 1

Context: ...                                          r"model.text_projection.\1",     # encoder     r"encoder.fusion_layers.(\...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `text_threshold`

Occurrences: 1

Context: ...t_ids,             box_threshold=0.4,             text_threshold=0.3,         )         result = results[0]       ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `tokenization_bert`

Occurrences: 1

Context: ...m PIL import Image  from transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.gro...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `torch`

Occurrences: 30

Context: ...import argparse import re  import requests import torch from PIL import Image  from transformers.models.b...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...requests import torch from PIL import Image  from transformers.models.bert.tokenization_bert import BertTokenize...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.bert.tokenization_bert`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers.models.bert.tokenization_bert import BertTokenizer from transformers.models.gro...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.grounding_dino.image_processing_grounding_dino`

Occurrences: 1

Context: ....bert.tokenization_bert import BertTokenizer from transformers.models.grounding_dino.image_processing_grounding_dino import GroundingDinoImageProcessor from transform...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.grounding_dino.processing_grounding_dino`

Occurrences: 1

Context: ...ding_dino import GroundingDinoImageProcessor from transformers.models.grounding_dino.processing_grounding_dino import GroundingDinoProcessor from transformers.m...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.mm_grounding_dino.configuration_mm_grounding_dino`

Occurrences: 1

Context: ...grounding_dino import GroundingDinoProcessor from transformers.models.mm_grounding_dino.configuration_mm_grounding_dino import MMGroundingDinoConfig from transformers.mo...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.mm_grounding_dino.modeling_mm_grounding_dino`

Occurrences: 1

Context: ..._grounding_dino import MMGroundingDinoConfig from transformers.models.mm_grounding_dino.modeling_mm_grounding_dino import MMGroundingDinoForObjectDetection from tra...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `transformers.models.swin.configuration_swin`

Occurrences: 1

Context: ...ino import MMGroundingDinoForObjectDetection from transformers.models.swin.configuration_swin import SwinConfig   MODEL_NAME_TO_CHECKPOINT_URL_...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `txt_processor`

Occurrences: 2

Context: ...img_processor = GroundingDinoImageProcessor()     txt_processor = BertTokenizer.from_pretrained("bert-base-uncase...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `v_param`

Occurrences: 6

Context: ..._msa.qkv" in k:                 q_param, k_param, v_param = new_state_dict.pop(k).chunk(3)                 ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ision.\2",     r"encoder.fusion_layers.(\d+).attn.v_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...d+).self_attn.(sampling_offsets|attention_weights|value_proj|output_proj).(weight|bias)":    r"model.encoder.l...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `values_l_proj`

Occurrences: 1

Context: ..._proj.\2",     r"encoder.fusion_layers.(\d+).attn.values_l_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `values_text_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.values_text_proj.\2",     r"encoder.fusion_layers.(\d+).attn.out_l...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `values_v_proj`

Occurrences: 1

Context: ..._proj.\2",     r"encoder.fusion_layers.(\d+).attn.values_v_proj.(weight|bias)":                                  ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `values_vision_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.values_vision_proj.\2",     r"encoder.fusion_layers.(\d+).attn.out_v...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `verify_outputs`

Occurrences: 3

Context: ...ounding_dino_checkpoint(     model_name: str,     verify_outputs: bool,     push_to_hub: bool,     hub_user_name: ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `vision_param`

Occurrences: 1

Context: ...           r"model.encoder.layers.\1.fusion_layer.vision_param",     r"encoder.fusion_layers.(\d+).gamma_l":    ...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `vision_proj`

Occurrences: 1

Context: ...      r"model.encoder.layers.\1.fusion_layer.attn.vision_proj.\2",     r"encoder.fusion_layers.(\d+).attn.value...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `w_msa`

Occurrences: 4

Context: ...1",     r"backbone.stages.(\d+).blocks.(\d+).attn.w_msa.(relative_position_bias_table|relative_position_i...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...nfig(         image_size=swin_image_size,         window_size=swin_window_size,         embed_dim=swin_embed_di...

[View in documentation](convert_mm_grounding_dino_to_hf.py_docs.md)

