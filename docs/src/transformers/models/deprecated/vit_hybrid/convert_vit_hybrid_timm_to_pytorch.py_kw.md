# Keywords: convert_vit_hybrid_timm_to_pytorch.py

**File**: `src/transformers/models/deprecated/vit_hybrid/convert_vit_hybrid_timm_to_pytorch.py`
**Keywords extracted**: 88

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `BitConfig`

Occurrences: 2

Context: ... create_transform  from transformers import (     BitConfig,     ViTHybridConfig,     ViTHybridForImageClassi...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from timm.data import resolve_data_config from ti...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `PILImageResampling`

Occurrences: 4

Context: ...bridModel, ) from transformers.image_utils import PILImageResampling from transformers.utils import logging   logging....

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...  import argparse import json from pathlib import Path  import requests import timm import torch from hu...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--vit_name",         default="vit_base_...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...rid checkpoints from the timm library."""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 5

Context: ...rm.bias"))      for stage_idx in range(len(config.backbone_config.depths)):         for layer_idx in range(config.b...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 9

Context: ...name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []      # fmt: off     ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...  # fmt: off     # stem:     rename_keys.append(("cls_token", "vit.embeddings.cls_token"))     rename_keys.ap...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `convert_vit_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path, push_to_hub=F...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `create_model`

Occurrences: 1

Context: ...ad original model from timm     timm_model = timm.create_model(vit_name, pretrained=True)     timm_model.eval() ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, base_model=False):     rename_keys = []  ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `create_transform`

Occurrences: 2

Context: ...a_config from timm.data.transforms_factory import create_transform  from transformers import (     BitConfig,     Vi...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...tion.value],         do_center_crop=True,         crop_size={"height": timm_transforms[1].size[0], "width": t...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...[timm_transforms[0].interpolation.value],         do_center_crop=True,         crop_size={"height": timm_transform...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...0], "width": timm_transforms[1].size[1]},         do_normalize=True,         image_mean=timm_transforms[-1].mean...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...     processor = ViTHybridImageProcessor(         do_resize=True,         size={"shortest_edge": timm_transfo...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `embedding_dynamic_padding`

Occurrences: 1

Context: ..., 4, 9),         out_features=["stage3"],         embedding_dynamic_padding=True,     )     config = ViTHybridConfig(backbone...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {vit_name} to ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `forward_features`

Occurrences: 1

Context: ...se_model:         timm_pooled_output = timm_model.forward_features(pixel_values)         assert timm_pooled_output.s...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `global_padding`

Occurrences: 1

Context: ...guration     backbone_config = BitConfig(         global_padding="same",         layer_type="bottleneck",         ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort timm import torch from huggingface_hub import hf_hub_download from PIL import Image from timm.data import resol...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...y.weight"] = in_proj_weight[             : config.hidden_size, :         ]         state_dict[f"{prefix}encoder...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...th  import requests import timm import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ... def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "head.bias"]     for k in ignor...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...s[1].size[1]},         do_normalize=True,         image_mean=timm_transforms[-1].mean.tolist(),         image_...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ... ViTHybridConfig(backbone_config=backbone_config, image_size=384, num_labels=1000)     base_model = False     ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...e_mean=timm_transforms[-1].mean.tolist(),         image_std=timm_transforms[-1].std.tolist(),     )      imag...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rocessor,     ViTHybridModel, ) from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 4

Context: ...e_dict.pop(f"blocks.{i}.attn.qkv.weight")         in_proj_bias = state_dict.pop(f"blocks.{i}.attn.qkv.bias")    ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 4

Context: ...(in timm, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"blocks.{i}.attn.qkv.weight")  ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...from the timm library."""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 19

Context: ...(len(config.backbone_config.depths)):         for layer_idx in range(config.backbone_config.depths[stage_idx]...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...BitConfig(         global_padding="same",         layer_type="bottleneck",         depths=(3, 4, 9),         o...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...blocks.{i}.norm2.weight", f"vit.encoder.layer.{i}.layernorm_after.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...blocks.{i}.norm1.weight", f"vit.encoder.layer.{i}.layernorm_before.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...idForImageClassification(config).eval()     model.load_state_dict(state_dict)      # create image processor     tra...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_du...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...  # transformer encoder     for i in range(config.num_hidden_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...(backbone_config=backbone_config, image_size=384, num_labels=1000)     base_model = False      # load original...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...e="bottleneck",         depths=(3, 4, 9),         out_features=["stage3"],         embedding_dynamic_padding=Tru...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...to the HuggingFace hub."     )      args = parser.parse_args()     convert_vit_checkpoint(args.vit_name, args....

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 17

Context: ....position_embeddings"))      rename_keys.append(("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.pr...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 17

Context: ...ppend(("patch_embed.proj.weight", "vit.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pat...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...imm library."""  import argparse import json from pathlib import Path  import requests import timm import t...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pillow_resamplings`

Occurrences: 2

Context: ...)     timm_transforms = transform.transforms      pillow_resamplings = {         "bilinear": PILImageResampling.BILINE...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ..._pixel_values = transform(image).unsqueeze(0)     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...       assert timm_pooled_output.shape == outputs.pooler_output.shape         assert torch.allclose(timm_pooled_o...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ....embeddings.cls_token"))     rename_keys.append(("pos_embed", "vit.embeddings.position_embeddings"))      ren...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ... rename_keys.append(("pos_embed", "vit.embeddings.position_embeddings"))      rename_keys.append(("patch_embed.proj.wei...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pre_logits`

Occurrences: 2

Context: ..."norm.bias", "layernorm.bias"),                 ("pre_logits.fc.weight", "pooler.dense.weight"),              ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...it_checkpoint(vit_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...ch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `remove_classification_head_`

Occurrences: 2

Context: ...ias"] = in_proj_bias[-config.hidden_size :]   def remove_classification_head_(state_dict):     ignore_keys = ["head.weight", "h...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...gnore_keys:         state_dict.pop(k, None)   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 37

Context: ...create_rename_keys(config, base_model=False):     rename_keys = []      # fmt: off     # stem:     rename_keys....

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...ead_in_q_k_v(state_dict, config, base_model)      repo_id = "huggingface/label-files"     filename = "image...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import timm import torch from huggingface_hub imp...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `resolve_data_config`

Occurrences: 2

Context: ...nload from PIL import Image from timm.data import resolve_data_config from timm.data.transforms_factory import create_t...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ....unsqueeze(0)     pixel_values = processor(image, return_tensors="pt").pixel_values      # verify pixel values    ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...Processor(         do_resize=True,         size={"shortest_edge": timm_transforms[0].size},         resample=pill...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `stage_idx`

Occurrences: 26

Context: ...dings.backbone.bit.embedder.norm.bias"))      for stage_idx in range(len(config.backbone_config.depths)):    ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 18

Context: ...r into queries, keys and values def read_in_q_k_v(state_dict, config, base_model=False):     for i in range(co...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...er.add_argument(         "--push_to_hub", action="store_true", help="Whether to upload the model to the Huggin...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm`

Occurrences: 8

Context: ...cense. """Convert ViT hybrid checkpoints from the timm library."""  import argparse import json from pat...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm.data`

Occurrences: 2

Context: ...import hf_hub_download from PIL import Image from timm.data import resolve_data_config from timm.data.transfo...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm.data.transforms_factory`

Occurrences: 1

Context: ...ge from timm.data import resolve_data_config from timm.data.transforms_factory import create_transform  from transformers import...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm_logits`

Occurrences: 3

Context: ...tputs.pooler_output, atol=1e-3)     else:         timm_logits = timm_model(pixel_values)         assert timm_lo...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm_model`

Occurrences: 6

Context: ... = False      # load original model from timm     timm_model = timm.create_model(vit_name, pretrained=True)   ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm_pixel_values`

Occurrences: 2

Context: ...td.tolist(),     )      image = prepare_img()     timm_pixel_values = transform(image).unsqueeze(0)     pixel_values ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm_pooled_output`

Occurrences: 3

Context: ...its.argmax(-1).item())     if base_model:         timm_pooled_output = timm_model.forward_features(pixel_values)      ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `timm_transforms`

Occurrences: 7

Context: ...(**resolve_data_config({}, model=timm_model))     timm_transforms = transform.transforms      pillow_resamplings = ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ...b import Path  import requests import timm import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ....transforms_factory import create_transform  from transformers import (     BitConfig,     ViTHybridConfig,     ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...THybridImageProcessor,     ViTHybridModel, ) from transformers.image_utils import PILImageResampling from transformers.utils...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers.image_utils import PILImageResampling from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `transforms_factory`

Occurrences: 1

Context: ...mm.data import resolve_data_config from timm.data.transforms_factory import create_transform  from transformers import...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

### `vit_name`

Occurrences: 9

Context: ... im   @torch.no_grad() def convert_vit_checkpoint(vit_name, pytorch_dump_folder_path, push_to_hub=False):   ...

[View in documentation](convert_vit_hybrid_timm_to_pytorch.py_docs.md)

