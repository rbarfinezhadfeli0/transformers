# Keywords: convert_clip_original_pytorch_to_hf.py

**File**: `src/transformers/models/clip/convert_clip_original_pytorch_to_hf.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `CLIPConfig`

Occurrences: 3

Context: ...h from clip import load  from transformers import CLIPConfig, CLIPModel   def copy_attn_layer(hf_attn_layer, p...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import torch from clip import load  from transfo...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...tensor(         [             [config.text_config.bos_token_id]             + list(range(3, 77))             + [...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ..._mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     copy_linear(hf_mlp.fc2, pt_mlp.c_proj)   def...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ..., pt_mlp.c_fc)     copy_linear(hf_mlp.fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...s)   @torch.no_grad() def convert_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):    ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ....weight.data     hf_model.vision_model.embeddings.class_embedding = pt_model.visual.class_embedding     hf_model.vi...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `clip`

Occurrences: 1

Context: ... the License.  import argparse  import torch from clip import load  from transformers import CLIPConfig,...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `convert_clip_checkpoint`

Occurrences: 2

Context: ...ual.transformer.resblocks)   @torch.no_grad() def convert_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_attn_layer`

Occurrences: 2

Context: ...m transformers import CLIPConfig, CLIPModel   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_encoder`

Occurrences: 2

Context: ...rs):         copy_layer(hf_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_layer`

Occurrences: 2

Context: ....weight     hf_linear.bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     c...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_layers`

Occurrences: 3

Context: ...tn_layer(hf_layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_linear`

Occurrences: 8

Context: ...out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     copy_linear(hf_mlp.f...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_mlp`

Occurrences: 2

Context: ...hf_attn_layer.out_proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_m...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_text_model_and_projection`

Occurrences: 2

Context: ...der.layers, pt_model.transformer.resblocks)   def copy_text_model_and_projection(hf_model, pt_model):     # copy projection     hf...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `copy_vison_model_and_projection`

Occurrences: 2

Context: ...copy_encoder(hf_model.text_model, pt_model)   def copy_vison_model_and_projection(hf_model, pt_model):     # copy projection     hf...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...el.logit_scale = pt_model.logit_scale      # Use `eos_token` so the example is more meaningful     input_ids ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...t(range(3, 77))             + [config.text_config.eos_token_id]             + [config.text_config.pad_token_id] ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...     # copy layer norm     copy_linear(hf_encoder.final_layer_norm, pt_model.ln_final)      # copy hidden layers    ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...fig_path is not None:         config = CLIPConfig.from_pretrained(config_path)     else:         config = CLIPConfi...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_attn_layer`

Occurrences: 9

Context: ...mport CLIPConfig, CLIPModel   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_encoder`

Occurrences: 5

Context: ...copy_layer(hf_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_encoder.emb...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_layer`

Occurrences: 7

Context: ... hf_linear.bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     copy_linea...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_layers`

Occurrences: 2

Context: ...layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer in zip(hf...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_linear`

Occurrences: 3

Context: ...near(hf_mlp.fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_linear.weight = pt_linear.wei...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_logits_per_image`

Occurrences: 2

Context: ... pixel_values=pixel_values, return_dict=True)     hf_logits_per_image = hf_outputs.logits_per_image     hf_logits_per_t...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_logits_per_text`

Occurrences: 2

Context: ...ogits_per_image = hf_outputs.logits_per_image     hf_logits_per_text = hf_outputs.logits_per_text     pt_logits_per_im...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_mlp`

Occurrences: 3

Context: ...ayer.out_proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_model`

Occurrences: 17

Context: ...r.resblocks)   def copy_text_model_and_projection(hf_model, pt_model):     # copy projection     hf_model.te...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `hf_outputs`

Occurrences: 3

Context: ...  pixel_values = torch.randn(1, 3, 224, 224)      hf_outputs = hf_model(input_ids=input_ids, pixel_values=pixe...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...oj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3, dim=0)      out_proj_weights = pt_attn_l...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...ayer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_p...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...`eos_token` so the example is more meaningful     input_ids = torch.tensor(         [             [config.tex...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ..._layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, d...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `k_proj_bias`

Occurrences: 2

Context: ...r.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `ln_final`

Occurrences: 1

Context: ...copy_linear(hf_encoder.final_layer_norm, pt_model.ln_final)      # copy hidden layers     copy_layers(hf_enc...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ...odel.vision_model.post_layernorm, pt_model.visual.ln_post)      # copy embeds     hf_model.vision_model.emb...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 1

Context: ..._model.vision_model.pre_layrnorm, pt_model.visual.ln_pre)     copy_linear(hf_model.vision_model.post_layer...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `load`

Occurrences: 2

Context: ....  import argparse  import torch from clip import load  from transformers import CLIPConfig, CLIPModel  ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...l_and_projection(hf_model, pt_model)     hf_model.logit_scale = pt_model.logit_scale      # Use `eos_token` so ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `logits_per_image`

Occurrences: 1

Context: ...n_dict=True)     hf_logits_per_image = hf_outputs.logits_per_image     hf_logits_per_text = hf_outputs.logits_per_te...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...its_per_image     hf_logits_per_text = hf_outputs.logits_per_text     pt_logits_per_image, pt_logits_per_text = pt_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..., pt_model.visual.transformer.resblocks)   @torch.no_grad() def convert_clip_checkpoint(checkpoint_path, py...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...k(3, dim=0)      out_proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias = pt_attn_layer.out_proj...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj_bias`

Occurrences: 2

Context: ..._proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias = pt_attn_layer.out_proj.bias      hf_attn_layer....

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj_weights`

Occurrences: 2

Context: ...= pt_attn_layer.in_proj_bias.chunk(3, dim=0)      out_proj_weights = pt_attn_layer.out_proj.weight     out_proj_bias...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...g.eos_token_id]             + [config.text_config.pad_token_id]         ]     )     pixel_values = torch.randn(1...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()      convert_clip_checkpoint(args.checkpoint_pa...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ... copy embeds     hf_model.vision_model.embeddings.patch_embedding.weight.data = pt_model.visual.conv1.weight.data  ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...fig.text_config.pad_token_id]         ]     )     pixel_values = torch.randn(1, 3, 224, 224)      hf_outputs = h...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ....token_embedding.weight     hf_encoder.embeddings.position_embedding.weight.data = pt_model.positional_embedding      ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...eddings.position_embedding.weight.data = pt_model.positional_embedding      # copy layer norm     copy_linear(hf_encoder...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...ual.ln_pre)     copy_linear(hf_model.vision_model.post_layernorm, pt_model.visual.ln_post)      # copy embeds     ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...layer norms     copy_linear(hf_model.vision_model.pre_layrnorm, pt_model.visual.ln_pre)     copy_linear(hf_model...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...onfig_path)     else:         config = CLIPConfig(projection_dim=512, text_config={}, vision_config={})      hf_mo...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_attn_layer`

Occurrences: 5

Context: ...g, CLIPModel   def copy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_p...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_layer`

Occurrences: 7

Context: ....bias = pt_linear.bias   def copy_layer(hf_layer, pt_layer):     # copy layer norms     copy_linear(hf_layer...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_layers`

Occurrences: 2

Context: ...attn, pt_layer.attn)   def copy_layers(hf_layers, pt_layers):     for hf_layer, pt_layer in zip(hf_layers, pt...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_linear`

Occurrences: 3

Context: ....fc2, pt_mlp.c_proj)   def copy_linear(hf_linear, pt_linear):     hf_linear.weight = pt_linear.weight     hf_...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_logits_per_image`

Occurrences: 2

Context: ..._logits_per_text = hf_outputs.logits_per_text     pt_logits_per_image, pt_logits_per_text = pt_model(pixel_values, inpu...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_logits_per_text`

Occurrences: 2

Context: ..._outputs.logits_per_text     pt_logits_per_image, pt_logits_per_text = pt_model(pixel_values, input_ids)      assert t...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_mlp`

Occurrences: 3

Context: ..._proj.bias = out_proj_bias   def copy_mlp(hf_mlp, pt_mlp):     copy_linear(hf_mlp.fc1, pt_mlp.c_fc)     co...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pt_model`

Occurrences: 23

Context: ...f_layer, pt_layer)   def copy_encoder(hf_encoder, pt_model):     # copy  embeds     hf_encoder.embeddings.to...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...ad() def convert_clip_checkpoint(checkpoint_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...opy_attn_layer(hf_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.ch...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `q_proj_bias`

Occurrences: 2

Context: ... pt_attn_layer.in_proj_weight.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...l(input_ids=input_ids, pixel_values=pixel_values, return_dict=True)     hf_logits_per_image = hf_outputs.logits...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ext, pt_logits_per_text, atol=1e-3)      hf_model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...lp)      # copy attn     copy_attn_layer(hf_layer.self_attn, pt_layer.attn)   def copy_layers(hf_layers, pt_l...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...:         config = CLIPConfig(projection_dim=512, text_config={}, vision_config={})      hf_model = CLIPModel(c...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...    # copy text encoder     copy_encoder(hf_model.text_model, pt_model)   def copy_vison_model_and_projection(...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...el, pt_model):     # copy projection     hf_model.text_projection.weight.data = pt_model.text_projection.data.T.con...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...el):     # copy  embeds     hf_encoder.embeddings.token_embedding.weight = pt_model.token_embedding.weight     hf_e...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...tions under the License.  import argparse  import torch from clip import load  from transformers import C...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rgparse  import torch from clip import load  from transformers import CLIPConfig, CLIPModel   def copy_attn_laye...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...f_attn_layer, pt_attn_layer):     q_proj, k_proj, v_proj = pt_attn_layer.in_proj_weight.chunk(3, dim=0)   ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `v_proj_bias`

Occurrences: 2

Context: ...ght.chunk(3, dim=0)     q_proj_bias, k_proj_bias, v_proj_bias = pt_attn_layer.in_proj_bias.chunk(3, dim=0)     ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ... = CLIPConfig(projection_dim=512, text_config={}, vision_config={})      hf_model = CLIPModel(config).eval()     ...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...      # copy layer norms     copy_linear(hf_model.vision_model.pre_layrnorm, pt_model.visual.ln_pre)     copy_li...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...el, pt_model):     # copy projection     hf_model.visual_projection.weight.data = pt_model.visual.proj.data.T.contigu...

[View in documentation](convert_clip_original_pytorch_to_hf.py_docs.md)

