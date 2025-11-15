# Keywords: convert_owlvit_original_flax_to_hf.py

**File**: `src/transformers/models/owlvit/convert_owlvit_original_flax_to_hf.py`
**Keywords extracted**: 145

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `CLIP`

Occurrences: 5

Context: ...orch import torch.nn as nn from clip.model import CLIP from flax.training import checkpoints from huggin...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ..._key else k          if isinstance(v, collections.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `PyToch`

Occurrences: 1

Context: ...     args = parser.parse_args()      # Initialize PyToch clip model     model_name = args.owlvit_version  ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...r(torch.from_numpy(v))      # Copy flax params to PyTorch params     for name, param in new_params.items():...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `Repository`

Occurrences: 2

Context: ...ng import checkpoints from huggingface_hub import Repository  from transformers import (     CLIPTokenizer,   ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `_convert_attn_layers`

Occurrences: 2

Context: ...f_backbone.state_dict()[torch_key].copy_(v)   def _convert_attn_layers(params):     new_params = {}     processed_attn_l...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--owlvit_version",         default=None...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...enic/tree/main/scenic/projects/owl_vit"""  import argparse import collections  import jax import jax.numpy a...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `attn_params`

Occurrences: 9

Context: ...v.T          new_torch_params[torch_key] = v      attn_params = _convert_attn_layers(new_torch_params)     new_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `box_head`

Occurrences: 1

Context: ...key.replace("_", "").lower()         torch_key = "box_head." + torch_key          if "weight" in torch_key a...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ..._mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     copy_linear(hf_mlp.fc2, pt_mlp.c_proj)   def...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ..., pt_mlp.c_fc)     copy_linear(hf_mlp.fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `checkpoint`

Occurrences: 2

Context: ...type=str, required=True, help="Path to flax model checkpoint."     )     parser.add_argument("--hf_config", de...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `checkpoints`

Occurrences: 3

Context: ...limitations under the License. """Convert OWL-ViT checkpoints from the original repository. URL: https://github...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ....weight.data     hf_model.vision_model.embeddings.class_embedding = pt_model.visual.class_embedding     hf_model.vi...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `class_head`

Occurrences: 2

Context: ...x_class_params = flatten_nested_dict(flax_params["class_head"])      for flax_key, v in flax_class_params.item...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `clip.model`

Occurrences: 1

Context: ...py as jnp import torch import torch.nn as nn from clip.model import CLIP from flax.training import checkpoints...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `clip_pt`

Occurrences: 2

Context: ...  # Convert CLIP backbone     pt_backbone_params, clip_pt, attn_params = convert_clip_backbone(flax_params,...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `clone_from`

Occurrences: 1

Context: ..."     repo = Repository(pytorch_dump_folder_path, clone_from=f"google/{pytorch_dump_folder_path}")     repo.gi...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: ...cenic/projects/owl_vit"""  import argparse import collections  import jax import jax.numpy as jnp import torch ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `config_path`

Occurrences: 3

Context: ...ax_params, attn_params, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `context_length`

Occurrences: 3

Context: ...": 512,         "image_resolution": 768,         "context_length": 16,         "vocab_size": 49408,         "visio...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `convert_clip_backbone`

Occurrences: 2

Context: ...    new_params[k] = v     return new_params   def convert_clip_backbone(flax_params, torch_config):     torch_model = CLI...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `convert_owlvit_checkpoint`

Occurrences: 2

Context: ..., torch_model, attn_params   @torch.no_grad() def convert_owlvit_checkpoint(pt_backbone, flax_params, attn_params, pytorch_du...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_attn_layer`

Occurrences: 2

Context: ... if x.dtype == jnp.bfloat16 else x, params)   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_class_box_heads`

Occurrences: 2

Context: ..._model.layer_norm.bias = nn.Parameter(bias)   def copy_class_box_heads(hf_model, flax_params):     pt_params = hf_model....

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_class_merge_token`

Occurrences: 2

Context: ...ers, pt_model.visual.transformer.resblocks)   def copy_class_merge_token(hf_model, flax_params):     flax_class_token_para...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_encoder`

Occurrences: 2

Context: ...rs):         copy_layer(hf_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_flax_attn_params`

Occurrences: 2

Context: ...s:             pt_params[name].copy_(param)   def copy_flax_attn_params(hf_backbone, flax_attn_params):     for k, v in f...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_layer`

Occurrences: 2

Context: ....weight     hf_linear.bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     c...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_layers`

Occurrences: 3

Context: ...tn_layer(hf_layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_linear`

Occurrences: 8

Context: ...out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     copy_linear(hf_mlp.f...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_mlp`

Occurrences: 2

Context: ...hf_attn_layer.out_proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_m...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_text_model_and_projection`

Occurrences: 2

Context: ...der.layers, pt_model.transformer.resblocks)   def copy_text_model_and_projection(hf_model, pt_model):     # copy projection     hf...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `copy_vision_model_and_projection`

Occurrences: 2

Context: ...copy_encoder(hf_model.text_model, pt_model)   def copy_vision_model_and_projection(hf_model, pt_model):     # copy projection     hf...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...or(         size=config.vision_config.image_size, crop_size=config.vision_config.image_size     )     # Initi...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...cessor, )   CONFIGS = {     "vit_b32": {         "embed_dim": 512,         "image_resolution": 768,         "...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...     # copy layer norm     copy_linear(hf_encoder.final_layer_norm, pt_model.ln_final)      # copy hidden layers    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 6

Context: ...         "transformer_layers": 12,     }, }   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []  ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax.training`

Occurrences: 1

Context: ...t torch.nn as nn from clip.model import CLIP from flax.training import checkpoints from huggingface_hub import Re...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_attn_params`

Occurrences: 2

Context: ..._(param)   def copy_flax_attn_params(hf_backbone, flax_attn_params):     for k, v in flax_attn_params.items():      ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_box_params`

Occurrences: 2

Context: ... box prediction box flax params to pytorch HF     flax_box_params = flatten_nested_dict(flax_params["obj_box_head"]...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_class_params`

Occurrences: 2

Context: ...ass prediction head flax params to pytorch HF     flax_class_params = flatten_nested_dict(flax_params["class_head"]) ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_class_token_params`

Occurrences: 3

Context: ...opy_class_merge_token(hf_model, flax_params):     flax_class_token_params = flatten_nested_dict(flax_params["backbone"]["me...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_clip_params`

Occurrences: 2

Context: ...torch_clip_params = torch_model.state_dict()      flax_clip_params = flatten_nested_dict(flax_params["backbone"]["cl...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_key`

Occurrences: 6

Context: ...n_nested_dict(flax_params["class_head"])      for flax_key, v in flax_class_params.items():         torch_ke...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `flax_params`

Occurrences: 13

Context: ...resblocks)   def copy_class_merge_token(hf_model, flax_params):     flax_class_token_params = flatten_nested_di...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 6

Context: ...bone"]["merged_class_token"])      weight = torch.from_numpy(flax_class_token_params["scale"])     bias = torc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...g_path is not None:         config = OwlViTConfig.from_pretrained(config_path)     else:         config = OwlViTCon...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `git_add`

Occurrences: 1

Context: ...ocessor.save_pretrained(repo.local_dir)      repo.git_add()     repo.git_commit("Upload model and processor...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `git_commit`

Occurrences: 1

Context: ...ined(repo.local_dir)      repo.git_add()     repo.git_commit("Upload model and processor")     repo.git_push()...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `git_pull`

Occurrences: 1

Context: ...om=f"google/{pytorch_dump_folder_path}")     repo.git_pull()      if config_path is not None:         config...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `git_push`

Occurrences: 1

Context: ...git_commit("Upload model and processor")     repo.git_push()   if __name__ == "__main__":     parser = argpa...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_attn_layer`

Occurrences: 9

Context: ...np.bfloat16 else x, params)   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_backbone`

Occurrences: 8

Context: ...ms[name].copy_(param)   def copy_flax_attn_params(hf_backbone, flax_attn_params):     for k, v in flax_attn_par...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_config`

Occurrences: 2

Context: ...del checkpoint."     )     parser.add_argument("--hf_config", default=None, type=str, required=True, help="Pa...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_encoder`

Occurrences: 5

Context: ...copy_layer(hf_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_encoder.emb...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_layer`

Occurrences: 7

Context: ... hf_linear.bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     copy_linea...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_layers`

Occurrences: 2

Context: ...layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer in zip(hf...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_linear`

Occurrences: 3

Context: ...near(hf_mlp.fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_linear.weight = pt_linear.wei...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_mlp`

Occurrences: 3

Context: ...ayer.out_proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `hf_model`

Occurrences: 22

Context: ...r.resblocks)   def copy_text_model_and_projection(hf_model, pt_model):     # copy projection     hf_model.te...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t CLIP from flax.training import checkpoints from huggingface_hub import Repository  from transformers import (    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ....local_dir)      # Initialize image processor     image_processor = OwlViTImageProcessor(         size=config.visio...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `image_resolution`

Occurrences: 3

Context: ...  "vit_b32": {         "embed_dim": 512,         "image_resolution": 768,         "context_length": 16,         "voc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...ImageProcessor(         size=config.vision_config.image_size, crop_size=config.vision_config.image_size     ) ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...oj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3, dim=0)      out_proj_weights = pt_attn_l...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...ayer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_p...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `jax.numpy`

Occurrences: 1

Context: ...rt argparse import collections  import jax import jax.numpy as jnp import torch import torch.nn as nn from cl...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `k_proj`

Occurrences: 5

Context: ..._layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, d...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `k_proj_bias`

Occurrences: 2

Context: ...r.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...mpy(flax_class_token_params["bias"])     hf_model.layer_norm.weight = nn.Parameter(weight)     hf_model.layer_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...copy_linear(hf_encoder.final_layer_norm, pt_model.ln_final)      # copy hidden layers     copy_layers(hf_enc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ...odel.vision_model.post_layernorm, pt_model.visual.ln_post)      # copy embeds     hf_model.vision_model.emb...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 1

Context: ...model.vision_model.pre_layernorm, pt_model.visual.ln_pre)     copy_linear(hf_model.vision_model.post_layer...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `local_dir`

Occurrences: 3

Context: ...# Save HF model     hf_model.save_pretrained(repo.local_dir)      # Initialize image processor     image_proc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...jection(hf_backbone, pt_backbone)     hf_backbone.logit_scale = pt_backbone.logit_scale     copy_flax_attn_para...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `merged_class_token`

Occurrences: 1

Context: ...ms = flatten_nested_dict(flax_params["backbone"]["merged_class_token"])      weight = torch.from_numpy(flax_class_toke...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ed("openai/clip-vit-base-patch32", pad_token="!", model_max_length=16)      # Initialize processor     processor = O...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...se_args()      # Initialize PyToch clip model     model_name = args.owlvit_version     if model_name == "clip_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...ems = []      for k, v in params.items():         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `new_param`

Occurrences: 2

Context: ...        if name in torch_clip_params:             new_param = torch.from_numpy(param)             torch_clip_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `new_params`

Occurrences: 9

Context: ...arams):     pt_params = hf_model.state_dict()     new_params = {}      # Rename class prediction head flax par...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `new_torch_params`

Occurrences: 5

Context: ..._nested_dict(flax_params["backbone"]["clip"])     new_torch_params = {}      for flax_key, v in flax_clip_params.ite...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ch_clip_params, torch_model, attn_params   @torch.no_grad() def convert_owlvit_checkpoint(pt_backbone, flax...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `obj_box_head`

Occurrences: 1

Context: ...lax_box_params = flatten_nested_dict(flax_params["obj_box_head"])      for flax_key, v in flax_box_params.items(...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `out_proj`

Occurrences: 7

Context: ...k(3, dim=0)      out_proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias = pt_attn_layer.out_proj...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `out_proj_bias`

Occurrences: 2

Context: ..._proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias = pt_attn_layer.out_proj.bias      hf_attn_layer....

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `out_proj_weights`

Occurrences: 2

Context: ...= pt_attn_layer.in_proj_bias.chunk(3, dim=0)      out_proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `owl_vit`

Occurrences: 1

Context: .../google-research/scenic/tree/main/scenic/projects/owl_vit"""  import argparse import collections  import ja...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `owlvit_checkpoint`

Occurrences: 2

Context: ...l14].",     )     parser.add_argument(         "--owlvit_checkpoint", default=None, type=str, required=True, help="Pa...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `owlvit_version`

Occurrences: 2

Context: ...ed parameters     parser.add_argument(         "--owlvit_version",         default=None,         type=str,        ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...r.from_pretrained("openai/clip-vit-base-patch32", pad_token="!", model_max_length=16)      # Initialize proce...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...": 12,     }, }   def flatten_nested_dict(params, parent_key="", sep="/"):     items = []      for k, v in par...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()      # Initialize PyToch clip model     model_n...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ... copy embeds     hf_model.vision_model.embeddings.patch_embedding.weight.data = pt_model.visual.conv1.weight.data  ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ....token_embedding.weight     hf_encoder.embeddings.position_embedding.weight.data = pt_model.positional_embedding      ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...eddings.position_embedding.weight.data = pt_model.positional_embedding      # copy layer norm     copy_linear(hf_encoder...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...ual.ln_pre)     copy_linear(hf_model.vision_model.post_layernorm, pt_model.visual.ln_post)      # copy embeds     ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pre_layernorm`

Occurrences: 1

Context: ...layer norms     copy_linear(hf_model.vision_model.pre_layernorm, pt_model.visual.ln_pre)     copy_linear(hf_model...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `prediction`

Occurrences: 2

Context: ...te_dict()     new_params = {}      # Rename class prediction head flax params to pytorch HF     flax_class_par...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `processed_attn_layers`

Occurrences: 3

Context: ...vert_attn_layers(params):     new_params = {}     processed_attn_layers = []      for k, v in params.items():         if ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_attn_layer`

Occurrences: 5

Context: ...e x, params)   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_p...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_backbone`

Occurrences: 4

Context: ...   @torch.no_grad() def convert_owlvit_checkpoint(pt_backbone, flax_params, attn_params, pytorch_dump_folder_pa...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_backbone_params`

Occurrences: 1

Context: ...   del variables      # Convert CLIP backbone     pt_backbone_params, clip_pt, attn_params = convert_clip_backbone(fla...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_layer`

Occurrences: 7

Context: ....bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     copy_linear(hf_layer...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_layers`

Occurrences: 2

Context: ...attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer in zip(hf_layers, pt...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_linear`

Occurrences: 3

Context: ....fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_linear.weight = pt_linear.weight     hf_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_mlp`

Occurrences: 3

Context: ..._proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     co...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_model`

Occurrences: 16

Context: ...f_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_encoder.embeddings.to...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pt_params`

Occurrences: 3

Context: ... copy_class_box_heads(hf_model, flax_params):     pt_params = hf_model.state_dict()     new_params = {}      ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...checkpoint(pt_backbone, flax_params, attn_params, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...opy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.ch...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `q_proj_bias`

Occurrences: 2

Context: ... pt_attn_layer.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `restore_checkpoint`

Occurrences: 1

Context: ...rt params to float-32     variables = checkpoints.restore_checkpoint(args.owlvit_checkpoint, target=None)["optimizer"]...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...l, flax_params)      # Save HF model     hf_model.save_pretrained(repo.local_dir)      # Initialize image processor...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lp)      # copy attn     copy_attn_layer(hf_layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_l...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...(hf_model, flax_params):     pt_params = hf_model.state_dict()     new_params = {}      # Rename class predict...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `text_model`

Occurrences: 2

Context: ...    # copy text encoder     copy_encoder(hf_model.text_model, pt_model)   def copy_vision_model_and_projection...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `text_projection`

Occurrences: 5

Context: ...el, pt_model):     # copy projection     hf_model.text_projection.weight.data = pt_model.text_projection.data.T    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `to_f32`

Occurrences: 1

Context: ...append((new_key, v))     return dict(items)   def to_f32(params):     return jax.tree_util.tree_map(lambda...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 4

Context: ...el):     # copy  embeds     hf_encoder.embeddings.token_embedding.weight = pt_model.token_embedding.weight     hf_e...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ctions  import jax import jax.numpy as jnp import torch import torch.nn as nn from clip.model import CLIP...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...t jax import jax.numpy as jnp import torch import torch.nn as nn from clip.model import CLIP from flax.train...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch_clip_params`

Occurrences: 4

Context: ...= CLIP(**torch_config)     torch_model.eval()     torch_clip_params = torch_model.state_dict()      flax_clip_params ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch_config`

Occurrences: 6

Context: ...w_params   def convert_clip_backbone(flax_params, torch_config):     torch_model = CLIP(**torch_config)     torc...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch_key`

Occurrences: 58

Context: ...flax_key, v in flax_class_params.items():         torch_key = flax_key.replace("/", ".")         torch_key = ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `torch_model`

Occurrences: 4

Context: ...ert_clip_backbone(flax_params, torch_config):     torch_model = CLIP(**torch_config)     torch_model.eval()    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `transformer_heads`

Occurrences: 3

Context: ...": 32,         "transformer_width": 512,         "transformer_heads": 8,         "transformer_layers": 12,     },    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `transformer_layers`

Occurrences: 3

Context: ...h": 512,         "transformer_heads": 8,         "transformer_layers": 12,     },     "vit_b16": {         "embed_dim"...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `transformer_width`

Occurrences: 3

Context: ...": 768,         "vision_patch_size": 32,         "transformer_width": 512,         "transformer_heads": 8,         "t...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ints from huggingface_hub import Repository  from transformers import (     CLIPTokenizer,     OwlViTConfig,    ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `tree_map`

Occurrences: 2

Context: ...s)   def to_f32(params):     return jax.tree_util.tree_map(lambda x: x.astype(jnp.float32) if x.dtype == jnp...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `tree_util`

Occurrences: 2

Context: ... dict(items)   def to_f32(params):     return jax.tree_util.tree_map(lambda x: x.astype(jnp.float32) if x.dty...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...f_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, dim=0)   ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `v_proj_bias`

Occurrences: 2

Context: ...ght.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3, dim=0)     ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...essor = OwlViTImageProcessor(         size=config.vision_config.image_size, crop_size=config.vision_config.image_...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vision_layers`

Occurrences: 3

Context: ...ength": 16,         "vocab_size": 49408,         "vision_layers": 12,         "vision_width": 768,         "visio...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vision_model`

Occurrences: 7

Context: ...      # copy layer norms     copy_linear(hf_model.vision_model.pre_layernorm, pt_model.visual.ln_pre)     copy_l...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vision_patch_size`

Occurrences: 3

Context: ...ayers": 12,         "vision_width": 768,         "vision_patch_size": 32,         "transformer_width": 512,         "...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vision_width`

Occurrences: 3

Context: ...ze": 49408,         "vision_layers": 12,         "vision_width": 768,         "vision_patch_size": 32,         "...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...el, pt_model):     # copy projection     hf_model.visual_projection.weight.data = pt_model.visual.proj.data.T      # ...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...ion": 768,         "context_length": 16,         "vocab_size": 49408,         "vision_layers": 12,         "vi...

[View in documentation](convert_owlvit_original_flax_to_hf.py_docs.md)

