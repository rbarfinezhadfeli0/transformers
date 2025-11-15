# Keywords: convert_table_transformer_to_hf.py

**File**: `src/transformers/models/table_transformer/convert_table_transformer_to_hf.py`
**Keywords extracted**: 97

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ... import functional as F  from transformers import DetrImageProcessor, TableTransformerConfig, TableTransformerForObjec...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision.transforms import functional as ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `MultiHeadAttention`

Occurrences: 1

Context: ...ts + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + bias)         in_proj_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...rmer """  import argparse from collections import OrderedDict from pathlib import Path  import torch from huggi...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...d in weights + bias of input projection layer (in PyTorch's MultiHeadAttention, this is a single matrix + b...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `TableTransformerConfig`

Occurrences: 2

Context: ...s F  from transformers import DetrImageProcessor, TableTransformerConfig, TableTransformerForObjectDetection from transfor...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `TableTransformerForObjectDetection`

Occurrences: 2

Context: ...mport DetrImageProcessor, TableTransformerConfig, TableTransformerForObjectDetection from transformers.utils import logging   logging....

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ithub.com/microsoft/table-transformer """  import argparse from collections import OrderedDict from pathlib ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `bbox_cost`

Occurrences: 1

Context: ...os_coefficient=0.4,         class_cost=1,         bbox_cost=5,         giou_cost=2,     )      if "detection"...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `bbox_embed`

Occurrences: 6

Context: ...bias", "class_labels_classifier.bias"),         ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `bbox_loss_coefficient`

Occurrences: 1

Context: ...ficient=1,         ce_loss_coefficient=1,         bbox_loss_coefficient=5,         giou_loss_coefficient=2,         eos_c...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `bbox_predictor`

Occurrences: 7

Context: ...r.bias"),         ("bbox_embed.layers.0.weight", "bbox_predictor.layers.0.weight"),         ("bbox_embed.layers.0....

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `ce_loss_coefficient`

Occurrences: 1

Context: ...cient=1,         dice_loss_coefficient=1,         ce_loss_coefficient=1,         bbox_loss_coefficient=5,         giou_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 12

Context: ...n_proj_bias_cross_attn[-256:]   def resize(image, checkpoint_url):     width, height = image.size     current_max_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `class_cost`

Occurrences: 1

Context: ...efficient=2,         eos_coefficient=0.4,         class_cost=1,         bbox_cost=5,         giou_cost=2,     ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ....norm.bias", "decoder.layernorm.bias"),         ("class_embed.weight", "class_labels_classifier.weight"),      ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `class_labels_classifier`

Occurrences: 3

Context: ...layernorm.bias"),         ("class_embed.weight", "class_labels_classifier.weight"),         ("class_embed.bias", "class_lab...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...e_processor = DetrImageProcessor(         format="coco_detection", max_size=800 if "detection" in checkpoint_url e...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `collections`

Occurrences: 1

Context: ...osoft/table-transformer """  import argparse from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `conv_encoder`

Occurrences: 1

Context: ...ew_key = key.replace("backbone.0.body", "backbone.conv_encoder.model")             new_state_dict[new_key] = val...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `convert_table_transformer_checkpoint`

Occurrences: 2

Context: ..., 0.225])     return image   @torch.no_grad() def convert_table_transformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `current_max_size`

Occurrences: 2

Context: ...eckpoint_url):     width, height = image.size     current_max_size = max(width, height)     target_max_size = 800 if...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `dice_loss_coefficient`

Occurrences: 1

Context: ...snet18",         mask_loss_coefficient=1,         dice_loss_coefficient=1,         ce_loss_coefficient=1,         bbox_lo...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 8

Context: ...ut_proj.weight",             f"decoder.layers.{i}.encoder_attn.out_proj.weight",         )     )     rename_keys...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...er.layers.{i}.norm2.weight", f"decoder.layers.{i}.encoder_attn_layer_norm.weight")     )     rename_keys.append(         (f...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `eos_coefficient`

Occurrences: 1

Context: ...cient=5,         giou_loss_coefficient=2,         eos_coefficient=0.4,         class_cost=1,         bbox_cost=5,  ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `example_pdf`

Occurrences: 1

Context: ...al()      # verify our conversion     filename = "example_pdf.png" if "detection" in checkpoint_url else "examp...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `example_table`

Occurrences: 1

Context: ...e_pdf.png" if "detection" in checkpoint_url else "example_table.png"     file_path = hf_hub_download(repo_id="nie...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: .....")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `expected_boxes`

Occurrences: 3

Context: ...], [-7.3117, -21.0708, 7.4055]]         )         expected_boxes = torch.tensor([[0.4867, 0.1767, 0.6732], [0.6718...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `expected_logits`

Occurrences: 3

Context: ..._url:         expected_shape = (1, 15, 3)         expected_logits = torch.tensor(             [[-6.7897, -16.9985, ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...s)      if "detection" in checkpoint_url:         expected_shape = (1, 15, 3)         expected_logits = torch.tens...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...n" in checkpoint_url else "example_table.png"     file_path = hf_hub_download(repo_id="nielsr/example-pdf", r...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm2.weight", f"encoder.layers.{i}.final_layer_norm.weight"))     rename_keys.append((f"transformer.e...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `functional`

Occurrences: 1

Context: ...L import Image from torchvision.transforms import functional as F  from transformers import DetrImageProcessor...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # here we list all keys to be renamed ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `giou_cost`

Occurrences: 1

Context: ...       class_cost=1,         bbox_cost=5,         giou_cost=2,     )      if "detection" in checkpoint_url:  ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `giou_loss_coefficient`

Occurrences: 1

Context: ...cient=1,         bbox_loss_coefficient=5,         giou_loss_coefficient=2,         eos_coefficient=0.4,         class_cos...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt Path  import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision.transforms...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...dDict from pathlib import Path  import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...bel2id = {v: k for k, v in id2label.items()}      image_processor = DetrImageProcessor(         format="coco_detect...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 11

Context: ...der.layers.{i}.self_attn.in_proj_weight")         in_proj_bias = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `in_proj_bias_cross_attn`

Occurrences: 4

Context: ....multihead_attn.in_proj_weight"         )         in_proj_bias_cross_attn = state_dict.pop(f"{prefix}transformer.decoder.la...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 11

Context: ...ttention, this is a single matrix + bias)         in_proj_weight = state_dict.pop(f"{prefix}transformer.encoder.la...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `in_proj_weight_cross_attn`

Occurrences: 4

Context: ...input projection layer of cross-attention         in_proj_weight_cross_attn = state_dict.pop(             f"{prefix}transform...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...ing box heads rename_keys.extend(     [         ("input_proj.weight", "input_projection.weight"),         ("in...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...keys.extend(     [         ("input_proj.weight", "input_projection.weight"),         ("input_proj.bias", "input_proj...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.k_proj.weight"] = in_proj_weight[256:512, :]         sta...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...leTransformerForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()      # verify our co...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ad original state dict     state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # rename ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")     # rename keys     for src, dest in ren...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `mask_loss_coefficient`

Occurrences: 1

Context: ...ormerConfig(         backbone="resnet18",         mask_loss_coefficient=1,         dice_loss_coefficient=1,         ce_lo...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `max_size`

Occurrences: 1

Context: ...rImageProcessor(         format="coco_detection", max_size=800 if "detection" in checkpoint_url else 1000   ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...ogger.info("Pushing model to the hub...")         model_name = (             "microsoft/table-transformer-dete...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `multihead_attn`

Occurrences: 4

Context: ...   (             f"transformer.decoder.layers.{i}.multihead_attn.out_proj.weight",             f"decoder.layers.{i...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...         if "backbone.0.body" in key:             new_key = key.replace("backbone.0.body", "backbone.conv_e...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 4

Context: ...= val   def rename_backbone_keys(state_dict):     new_state_dict = OrderedDict()     for key, value in state_dict....

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...=[0.229, 0.224, 0.225])     return image   @torch.no_grad() def convert_table_transformer_checkpoint(checkp...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `normalize`

Occurrences: 3

Context: ...cale * height))))      return resized_image   def normalize(image):     image = F.to_tensor(image)     image ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...l:         config.num_queries = 15         config.num_labels = 2         id2label = {0: "table", 1: "table rot...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `num_queries`

Occurrences: 2

Context: ... if "detection" in checkpoint_url:         config.num_queries = 15         config.num_labels = 2         id2lab...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `out_proj`

Occurrences: 12

Context: ...      (f"transformer.encoder.layers.{i}.self_attn.out_proj.weight", f"encoder.layers.{i}.self_attn.out_proj....

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     convert_table_transformer_checkpoint(args.c...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import OrderedDict from pathlib import Path  import torch from huggingface_hub im...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ... image = Image.open(file_path).convert("RGB")     pixel_values = normalize(resize(image, checkpoint_url)).unsque...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...its, atol=1e-4)     assert torch.allclose(outputs.pred_boxes[0, :3, :3], expected_boxes, atol=1e-4)     print(...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...vert_table_transformer_checkpoint(checkpoint_url, pytorch_dump_folder_path, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.q_proj.weight"] = in_proj_weight[:256, :]         state_...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `query_embed`

Occurrences: 1

Context: ...t_proj.bias", "input_projection.bias"),         ("query_embed.weight", "query_position_embeddings.weight"),    ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `query_position_embeddings`

Occurrences: 1

Context: ...rojection.bias"),         ("query_embed.weight", "query_position_embeddings.weight"),         ("transformer.encoder.norm.weig...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `read_in_q_k_v`

Occurrences: 2

Context: ...ict[key] = value      return new_state_dict   def read_in_q_k_v(state_dict):     prefix = ""      # first: transf...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `rename_backbone_keys`

Occurrences: 2

Context: ...ate_dict.pop(old)     state_dict[new] = val   def rename_backbone_keys(state_dict):     new_state_dict = OrderedDict()  ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...", "bbox_predictor.layers.2.bias"),     ] )   def rename_key(state_dict, old, new):     val = state_dict.pop(o...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 27

Context: ...original name on the left, our name on the right) rename_keys = [] for i in range(6):     # encoder layers: out...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...xample_table.png"     file_path = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filena...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...h = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filename=filename)     image = Image.o...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `resize`

Occurrences: 3

Context: ...roj.bias"] = in_proj_bias_cross_attn[-256:]   def resize(image, checkpoint_url):     width, height = image...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `resized_image`

Occurrences: 2

Context: ...   scale = target_max_size / current_max_size     resized_image = image.resize((int(round(scale * width)), int(ro...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `self_attn`

Occurrences: 24

Context: ...append(         (f"transformer.encoder.layers.{i}.self_attn.out_proj.weight", f"encoder.layers.{i}.self_attn....

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...er.layers.{i}.norm1.weight", f"encoder.layers.{i}.self_attn_layer_norm.weight")     )     rename_keys.append((f"transfor...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  # here w...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `state_dict`

Occurrences: 39

Context: ...edictor.layers.2.bias"),     ] )   def rename_key(state_dict, old, new):     val = state_dict.pop(old)     sta...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `target_max_size`

Occurrences: 2

Context: ...ize     current_max_size = max(width, height)     target_max_size = 800 if "detection" in checkpoint_url else 1000 ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `to_tensor`

Occurrences: 1

Context: ...sized_image   def normalize(image):     image = F.to_tensor(image)     image = F.normalize(image, mean=[0.485...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...port OrderedDict from pathlib import Path  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision.transforms import functional as F  from transformers import ...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rchvision.transforms import functional as F  from transformers import DetrImageProcessor, TableTransformerConfig...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...erConfig, TableTransformerForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...        state_dict[f"encoder.layers.{i}.self_attn.v_proj.weight"] = in_proj_weight[-256:, :]         state...

[View in documentation](convert_table_transformer_to_hf.py_docs.md)

