# Keywords: convert_vit_timm_to_pytorch.py

**File**: `src/transformers/models/vit/convert_vit_timm_to_pytorch.py`
**Keywords extracted**: 81

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `DeiTImageProcessor`

Occurrences: 3

Context: ..., infer_imagenet_subset  from transformers import DeiTImageProcessor, ViTConfig, ViTForImageClassification, ViTImagePr...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...requests import timm import torch from PIL import Image from timm.data import ImageNetInfo, infer_imagene...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...m_labels = timm_model.num_classes         # infer ImageNet subset from timm model         imagenet_subset = ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ImageNetInfo`

Occurrences: 2

Context: ...torch from PIL import Image from timm.data import ImageNetInfo, infer_imagenet_subset  from transformers import ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `PatchEmbed`

Occurrences: 1

Context: ...ot isinstance(timm_model.patch_embed, timm.layers.PatchEmbed):         raise ValueError(f"{vit_name} is not su...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ... library."""  import argparse from pathlib import Path  import requests import timm import torch from PI...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ResNet`

Occurrences: 2

Context: ...uses a layer scale in its blocks.")      # Hybrid ResNet-ViTs     if not isinstance(timm_model.patch_embed...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...c_norm", None), torch.nn.Identity):         raise ValueError(f"{vit_name} is not supported in transformers bec...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ViTs`

Occurrences: 1

Context: ...layer scale in its blocks.")      # Hybrid ResNet-ViTs     if not isinstance(timm_model.patch_embed, tim...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--vit_name",         default="vit_base_...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...  if base_model:         model = ViTModel(config, add_pooling_layer=False).eval()     else:         model = ViTForIma...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...eiT checkpoints from the timm library."""  import argparse from pathlib import Path  import requests import ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `attn_pool`

Occurrences: 2

Context: ...re layer."         )      # SigLIP style vit with attn_pool layer present     if "siglip" in vit_name and get...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 11

Context: ...name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(c...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("cls_token", "vit.embeddings.cls_token"),             ("patc...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `convert_vit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path):     """     ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...ad original model from timm     timm_model = timm.create_model(vit_name, pretrained=True)     timm_model.eval() ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []  ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `dataset_info`

Occurrences: 3

Context: ...ubset = infer_imagenet_subset(timm_model)         dataset_info = ImageNetInfo(imagenet_subset)         config.id...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...he timm model     config.hidden_size = timm_model.embed_dim     config.intermediate_size = timm_model.blocks[...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l=1e-3)      Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model {vit_name} to {pyt...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `fc_norm`

Occurrences: 3

Context: ...tect unsupported ViT models in transformers     # fc_norm is present     if not isinstance(getattr(timm_mod...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ...se_model:         timm_pooled_output = timm_model.forward_features(pixel_values)         assert timm_pooled_output.s...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `global_pool`

Occurrences: 2

Context: ... without) class token     if getattr(timm_model, "global_pool", None) == "avg":         raise ValueError(f"{vit...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "head.bias"]     for k in ignor...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ImageProcessor     if "deit" in vit_name:         image_processor = DeiTImageProcessor(size=config.image_size)     ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...= timm_model.patch_embed.patch_size[0]     config.image_size = timm_model.patch_embed.img_size[0]      # retri...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `imagenet_subset`

Occurrences: 2

Context: ...  # infer ImageNet subset from timm model         imagenet_subset = infer_imagenet_subset(timm_model)         datas...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `img_size`

Occurrences: 1

Context: ...0]     config.image_size = timm_model.patch_embed.img_size[0]      # retrieve architecture-specific paramete...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `index_to_label_name`

Occurrences: 1

Context: ...ubset)         config.id2label = {i: dataset_info.index_to_label_name(i) for i in range(dataset_info.num_classes())}   ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `infer_imagenet_subset`

Occurrences: 2

Context: ... import Image from timm.data import ImageNetInfo, infer_imagenet_subset  from transformers import DeiTImageProcessor, ViT...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...fig.hidden_size = timm_model.embed_dim     config.intermediate_size = timm_model.blocks[0].mlp.fc1.out_features     c...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       assert timm_pooled_output.shape == outputs.last_hidden_state.shape         assert torch.allclose(timm_pooled_o...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...blocks.{i}.norm2.weight", f"vit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...blocks.{i}.norm1.weight", f"vit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...iTForImageClassification(config).eval()     model.load_state_dict(state_dict)      # Check outputs on an image, pre...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rocessor, ViTModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_du...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `norm_pre`

Occurrences: 3

Context: ...bal average pooling.")      # CLIP style vit with norm_pre layer present     if "clip" in vit_name and not i...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...hidden_layers = len(timm_model.blocks)     config.num_attention_heads = timm_model.blocks[0].attn.num_heads      # chec...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...as a classification head or not     if timm_model.num_classes != 0:         config.num_labels = timm_model.num_...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...g.num_attention_heads = timm_model.blocks[0].attn.num_heads      # check whether the model has a classificati...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...):     rename_keys = []     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...   if timm_model.num_classes != 0:         config.num_labels = timm_model.num_classes         # infer ImageNet...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ....intermediate_size = timm_model.blocks[0].mlp.fc1.out_features     config.num_hidden_layers = len(timm_model.blo...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_vit_checkpoint(args.vit_name, args....

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 5

Context: ...oken", "vit.embeddings.cls_token"),             ("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.pr...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...      ("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.projection.weight"),             ("patch_embed.pr...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...ize from the patch embedding submodule     config.patch_size = timm_model.patch_embed.patch_size[0]     config...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s from the timm library."""  import argparse from pathlib import Path  import requests import timm import t...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...or(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]     outputs = model(pi...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...patch_embeddings.projection.bias"),             ("pos_embed", "vit.embeddings.position_embeddings"),         ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...bias"),             ("pos_embed", "vit.embeddings.position_embeddings"),         ]     )      if base_model:         # ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...ch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `remove_classification_head_`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "h...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 19

Context: ...create_rename_keys(config, base_model=False):     rename_keys = []     for i in range(config.num_hidden_layers)...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ... import argparse from pathlib import Path  import requests import timm import torch from PIL import Image fr...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... encoding = image_processor(images=prepare_img(), return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...t_name} to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)     print(f"Saving imag...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i in range(co...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `timm`

Occurrences: 10

Context: ...t ViT and non-distilled DeiT checkpoints from the timm library."""  import argparse from pathlib import ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `timm.data`

Occurrences: 1

Context: ...port timm import torch from PIL import Image from timm.data import ImageNetInfo, infer_imagenet_subset  from ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `timm_logits`

Occurrences: 3

Context: ...s.last_hidden_state, atol=1e-1)     else:         timm_logits = timm_model(pixel_values)         assert timm_lo...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `timm_model`

Occurrences: 21

Context: ... = False      # load original model from timm     timm_model = timm.create_model(vit_name, pretrained=True)   ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `timm_pooled_output`

Occurrences: 3

Context: ...= model(pixel_values)      if base_model:         timm_pooled_output = timm_model.forward_features(pixel_values)      ...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `token`

Occurrences: 1

Context: ...average pooling in combination (or without) class token     if getattr(timm_model, "global_pool", None) =...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ...b import Path  import requests import timm import torch from PIL import Image from timm.data import Image...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... import ImageNetInfo, infer_imagenet_subset  from transformers import DeiTImageProcessor, ViTConfig, ViTForImage...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...eClassification, ViTImageProcessor, ViTModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

### `vit_name`

Occurrences: 15

Context: ... im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path):     """     Copy/past...

[View in documentation](convert_vit_timm_to_pytorch.py_docs.md)

