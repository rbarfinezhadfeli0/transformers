# Keywords: convert_chinese_clip_original_pytorch_to_hf.py

**File**: `src/transformers/models/chinese_clip/convert_chinese_clip_original_pytorch_to_hf.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dum...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `ChineseCLIPConfig`

Occurrences: 2

Context: ... argparse  import torch  from transformers import ChineseCLIPConfig, ChineseCLIPModel   def copy_attn_layer(hf_attn_l...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OFA-Sys Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...p="Path to the output folder storing converted hf PyTorch model.",     )     parser.add_argument(         "...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dump_folder_path",         de...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch  from transformers import ChineseCL...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...   copy_linear(hf_mlp.fc1, pt_weights, f"{prefix}.c_fc")     copy_linear(hf_mlp.fc2, pt_weights, f"{pref...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...   copy_linear(hf_mlp.fc2, pt_weights, f"{prefix}.c_proj")   def copy_linear(hf_linear, pt_weights, prefix...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...rch.no_grad() def convert_chinese_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):    ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...eight"].data     hf_model.vision_model.embeddings.class_embedding.data = pt_weights["visual.class_embedding"].data ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `convert_chinese_clip_checkpoint`

Occurrences: 2

Context: ...al.transformer.resblocks")   @torch.no_grad() def convert_chinese_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_attn_layer`

Occurrences: 2

Context: ... import ChineseCLIPConfig, ChineseCLIPModel   def copy_attn_layer(hf_attn_layer, pt_weights, prefix):     q_proj, k...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_layer`

Occurrences: 2

Context: ...as.data = pt_weights[f"{prefix}.bias"].data   def copy_layer(hf_layer, pt_weights, prefix):     # copy layer n...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_layers`

Occurrences: 2

Context: ...er.self_attn, pt_weights, f"{prefix}.attn")   def copy_layers(hf_layers, pt_weights, prefix):     for layer_id,...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_linear`

Occurrences: 7

Context: ...s   def copy_mlp(hf_mlp, pt_weights, prefix):     copy_linear(hf_mlp.fc1, pt_weights, f"{prefix}.c_fc")     cop...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_mlp`

Occurrences: 2

Context: ...tn_layer.out_proj.bias.data = out_proj_bias   def copy_mlp(hf_mlp, pt_weights, prefix):     copy_linear(hf_m...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_text_model_and_projection`

Occurrences: 2

Context: ..._layer, pt_weights, f"{prefix}.{layer_id}")   def copy_text_model_and_projection(hf_model, pt_weights):     # copy projection     ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `copy_vision_model_and_projection`

Occurrences: 2

Context: ...aram.data = pt_weights[f"bert.{name}"].data   def copy_vision_model_and_projection(hf_model, pt_weights):     # copy projection     ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...nding model size."     config = ChineseCLIPConfig.from_pretrained(config_path)      hf_model = ChineseCLIPModel(con...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_attn_layer`

Occurrences: 9

Context: ...LIPConfig, ChineseCLIPModel   def copy_attn_layer(hf_attn_layer, pt_weights, prefix):     q_proj, k_proj, v_proj ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_layer`

Occurrences: 7

Context: ...t_weights[f"{prefix}.bias"].data   def copy_layer(hf_layer, pt_weights, prefix):     # copy layer norms     ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_layers`

Occurrences: 2

Context: ..., pt_weights, f"{prefix}.attn")   def copy_layers(hf_layers, pt_weights, prefix):     for layer_id, hf_layer ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_linear`

Occurrences: 3

Context: ...pt_weights, f"{prefix}.c_proj")   def copy_linear(hf_linear, pt_weights, prefix):     hf_linear.weight.data =...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_mlp`

Occurrences: 3

Context: ...out_proj.bias.data = out_proj_bias   def copy_mlp(hf_mlp, pt_weights, prefix):     copy_linear(hf_mlp.fc1,...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `hf_model`

Occurrences: 16

Context: ...{layer_id}")   def copy_text_model_and_projection(hf_model, pt_weights):     # copy projection     hf_model....

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ... k_proj_bias, v_proj_bias = pt_weights[f"{prefix}.in_proj_bias"].chunk(3, dim=0)      out_proj_weights = pt_weig...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...   q_proj, k_proj, v_proj = pt_weights[f"{prefix}.in_proj_weight"].chunk(3, dim=0)     q_proj_bias, k_proj_bias, v...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...r(hf_attn_layer, pt_weights, prefix):     q_proj, k_proj, v_proj = pt_weights[f"{prefix}.in_proj_weight"]....

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `k_proj_bias`

Occurrences: 2

Context: ...in_proj_weight"].chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_weights[f"{prefix}.in_proj_bias...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `layer_id`

Occurrences: 2

Context: ...py_layers(hf_layers, pt_weights, prefix):     for layer_id, hf_layer in enumerate(hf_layers):         copy_l...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ....vision_model.post_layernorm, pt_weights, "visual.ln_post")      # copy embeddings     hf_model.vision_mode...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 1

Context: ...el.vision_model.pre_layrnorm, pt_weights, "visual.ln_pre")     copy_linear(hf_model.vision_model.post_laye...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...and_projection(hf_model, pt_weights)     hf_model.logit_scale.data = pt_weights["logit_scale"].data      hf_mod...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...l()      pt_weights = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["state_dict"]     pt_we...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...ncoder     for name, param in hf_model.text_model.named_parameters():         param.data = pt_weights[f"bert.{name}"...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...weights, "visual.transformer.resblocks")   @torch.no_grad() def convert_chinese_clip_checkpoint(checkpoint_...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...=0)      out_proj_weights = pt_weights[f"{prefix}.out_proj.weight"]     out_proj_bias = pt_weights[f"{prefix...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj_bias`

Occurrences: 2

Context: ...hts = pt_weights[f"{prefix}.out_proj.weight"]     out_proj_bias = pt_weights[f"{prefix}.out_proj.bias"]      hf_a...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj_weights`

Occurrences: 2

Context: ...ts[f"{prefix}.in_proj_bias"].chunk(3, dim=0)      out_proj_weights = pt_weights[f"{prefix}.out_proj.weight"]     out...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...son of model to convert."     )     args = parser.parse_args()      convert_chinese_clip_checkpoint(args.check...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...y embeddings     hf_model.vision_model.embeddings.patch_embedding.weight.data = pt_weights["visual.conv1.weight"].d...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...dding"].data     hf_model.vision_model.embeddings.position_embedding.weight.data = pt_weights["visual.positional_embed...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ...sition_embedding.weight.data = pt_weights["visual.positional_embedding"].data      # copy encoder     copy_layers(hf_mod...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...al.ln_pre")     copy_linear(hf_model.vision_model.post_layernorm, pt_weights, "visual.ln_post")      # copy embedd...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...layer norms     copy_linear(hf_model.vision_model.pre_layrnorm, pt_weights, "visual.ln_pre")     copy_linear(hf_...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `pt_weights`

Occurrences: 35

Context: ...eseCLIPModel   def copy_attn_layer(hf_attn_layer, pt_weights, prefix):     q_proj, k_proj, v_proj = pt_weights...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ... convert_chinese_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ttn_layer(hf_attn_layer, pt_weights, prefix):     q_proj, k_proj, v_proj = pt_weights[f"{prefix}.in_proj_w...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `q_proj_bias`

Occurrences: 2

Context: ...s[f"{prefix}.in_proj_weight"].chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_weights[f"{prefix}...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ta = pt_weights["logit_scale"].data      hf_model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...p")      # copy attn     copy_attn_layer(hf_layer.self_attn, pt_weights, f"{prefix}.attn")   def copy_layers(...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...int_path, map_location="cpu", weights_only=True)["state_dict"]     pt_weights = {(name.removeprefix("module.")...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...copy text encoder     for name, param in hf_model.text_model.named_parameters():         param.data = pt_weigh...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ..., pt_weights):     # copy projection     hf_model.text_projection.weight.data = pt_weights["text_projection"].data....

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...tions under the License.  import argparse  import torch  from transformers import ChineseCLIPConfig, Chin...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...the License.  import argparse  import torch  from transformers import ChineseCLIPConfig, ChineseCLIPModel   def ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...n_layer, pt_weights, prefix):     q_proj, k_proj, v_proj = pt_weights[f"{prefix}.in_proj_weight"].chunk(3,...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `v_proj_bias`

Occurrences: 2

Context: ...t"].chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_weights[f"{prefix}.in_proj_bias"].chunk(3, d...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...      # copy layer norms     copy_linear(hf_model.vision_model.pre_layrnorm, pt_weights, "visual.ln_pre")     co...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ..., pt_weights):     # copy projection     hf_model.visual_projection.weight.data = pt_weights["visual.proj"].data.T   ...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["state_dict"]     pt_weights = {(name.remov...

[View in documentation](convert_chinese_clip_original_pytorch_to_hf.py_docs.md)

