# Keywords: convert_maskformer_swin_to_pytorch.py

**File**: `src/transformers/models/maskformer/convert_maskformer_swin_to_pytorch.py`
**Keywords extracted**: 101

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import MaskFormerConfig, MaskF...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `MaskFormer`

Occurrences: 5

Context: ...s and # limitations under the License. """Convert MaskFormer checkpoints with Swin backbone from the original ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `MaskFormerConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import MaskFormerConfig, MaskFormerForInstanceSegmentation, MaskFormerIma...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 2

Context: ...Image  from transformers import MaskFormerConfig, MaskFormerForInstanceSegmentation, MaskFormerImageProcessor, SwinConfig from transf...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 2

Context: ...kFormerConfig, MaskFormerForInstanceSegmentation, MaskFormerImageProcessor, SwinConfig from transformers.utils import loggin...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ... json import os import pickle from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...orInstanceSegmentation, MaskFormerImageProcessor, SwinConfig from transformers.utils import logging  from ...u...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...get("TRUST_REMOTE_CODE", "False")):         raise ValueError(             "This part uses `pickle.load` which ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="maskfor...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...github.com/facebookresearch/MaskFormer"""  import argparse import json import os import pickle from pathlib ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 11

Context: ...  def get_maskformer_config(model_name: str):     backbone_config = SwinConfig.from_pretrained(         "microsoft/...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...nvert_maskformer_checkpoint(     model_name: str, checkpoint_path: str, pytorch_dump_folder_path: str, push_to_hub:...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...      rename_keys.append(("sem_seg_head.predictor.class_embed.weight", "class_predictor.weight"))     rename_ke...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...nd(("sem_seg_head.predictor.class_embed.weight", "class_predictor.weight"))     rename_keys.append(("sem_seg_head.p...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `class_queries_logits`

Occurrences: 2

Context: ...s = model(**inputs)      print("Logits:", outputs.class_queries_logits[0, :3, :3])      if model_name == "maskformer-swi...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `convert_maskformer_checkpoint`

Occurrences: 2

Context: ...m=True).raw)     return im   @torch.no_grad() def convert_maskformer_checkpoint(     model_name: str, checkpoint_path: str, pytor...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ..., v in id2label.items()}      return config   def create_rename_keys(config):     rename_keys = []     # stem     # fm...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...# Transformer decoder     for idx in range(config.decoder_config.decoder_layers):         # self-attention out pro...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...ecoder     for idx in range(config.decoder_config.decoder_layers):         # self-attention out projection        ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `do_reduce_labels`

Occurrences: 3

Context: ... = 65535     else:         ignore_index = 255     do_reduce_labels = "ade" in model_name     image_processor = MaskF...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ..._config):     num_features = [int(backbone_config.embed_dim * 2**i) for i in range(len(backbone_config.depths...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ..., f"model.transformer_module.decoder.layers.{idx}.encoder_attn.out_proj.weight"))         rename_keys.append((f"...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ..., f"model.transformer_module.decoder.layers.{idx}.encoder_attn_layer_norm.weight"))         rename_keys.append((f"sem_seg_h...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...h}")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 2

Context: ...model_name == "maskformer-swin-tiny-ade":         expected_logits = torch.tensor(             [[3.6353, -4.4770, -2...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ..., f"model.transformer_module.decoder.layers.{idx}.final_layer_norm.weight"))         rename_keys.append((f"sem_seg_h...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ate_dict.items():         state_dict[key] = torch.from_numpy(value)      # load 🤗 model     model = MaskFormer...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...odel_name: str):     backbone_config = SwinConfig.from_pretrained(         "microsoft/swin-tiny-patch4-window7-224"...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_maskformer_config(model_name:...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `get_maskformer_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_maskformer_config(model_name: str):     backbone_config = SwinConfi...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import M...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...der_q_k_v(state_dict, config):     # fmt: off     hidden_size = config.decoder_config.hidden_size     for idx i...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 2

Context: ...rm{i}.weight", f"model.pixel_level_module.encoder.hidden_states_norms.{i}.weight"))         rename_keys.append((f"backb...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `ignore_index`

Occurrences: 5

Context: ...pare_img()     if "vistas" in model_name:         ignore_index = 65     elif "cityscapes" in model_name:        ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...55     do_reduce_labels = "ade" in model_name     image_processor = MaskFormerImageProcessor(ignore_index=ignore_in...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 14

Context: ...yers.{i}.blocks.{j}.attn.qkv.weight")             in_proj_bias = state_dict.pop(f"backbone.layers.{i}.blocks.{j}...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 14

Context: ...tion, this is a single matrix + bias)             in_proj_weight = state_dict.pop(f"backbone.layers.{i}.blocks.{j}...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...      rename_keys.append(("sem_seg_head.predictor.input_proj.weight", "model.transformer_module.input_projecti...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...tor.input_proj.weight", "model.transformer_module.input_projection.weight"))     rename_keys.append(("sem_seg_head.p...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `json`

Occurrences: 8

Context: ...ookresearch/MaskFormer"""  import argparse import json import os import pickle from pathlib import Path ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...transformer_module.decoder.layers.{idx}.self_attn.k_proj.weight"] = in_proj_weight[hidden_size : hidden_si...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...odule.encoder.model.encoder.layers.{i}.blocks.{j}.layernorm_after.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...odule.encoder.model.encoder.layers.{i}.blocks.{j}.layernorm_before.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...shape)      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     assert missing_keys...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...cessor, SwinConfig from transformers.utils import logging  from ...utils import strtobool   logging.set_ver...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...     rename_keys.append((f"sem_seg_head.predictor.mask_embed.layers.{i}.weight", f"mask_embedder.{i}.0.weight"...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `mask_embedder`

Occurrences: 2

Context: ...g_head.predictor.mask_embed.layers.{i}.weight", f"mask_embedder.{i}.0.weight"))         rename_keys.append((f"sem...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `mask_features`

Occurrences: 2

Context: ...k.1.bias"))     rename_keys.append(("sem_seg_head.mask_features.weight", "model.pixel_level_module.decoder.mask_p...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...atures.weight", "model.pixel_level_module.decoder.mask_projection.weight"))     rename_keys.append(("sem_seg_head.m...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...rameters():         print(name, param.shape)      missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 17

Context: ....get_logger(__name__)   def get_maskformer_config(model_name: str):     backbone_config = SwinConfig.from_pret...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...g_head.predictor.transformer.decoder.layers.{idx}.multihead_attn.out_proj.weight", f"model.transformer_module.deco...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...g)     model.eval()      for name, param in model.named_parameters():         print(name, param.shape)      missing_...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...get(url, stream=True).raw)     return im   @torch.no_grad() def convert_maskformer_checkpoint(     model_na...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...d_in_swin_q_k_v(state_dict, backbone_config):     num_features = [int(backbone_config.embed_dim * 2**i) for i in...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ..._name:         # this should be ok         config.num_labels = 847         filename = "maskformer-ade20k-full-...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...        "microsoft/swin-tiny-patch4-window7-224", out_features=["stage1", "stage2", "stage3", "stage4"]     )   ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 8

Context: ...dictor.transformer.decoder.layers.{idx}.self_attn.out_proj.weight", f"model.transformer_module.decoder.layer...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_maskformer_checkpoint(         args...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...     # fmt: off     rename_keys.append(("backbone.patch_embed.proj.weight", "model.pixel_level_module.encoder.m...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...model.pixel_level_module.encoder.model.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("bac...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse import json import os import pickle from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `pickle`

Occurrences: 5

Context: ..."""  import argparse import json import os import pickle from pathlib import Path  import requests import ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `pixel_level_module`

Occurrences: 40

Context: ...ppend(("backbone.patch_embed.proj.weight", "model.pixel_level_module.encoder.model.embeddings.patch_embeddings.project...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img() -> torch.Tensor:     url = "http://images.cocod...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint_path: str, pytorch_dump_folder_path: str, push_to_hub: bool = False ):     """     Copy/paste/tweak mod...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...point(     model_name: str, checkpoint_path: str, pytorch_dump_folder_path: str, push_to_hub: bool = False ):     """     Co...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...transformer_module.decoder.layers.{idx}.self_attn.q_proj.weight"] = in_proj_weight[: hidden_size, :]      ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `queries_embedder`

Occurrences: 1

Context: ...or.query_embed.weight", "model.transformer_module.queries_embedder.weight"))      rename_keys.append(("sem_seg_head....

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...p     rename_keys.append(("sem_seg_head.predictor.query_embed.weight", "model.transformer_module.queries_embedd...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `read_in_decoder_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_decoder_q_k_v(state_dict, config):     # fmt: off     hidden_si...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `read_in_swin_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_swin_q_k_v(state_dict, backbone_config):     num_features = ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...eys.append((f"backbone.layers.{i}.blocks.{j}.attn.relative_position_bias_table", f"model.pixel_level_module.encoder.model.encode...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...eys.append((f"backbone.layers.{i}.blocks.{j}.attn.relative_position_index", f"model.pixel_level_module.encoder.model.encode...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))     # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 59

Context: ...turn config   def create_rename_keys(config):     rename_keys = []     # stem     # fmt: off     rename_keys.ap...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...ormerConfig(backbone_config=backbone_config)      repo_id = "huggingface/label-files"     if "ade20k-full" ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...os import pickle from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...duce_labels)      inputs = image_processor(image, return_tensors="pt")      outputs = model(**inputs)      print("...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...g_head.predictor.transformer.decoder.layers.{idx}.self_attn.out_proj.weight", f"model.transformer_module.deco...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ..., f"model.transformer_module.decoder.layers.{idx}.self_attn_layer_norm.weight"))         rename_keys.append((f"sem_seg_h...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `sem_seg_head`

Occurrences: 38

Context: ...s.{i}.bias"))      # FPN     rename_keys.append(("sem_seg_head.layer_4.weight", "model.pixel_level_module.decode...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...logging  from ...utils import strtobool   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `source_index`

Occurrences: 7

Context: ...l_level_module.decoder.fpn.stem.1.bias"))     for source_index, target_index in zip(range(3, 0, -1), range(0, 3)...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 35

Context: ...o queries, keys and values def read_in_swin_q_k_v(state_dict, backbone_config):     num_features = [int(backbo...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `strtobool`

Occurrences: 2

Context: ...ormers.utils import logging  from ...utils import strtobool   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `target_index`

Occurrences: 7

Context: ....decoder.fpn.stem.1.bias"))     for source_index, target_index in zip(range(3, 0, -1), range(0, 3)):         ren...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `torch`

Occurrences: 7

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `transformer_module`

Occurrences: 31

Context: ....layers.{idx}.self_attn.out_proj.weight", f"model.transformer_module.decoder.layers.{idx}.self_attn.out_proj.weight"))...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import MaskFormerConfig, MaskFormerForInstanceSeg...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tation, MaskFormerImageProcessor, SwinConfig from transformers.utils import logging  from ...utils import strtobool   ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...      print(name, param.shape)      missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...transformer_module.decoder.layers.{idx}.self_attn.v_proj.weight"] = in_proj_weight[-hidden_size :, :]     ...

[View in documentation](convert_maskformer_swin_to_pytorch.py_docs.md)

