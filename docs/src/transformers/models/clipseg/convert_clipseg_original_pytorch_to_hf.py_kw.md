# Keywords: convert_clipseg_original_pytorch_to_hf.py

**File**: `src/transformers/models/clipseg/convert_clipseg_original_pytorch_to_hf.py`
**Keywords extracted**: 77

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rse  import requests import torch from PIL import Image  from transformers import (     CLIPSegConfig,   ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...on_model.embeddings.position_ids"]:         raise ValueError(f"Missing keys that are not expected: {missing_ke...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="clipseg...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...RL: https://github.com/timojl/clipseg."""  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...ame = name.replace("ln_2", "layer_norm2")     if "c_fc" in name:         name = name.replace("c_fc", "fc...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...       name = name.replace("c_fc", "fc1")     if "c_proj" in name:         name = name.replace("c_proj", "...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...mage   def convert_clipseg_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     conf...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ..._layer_norm")     # vision encoder     if "visual.class_embedding" in name:         name = name.replace("visual.cla...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `clip_model`

Occurrences: 3

Context: ...f rename_key(name):     # update prefixes     if "clip_model" in name:         name = name.replace("clip_model...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `conditional_embeddings`

Occurrences: 1

Context: ...ice, atol=1e-3)     assert torch.allclose(outputs.conditional_embeddings[0, :3], expected_conditional, atol=1e-3)     asse...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `convert_clipseg_checkpoint`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return image   def convert_clipseg_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...ce("norm2", "layer_norm2")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `expected_conditional`

Occurrences: 2

Context: ...utputs = model(**inputs)      # verify values     expected_conditional = torch.tensor([0.1110, -0.1882, 0.1645])     exp...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `expected_masks_slice`

Occurrences: 4

Context: ... if model_name == "clipseg-rd64-refined":         expected_masks_slice = torch.tensor(             [[-10.0407, -9.9431, ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `expected_pooled_output`

Occurrences: 2

Context: ...nal = torch.tensor([0.1110, -0.1882, 0.1645])     expected_pooled_output = torch.tensor([0.2692, -0.7197, -0.1328])     if...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `film_add`

Occurrences: 1

Context: ...posed_convolution")     if "film_mul" in name or "film_add" in name or "reduce" in name or "transposed_convo...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `film_mul`

Occurrences: 1

Context: ...e("trans_conv", "transposed_convolution")     if "film_mul" in name or "film_add" in name or "reduce" in nam...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...      name = name.replace("ln_final", "text_model.final_layer_norm")     # vision encoder     if "visual.class_embed...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Processor(size=352)     tokenizer = CLIPTokenizer.from_pretrained("openai/clip-vit-base-patch32")     processor = C...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `get_clipseg_config`

Occurrences: 2

Context: ...    CLIPTokenizer,     ViTImageProcessor, )   def get_clipseg_config(model_name):     text_config = CLIPSegTextConfig(...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...it[4])                 dim = config.vision_config.hidden_size                 prefix = "vision_model"          ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...Error(f"Unexpected keys: {unexpected_keys}")      image_processor = ViTImageProcessor(size=352)     tokenizer = CLI...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...        if key.startswith("clip_model") and "attn.in_proj" in key:             key_split = key.split(".")  ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...lip.{prefix}.encoder.layers.{layer_num}.self_attn.k_proj.weight"] = val[                     dim : dim * 2...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `key_split`

Occurrences: 5

Context: ...ip_model") and "attn.in_proj" in key:             key_split = key.split(".")             if "visual" in key: ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `layer_num`

Occurrences: 15

Context: ...)             if "visual" in key:                 layer_num = int(key_split[4])                 dim = config....

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...el.embeddings.position_embedding.weight")     if "ln_final" in name:         name = name.replace("ln_final",...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ...pre", "vision_model.pre_layrnorm")     if "visual.ln_post" in name:         name = name.replace("visual.ln_...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ...ddings.position_embedding.weight")     if "visual.ln_pre" in name:         name = name.replace("visual.ln_...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)      if missing_keys !=...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...l()      state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # remove some keys...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...r(text=text, images=[image] * len(text), padding="max_length", return_tensors="pt")      with torch.no_grad():...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...dict = convert_state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...    ViTImageProcessor, )   def get_clipseg_config(model_name):     text_config = CLIPSegTextConfig()     visio...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `new_name`

Occurrences: 4

Context: ...roj.bias"] = val[-dim:]         else:             new_name = rename_key(key)             if "visual_projecti...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...max_length", return_tensors="pt")      with torch.no_grad():         outputs = model(**inputs)      # verif...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 17

Context: ...norm2")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...= val[-dim:]         elif "self_attn" in key and "out_proj" not in key:             key_split = key.split("....

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_clipseg_checkpoint(args.model_name,...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ....replace("visual.conv1", "vision_model.embeddings.patch_embedding")     if "visual.positional_embedding" in name:  ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...tConfig()     vision_config = CLIPSegVisionConfig(patch_size=16)      use_complex_transposed_convolution = "re...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `pooled_output`

Occurrences: 1

Context: ...nal, atol=1e-3)     assert torch.allclose(outputs.pooled_output[0, :3], expected_pooled_output, atol=1e-3)     pr...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...ce("positional_embedding", "text_model.embeddings.position_embedding.weight")     if "ln_final" in name:         name ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...  if missing_keys != ["clip.text_model.embeddings.position_ids", "clip.vision_model.embeddings.position_ids"]:  ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ... "text_model.embeddings.token_embedding")     if "positional_embedding" in name and "visual" not in name:         name =...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...me = name.replace("visual.ln_post", "vision_model.post_layernorm")     # projection layers     if "visual.proj" in...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...ame = name.replace("visual.ln_pre", "vision_model.pre_layrnorm")     if "visual.ln_post" in name:         name =...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     config = get_clipseg_config(model_name)    ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...t_clipseg_checkpoint(model_name, checkpoint_path, pytorch_dump_folder_path, push_to_hub):     config = get_clipseg_config(mo...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...lip.{prefix}.encoder.layers.{layer_num}.self_attn.q_proj.weight"] = val[:dim, :]                 orig_stat...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `reduce_dim`

Occurrences: 4

Context: ...nsposed_convolution = "refined" in model_name     reduce_dim = 16 if "rd16" in model_name else 64      config ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...uce_dim=reduce_dim,     )     return config   def rename_key(name):     # update prefixes     if "clip_model" ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...b.com/timojl/clipseg."""  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...images=[image] * len(text), padding="max_length", return_tensors="pt")      with torch.no_grad():         outputs ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `self_attn`

Occurrences: 14

Context: ...not in name:         name = name.replace("attn", "self_attn")     # text encoder     if "token_embedding" in ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...orImageSegmentation(config)     model.eval()      state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...ssor, )   def get_clipseg_config(model_name):     text_config = CLIPSegTextConfig()     vision_config = CLIPSeg...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 6

Context: ...:             name = name.replace("transformer", "text_model")     if "resblocks" in name:         name = name...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...visual.proj", "visual_projection.weight")     if "text_projection" in name:         name = name.replace("text_proje...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...e("attn", "self_attn")     # text encoder     if "token_embedding" in name:         name = name.replace("token_embe...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 11

Context: ...pseg."""  import argparse  import requests import torch from PIL import Image  from transformers import (...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `trans_conv`

Occurrences: 2

Context: ..., "text_projection.weight")     # decoder     if "trans_conv" in name:         name = name.replace("trans_conv...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...requests import torch from PIL import Image  from transformers import (     CLIPSegConfig,     CLIPSegForImageSe...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `transposed_convolution`

Occurrences: 2

Context: ... name:         name = name.replace("trans_conv", "transposed_convolution")     if "film_mul" in name or "film_add" in name...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ..._state_dict(state_dict, config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `use_complex_transposed_convolution`

Occurrences: 3

Context: ..._config = CLIPSegVisionConfig(patch_size=16)      use_complex_transposed_convolution = "refined" in model_name     reduce_dim = 16 if ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...lip.{prefix}.encoder.layers.{layer_num}.self_attn.v_proj.weight"] = val[-dim:, :]             else:       ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ..._name):     text_config = CLIPSegTextConfig()     vision_config = CLIPSegVisionConfig(patch_size=16)      use_com...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 8

Context: ...       name = name.replace("visual.transformer", "vision_model")         else:             name = name.replace("...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 2

Context: ...name:         name = name.replace("visual.proj", "visual_projection.weight")     if "text_projection" in name:       ...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # remove some keys     for key in stat...

[View in documentation](convert_clipseg_original_pytorch_to_hf.py_docs.md)

