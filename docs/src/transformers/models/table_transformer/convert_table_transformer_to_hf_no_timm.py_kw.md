# Keywords: convert_table_transformer_to_hf_no_timm.py

**File**: `src/transformers/models/table_transformer/convert_table_transformer_to_hf_no_timm.py`
**Keywords extracted**: 106

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ... import functional as F  from transformers import DetrImageProcessor, ResNetConfig, TableTransformerConfig, TableTrans...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision.transforms import functional as ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `Path`

Occurrences: 3

Context: ...nsformer """  import argparse from pathlib import Path  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...                )             )             # all ResNet stages except the first one have a downsample as ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `ResNetConfig`

Occurrences: 2

Context: ...s F  from transformers import DetrImageProcessor, ResNetConfig, TableTransformerConfig, TableTransformerForObjec...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `TableTransformerConfig`

Occurrences: 2

Context: ...sformers import DetrImageProcessor, ResNetConfig, TableTransformerConfig, TableTransformerForObjectDetection from transfor...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `TableTransformerForObjectDetection`

Occurrences: 2

Context: ...eProcessor, ResNetConfig, TableTransformerConfig, TableTransformerForObjectDetection from transformers.utils import logging   logging....

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ithub.com/microsoft/table-transformer """  import argparse from pathlib import Path  import torch from huggi...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `backbone_config`

Occurrences: 5

Context: ...   # stages     for stage_idx in range(len(config.backbone_config.depths)):         for layer_idx in range(config.b...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `bbox_cost`

Occurrences: 1

Context: ...os_coefficient=0.4,         class_cost=1,         bbox_cost=5,         giou_cost=2,     )      # load origina...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `bbox_embed`

Occurrences: 6

Context: ...", "class_labels_classifier.bias"),             ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 1

Context: ...ficient=1,         ce_loss_coefficient=1,         bbox_loss_coefficient=5,         giou_loss_coefficient=2,         eos_c...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `bbox_predictor`

Occurrences: 7

Context: ...as"),             ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight"),             ("bbox_embed.layer...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `ce_loss_coefficient`

Occurrences: 1

Context: ...cient=1,         dice_loss_coefficient=1,         ce_loss_coefficient=1,         bbox_loss_coefficient=5,         giou_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `checkpoint_url`

Occurrences: 11

Context: ...n_proj_bias_cross_attn[-256:]   def resize(image, checkpoint_url):     width, height = image.size     current_max_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `class_cost`

Occurrences: 1

Context: ...efficient=2,         eos_coefficient=0.4,         class_cost=1,         bbox_cost=5,         giou_cost=2,     ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ...m.bias", "decoder.layernorm.bias"),             ("class_embed.weight", "class_labels_classifier.weight"),      ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `class_labels_classifier`

Occurrences: 3

Context: ...rnorm.bias"),             ("class_embed.weight", "class_labels_classifier.weight"),             ("class_embed.bias", "class...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...     image_processor = DetrImageProcessor(format="coco_detection", size={"longest_edge": 800})     model = TableTr...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `conv_encoder`

Occurrences: 21

Context: ...append(("backbone.0.body.conv1.weight", "backbone.conv_encoder.model.embedder.embedder.convolution.weight"))    ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `convert_table_transformer_checkpoint`

Occurrences: 2

Context: ..., 0.225])     return image   @torch.no_grad() def convert_table_transformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def create_rename_keys(config):     # here we list all keys to be rename...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `current_max_size`

Occurrences: 2

Context: ...eckpoint_url):     width, height = image.size     current_max_size = max(width, height)     target_max_size = 800 if...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 1

Context: ...e=False,         mask_loss_coefficient=1,         dice_loss_coefficient=1,         ce_loss_coefficient=1,         bbox_lo...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...roj.weight",                 f"decoder.layers.{i}.encoder_attn.out_proj.weight",             )         )        ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...er.layers.{i}.norm2.weight", f"decoder.layers.{i}.encoder_attn_layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...       )     # fmt: on      for i in range(config.encoder_layers):         # encoder layers: output projection, 2 ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `eos_coefficient`

Occurrences: 1

Context: ...cient=5,         giou_loss_coefficient=2,         eos_coefficient=0.4,         class_cost=1,         bbox_cost=5,  ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `example_pdf`

Occurrences: 1

Context: ...al()      # verify our conversion     filename = "example_pdf.png" if "detection" in checkpoint_url else "examp...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `example_table`

Occurrences: 1

Context: ...e_pdf.png" if "detection" in checkpoint_url else "example_table.png"     file_path = hf_hub_download(repo_id="nie...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: .....")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `expected_boxes`

Occurrences: 3

Context: ...], [-7.3117, -21.0708, 7.4055]]         )         expected_boxes = torch.tensor([[0.4867, 0.1767, 0.6732], [0.6718...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ..._url:         expected_shape = (1, 15, 3)         expected_logits = torch.tensor(             [[-6.7897, -16.9985, ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...s)      if "detection" in checkpoint_url:         expected_shape = (1, 15, 3)         expected_logits = torch.tens...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...n" in checkpoint_url else "example_table.png"     file_path = hf_hub_download(repo_id="nielsr/example-pdf", r...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm2.weight", f"encoder.layers.{i}.final_layer_norm.weight")         )         rename_keys.append((f"...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...oad state dict     backbone_config = ResNetConfig.from_pretrained(         "microsoft/resnet-18", out_features=["st...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `functional`

Occurrences: 1

Context: ...L import Image from torchvision.transforms import functional as F  from transformers import DetrImageProcessor...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def create_rename_keys(config):     #...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `giou_cost`

Occurrences: 1

Context: ...       class_cost=1,         bbox_cost=5,         giou_cost=2,     )      # load original state dict     stat...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 1

Context: ...cient=1,         bbox_loss_coefficient=5,         giou_loss_coefficient=2,         eos_coefficient=0.4,         class_cos...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt Path  import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision.transforms...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...parse from pathlib import Path  import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...bel2id = {v: k for k, v in id2label.items()}      image_processor = DetrImageProcessor(format="coco_detection", siz...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `in_proj_bias`

Occurrences: 11

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `in_proj_bias_cross_attn`

Occurrences: 4

Context: ....multihead_attn.in_proj_weight"         )         in_proj_bias_cross_attn = state_dict.pop(f"{prefix}transformer.decoder.la...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `in_proj_weight`

Occurrences: 11

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `in_proj_weight_cross_attn`

Occurrences: 4

Context: ...input projection layer of cross-attention         in_proj_weight_cross_attn = state_dict.pop(             f"{prefix}transform...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...s     rename_keys.extend(         [             ("input_proj.weight", "input_projection.weight"),             ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...end(         [             ("input_proj.weight", "input_projection.weight"),             ("input_proj.bias", "input_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `is_panoptic`

Occurrences: 2

Context: ...e_dict[new] = val   def read_in_q_k_v(state_dict, is_panoptic=False):     prefix = ""     if is_panoptic:      ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]         sta...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `layer_idx`

Occurrences: 32

Context: ...(len(config.backbone_config.depths)):         for layer_idx in range(config.backbone_config.depths[stage_idx]...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...leTransformerForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      # verify our co...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ad original state dict     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")      # rename...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...etrImageProcessor(format="coco_detection", size={"longest_edge": 800})     model = TableTransformerForObjectDete...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")      # rename keys     for src, dest in cr...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 1

Context: ..._config,         use_timm_backbone=False,         mask_loss_coefficient=1,         dice_loss_coefficient=1,         ce_lo...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...ogger.info("Pushing model to the hub...")         model_name = (             "microsoft/table-transformer-dete...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...                 f"transformer.decoder.layers.{i}.multihead_attn.out_proj.weight",                 f"decoder.layer...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...=[0.229, 0.224, 0.225])     return image   @torch.no_grad() def convert_table_transformer_checkpoint(checkp...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `no_timm`

Occurrences: 2

Context: ...)         model.push_to_hub(model_name, revision="no_timm")         image_processor.push_to_hub(model_name,...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `normalize`

Occurrences: 3

Context: ...cale * height))))      return resized_image   def normalize(image):     image = F.to_tensor(image)     image ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...l:         config.num_queries = 15         config.num_labels = 2         id2label = {0: "table", 1: "table rot...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `num_queries`

Occurrences: 2

Context: ... if "detection" in checkpoint_url:         config.num_queries = 15         config.num_labels = 2         id2lab...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...g.from_pretrained(         "microsoft/resnet-18", out_features=["stage1", "stage2", "stage3", "stage4"]     )   ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `out_proj`

Occurrences: 12

Context: ...       f"transformer.encoder.layers.{i}.self_attn.out_proj.weight",                 f"encoder.layers.{i}.sel...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     convert_table_transformer_checkpoint(args.c...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...osoft/table-transformer """  import argparse from pathlib import Path  import torch from huggingface_hub im...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image = Image.open(file_path).convert("RGB")     pixel_values = normalize(resize(image, checkpoint_url)).unsque...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...its, atol=1e-4)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_boxes, atol=1e-4)     print(...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...vert_table_transformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]         state_...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...oj.bias", "input_projection.bias"),             ("query_embed.weight", "query_position_embeddings.weight"),    ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...ction.bias"),             ("query_embed.weight", "query_position_embeddings.weight"),             ("transformer.decoder.norm....

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...ate_dict.pop(old)     state_dict[new] = val   def read_in_q_k_v(state_dict, is_panoptic=False):     prefix = ""  ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..."),         ]     )      return rename_keys   def rename_key(state_dict, old, new):     val = state_dict.pop(o...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `rename_keys`

Occurrences: 47

Context: ...inal name on the left, our name on the right)     rename_keys = []      # stem     # fmt: off     rename_keys.a...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...xample_table.png"     file_path = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filena...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...h = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filename=filename)     image = Image.o...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `resize`

Occurrences: 3

Context: ...roj.bias"] = in_proj_bias_cross_attn[-256:]   def resize(image, checkpoint_url):     width, height = image...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...   scale = target_max_size / current_max_size     resized_image = image.resize((int(round(scale * width)), int(ro...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `running_mean`

Occurrences: 8

Context: ...s"))     rename_keys.append(("backbone.0.body.bn1.running_mean", "backbone.conv_encoder.model.embedder.embedder....

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `running_var`

Occurrences: 9

Context: ...n"))     rename_keys.append(("backbone.0.body.bn1.running_var", "backbone.conv_encoder.model.embedder.embedder....

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ...                 f"transformer.encoder.layers.{i}.self_attn.out_proj.weight",                 f"encoder.layer...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm1.weight", f"encoder.layers.{i}.self_attn_layer_norm.weight")         )         rename_keys.append(   ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def cre...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `stage_idx`

Occurrences: 33

Context: ...normalization.running_var"))     # stages     for stage_idx in range(len(config.backbone_config.depths)):    ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `state_dict`

Occurrences: 35

Context: ... ]     )      return rename_keys   def rename_key(state_dict, old, new):     val = state_dict.pop(old)     sta...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `target_max_size`

Occurrences: 2

Context: ...ize     current_max_size = max(width, height)     target_max_size = 800 if "detection" in checkpoint_url else 1000 ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `to_tensor`

Occurrences: 1

Context: ...sized_image   def normalize(image):     image = F.to_tensor(image)     image = F.normalize(image, mean=[0.485...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `torch`

Occurrences: 9

Context: ... import argparse from pathlib import Path  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision.transforms import functional as F  from transformers import ...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rchvision.transforms import functional as F  from transformers import DetrImageProcessor, ResNetConfig, TableTra...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...erConfig, TableTransformerForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `use_timm_backbone`

Occurrences: 1

Context: ...         backbone_config=backbone_config,         use_timm_backbone=False,         mask_loss_coefficient=1,         d...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]         state...

[View in documentation](convert_table_transformer_to_hf_no_timm.py_docs.md)

