# Keywords: convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/data2vec/convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...] = index   def get_args():     parser = argparse.ArgumentParser(         "Convert Data2VecVision to HF for image ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `BeitImageProcessor`

Occurrences: 2

Context: ...port create_model  from transformers import (     BeitImageProcessor,     Data2VecVisionConfig,     Data2VecVisionForI...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from timm.models import create_model  from transf...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...e[0] != dst_patch_shape[1]:                 raise NotImplementedError()      load_state_dict(model, checkpoint_model, p...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...and pretraining", add_help=False     )     parser.add_argument("--hf_checkpoint_name", type=str)     parser.add_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_help`

Occurrences: 1

Context: ... to HF for image classification and pretraining", add_help=False     )     parser.add_argument("--hf_checkpo...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `all_keys`

Occurrences: 2

Context: ... model_key = {model_key}")             break      all_keys = list(checkpoint_model.keys())     for key in al...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...#!/usr/bin/env python3 import argparse import json  import torch from huggingface_hub im...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `auxiliary_head`

Occurrences: 4

Context: ..."decode_head.classifier.bias"),                 ("auxiliary_head.conv_seg.weight", "auxiliary_head.classifier.weig...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `beit_checkpoint`

Occurrences: 7

Context: ...p="images input size")     parser.add_argument("--beit_checkpoint", default="", help="beit checkpoint")      return...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_model`

Occurrences: 6

Context: ...int(f"Load ckpt from {args.beit_checkpoint}")     checkpoint_model = None     for model_key in ("model", "module"): ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...ame_keys.extend(         [             (f"{prefix}cls_token", f"{hf_prefix}embeddings.cls_token"),           ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_seg`

Occurrences: 4

Context: ...tend(             [                 ("decode_head.conv_seg.weight", "decode_head.classifier.weight"),       ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 2

Context: ...oad from PIL import Image from timm.models import create_model  from transformers import (     BeitImageProcesso...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...eClassification,     Data2VecVisionModel, )   def create_rename_keys(config, has_lm_head=False, is_semantic=False, hf_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `decode_head`

Occurrences: 4

Context: ...name_keys.extend(             [                 ("decode_head.conv_seg.weight", "decode_head.classifier.weight"...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...ssor = BeitImageProcessor(size=config.image_size, do_center_crop=False)     image = Image.open("../../../../tests/...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_num_pos`

Occurrences: 1

Context: ... num_attn_heads = rel_pos_bias.size()             dst_num_pos, _ = model.state_dict()[key].size()             d...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `dst_patch_shape`

Occurrences: 3

Context: ...s, _ = model.state_dict()[key].size()             dst_patch_shape = model.patch_embed.patch_shape             if ds...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `error_msgs`

Occurrences: 4

Context: ...ng_keys = []         unexpected_keys = []         error_msgs = []         # copy state_dict so _load_from_stat...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fc_norm`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("fc_norm.weight", f"{hf_prefix}pooler.layernorm.weight"), ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `finetuned_base`

Occurrences: 1

Context: ...o_pytorch.py \     #          --beit_checkpoint ./finetuned_base.pt \     #          --hf_checkpoint_name "./data2...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `finetuned_large`

Occurrences: 1

Context: ...o_pytorch.py \     #          --beit_checkpoint ./finetuned_large.pt \     #          --hf_checkpoint_name "./data2...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...da because otherwise they are renamed when using .from_pretrained         gamma_1 = state_dict.pop(f"{prefix}blocks...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_args`

Occurrences: 2

Context: ...ative_position_index"             ] = index   def get_args():     parser = argparse.ArgumentParser(         ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `has_lm_head`

Occurrences: 10

Context: ...ecVisionModel, )   def create_rename_keys(config, has_lm_head=False, is_semantic=False, hf_prefix="data2vec."):...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_checkpoint_name`

Occurrences: 10

Context: ..., add_help=False     )     parser.add_argument("--hf_checkpoint_name", type=str)     parser.add_argument("--input_size...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt json  import torch from huggingface_hub import hf_hub_download from PIL import Image from timm.models import cre...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ...Data2VecVision model     if is_finetuned:         hf_model = Data2VecVisionForImageClassification(config)   ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_model_output`

Occurrences: 3

Context: ...VecVision model     with torch.no_grad():         hf_model_output = hf_model(pixel_values)      hf_output = hf_mode...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_output`

Occurrences: 3

Context: ...    hf_model_output = hf_model(pixel_values)      hf_output = hf_model_output.logits if is_finetuned else hf_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_prefix`

Occurrences: 35

Context: ...eys(config, has_lm_head=False, is_semantic=False, hf_prefix="data2vec."):     prefix = "backbone." if is_sema...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{hf_prefix}enco...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...n3 import argparse import json  import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_key`

Occurrences: 2

Context: ...eys:             keep_flag = True             for ignore_key in ignore_missing.split("|"):                 if ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_missing`

Occurrences: 2

Context: ...def load_state_dict(model, state_dict, prefix="", ignore_missing="relative_position_index"):         missing_keys ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ignore_missing_keys`

Occurrences: 4

Context: ...x=prefix)          warn_missing_keys = []         ignore_missing_keys = []         for key in missing_keys:            ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...rig_model.eval()      # 3. Forward Beit model     image_processor = BeitImageProcessor(size=config.image_size, do_c...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ... image_processor = BeitImageProcessor(size=config.image_size, do_center_crop=False)     image = Image.open(".....

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...lse ""         # queries, keys and values         in_proj_weight = state_dict.pop(f"{prefix}blocks.{i}.attn.qkv.we...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_scale`

Occurrences: 1

Context: ...       "use_mean_pooling": True,                 "init_scale": 0.001,                 "use_rel_pos_bias": True...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `init_values`

Occurrences: 1

Context: ... True,         "use_abs_pos_emb": False,         "init_values": 0.1,     }      if is_finetuned:         model_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...point_name", type=str)     parser.add_argument("--input_size", default=224, type=int, help="images input size"...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...         config.hidden_size = 1024         config.intermediate_size = 4096         config.num_hidden_layers = 24     ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_finetuned`

Occurrences: 9

Context: ...n parser.parse_args()   def load_beit_model(args, is_finetuned, is_large):     def load_state_dict(model, state_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_large`

Occurrences: 5

Context: ..._args()   def load_beit_model(args, is_finetuned, is_large):     def load_state_dict(model, state_dict, pref...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `is_semantic`

Occurrences: 5

Context: ...def create_rename_keys(config, has_lm_head=False, is_semantic=False, hf_prefix="data2vec."):     prefix = "back...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...#!/usr/bin/env python3 import argparse import json  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `keep_flag`

Occurrences: 3

Context: ...= []         for key in missing_keys:             keep_flag = True             for ignore_key in ignore_missi...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...utput.logits if is_finetuned else hf_model_output.last_hidden_state      # 6. Compare     max_absolute_diff = torch.m...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...{i}.norm2.weight", f"{hf_prefix}encoder.layer.{i}.layernorm_after.weight")         )         rename_keys.append((f"...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...{i}.norm1.weight", f"{hf_prefix}encoder.layer.{i}.layernorm_before.weight")         )         rename_keys.append((f"...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load`

Occurrences: 5

Context: ...     state_dict._metadata = metadata          def load(module, prefix=""):             local_metadata = ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_beit_model`

Occurrences: 2

Context: ...heckpoint")      return parser.parse_args()   def load_beit_model(args, is_finetuned, is_large):     def load_state...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...beit_model(args, is_finetuned, is_large):     def load_state_dict(model, state_dict, prefix="", ignore_missing="rel...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...         def load(module, prefix=""):             local_metadata = {} if metadata is None else metadata.get(prefix...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...    checkpoint = torch.load(args.beit_checkpoint, map_location="cpu", weights_only=True)      print(f"Load ckpt ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...name_keys.extend(             [                 ("mask_token", f"{hf_prefix}embeddings.mask_token"),          ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `max_absolute_diff`

Occurrences: 3

Context: ...el_output.last_hidden_state      # 6. Compare     max_absolute_diff = torch.max(torch.abs(hf_output - orig_model_outp...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 8

Context: ...gnore_missing="relative_position_index"):         missing_keys = []         unexpected_keys = []         error_m...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_key`

Occurrences: 5

Context: ...checkpoint}")     checkpoint_model = None     for model_key in ("model", "module"):         if model_key in c...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_kwargs`

Occurrences: 3

Context: ... 0:             print("\n".join(error_msgs))      model_kwargs = {         "pretrained": False,         "use_sha...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_cyclical`

Occurrences: 3

Context: ...m/facebookresearch/data2vec_vision/blob/main/beit/modeling_cyclical.py         # into this folder         # IMPORTANT...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `modeling_finetune`

Occurrences: 2

Context: ...m/facebookresearch/data2vec_vision/blob/main/beit/modeling_finetune.py         # into this folder.         import mod...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...inetuned else (pixel_values, None)     with torch.no_grad():         orig_model_output = orig_model(*orig_a...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...     config.num_hidden_layers = 24         config.num_attention_heads = 16      # 2. Load Beit model     orig_model = l...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ... = checkpoint_model[key]             src_num_pos, num_attn_heads = rel_pos_bias.size()             dst_num_pos, _ ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...del_kwargs.update(             {                 "num_classes": 1000,                 "use_mean_pooling": True,...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."      rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...    config.use_mean_pooling = True         config.num_labels = 1000          repo_id = "huggingface/label-file...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `orig_args`

Occurrences: 2

Context: ...     pixel_values = encoding["pixel_values"]      orig_args = (pixel_values,) if is_finetuned else (pixel_val...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `orig_model`

Occurrences: 4

Context: ...ttention_heads = 16      # 2. Load Beit model     orig_model = load_beit_model(args, is_finetuned, is_large)  ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `orig_model_output`

Occurrences: 3

Context: ...l_values, None)     with torch.no_grad():         orig_model_output = orig_model(*orig_args)      # 4. Load HF Data2V...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...lt="", help="beit checkpoint")      return parser.parse_args()   def load_beit_model(args, is_finetuned, is_la...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...ix}embeddings.cls_token"),             (f"{prefix}patch_embed.proj.weight", f"{hf_prefix}embeddings.patch_embed...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...patch_embed.proj.weight", f"{hf_prefix}embeddings.patch_embeddings.projection.weight"),             (f"{prefix}patch...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_shape`

Occurrences: 1

Context: ...)             dst_patch_shape = model.patch_embed.patch_shape             if dst_patch_shape[0] != dst_patch_sh...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...e_patch16_224",         **model_kwargs,     )     patch_size = model.patch_embed.patch_size     args.window_si...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ..._processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]      orig_args = (pixe...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained`

Occurrences: 5

Context: ...f {model.__class__.__name__} not initialized from pretrained model: {missing_keys}")         if len(unexpected...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained_base`

Occurrences: 1

Context: ...o_pytorch.py \     #          --beit_checkpoint ./pretrained_base.pt \     #          --hf_checkpoint_name "./data2...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained_large`

Occurrences: 1

Context: ...o_pytorch.py \     #          --beit_checkpoint ./pretrained_large.pt \     #          --hf_checkpoint_name "./data2...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...op(f"{prefix}blocks.{i}.attn.qkv.weight")         q_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.q_bias...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...        ]         )      return rename_keys   def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semanti...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rel_pos_bias`

Occurrences: 4

Context: ...k_token"),                 (                     "rel_pos_bias.relative_position_bias_table",                   ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position`

Occurrences: 1

Context: ...encoder.layer.{i}.lambda_2"] = gamma_2          # relative_position bias table + index         if not has_lm_head:   ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_bias`

Occurrences: 4

Context: ..._table",                     f"{hf_prefix}encoder.relative_position_bias.relative_position_bias_table",                 ),...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 5

Context: ...              (                     "rel_pos_bias.relative_position_bias_table",                     f"{hf_prefix}encoder.relati...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 6

Context: ...              (                     "rel_pos_bias.relative_position_index",                     f"{hf_prefix}encoder.relati...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 18

Context: ... prefix = "backbone." if is_semantic else ""      rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... = True         config.num_labels = 1000          repo_id = "huggingface/label-files"         filename = "i...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ng")     encoding = image_processor(images=image, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...aving to {args.hf_checkpoint_name}")     hf_model.save_pretrained(args.hf_checkpoint_name)     image_processor.save...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `src_num_pos`

Occurrences: 1

Context: ... rel_pos_bias = checkpoint_model[key]             src_num_pos, num_attn_heads = rel_pos_bias.size()            ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 32

Context: ...    )      return rename_keys   def read_in_q_k_v(state_dict, config, has_lm_head=False, is_semantic=False, hf...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tests_samples`

Occurrences: 1

Context: ...   image = Image.open("../../../../tests/fixtures/tests_samples/COCO/000000039769.png")     encoding = image_proc...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `timm.models`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from timm.models import create_model  from transformers import (  ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ...n/env python3 import argparse import json  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... Image from timm.models import create_model  from transformers import (     BeitImageProcessor,     Data2VecVisi...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 7

Context: ...sition_index"):         missing_keys = []         unexpected_keys = []         error_msgs = []         # copy state...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_abs_pos_emb`

Occurrences: 1

Context: ...        "use_shared_rel_pos_bias": True,         "use_abs_pos_emb": False,         "init_values": 0.1,     }      i...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_mean_pooling`

Occurrences: 3

Context: ...            "num_classes": 1000,                 "use_mean_pooling": True,                 "init_scale": 0.001,     ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_rel_pos_bias`

Occurrences: 1

Context: ...            "init_scale": 0.001,                 "use_rel_pos_bias": True,             }         )      model = crea...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_relative_position_bias`

Occurrences: 2

Context: ...isionConfig()     if is_finetuned:         config.use_relative_position_bias = True         config.use_shared_relative_positio...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_shared_rel_pos_bias`

Occurrences: 1

Context: ..._kwargs = {         "pretrained": False,         "use_shared_rel_pos_bias": True,         "use_abs_pos_emb": False,        ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `use_shared_relative_position_bias`

Occurrences: 2

Context: ....use_relative_position_bias = True         config.use_shared_relative_position_bias = False         config.use_mean_pooling = True   ...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ...ct.pop(f"{prefix}blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"{prefix}blocks.{i}.attn.v_bias...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `warn_missing_keys`

Occurrences: 3

Context: ...".")          load(model, prefix=prefix)          warn_missing_keys = []         ignore_missing_keys = []         for...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ch.load(args.beit_checkpoint, map_location="cpu", weights_only=True)      print(f"Load ckpt from {args.beit_chec...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...atch_size = model.patch_embed.patch_size     args.window_size = (args.input_size // patch_size[0], args.input_s...

[View in documentation](convert_data2vec_vision_original_pytorch_checkpoint_to_pytorch.py_docs.md)

