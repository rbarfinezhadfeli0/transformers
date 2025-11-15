# Keywords: convert_florence2_original_pytorch_to_hf.py

**File**: `src/transformers/models/florence2/convert_florence2_original_pytorch_to_hf.py`
**Keywords extracted**: 83

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...ict  import torch  from transformers import (     AddedToken,     AutoConfig,     AutoModelForCausalLM,     Au...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_model_id...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...h  from transformers import (     AddedToken,     AutoConfig,     AutoModelForCausalLM,     AutoProcessor,    ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...en,     AutoConfig,     AutoModelForCausalLM,     AutoProcessor,     Florence2Config,     Florence2ForConditional...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Microsoft and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ... License. import argparse from collections import OrderedDict  import torch  from transformers import (     Add...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--hf_model_id",         default="micros...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...oken_id = tokenizer.encode(tokenizer.image_token, add_special_tokens=False)[0]     tokenizer.extra_special_tokens = {"...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...  tokenizer.image_token = "<image>"     tokenizer.add_tokens(AddedToken(tokenizer.image_token, special=True, n...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `area_threshold`

Occurrences: 1

Context: ...><loc_(\d+)><loc_(\d+)><loc_(\d+)>",             "area_threshold": 0.0,         },         "phrase_grounding": {  ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse from collections import OrderedDict  import torch...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ..._id, trust_remote_code=True, dtype=torch.float16, attn_implementation="eager"     )     hf_processor = AutoProcessor.fr...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `banned_grounding_tokens`

Occurrences: 1

Context: ...    },         "phrase_grounding": {             "banned_grounding_tokens": [                 "it",                 "I",   ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `block_idx`

Occurrences: 69

Context: ...eturn convs   def vision_spatial_block(stage_idx, block_idx):     """     The function helps in renaming visi...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `channel_attn`

Occurrences: 10

Context: ...ower.blocks.{stage_idx}.{block_idx}.channel_block.channel_attn.norm.weight",             f"model.vision_tower.bl...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `channel_block`

Occurrences: 50

Context: ...   cnt: count of blocks in each stage     """     channel_block = []     channel_block.append(         (         ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `collections`

Occurrences: 1

Context: ...mitations under the License. import argparse from collections import OrderedDict  import torch  from transforme...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `column_embeddings`

Occurrences: 2

Context: ...or.append(         (             "image_pos_embed.column_embeddings.weight",             "model.multi_modal_projector...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...nce2Processor,     Florence2VisionConfig, )   def convert_config(original_config: dict):     new_config = Florence...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `convert_florence2_checkpoint`

Occurrences: 2

Context: ...ight"))     return language_state_dict_keys   def convert_florence2_checkpoint(hf_model_id, pytorch_dump_folder, output_hub_path...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `description_with_bboxes`

Occurrences: 1

Context: ...  ],         },         "pure_text": {},         "description_with_bboxes": {},         "description_with_polygons": {},   ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `description_with_bboxes_or_polygons`

Occurrences: 1

Context: ...   "polygons": {},         "bboxes": {},         "description_with_bboxes_or_polygons": {},     }     processor = Florence2Processor(  ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `description_with_polygons`

Occurrences: 1

Context: ...,         "description_with_bboxes": {},         "description_with_polygons": {},         "polygons": {},         "bboxes": {...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `dim_embed`

Occurrences: 1

Context: ...2VisionConfig(         embed_dim=original_config["dim_embed"],         max_temporal_embeddings=original_confi...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...:     new_config = Florence2VisionConfig(         embed_dim=original_config["dim_embed"],         max_tempora...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...token, add_special_tokens=False)[0]     tokenizer.extra_special_tokens = {"image_token": "<image>"}      post_processor_...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ce checkpoint     """      hf_config = AutoConfig.from_pretrained(hf_model_id, trust_remote_code=True)     hf_model...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `hf_config`

Occurrences: 3

Context: ...checkpoint to huggingface checkpoint     """      hf_config = AutoConfig.from_pretrained(hf_model_id, trust_r...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `hf_model`

Occurrences: 2

Context: ...etrained(hf_model_id, trust_remote_code=True)     hf_model = AutoModelForCausalLM.from_pretrained(         h...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `hf_model_id`

Occurrences: 6

Context: ...tate_dict_keys   def convert_florence2_checkpoint(hf_model_id, pytorch_dump_folder, output_hub_path):     """  ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `hf_processor`

Occurrences: 3

Context: ...ch.float16, attn_implementation="eager"     )     hf_processor = AutoProcessor.from_pretrained(hf_model_id, trus...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `huggingface_weights`

Occurrences: 3

Context: ...etrained(hf_model_id, trust_remote_code=True)     huggingface_weights = OrderedDict()     list_of_state_dict = []      ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_pos_embed`

Occurrences: 3

Context: ...gs"],         max_pos_embeddings=original_config["image_pos_embed"]["max_pos_embeddings"],         **original_confi...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_position_embed`

Occurrences: 2

Context: ...weight",             "model.multi_modal_projector.image_position_embed.row_embeddings.weight",         )     )     proje...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... = OrderedDict()     list_of_state_dict = []      image_processor = hf_processor.image_processor      tokenizer = h...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_proj_norm`

Occurrences: 4

Context: ...image_projection.weight"))     projector.append(("image_proj_norm.weight", "model.multi_modal_projector.image_proj_...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_projection`

Occurrences: 3

Context: ...    """     projector = []     projector.append(("image_projection", "model.multi_modal_projector.image_projection.w...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_token`

Occurrences: 4

Context: ... tokenizer = hf_processor.tokenizer     tokenizer.image_token = "<image>"     tokenizer.add_tokens(AddedToken(t...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...alized=False), special_tokens=True)     tokenizer.image_token_id = tokenizer.encode(tokenizer.image_token, add_spe...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `language_model`

Occurrences: 6

Context: ...mbed",         )     )     return projector   def language_model(state_dict):     language_state_dict_keys = []   ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `language_state_dict_keys`

Occurrences: 4

Context: ...n projector   def language_model(state_dict):     language_state_dict_keys = []     for key in state_dict.keys():         if...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `list_of_state_dict`

Occurrences: 16

Context: ...True)     huggingface_weights = OrderedDict()     list_of_state_dict = []      image_processor = hf_processor.image_pr...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...   if key.startswith("language_model.model") and "lm_head" not in key:             new_key = key.replace("l...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orence2ForConditionalGeneration(config)     model.load_state_dict(huggingface_weights, strict=True, assign=True)   ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `max_pos_embeddings`

Occurrences: 2

Context: ...l_embedding"]["max_temporal_embeddings"],         max_pos_embeddings=original_config["image_pos_embed"]["max_pos_embed...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `max_temporal_embeddings`

Occurrences: 2

Context: ...  embed_dim=original_config["dim_embed"],         max_temporal_embeddings=original_config["visual_temporal_embedding"]["max...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...nfig.text_config.__dict__     if text_config.get("model_type") == "florence2_language":         text_config["m...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 8

Context: ...",         )     )     return channel_block   def multi_modal_projector():     """     Function helps in renaming final c...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ...   def convert_config(original_config: dict):     new_config = Florence2VisionConfig(         embed_dim=origin...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...del.model") and "lm_head" not in key:             new_key = key.replace("language_model.model.", "model.lan...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `original_config`

Occurrences: 5

Context: ...    Florence2VisionConfig, )   def convert_config(original_config: dict):     new_config = Florence2VisionConfig(  ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `original_weights`

Occurrences: 4

Context: ...+ vision_channel_block(stage_idx, block_idx)      original_weights = hf_model.state_dict()     list_of_state_dict = ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 6

Context: ...nce2_checkpoint(hf_model_id, pytorch_dump_folder, output_hub_path):     """     Function to convert the microsoft f...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...e model and pad to 64 for performance reasons     pad_shape = 64     model.resize_token_embeddings(len(tokeni...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...of the converted model",     )      args = parser.parse_args()     convert_florence2_checkpoint(args.hf_model_...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `phrase_grounding`

Occurrences: 1

Context: ...       "area_threshold": 0.0,         },         "phrase_grounding": {             "banned_grounding_tokens": [     ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `pos_idx_to_embed`

Occurrences: 2

Context: ...end(         (             "visual_temporal_embed.pos_idx_to_embed",             "model.multi_modal_projector.visual...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `post_processor_config`

Occurrences: 3

Context: ..._special_tokens = {"image_token": "<image>"}      post_processor_config = {         "ocr": {             "pattern": r"(.+...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `pure_text`

Occurrences: 1

Context: ...      "a set",             ],         },         "pure_text": {},         "description_with_bboxes": {},     ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...mp_folder)      if output_hub_path:         model.push_to_hub(output_hub_path)         processor.push_to_hub(ou...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 4

Context: ...s   def convert_florence2_checkpoint(hf_model_id, pytorch_dump_folder, output_hub_path):     """     Function to conver...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...vert.",     )     parser.add_argument(         "--pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ... performance reasons     pad_shape = 64     model.resize_token_embeddings(len(tokenizer), pad_shape)      if pytorch_dump_f...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `row_embeddings`

Occurrences: 2

Context: ...or.append(         (             "image_pos_embed.row_embeddings.weight",             "model.multi_modal_projector...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...shape)      if pytorch_dump_folder:         model.save_pretrained(pytorch_dump_folder)         processor.save_pretr...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `spatial_block`

Occurrences: 50

Context: ...   cnt: count of blocks in each stage     """     spatial_block = []     spatial_block.append(         (         ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...zer.image_token, special=True, normalized=False), special_tokens=True)     tokenizer.image_token_id = tokenizer.en...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `stage_idx`

Occurrences: 71

Context: ...    )     return convs   def vision_spatial_block(stage_idx, block_idx):     """     The function helps in re...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...)     )     return projector   def language_model(state_dict):     language_state_dict_keys = []     for key i...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...vert_config(hf_config.vision_config.__dict__)     text_config = hf_config.text_config.__dict__     if text_conf...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...face_weights, strict=True, assign=True)     model.tie_weights()     # We add an image token so we resize the mo...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...parse from collections import OrderedDict  import torch  from transformers import (     AddedToken,     A...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ollections import OrderedDict  import torch  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ..._config = AutoConfig.from_pretrained(hf_model_id, trust_remote_code=True)     hf_model = AutoModelForCausalLM.from_pr...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `vision_channel_block`

Occurrences: 2

Context: ...",         )     )     return spatial_block   def vision_channel_block(stage_idx, block_idx):     """     The function h...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...processor_config=post_processor_config     )      vision_config = convert_config(hf_config.vision_config.__dict__...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `vision_conv_embeddings`

Occurrences: 2

Context: ...iginal_config,     )      return new_config   def vision_conv_embeddings(idx):     """     The function helps in renaming ...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `vision_spatial_block`

Occurrences: 2

Context: ...orm.bias",         )     )     return convs   def vision_spatial_block(stage_idx, block_idx):     """     The function h...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 72

Context: ...vs = []     convs.append(         (             f"vision_tower.convs.{idx}.proj.weight",             f"model.vis...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `visual_temporal_embed`

Occurrences: 2

Context: ...   )     projector.append(         (             "visual_temporal_embed.pos_idx_to_embed",             "model.multi_modal...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `visual_temporal_embedding`

Occurrences: 1

Context: ...         max_temporal_embeddings=original_config["visual_temporal_embedding"]["max_temporal_embeddings"],         max_pos_emb...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

### `window_attn`

Occurrences: 10

Context: ...ower.blocks.{stage_idx}.{block_idx}.spatial_block.window_attn.norm.weight",             f"model.vision_tower.bl...

[View in documentation](convert_florence2_original_pytorch_to_hf.py_docs.md)

