# Keywords: convert_groupvit_nvlab_to_hf.py

**File**: `src/transformers/models/groupvit/convert_groupvit_nvlab_to_hf.py`
**Keywords extracted**: 73

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dum...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `CLIPProcessor`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import CLIPProcessor, GroupViTConfig, GroupViTModel   def rename_key(n...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image  from transformers import CLIPProcessor, GroupViT...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...e, type=str, help="Path to dump the processor and PyTorch model."     )     parser.add_argument("--checkpoi...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...nsor([[16.1873, 8.6230]])     else:         raise ValueError(f"Model name {model_name} not supported.")     as...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dump_folder_path", default=No...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...L: https://github.com/NVlabs/GroupViT """  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...ame = name.replace("ln_2", "layer_norm2")     if "c_fc" in name:         name = name.replace("c_fc", "fc...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...       name = name.replace("c_fc", "fc1")     if "c_proj" in name:         name = name.replace("c_proj", "...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ch.no_grad() def convert_groupvit_checkpoint(     checkpoint_path, pytorch_dump_folder_path, model_name="groupvit-g...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `convert_groupvit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_groupvit_checkpoint(     checkpoint_path, pytorch_dump_folder_path, m...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...out", "text_projection.3")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ...    if model_name == "groupvit-gcc-yfcc":         expected_logits = torch.tensor([[13.3523, 6.3629]])     elif mode...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...in name:         name = name.replace("ln_final", "final_layer_norm")     # projection layers     if "img_projector.l...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...    # verify result     processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")     image = prepa...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ..._split[4])             dim = config.vision_config.hidden_size             if "weight" in key:                 o...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `img_encoder`

Occurrences: 10

Context: ...ef rename_key(name):     # vision encoder     if "img_encoder.pos_embed" in name:         name = name.replace("...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `img_projector`

Occurrences: 4

Context: ...inal_layer_norm")     # projection layers     if "img_projector.linear_hidden." in name:         name = name.repl...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...ias"                 ] = val[-dim:]         elif "in_proj" in key:             # weights and biases of the ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...r.stages.{stage_num}.layers.{layer_num}.self_attn.k_proj.weight"                 ] = val[dim : dim * 2, :]...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `key_split`

Occurrences: 5

Context: ...hem up into separate matrices/vectors             key_split = key.split(".")             stage_num, layer_num...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `layer_num`

Occurrences: 14

Context: ...key_split = key.split(".")             stage_num, layer_num = int(key_split[2]), int(key_split[4])           ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `linear_hidden`

Occurrences: 4

Context: ...m")     # projection layers     if "img_projector.linear_hidden." in name:         name = name.replace("img_proje...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `linear_out`

Occurrences: 4

Context: ...en.", "visual_projection.")     if "img_projector.linear_out." in name:         name = name.replace("img_proje...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...ame.replace("text_encoder", "text_model")     if "ln_final" in name:         name = name.replace("ln_final",...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)     assert missing_...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `logits_per_image`

Occurrences: 1

Context: ...ot supported.")     assert torch.allclose(outputs.logits_per_image, expected_logits, atol=1e-3)      processor.save_...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...l()      state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     new_state_...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...dict = convert_state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...t(     checkpoint_path, pytorch_dump_folder_path, model_name="groupvit-gcc-yfcc", push_to_hub=False ):     """...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `multi_label_logit_scale`

Occurrences: 1

Context: ...s.position_ids"]     assert (unexpected_keys == ["multi_label_logit_scale"]) or (len(unexpected_keys) == 0)      # verify r...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `new_name`

Occurrences: 7

Context: ...roj.bias"] = val[-dim:]         else:             new_name = rename_key(key)             # squeeze if necess...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...p_location="cpu", weights_only=True)["model"]     new_state_dict = convert_state_dict(state_dict, config)     miss...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_groupvit_checkpoint(     checkpoint...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 18

Context: ...ion.3")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...not in name:         name = name.replace("proj", "out_proj")     if "pre_assign_attn.attn.proj" in name:    ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... provided `model_name`.",     )     args = parser.parse_args()      convert_groupvit_checkpoint(args.checkpoin...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...eddings.position_embeddings")     if "img_encoder.patch_embed.proj" in name:         name = name.replace("img_e...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...coder.patch_embed.proj", "vision_model.embeddings.patch_embeddings.projection")     if "img_encoder.patch_embed.norm...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...y(name):     # vision encoder     if "img_encoder.pos_embed" in name:         name = name.replace("img_encode...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...der.positional_embedding", "text_model.embeddings.position_embedding.weight")     if "text_encoder.transformer.resbloc...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ..."img_encoder.pos_embed", "vision_model.embeddings.position_embeddings")     if "img_encoder.patch_embed.proj" in name: ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ...   assert missing_keys == ["text_model.embeddings.position_ids"]     assert (unexpected_keys == ["multi_label_lo...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...embeddings.token_embedding")     if "text_encoder.positional_embedding" in name:         name = name.replace("text_encod...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `pre_assign`

Occurrences: 2

Context: ...ce("blocks", "layers")     if "attn" in name and "pre_assign" not in name:         name = name.replace("attn",...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `pre_assign_attn`

Occurrences: 3

Context: ...  name = name.replace("proj", "out_proj")     if "pre_assign_attn.attn.proj" in name:         name = name.replace("...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...dump_folder_path, model_name="groupvit-gcc-yfcc", push_to_hub=False ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...convert_groupvit_checkpoint(     checkpoint_path, pytorch_dump_folder_path, model_name="groupvit-gcc-yfcc", push_to_hub=Fals...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...r.stages.{stage_num}.layers.{layer_num}.self_attn.q_proj.weight"                 ] = val[:dim, :]         ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...LIPProcessor, GroupViTConfig, GroupViTModel   def rename_key(name):     # vision encoder     if "img_encoder.p...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ....com/NVlabs/GroupViT """  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... "a photo of a dog"], images=image, padding=True, return_tensors="pt")      with torch.no_grad():         outputs ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...image, expected_logits, atol=1e-3)      processor.save_pretrained(pytorch_dump_folder_path)     model.save_pretrain...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `self_attn`

Occurrences: 14

Context: ...not in name:         name = name.replace("attn", "self_attn")     if "proj" in name and "self_attn" in name a...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `stage_num`

Occurrences: 7

Context: ...           key_split = key.split(".")             stage_num, layer_num = int(key_split[2]), int(key_split[4])...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...g()     model = GroupViTModel(config).eval()      state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `text_config`

Occurrences: 1

Context: ..._num = int(key_split[3])             dim = config.text_config.hidden_size             if "weight" in key:      ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `text_encoder`

Occurrences: 8

Context: ...sion_model.layernorm")     # text encoder     if "text_encoder.token_embedding" in name:         name = name.rep...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `text_model`

Occurrences: 11

Context: ...e = name.replace("text_encoder.token_embedding", "text_model.embeddings.token_embedding")     if "text_encoder...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...e = name.replace("text_projector.linear_hidden", "text_projection")     if "text_projector.linear_out" in name:    ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `text_projector`

Occurrences: 4

Context: ...tor.linear_out.", "visual_projection.3.")     if "text_projector.linear_hidden" in name:         name = name.repla...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...yernorm")     # text encoder     if "text_encoder.token_embedding" in name:         name = name.replace("text_encod...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `torch`

Occurrences: 7

Context: ...pViT """  import argparse  import requests import torch from PIL import Image  from transformers import C...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import CLIPProcessor, GroupViTConfig, GroupViTMod...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ..._state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...r.stages.{stage_num}.layers.{layer_num}.self_attn.v_proj.weight"                 ] = val[-dim:, :]        ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...t[2]), int(key_split[4])             dim = config.vision_config.hidden_size             if "weight" in key:      ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `vision_model`

Occurrences: 11

Context: ...    name = name.replace("img_encoder.pos_embed", "vision_model.embeddings.position_embeddings")     if "img_enco...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...e = name.replace("img_projector.linear_hidden.", "visual_projection.")     if "img_projector.linear_out." in name:   ...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     new_state_dict = convert_state...

[View in documentation](convert_groupvit_nvlab_to_hf.py_docs.md)

