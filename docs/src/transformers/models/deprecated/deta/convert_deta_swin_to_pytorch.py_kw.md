# Keywords: convert_deta_swin_to_pytorch.py

**File**: `src/transformers/models/deprecated/deta/convert_deta_swin_to_pytorch.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `DetaConfig`

Occurrences: 2

Context: ...d from PIL import Image  from transformers import DetaConfig, DetaForObjectDetection, DetaImageProcessor, Swin...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `DetaForObjectDetection`

Occurrences: 2

Context: ...mport Image  from transformers import DetaConfig, DetaForObjectDetection, DetaImageProcessor, SwinConfig from transformers...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `DetaImageProcessor`

Occurrences: 2

Context: ...ormers import DetaConfig, DetaForObjectDetection, DetaImageProcessor, SwinConfig from transformers.utils import loggin...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import DetaConfig, DetaForObje...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...  import argparse import json from pathlib import Path  import requests import torch from huggingface_hu...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... model and processor         logger.info(f"Saving PyTorch model and processor to {pytorch_dump_folder_path}...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...nfig, DetaForObjectDetection, DetaImageProcessor, SwinConfig from transformers.utils import logging   logging....

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...="deta_swin_pt_o365.pth")     else:         raise ValueError(f"Model name {model_name} not supported")      st...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name",         type=str,       ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `adet_swin_ft`

Occurrences: 1

Context: ...load(repo_id="nielsr/deta-checkpoints", filename="adet_swin_ft.pth")     elif model_name == "deta-swin-large-o36...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../github.com/jozhang97/DETA/tree/master"""  import argparse import json from pathlib import Path  import requ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `assign_first_stage`

Occurrences: 1

Context: ...n_dim=2048,         num_feature_levels=5,         assign_first_stage=True,         with_box_refine=True,         two_s...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `attention_weights`

Occurrences: 8

Context: ...ppend((f"transformer.encoder.layers.{i}.self_attn.attention_weights.weight", f"model.encoder.layers.{i}.self_attn.att...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `backbone_config`

Occurrences: 11

Context: ...(__name__)   def get_deta_config(model_name):     backbone_config = SwinConfig(         embed_dim=192,         dept...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 1

Context: ...coder.class_embed" in key or "transformer.decoder.bbox_embed" in key:             val = state_dict.pop(key)   ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 3

Context: ...t     if model_name == "deta-swin-large":         checkpoint_path = hf_hub_download(repo_id="nielsr/deta-checkpoint...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 1

Context: ...tate_dict.copy():         if "transformer.decoder.class_embed" in key or "transformer.decoder.bbox_embed" in ke...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...cessor     processor = DetaImageProcessor(format="coco_detection")      # verify our conversion on image     img =...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `convert_deta_checkpoint`

Occurrences: 2

Context: ...=True).raw)      return im   @torch.no_grad() def convert_deta_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # stem     # f...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `cross_attn`

Occurrences: 8

Context: ...ame_keys.append((f"transformer.decoder.layers.{i}.cross_attn.sampling_offsets.weight", f"model.decoder.layers....

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...er self-attention layers     hidden_size = config.d_model     for i in range(config.decoder_layers):       ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...ueries=900,         encoder_ffn_dim=2048,         decoder_ffn_dim=2048,         num_feature_levels=5,         assig...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...  # transformer decoder     for i in range(config.decoder_layers):         rename_keys.append((f"transformer.decod...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ..._name):     backbone_config = SwinConfig(         embed_dim=192,         depths=(2, 2, 18, 2),         num_he...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `enc_output`

Occurrences: 1

Context: ...y or "pos_trans" in key or "pix_trans" in key or "enc_output" in key:             val = state_dict.pop(key)   ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...pling_offsets.weight", f"model.decoder.layers.{i}.encoder_attn.sampling_offsets.weight"))         rename_keys.ap...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...ers.{i}.norm1.weight", f"model.decoder.layers.{i}.encoder_attn_layer_norm.weight"))         rename_keys.append((f"transform...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...backbone_config,         num_queries=900,         encoder_ffn_dim=2048,         decoder_ffn_dim=2048,         num_f...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...  # transformer encoder     for i in range(config.encoder_layers):         rename_keys.append((f"transformer.encod...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: .....")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `expected_boxes`

Occurrences: 3

Context: ...], [-7.2943, -4.2611, -4.6617]]         )         expected_boxes = torch.tensor([[0.4987, 0.4969, 0.9999], [0.2549...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ...)     if model_name == "deta-swin-large":         expected_logits = torch.tensor(             [[-7.6308, -2.8485, -...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...ers.{i}.norm2.weight", f"model.encoder.layers.{i}.final_layer_norm.weight"))         rename_keys.append((f"transform...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `get_deta_config`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def get_deta_config(model_name):     backbone_config = SwinConfig(   ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get_deta_config(model_name):     ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import D...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...  # transformer decoder self-attention layers     hidden_size = config.d_model     for i in range(config.decode...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `hidden_states_norms`

Occurrences: 6

Context: ...kbone.0.body.norm1.weight", "model.backbone.model.hidden_states_norms.stage2.weight"))     rename_keys.append(("backbon...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ib import Path  import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `in_proj_bias`

Occurrences: 9

Context: ...yers.{i}.blocks.{j}.attn.qkv.weight")             in_proj_bias = state_dict.pop(f"backbone.0.body.layers.{i}.blo...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `in_proj_weight`

Occurrences: 9

Context: ...tion, this is a single matrix + bias)             in_proj_weight = state_dict.pop(f"backbone.0.body.layers.{i}.blo...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 1

Context: ...mer.decoder", "model.decoder")] = val         if "input_proj" in key:             val = state_dict.pop(key)   ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...  model.eval()      device = "cuda" if torch.cuda.is_available() else "cpu"     model.to(device)      # load ima...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...ang97/DETA/tree/master"""  import argparse import json from pathlib import Path  import requests import ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...  state_dict[f"model.decoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[             hidden_siz...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...odel.backbone.model.encoder.layers.{i}.blocks.{j}.layernorm_after.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...odel.backbone.model.encoder.layers.{i}.blocks.{j}.layernorm_before.weight"))             rename_keys.append((f"backb...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `level_embed`

Occurrences: 1

Context: ...     state_dict["model." + key] = val         if "level_embed" in key or "pos_trans" in key or "pix_trans" in k...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... model = DetaForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      device = "cuda"...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...cessor, SwinConfig from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...d")      state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      # origina...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 13

Context: ...ogging.get_logger(__name__)   def get_deta_config(model_name):     backbone_config = SwinConfig(         embed...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...et(url, stream=True).raw)      return im   @torch.no_grad() def convert_deta_checkpoint(model_name, pytorch...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `num_feature_levels`

Occurrences: 1

Context: ...n_dim=2048,         decoder_ffn_dim=2048,         num_feature_levels=5,         assign_first_stage=True,         with_...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...d_in_swin_q_k_v(state_dict, backbone_config):     num_features = [int(backbone_config.embed_dim * 2**i) for i in...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...ed_dim=192,         depths=(2, 2, 18, 2),         num_heads=(6, 12, 24, 48),         window_size=12,         ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...label-files"     if "o365" in model_name:         num_labels = 366         filename = "object365-id2label.json...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...         backbone_config=backbone_config,         num_queries=900,         encoder_ffn_dim=2048,         decode...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...=(6, 12, 24, 48),         window_size=12,         out_features=["stage2", "stage3", "stage4"],     )      config...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...ppend((f"transformer.decoder.layers.{i}.self_attn.out_proj.weight", f"model.decoder.layers.{i}.self_attn.out...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `output_proj`

Occurrences: 8

Context: ...ppend((f"transformer.encoder.layers.{i}.self_attn.output_proj.weight", f"model.encoder.layers.{i}.self_attn.out...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     convert_deta_checkpoint(args.model_name, ar...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...fmt: off     rename_keys.append(("backbone.0.body.patch_embed.proj.weight", "model.backbone.model.embeddings.pa...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...ed.proj.weight", "model.backbone.model.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("bac...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: .../tree/master"""  import argparse import json from pathlib import Path  import requests import torch from hu...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pix_trans`

Occurrences: 1

Context: ...if "level_embed" in key or "pos_trans" in key or "pix_trans" in key or "enc_output" in key:             val =...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ... = processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]     outputs = model(pi...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pos_trans`

Occurrences: 1

Context: ... + key] = val         if "level_embed" in key or "pos_trans" in key or "pix_trans" in key or "enc_output" in ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...ts.logits[0, :3, :3])     print("Boxes:", outputs.pred_boxes[0, :3, :3])     if model_name == "deta-swin-large...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...no_grad() def convert_deta_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...  state_dict[f"model.decoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:hidden_size, :]       ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `read_in_decoder_q_k_v`

Occurrences: 2

Context: ... in_proj_bias[-dim :]             # fmt: on   def read_in_decoder_q_k_v(state_dict, config):     # transformer decoder se...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `read_in_swin_q_k_v`

Occurrences: 2

Context: ...h encoder layer into queries, keys and values def read_in_swin_q_k_v(state_dict, backbone_config):     num_features = ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): v for k, v in id2label...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `relative_position_bias_table`

Occurrences: 2

Context: ...end((f"backbone.0.body.layers.{i}.blocks.{j}.attn.relative_position_bias_table", f"model.backbone.model.encoder.layers.{i}.block...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `relative_position_index`

Occurrences: 2

Context: ...end((f"backbone.0.body.layers.{i}.blocks.{j}.attn.relative_position_index", f"model.backbone.model.encoder.layers.{i}.block...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...s"))      # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 65

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # stem     # fmt: off     rename_keys.a...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...      two_stage=True,     )      # set labels     repo_id = "huggingface/label-files"     if "o365" in mode...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...son.loads(Path(hf_hub_download(repo_id, filename, repo_type="dataset")).read_text())     id2label = {int(k): ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...arse import json from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...repare_img()     encoding = processor(images=img, return_tensors="pt")     pixel_values = encoding["pixel_values"]...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `sampling_offsets`

Occurrences: 8

Context: ...ppend((f"transformer.encoder.layers.{i}.self_attn.sampling_offsets.weight", f"model.encoder.layers.{i}.self_attn.sam...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 28

Context: ...ame_keys.append((f"transformer.encoder.layers.{i}.self_attn.sampling_offsets.weight", f"model.encoder.layers....

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...ers.{i}.norm1.weight", f"model.encoder.layers.{i}.self_attn_layer_norm.weight"))         rename_keys.append((f"transform...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def get...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 31

Context: ...o queries, keys and values def read_in_swin_q_k_v(state_dict, backbone_config):     num_features = [int(backbo...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ... from pathlib import Path  import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import DetaConfig, DetaForObjectDetection, DetaIm...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ectDetection, DetaImageProcessor, SwinConfig from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `two_stage`

Occurrences: 1

Context: ...stage=True,         with_box_refine=True,         two_stage=True,     )      # set labels     repo_id = "hugg...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...  state_dict[f"model.decoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-hidden_size:, :]      ...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `value_proj`

Occurrences: 8

Context: ...ppend((f"transformer.encoder.layers.{i}.self_attn.value_proj.weight", f"model.encoder.layers.{i}.self_attn.val...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)["model"]      # original state dict     for...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...8, 2),         num_heads=(6, 12, 24, 48),         window_size=12,         out_features=["stage2", "stage3", "st...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

### `with_box_refine`

Occurrences: 1

Context: ...evels=5,         assign_first_stage=True,         with_box_refine=True,         two_stage=True,     )      # set la...

[View in documentation](convert_deta_swin_to_pytorch.py_docs.md)

