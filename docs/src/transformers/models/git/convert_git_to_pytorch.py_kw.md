# Keywords: convert_git_to_pytorch.py

**File**: `src/transformers/models/git/convert_git_to_pytorch.py`
**Keywords extracted**: 128

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... Resize, ToTensor  from transformers import (     AutoTokenizer,     CLIPImageProcessor,     GitConfig,     GitFo...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `CenterCrop`

Occurrences: 2

Context: ...L import Image from torchvision.transforms import CenterCrop, Compose, Normalize, Resize, ToTensor  from trans...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `GitConfig`

Occurrences: 2

Context: ... (     AutoTokenizer,     CLIPImageProcessor,     GitConfig,     GitForCausalLM,     GitProcessor,     GitVis...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `GitProcessor`

Occurrences: 2

Context: ...Processor,     GitConfig,     GitForCausalLM,     GitProcessor,     GitVisionConfig,     VideoMAEImageProcessor,...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `GitVisionConfig`

Occurrences: 2

Context: ...Config,     GitForCausalLM,     GitProcessor,     GitVisionConfig,     VideoMAEImageProcessor, ) from transformers....

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision.transforms import CenterCrop, Co...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ... Args:             container (`av.container.input.InputContainer`): PyAV container.             indices (`list[int...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...ual.embedding.layer_norm.weight", "git.embeddings.LayerNorm.weight"))     rename_keys.append((f"{prefix}textu...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...tree/main"""  import argparse from pathlib import Path  import av import numpy as np import requests imp...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...ms import CenterCrop, Compose, Normalize, Resize, ToTensor  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="git-bas...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...he cats doing?"     input_ids = tokenizer(prompt, add_special_tokens=False).input_ids     input_ids = [processor.token...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...crosoft/GenerativeImage2Text/tree/main"""  import argparse from pathlib import Path  import av import numpy ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...t-base-uncased", model_input_names=["input_ids", "attention_mask"]     )     processor = GitProcessor(tokenizer=to...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...gth=50)     print("Generated caption:", processor.batch_decode(generated_ids, skip_special_tokens=True))      if...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...refix}image_encoder.transformer.resblocks.{i}.mlp.c_fc.weight", f"git.image_encoder.vision_model.encoder...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...refix}image_encoder.transformer.resblocks.{i}.mlp.c_proj.weight", f"git.image_encoder.vision_model.encoder...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...checkpoints take way too long to download         checkpoint_path = model_name_to_path[model_name]         state_di...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...u", weights_only=True)["model"]     else:         checkpoint_url = model_name_to_url[model_name]         state_dic...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ...ame_keys.append(         (f"{prefix}image_encoder.class_embedding", "git.image_encoder.vision_model.embeddings.clas...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `clip_len`

Occurrences: 5

Context: ...) for x in frames])      def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         """        ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...e).input_ids     input_ids = [processor.tokenizer.cls_token_id] + input_ids     input_ids = torch.tensor(input_i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `convert_git_checkpoint`

Occurrences: 2

Context: ...es)          return frames   @torch.no_grad() def convert_git_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `converted_len`

Occurrences: 3

Context: ...List of sampled frame indices         """         converted_len = int(clip_len * frame_sample_rate)         end_i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, prefix=""):     rename_keys = []      # i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 2

Context: ...(             size={"shortest_edge": image_size}, crop_size={"height": image_size, "width": image_size}      ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...b_download(repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset")     with av.open(file_...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `end_idx`

Occurrences: 4

Context: ...d_len = int(clip_len * frame_sample_rate)         end_idx = np.random.randint(converted_len, seg_len)      ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `end_index`

Occurrences: 2

Context: ....seek(0)         start_index = indices[0]         end_index = indices[-1]         for i, frame in enumerate(c...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model and processor ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `expected_slice_logits`

Occurrences: 18

Context: ...1, :3])      if model_name == "git-base":         expected_slice_logits = torch.tensor([-1.2832, -1.2835, -1.2840])     e...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `file_name`

Occurrences: 1

Context: ...dict_from_url(checkpoint_url, map_location="cpu", file_name=model_name)[             "model"         ]     # ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...ed for reproducibility     np.random.seed(0)      file_path = hf_hub_download(repo_id="nielsr/video-demo", fi...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `frame_sample_rate`

Occurrences: 4

Context: ... frames])      def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         """         Sample a given num...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ze}         )     )     tokenizer = AutoTokenizer.from_pretrained(         "google-bert/bert-base-uncased", model_i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...squeeze(0)     print("Generating caption...")     generated_ids = model.generate(pixel_values=pixel_values, input...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `get_git_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_git_config(model_name):     if "base" in model_name and "vqa...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_git_config(model_name):     i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `git_large_coco_model`

Occurrences: 1

Context: ...git-large-coco": "/Users/nielsrogge/Documents/GIT/git_large_coco_model.pt",         "git-large-textcaps": "/Users/nielsr...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `git_large_model`

Occurrences: 1

Context: ...    "git-large": "/Users/nielsrogge/Documents/GIT/git_large_model.pt",         "git-large-coco": "/Users/nielsrogge...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `git_large_textcaps_model`

Occurrences: 1

Context: ...large-textcaps": "/Users/nielsrogge/Documents/GIT/git_large_textcaps_model.pt",         "git-large-vqav2": "/Users/nielsrogg...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `git_large_textvqa_model`

Occurrences: 1

Context: ...-large-textvqa": "/Users/nielsrogge/Documents/GIT/git_large_textvqa_model.pt",     }      # define GIT configuration based ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision.transforms...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...sion_config.patch_size = 14         vision_config.hidden_size = 1024         vision_config.intermediate_size = ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `image_encoder`

Occurrences: 47

Context: ...m: off     rename_keys.append(         (f"{prefix}image_encoder.class_embedding", "git.image_encoder.vision_model...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ual_projection.weight"]      # verify results     image_processor = (         VideoMAEImageProcessor(             s...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...e" in model_name and "vqa" in model_name:         image_size = 480     elif "large" in model_name and "vqa" in...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `image_transforms`

Occurrences: 2

Context: ...:         image = prepare_img(model_name)         image_transforms = Compose(             [                 Resize(i...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `img_temperal_embedding`

Occurrences: 12

Context: ...bedding is not None:         rename_keys.append(("img_temperal_embedding.0", "git.img_temperal_embedding.0"))         rena...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 5

Context: ...ormer.resblocks.{i}.attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}image_encoder.transfor...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 5

Context: ...entation, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}image_encoder.transfor...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ...ogle-bert/bert-base-uncased", model_input_names=["input_ids", "attention_mask"]     )     processor = GitProc...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...n_config.hidden_size = 1024         vision_config.intermediate_size = 4096         vision_config.num_hidden_layers = ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `is_video`

Occurrences: 7

Context: ...      vision_config.num_attention_heads = 16      is_video = "vatex" in model_name or "msrvtt" in model_name...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...encoder.vision_model.encoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[             dim : dim ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...  rename_keys.append((f"{prefix}textual.embedding.layer_norm.weight", "git.embeddings.LayerNorm.weight"))     ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ...ame_keys.append(         (f"{prefix}image_encoder.ln_post.weight", "git.image_encoder.vision_model.post_lay...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ...)     rename_keys.append((f"{prefix}image_encoder.ln_pre.weight", "git.image_encoder.vision_model.pre_layr...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     model.eval()      p...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...to_url[model_name]         state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu", file_name=mod...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...EImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...         state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     else:     ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...e(pixel_values=pixel_values, input_ids=input_ids, max_length=50)     print("Generated caption:", processor.bat...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ...Face model     model = GitForCausalLM(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...trained(         "google-bert/bert-base-uncased", model_input_names=["input_ids", "attention_mask"]     )     process...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 45

Context: ...logging.get_logger(__name__)   def get_git_config(model_name):     if "base" in model_name and "vqa" in model_...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `model_name_to_path`

Occurrences: 2

Context: ...TEXTCAPS/snapshot/model.pt"         ),     }      model_name_to_path = {         "git-large": "/Users/nielsrogge/Docum...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `model_name_to_url`

Occurrences: 2

Context: ...odel's weights to our GIT structure.     """      model_name_to_url = {         "git-base": "https://publicgit.blob.c...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ntainer, indices)          return frames   @torch.no_grad() def convert_git_checkpoint(model_name, pytorch_...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...nfig.num_hidden_layers = 24         vision_config.num_attention_heads = 16      is_video = "vatex" in model_name or "ms...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...np.ndarray): np array of decoded frames of shape (num_frames, height, width, 3).         """         frames = ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ig.intermediate_size = 4096         vision_config.num_hidden_layers = 24         vision_config.num_attention_heads = ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `num_image_with_embedding`

Occurrences: 4

Context: ...atex" in model_name or "msrvtt" in model_name     num_image_with_embedding = 6 if is_video else None     config = GitConfig(...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...gparse from pathlib import Path  import av import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...58, 0.27577711)),             ]         )         original_pixel_values = image_transforms(image).unsqueeze(0)         pi...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...efix}image_encoder.transformer.resblocks.{i}.attn.out_proj.weight", f"git.image_encoder.vision_model.encoder...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the model to the hub.",     )      args = parser.parse_args()     convert_git_checkpoint(args.model_name, arg...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...ight", "git.image_encoder.vision_model.embeddings.patch_embedding.weight")     )     rename_keys.append((f"{prefix}...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...  if "large" in model_name:         vision_config.patch_size = 14         vision_config.hidden_size = 1024    ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...tiveImage2Text/tree/main"""  import argparse from pathlib import Path  import av import numpy as np import ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ...is_video:         video = prepare_video()         pixel_values = processor(images=list(video), return_tensors="p...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...       "git.image_encoder.vision_model.embeddings.position_embedding.weight",         )     )     rename_keys.append( ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...tual.embedding.positions.weight", "git.embeddings.position_embeddings.weight"))     rename_keys.append((f"{prefix}textu...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...eys)      assert missing_keys == ["git.embeddings.position_ids", "git.image_encoder.vision_model.embeddings.posi...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ...nd(         (             f"{prefix}image_encoder.positional_embedding",             "git.image_encoder.vision_model.emb...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ....ln_post.weight", "git.image_encoder.vision_model.post_layernorm.weight")     )     rename_keys.append((f"{prefix}...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...r.ln_pre.weight", "git.image_encoder.vision_model.pre_layrnorm.weight"))     rename_keys.append((f"{prefix}image...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...:]   # We will verify our results on an image def prepare_img(model_name):     if "textvqa" in model_name:     ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `prepare_video`

Occurrences: 2

Context: ...et(url, stream=True).raw)      return image   def prepare_video():     def read_video_pyav(container, indices):  ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ....no_grad() def convert_git_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...encoder.vision_model.encoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[             :dim, :   ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...P encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, prefix=""):     dim = config....

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...      return image   def prepare_video():     def read_video_pyav(container, indices):         """         Decode t...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...eral_embedding.5"))      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 54

Context: ...t) def create_rename_keys(config, prefix=""):     rename_keys = []      # image encoder     # ftm: off     rena...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...in model_name:         filepath = hf_hub_download(repo_id="nielsr/textvqa-sample", filename="bus.png", repo...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...o_id="nielsr/textvqa-sample", filename="bus.png", repo_type="dataset")         image = Image.open(filepath).c...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ... import Path  import av import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...     pixel_values = processor(images=list(video), return_tensors="pt").pixel_values     else:         image = prep...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `sample_frame_indices`

Occurrences: 2

Context: ...darray(format="rgb24") for x in frames])      def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ""...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `seg_len`

Occurrences: 4

Context: ...sample_frame_indices(clip_len, frame_sample_rate, seg_len):         """         Sample a given number of fr...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...git.image_encoder.vision_model.encoder.layers.{i}.self_attn.out_proj.weight"))         rename_keys.append((f"...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...       VideoMAEImageProcessor(             size={"shortest_edge": image_size}, crop_size={"height": image_size, "...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ... caption:", processor.batch_decode(generated_ids, skip_special_tokens=True))      if pytorch_dump_folder_path is not No...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...np.random.randint(converted_len, seg_len)         start_idx = end_idx - converted_len         indices = np.li...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...    frames = []         container.seek(0)         start_index = indices[0]         end_index = indices[-1]     ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, prefix=""):     dim = config.vision_conf...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model to the ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...   config = GitConfig(vision_config=vision_config.to_dict(), num_image_with_embedding=num_image_with_embedd...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ...  frames.append(frame)         return np.stack([x.to_ndarray(format="rgb24") for x in frames])      def sample...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `torch`

Occurrences: 25

Context: ...port av import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision.transforms import CenterCrop, Compose, Normalize, Resize, To...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rCrop, Compose, Normalize, Resize, ToTensor  from transformers import (     AutoTokenizer,     CLIPImageProcesso...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tVisionConfig,     VideoMAEImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ... model = GitForCausalLM(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...encoder.vision_model.encoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[             -dim:, :  ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...ize = 420     else:         image_size = 224      vision_config = GitVisionConfig(image_size=image_size)      if ...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `vision_model`

Occurrences: 24

Context: ...mage_encoder.class_embedding", "git.image_encoder.vision_model.embeddings.class_embedding")     )     rename_key...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `visual_projection`

Occurrences: 15

Context: ...f"{prefix}image_encoder.proj", "git.image_encoder.visual_projection.weight"))      # fmt: off     for i in range(conf...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]     else:         checkpoint_url =...

[View in documentation](convert_git_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...}textual.embedding.words.weight", "git.embeddings.word_embeddings.weight"))     rename_keys.append((f"{prefix}textu...

[View in documentation](convert_git_to_pytorch.py_docs.md)

