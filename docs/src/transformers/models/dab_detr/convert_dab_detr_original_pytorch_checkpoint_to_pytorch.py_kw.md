# Keywords: convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/dab_detr/convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 105

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ConditionalDetrImageProcessor`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import ConditionalDetrImageProcessor, DabDetrConfig, DabDetrForObjectDetection from tr...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DabDetrConfig`

Occurrences: 3

Context: ...ransformers import ConditionalDetrImageProcessor, DabDetrConfig, DabDetrForObjectDetection from transformers.util...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `DabDetrForObjectDetection`

Occurrences: 2

Context: ...ort ConditionalDetrImageProcessor, DabDetrConfig, DabDetrForObjectDetection from transformers.utils import logging   logging....

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...rt re from pathlib import Path from typing import Optional  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ...port gc import json import re from pathlib import Path from typing import Optional  import torch from hu...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...e_dict)     model.eval()     logger.info(f"Saving PyTorch model to {pytorch_dump_folder_path}...")     Path...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....group(1)             else:                 raise ValueError(f"Pattern not found in key: {key}")              ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...\.(\d+)\.activation\.weight": r"encoder.layers.\1.activation_fn.weight",     ####################################...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument(         "--model_name",         default="dab-det...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...ginal model state dictionary to HF compatible     all_keys = list(loaded.keys())     new_keys = convert_old_...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ense. """Convert DAB-DETR checkpoints."""  import argparse import gc import json import re from pathlib impo...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bbox_embed`

Occurrences: 3

Context: ...e of the overlap     r"(?<!transformer\.decoder\.)bbox_embed\.layers\.(\d+)\.(bias|weight)": r"bbox_predictor....

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `bbox_predictor`

Occurrences: 2

Context: ...er\.)bbox_embed\.layers\.(\d+)\.(bias|weight)": r"bbox_predictor.layers.\1.\2",     r"transformer\.encoder\.query_...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_kcontent_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.ca_kcontent_proj\.(bias|weight)": r"decoder.layers.\1.cross_attn.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_kpos_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.ca_kpos_proj\.(bias|weight)": r"decoder.layers.\1.cross_attn.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_qcontent_proj`

Occurrences: 1

Context: ...ecoder     r"transformer\.decoder\.layers\.(\d+)\.ca_qcontent_proj\.(bias|weight)": r"decoder.layers.\1.cross_attn.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_qpos_proj`

Occurrences: 1

Context: ...rs.\1.\2",     r"transformer\.decoder\.layers\.0\.ca_qpos_proj\.(bias|weight)": r"decoder.layers.0.cross_attn.cr...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_qpos_sine_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.ca_qpos_sine_proj\.(bias|weight)": r"decoder.layers.\1.cross_attn.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ca_v_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.ca_v_proj\.(bias|weight)": r"decoder.layers.\1.cross_attn.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_embed`

Occurrences: 3

Context: ...ight": r"query_refpoint_embeddings.weight",     r"class_embed\.(bias|weight)": r"class_embed.\1",     # negativ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...fo("Converting image processor...")     format = "coco_detection"     image_processor = ConditionalDetrImageProces...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...  image_processor.push_to_hub(repo_id=model_name, commit_message="Add new image processor")   @torch.no_grad() def...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_encoder`

Occurrences: 1

Context: ...ew_key = key.replace("backbone.0.body", "backbone.conv_encoder.model._backbone")             state_dict[new_key]...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_dab_detr_checkpoint`

Occurrences: 2

Context: ...model_name, commit_message="Add new model")   def convert_dab_detr_checkpoint(model_name, pretrained_model_weights_path, pytorc...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_mllama_weights_to_hf`

Occurrences: 1

Context: ...\2", }   # Copied from transformers.models.mllama.convert_mllama_weights_to_hf.convert_old_keys_to_new_keys def convert_old_keys...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 3

Context: ...ormers.models.mllama.convert_mllama_weights_to_hf.convert_old_keys_to_new_keys def convert_old_keys_to_new_keys(state_dict_keys:...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn`

Occurrences: 10

Context: ....ca_qpos_proj\.(bias|weight)": r"decoder.layers.0.cross_attn.cross_attn_query_pos_proj.\1",     # encoder laye...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_key_content_proj`

Occurrences: 1

Context: ...j\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_key_content_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_key_pos_proj`

Occurrences: 1

Context: ...j\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_key_pos_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 1

Context: ...2\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_layer_norm.\2",     # nm3     r"transformer\.decoder\.layers...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_query_content_proj`

Occurrences: 1

Context: ...j\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_query_content_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_query_pos_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.0.cross_attn.cross_attn_query_pos_proj.\1",     # encoder layers: output projection, 2 f...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_query_pos_sine_proj`

Occurrences: 1

Context: ...j\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_query_pos_sine_proj.\2", }   # Copied from transformers.models.mllama...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cross_attn_value_proj`

Occurrences: 1

Context: ...j\.(bias|weight)": r"decoder.layers.\1.cross_attn.cross_attn_value_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...=format)     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     image_processor.save_pretrained(pytorch...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...(\d+)\.norm2\.(bias|weight)": r"encoder.layers.\1.final_layer_norm.\2",     # activation function weight     r"trans...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  ORIGINAL_TO_CONVERTED_KEY_MAPPING = { ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ptional  import torch from huggingface_hub import hf_hub_download  from transformers import ConditionalDetrImagePro...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...th from typing import Optional  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ... processor...")     format = "coco_detection"     image_processor = ConditionalDetrImageProcessor(format=format)   ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_`

Occurrences: 2

Context: ... values mapping         elif re.search("self_attn.in_proj_(weight|bias)", key):             # Dynamically fi...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `in_proj_value`

Occurrences: 7

Context: ...(f"Pattern not found in key: {key}")              in_proj_value = loaded.pop(key)             if "weight" in key:...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_proj`

Occurrences: 1

Context: ...rt reference point head and query scale MLP     r"input_proj\.(bias|weight)": r"input_projection.\1",     r"re...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `input_projection`

Occurrences: 1

Context: ...ery scale MLP     r"input_proj\.(bias|weight)": r"input_projection.\1",     r"refpoint_embed\.weight": r"query_refpo...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...checkpoints."""  import argparse import gc import json import re from pathlib import Path from typing im...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...state_dict[f"encoder.layers.{layer_num}.self_attn.k_proj.weight"] = in_proj_value[256:512, :]             ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 7

Context: ...ttern, key)             if match:                 layer_num = match.group(1)             else:               ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...del = DabDetrForObjectDetection(config)     model.load_state_dict(state_dict)     model.eval()     logger.info(f"Sa...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `local`

Occurrences: 1

Context: ... id2label.items()}     # load original model from local path     loaded = torch.load(pretrained_model_wei...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...oaded = torch.load(pretrained_model_weights_path, map_location=torch.device("cpu"), weights_only=True)["model"] ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...   return output_dict   def write_image_processor(model_name, pytorch_dump_folder_path, push_to_hub):     logg...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 4

Context: ...         if "backbone.0.body" in key:             new_key = key.replace("backbone.0.body", "backbone.conv_e...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...compatible     all_keys = list(loaded.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)     stat...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ommit_message="Add new image processor")   @torch.no_grad() def write_model(model_name, pretrained_model_we...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...atterns.weight": r"patterns.weight"})      config.num_labels = 91     repo_id = "huggingface/label-files"     ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_patterns`

Occurrences: 2

Context: ... True     if "pat3" in model_name:         config.num_patterns = 3         # only when the number of patterns (n...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...r"transformer\.encoder\.layers\.(\d+)\.self_attn\.out_proj\.(bias|weight)": r"encoder.layers.\1.self_attn.ou...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...weight)": r"decoder.layers.\1.self_attn.self_attn.output_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.c...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...efault is set to false.",     )     args = parser.parse_args()     convert_dab_detr_checkpoint(         args.m...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort argparse import gc import json import re from pathlib import Path from typing import Optional  import t...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pretrained_model_weights_path`

Occurrences: 6

Context: ...")   @torch.no_grad() def write_model(model_name, pretrained_model_weights_path, pytorch_dump_folder_path, push_to_hub):     # lo...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 11

Context: ...e_processor(model_name, pytorch_dump_folder_path, push_to_hub):     logger.info("Converting image processor..."...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 12

Context: ...tput_dict   def write_image_processor(model_name, pytorch_dump_folder_path, push_to_hub):     logger.info("Converting image ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...state_dict[f"encoder.layers.{layer_num}.self_attn.q_proj.weight"] = in_proj_value[:256, :]                ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_refpoint_embeddings`

Occurrences: 1

Context: ..._projection.\1",     r"refpoint_embed\.weight": r"query_refpoint_embeddings.weight",     r"class_embed\.(bias|weight)": r"cla...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `query_scale`

Occurrences: 4

Context: ...dictor.layers.\1.\2",     r"transformer\.encoder\.query_scale\.layers\.(\d+)\.(bias|weight)": r"encoder.query_s...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `random_refpoints_xy`

Occurrences: 1

Context: ...= 10     if "fixxy" in model_name:         config.random_refpoints_xy = True     if "pat3" in model_name:         confi...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ref_anchor_head`

Occurrences: 2

Context: ...t_head.layers.\1.\2",     r"transformer\.decoder\.ref_anchor_head\.layers\.(\d+)\.(bias|weight)": r"decoder.ref_anc...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ref_point_head`

Occurrences: 2

Context: ...ecoder.layernorm.\1",     r"transformer\.decoder\.ref_point_head\.layers\.(\d+)\.(bias|weight)": r"decoder.ref_poi...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `refpoint_embed`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"input_projection.\1",     r"refpoint_embed\.weight": r"query_refpoint_embeddings.weight",   ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ... push_to_hub:         image_processor.push_to_hub(repo_id=model_name, commit_message="Add new image process...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))     id2label = {int(k): v for k...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sa_kcontent_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.sa_kcontent_proj\.(bias|weight)": r"decoder.layers.\1.self_attn.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sa_kpos_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.sa_kpos_proj\.(bias|weight)": r"decoder.layers.\1.self_attn.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sa_qcontent_proj`

Occurrences: 1

Context: ...ecoder     r"transformer\.decoder\.layers\.(\d+)\.sa_qcontent_proj\.(bias|weight)": r"decoder.layers.\1.self_attn.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sa_qpos_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.sa_qpos_proj\.(bias|weight)": r"decoder.layers.\1.self_attn.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `sa_v_proj`

Occurrences: 1

Context: ...j.\2",     r"transformer\.decoder\.layers\.(\d+)\.sa_v_proj\.(bias|weight)": r"decoder.layers.\1.self_attn.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...er_path).mkdir(exist_ok=True)     image_processor.save_pretrained(pytorch_dump_folder_path)      if push_to_hub:   ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 19

Context: ...ection     r"transformer\.encoder\.layers\.(\d+)\.self_attn\.out_proj\.(bias|weight)": r"encoder.layers.\1.se...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_key_content_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.\1.self_attn.self_attn_key_content_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.s...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_key_pos_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.\1.self_attn.self_attn_key_pos_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.s...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...(\d+)\.norm1\.(bias|weight)": r"encoder.layers.\1.self_attn_layer_norm.\2",     # nm2     r"transformer\.encoder\.layers...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_query_content_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.\1.self_attn.self_attn_query_content_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.s...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_query_pos_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.\1.self_attn.self_attn_query_pos_proj.\2",     r"transformer\.decoder\.layers\.(\d+)\.s...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_value_proj`

Occurrences: 1

Context: ...oj\.(bias|weight)": r"decoder.layers.\1.self_attn.self_attn_value_proj.\2",     # q, k, v projections in cross-attention...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  ORIGINAL...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 13

Context: ...keys = convert_old_keys_to_new_keys(all_keys)     state_dict = {}     for key in all_keys:         if "backbon...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...keys_to_new_keys def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `temperature_height`

Occurrences: 1

Context: ...detr-resnet-50-dc5" == model_name:         config.temperature_height = 10         config.temperature_width = 10     if...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `temperature_width`

Occurrences: 1

Context: ...    config.temperature_height = 10         config.temperature_width = 10     if "fixxy" in model_name:         config...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...b import Path from typing import Optional  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import ConditionalDetrImageProcessor, DabDetrConf...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.mllama.convert_mllama_weights_to_hf.convert_old_keys_to_new_keys`

Occurrences: 1

Context: ...s_attn_query_pos_sine_proj.\2", }   # Copied from transformers.models.mllama.convert_mllama_weights_to_hf.convert_old_keys_to_new_keys def convert_old_keys_to_new_keys(state_dict_keys:...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...or, DabDetrConfig, DabDetrForObjectDetection from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port json import re from pathlib import Path from typing import Optional  import torch from huggingface_hu...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...state_dict[f"encoder.layers.{layer_num}.self_attn.v_proj.weight"] = in_proj_value[-256:, :]             el...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...l_weights_path, map_location=torch.device("cpu"), weights_only=True)["model"]     # Renaming the original model ...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def write_image_processor(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `write_model`

Occurrences: 2

Context: ..."Add new image processor")   @torch.no_grad() def write_model(model_name, pretrained_model_weights_path, pytorc...

[View in documentation](convert_dab_detr_original_pytorch_checkpoint_to_pytorch.py_docs.md)

