# Keywords: convert_x_clip_original_pytorch_to_hf.py

**File**: `src/transformers/models/x_clip/convert_x_clip_original_pytorch_to_hf.py`
**Keywords extracted**: 94

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...9.9785e-01, 1.7966e-03]])     else:         raise ValueError(f"Model name {model_name} not supported")     ass...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="xclip-b...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  import gdown import numpy as np import torch fro...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...ame = name.replace("ln_2", "layer_norm2")     if "c_fc" in name:         name = name.replace("c_fc", "fc...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...       name = name.replace("c_fc", "fc1")     if "c_proj" in name:         name = name.replace("c_proj", "...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `cached_download`

Occurrences: 1

Context: ...       output = "pytorch_model.bin"         gdown.cached_download(checkpoint_url, output, quiet=False)         stat...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 4

Context: ..._Zoo/releases/download/v1.0/zero.pth",     }      checkpoint_url = model_to_url[model_name]     num_frames = 8    ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...orm")     # visual encoder     if name == "visual.class_embedding":         name = name.replace("visual.class_embed...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...mpts_generator.layernorm")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_sta...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `convert_xclip_checkpoint`

Occurrences: 2

Context: ...ideo = np.load(file)     return list(video)   def convert_xclip_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...y"     elif num_frames == 16:         filename = "eating_spaghetti.npy"     elif num_frames == 32:         filename ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `expected_probs`

Occurrences: 19

Context: ...   if model_name == "xclip-base-patch32":         expected_probs = torch.tensor([[0.0019, 0.9951, 0.0030]])     el...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...om_pretrained("openai/clip-vit-base-patch32")     fast_tokenizer = CLIPTokenizerFast.from_pretrained("openai/clip-...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...      name = name.replace("ln_final", "text_model.final_layer_norm")     # visual encoder     if name == "visual.cla...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...sor(size=size)     slow_tokenizer = CLIPTokenizer.from_pretrained("openai/clip-vit-base-patch32")     fast_tokenize...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `gdown`

Occurrences: 2

Context: ...tions under the License.  import argparse  import gdown import numpy as np import torch from huggingface_...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `get_xclip_config`

Occurrences: 2

Context: ...  XCLIPTextConfig,     XCLIPVisionConfig, )   def get_xclip_config(model_name, num_frames):     text_config = XCLIPT...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...py as np import torch from huggingface_hub import hf_hub_download  from transformers import (     CLIPTokenizer,   ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...    if "large" in model_name:         text_config.hidden_size = 768         text_config.intermediate_size = 307...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...e == "xclip-large-patch14-16-frames" else 224     image_processor = VideoMAEImageProcessor(size=size)     slow_toke...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...p-large-patch14-16-frames":         vision_config.image_size = 336      config = XCLIPConfig(text_config=text_...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ... val = orig_state_dict.pop(key)          if "attn.in_proj" in key:             key_split = key.split(".")  ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...text_config.hidden_size = 768         text_config.intermediate_size = 3072         text_config.num_attention_heads = ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `k_proj`

Occurrences: 8

Context: ...ion_model.encoder.layers.{layer_num}.message_attn.k_proj.weight"] = val[                             dim :...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `key_split`

Occurrences: 4

Context: ...y)          if "attn.in_proj" in key:             key_split = key.split(".")             if key.startswith("v...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `layer_num`

Occurrences: 27

Context: ...     if key.startswith("visual"):                 layer_num = key_split[3]                 dim = config.visio...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...ce("attn.out_proj", "self_attn.out_proj")     if "ln_final" in name:         name = name.replace("ln_final",...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ...re", "vision_model.pre_layernorm")     if "visual.ln_post" in name:         name = name.replace("visual.ln_...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ...model.embeddings.patch_embedding")     if "visual.ln_pre" in name:         name = name.replace("visual.ln_...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     assert missing_keys...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ..."model"]     else:         state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)["model"]      state_dict = conver...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `logits_per_video`

Occurrences: 3

Context: ...tputs = model(**inputs)      # Verify outputs     logits_per_video = outputs.logits_per_video     probs = logits_per...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...et=False)         state_dict = torch.load(output, map_location="cpu", weights_only=True)["model"]     else:     ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `message_attn`

Occurrences: 7

Context: ...fig.vision_config.hidden_size                 if "message_attn" in key:                     if "weight" in key: ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...dict, config)      model = XCLIPModel(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `mit_hidden_size`

Occurrences: 2

Context: ...nfig.num_hidden_layers = 24         vision_config.mit_hidden_size = 768         vision_config.mit_intermediate_size...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `mit_intermediate_size`

Occurrences: 1

Context: ...onfig.mit_hidden_size = 768         vision_config.mit_intermediate_size = 3072      if model_name == "xclip-large-patch14...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `model`

Occurrences: 16

Context: ...= XCLIPTextConfig()      # derive patch size from model name     start_idx = model_name.find("patch")    ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `model_name`

Occurrences: 37

Context: ...,     XCLIPVisionConfig, )   def get_xclip_config(model_name, num_frames):     text_config = XCLIPTextConfig()...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `model_to_url`

Occurrences: 2

Context: ...ch_dump_folder_path=None, push_to_hub=False):     model_to_url = {         # fully supervised kinetics-400 check...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `new_key_name`

Occurrences: 3

Context: ...roj.bias"] = val[-dim:]         else:             new_key_name = rename_key(key)             if new_key_name in ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ues:", inputs.pixel_values.shape)      with torch.no_grad():         outputs = model(**inputs)      # Verif...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...nfig.intermediate_size = 3072         text_config.num_attention_heads = 12          vision_config.hidden_size = 1024   ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `num_frames`

Occurrences: 12

Context: ...isionConfig, )   def get_xclip_config(model_name, num_frames):     text_config = XCLIPTextConfig()      # deri...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ig.num_attention_heads = 16         vision_config.num_hidden_layers = 24         vision_config.mit_hidden_size = 768 ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...he License.  import argparse  import gdown import numpy as np import torch from huggingface_hub import hf...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 29

Context: ...rnorm")      return name   def convert_state_dict(orig_state_dict, config):     for key in orig_state_dict.copy(): ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...locks", "text_model.encoder.layers")     if "attn.out_proj" in name and "message" not in name:         name ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_xclip_checkpoint(args.model_name, a...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ....replace("visual.conv1", "vision_model.embeddings.patch_embedding")     if "visual.ln_pre" in name:         name = ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...name     start_idx = model_name.find("patch")     patch_size = int(model_name[start_idx + len("patch") : start...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...    )      print("Shape of pixel values:", inputs.pixel_values.shape)      with torch.no_grad():         outputs...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...ce("positional_embedding", "text_model.embeddings.position_embedding.weight")     if "ln_1" in name:         name = na...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...   assert missing_keys == ["text_model.embeddings.position_ids", "vision_model.embeddings.position_ids"]     mod...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 5

Context: ...beddings.token_embedding.weight")     if name == "positional_embedding":         name = name.replace("positional_embeddi...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...me = name.replace("visual.ln_post", "vision_model.post_layernorm")     if "visual.proj" in name:         name = na...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `pre_layernorm`

Occurrences: 1

Context: ...ame = name.replace("visual.ln_pre", "vision_model.pre_layernorm")     if "visual.ln_post" in name:         name =...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ...key_name] = val      return orig_state_dict   def prepare_video(num_frames):     if num_frames == 8:         file...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...ig)      if "large" in model_name:         config.projection_dim = 768      return config   def rename_key(name): ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prompts_generator`

Occurrences: 3

Context: ...)     # prompts generator     if name.startswith("prompts_generator.norm"):         name = name.replace("prompts_gene...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prompts_visual_layernorm`

Occurrences: 1

Context: ...        name = name.replace("prompts_visual_ln", "prompts_visual_layernorm")     # mit     if name == "mit.positional_embedd...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prompts_visual_ln`

Occurrences: 2

Context: ...isual_proj", "prompts_visual_projection")     if "prompts_visual_ln" in name:         name = name.replace("prompts_vi...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prompts_visual_proj`

Occurrences: 2

Context: ...t_projection.weight")     # things on top     if "prompts_visual_proj" in name:         name = name.replace("prompts_vi...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `prompts_visual_projection`

Occurrences: 1

Context: ...      name = name.replace("prompts_visual_proj", "prompts_visual_projection")     if "prompts_visual_ln" in name:         nam...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     model_to_url = {         # fully supe...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...video)   def convert_xclip_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     model_to_url = {   ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...  if "drive" in checkpoint_url:         output = "pytorch_model.bin"         gdown.cached_download(checkpoint_url...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `q_proj`

Occurrences: 8

Context: ...ion_model.encoder.layers.{layer_num}.message_attn.q_proj.weight"] = val[                             :dim,...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...fig.projection_dim = 768      return config   def rename_key(name):     # text encoder     if name == "token_e...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...2_frames.npy"     file = hf_hub_download(         repo_id="hf-internal-testing/spaghetti-video",         fi...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ghetti-video",         filename=filename,         repo_type="dataset",     )     video = np.load(file)     re...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..."eating spaghetti", "go shopping"], videos=video, return_tensors="pt", padding=True     )      print("Shape of pix...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)      if push_to_hub:   ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `self_attn`

Occurrences: 19

Context: ...me:         name = name.replace("attn.out_proj", "self_attn.out_proj")     if "ln_final" in name:         nam...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `slow_tokenizer`

Occurrences: 2

Context: ...processor = VideoMAEImageProcessor(size=size)     slow_tokenizer = CLIPTokenizer.from_pretrained("openai/clip-vit-...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...ig()      # derive patch size from model name     start_idx = model_name.find("patch")     patch_size = int(m...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...load(checkpoint_url, output, quiet=False)         state_dict = torch.load(output, map_location="cpu", weights_...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...def get_xclip_config(model_name, num_frames):     text_config = XCLIPTextConfig()      # derive patch size from...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 11

Context: ...   name = name.replace("token_embedding.weight", "text_model.embeddings.token_embedding.weight")     if name =...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...visual.proj", "visual_projection.weight")     if "text_projection" in name:         name = name.replace("text_proje...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...ame_key(name):     # text encoder     if name == "token_embedding.weight":         name = name.replace("token_embed...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 23

Context: ... argparse  import gdown import numpy as np import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     CLIPTokenizer,     CLIPTokenizerFast...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 1

Context: ...     model = XCLIPModel(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `v_proj`

Occurrences: 8

Context: ...ion_model.encoder.layers.{layer_num}.message_attn.v_proj.weight"] = val[                             -dim:...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ...len("patch") : start_idx + len("patch") + 2])     vision_config = XCLIPVisionConfig(patch_size=patch_size, num_fr...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 19

Context: ...   name = name.replace("visual.class_embedding", "vision_model.embeddings.class_embedding")     if name == "visu...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 2

Context: ...name:         name = name.replace("visual.proj", "visual_projection.weight")     if "text_projection" in name:       ...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...ate_dict = torch.load(output, map_location="cpu", weights_only=True)["model"]     else:         state_dict = tor...

[View in documentation](convert_x_clip_original_pytorch_to_hf.py_docs.md)

