# Keywords: convert_lightglue_to_hf.py

**File**: `src/transformers/models/lightglue/convert_lightglue_to_hf.py`
**Keywords extracted**: 103

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `AutoModelForKeypointDetection`

Occurrences: 2

Context: ...port load_dataset  from transformers import (     AutoModelForKeypointDetection,     LightGlueForKeypointMatching,     LightGlueI...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `LightGlue`

Occurrences: 4

Context: ... DEFAULT_CHECKPOINT_URL = "https://github.com/cvg/LightGlue/releases/download/v0.1_arxiv/superpoint_lightglue...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `LightGlueConfig`

Occurrences: 2

Context: ...s.models.lightglue.configuration_lightglue import LightGlueConfig   DEFAULT_CHECKPOINT_URL = "https://github.com/cv...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `LightGlueForKeypointMatching`

Occurrences: 4

Context: ...s import (     AutoModelForKeypointDetection,     LightGlueForKeypointMatching,     LightGlueImageProcessor, ) from transformers...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `LightGlueImageProcessor`

Occurrences: 4

Context: ...tDetection,     LightGlueForKeypointMatching,     LightGlueImageProcessor, ) from transformers.models.lightglue.configurati...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default=DEFA...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `add_keypoint_detector_state_dict`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def add_keypoint_detector_state_dict(lightglue_state_dict):     keypoint_detector = Au...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...kpoint_url)      print("Converting model...")     all_keys = list(original_state_dict.keys())     new_keys =...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import os import re  import torch from ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 7

Context: ...ch.no_grad() def write_model(     model_path,     checkpoint_url,     organization,     safe_serialization=True,  ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...po_id=f"{organization}/{model_name}",             commit_message="Add model",         )         config.push_to_hub...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `configuration_lightglue`

Occurrences: 1

Context: ...geProcessor, ) from transformers.models.lightglue.configuration_lightglue import LightGlueConfig   DEFAULT_CHECKPOINT_URL =...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...).token.0": r"token_confidence.\1.token", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str]):     """     This fun...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 9

Context: ..."cross_attn.(\d+).to_qk": r"transformer_layers.\1.cross_attention.to_qk",     r"cross_attn.(\d+).to_v": r"transform...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 6

Context: ....3": r"transformer_layers.\1.self_mlp.fc2",     r"cross_attn.(\d+).to_qk": r"transformer_layers.\1.cross_atten...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `cross_mlp`

Occurrences: 3

Context: ..."cross_attn.(\d+).ffn.0": r"transformer_layers.\1.cross_mlp.fc1",     r"cross_attn.(\d+).ffn.1": r"transforme...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import gc import os import re  import torch from datasets import load_dataset  from transformers import (  ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `descriptor_dim`

Occurrences: 1

Context: ...----------      config = LightGlueConfig(         descriptor_dim=256,         num_hidden_layers=9,         num_att...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `do_grayscale`

Occurrences: 1

Context: ...        image_processor = LightGlueImageProcessor(do_grayscale=True)     else:         image_processor = LightGl...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...push_to_hub=False, ):     os.makedirs(model_path, exist_ok=True)      # ------------------------------------...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_matches_shape`

Occurrences: 2

Context: ...em()      expected_max_number_keypoints = 866     expected_matches_shape = torch.Size((len(images), 2, expected_max_number...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_matches_values`

Occurrences: 2

Context: ...(images), 2, expected_max_number_keypoints))      expected_matches_values = torch.tensor([-1, -1, 5, -1, -1, 19, -1, 10, -1...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_matching_scores_shape`

Occurrences: 2

Context: ...n(images), 2, expected_max_number_keypoints))     expected_matching_scores_shape = torch.Size((len(images), 2, expected_max_number...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_matching_scores_values`

Occurrences: 2

Context: ...1, 10, -1, 11], dtype=torch.int64).to(device)     expected_matching_scores_values = torch.tensor([0, 0, 0.2997, 0, 0, 0.6762, 0, 0....

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_max_number_keypoints`

Occurrences: 3

Context: ...orch.sum(outputs.matches[0][0] != -1).item()      expected_max_number_keypoints = 866     expected_matches_shape = torch.Size((le...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `expected_number_of_matches`

Occurrences: 2

Context: ...0, 0.6762, 0, 0.8826, 0, 0.5583]).to(device)      expected_number_of_matches = 140      assert outputs.matches.shape == expect...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `final_proj`

Occurrences: 1

Context: ...yers.\1.matchability",     r"log_assignment.(\d+).final_proj": r"match_assignment_layers.\1.final_projection",...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `final_projection`

Occurrences: 1

Context: ...t.(\d+).final_proj": r"match_assignment_layers.\1.final_projection",     r"token_confidence.(\d+).token.0": r"token_...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...keypoint_detector = AutoModelForKeypointDetection.from_pretrained("magic-leap-community/superpoint")     keypoint_d...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...alse):     if "superpoint" in model_name:         image_processor = LightGlueImageProcessor(do_grayscale=True)     ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...tate_dict[f"transformer_layers.{i}.self_attention.k_proj.weight"] = key_weight         state_dict[f"transf...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `key_bias`

Occurrences: 2

Context: ...ight[:, 1], Wqkv_weight[:, 2]         query_bias, key_bias, value_bias = Wqkv_bias[:, 0], Wqkv_bias[:, 1], W...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `key_weight`

Occurrences: 2

Context: ...= Wqkv_bias.reshape(256, 3)         query_weight, key_weight, value_weight = Wqkv_weight[:, 0], Wqkv_weight[:,...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `keypoint_detector`

Occurrences: 3

Context: ...nt_detector_state_dict(lightglue_state_dict):     keypoint_detector = AutoModelForKeypointDetection.from_pretrained("...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `keypoint_detector_state_dict`

Occurrences: 2

Context: ...pretrained("magic-leap-community/superpoint")     keypoint_detector_state_dict = keypoint_detector.state_dict()     for k, v in ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...tn.(\d+).ffn.1": r"transformer_layers.\1.self_mlp.layer_norm",     r"self_attn.(\d+).ffn.3": r"transformer_lay...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `lightglue_state_dict`

Occurrences: 3

Context: ...utput_dict   def add_keypoint_detector_state_dict(lightglue_state_dict):     keypoint_detector = AutoModelForKeypointDet...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...t os import re  import torch from datasets import load_dataset  from transformers import (     AutoModelForKeypo...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = LightGlueForKeypointMatching(config)     model.load_state_dict(state_dict)     print("Checkpoint loaded successf...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...int_url}...")     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)      print("Converting model...")...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `log_assignment`

Occurrences: 3

Context: ...3": r"transformer_layers.\1.cross_mlp.fc2",     r"log_assignment.(\d+).matchability": r"match_assignment_layers.\1...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `log_assignment_r_key`

Occurrences: 3

Context: ...ange(9):         # Remove unused r values         log_assignment_r_key = f"log_assignment.{i}.r"         if state_dict.g...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `match_assignment_layers`

Occurrences: 2

Context: ...fc2",     r"log_assignment.(\d+).matchability": r"match_assignment_layers.\1.matchability",     r"log_assignment.(\d+).fina...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `matching_scores`

Occurrences: 2

Context: ...0]     predicted_matching_scores_values = outputs.matching_scores[0, 0, 20:30]      predicted_number_of_matches = t...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `model_name`

Occurrences: 8

Context: ...h)     print("Model reloaded successfully.")      model_name = "lightglue"     if "superpoint" in checkpoint_u...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...tate_dict   @torch.no_grad() def write_model(     model_path,     checkpoint_url,     organization,     safe_s...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         state_dict[new_key] = ori...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...  all_keys = list(original_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...").to(device)     model.to(device)     with torch.no_grad():         outputs = model(**inputs, output_hidde...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tor_dim=256,         num_hidden_layers=9,         num_attention_heads=4,     )     config.architectures = ["LightGlueFo...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...htGlueConfig(         descriptor_dim=256,         num_hidden_layers=9,         num_attention_heads=4,     )     confi...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...out_proj": r"transformer_layers.\1.self_attention.o_proj",     r"self_attn.(\d+).ffn.0": r"transformer_lay...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ... from the checkpoint at {checkpoint_url}...")     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...rs.\1.self_attention.Wqkv",     r"self_attn.(\d+).out_proj": r"transformer_layers.\1.self_attention.o_proj",...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...puts = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_matches_values = outputs.mat...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...orch.no_grad():         outputs = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_matc...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... model to be uploaded.",     )      args = parser.parse_args()     write_model(         args.pytorch_dump_fold...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `positional_encoder`

Occurrences: 1

Context: ..._TO_CONVERTED_KEY_MAPPING = {     r"posenc.Wr": r"positional_encoder.projector",     r"self_attn.(\d+).Wqkv": r"transf...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `predicted_matches_values`

Occurrences: 2

Context: ..._hidden_states=True, output_attentions=True)      predicted_matches_values = outputs.matches[0, 0, 20:30]     predicted_matc...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `predicted_matching_scores_values`

Occurrences: 2

Context: ...matches_values = outputs.matches[0, 0, 20:30]     predicted_matching_scores_values = outputs.matching_scores[0, 0, 20:30]      predi...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `predicted_number_of_matches`

Occurrences: 2

Context: ...alues = outputs.matching_scores[0, 0, 20:30]      predicted_number_of_matches = torch.sum(outputs.matches[0][0] != -1).item()  ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...wnload/v0.1_arxiv/superpoint_lightglue.pth"   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 12

Context: ...   organization,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(model_path, exist_ok=Tr...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...vert.",     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=str,        ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...tate_dict[f"transformer_layers.{i}.self_attention.q_proj.weight"] = query_weight         state_dict[f"tran...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `query_bias`

Occurrences: 2

Context: ... 0], Wqkv_weight[:, 1], Wqkv_weight[:, 2]         query_bias, key_bias, value_bias = Wqkv_bias[:, 0], Wqkv_bia...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `query_weight`

Occurrences: 2

Context: ...    Wqkv_bias = Wqkv_bias.reshape(256, 3)         query_weight, key_weight, value_weight = Wqkv_weight[:, 0], Wq...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...e hub...")         model.push_to_hub(             repo_id=f"{organization}/{model_name}",             commi...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...cessor()     inputs = preprocessor(images=images, return_tensors="pt").to(device)     model.to(device)     with to...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ...l_path,     checkpoint_url,     organization,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(m...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `save_dir`

Occurrences: 2

Context: ...h_to_hub=push_to_hub)   def write_image_processor(save_dir, model_name, organization, push_to_hub=False):   ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...del directory.",     )     parser.add_argument("--save_model", action="store_true", help="Save model to local"...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...res = ["LightGlueForKeypointMatching"]     config.save_pretrained(model_path)     print("Model config saved success...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `self_attention`

Occurrences: 10

Context: ... r"self_attn.(\d+).Wqkv": r"transformer_layers.\1.self_attention.Wqkv",     r"self_attn.(\d+).out_proj": r"transfo...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...osenc.Wr": r"positional_encoder.projector",     r"self_attn.(\d+).Wqkv": r"transformer_layers.\1.self_attenti...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `self_mlp`

Occurrences: 3

Context: ...r"self_attn.(\d+).ffn.0": r"transformer_layers.\1.self_mlp.fc1",     r"self_attn.(\d+).ffn.1": r"transformer...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `split_weights`

Occurrences: 2

Context: ...r.{k}"] = v     return lightglue_state_dict   def split_weights(state_dict):     for i in range(9):         # Rem...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `state_dict`

Occurrences: 27

Context: ... keypoint_detector_state_dict = keypoint_detector.state_dict()     for k, v in keypoint_detector_state_dict.it...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...e.\1.token", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str]):     """     This function should be ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `superpoint_lightglue`

Occurrences: 1

Context: ...ub.com/cvg/LightGlue/releases/download/v0.1_arxiv/superpoint_lightglue.pth"   def prepare_imgs():     dataset = load_dat...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `to_out`

Occurrences: 1

Context: ...1.cross_attention.v_proj",     r"cross_attn.(\d+).to_out": r"transformer_layers.\1.cross_attention.o_proj"...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `to_qk`

Occurrences: 4

Context: ...r_layers.\1.self_mlp.fc2",     r"cross_attn.(\d+).to_qk": r"transformer_layers.\1.cross_attention.to_qk",...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `to_qk_bias`

Occurrences: 3

Context: ...layers.{i}.cross_attention.to_qk.weight")         to_qk_bias = state_dict.pop(f"transformer_layers.{i}.cross_a...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `to_qk_weight`

Occurrences: 3

Context: ...elf_attention.v_proj.bias"] = value_bias          to_qk_weight = state_dict.pop(f"transformer_layers.{i}.cross_a...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `to_v`

Occurrences: 1

Context: ...\1.cross_attention.to_qk",     r"cross_attn.(\d+).to_v": r"transformer_layers.\1.cross_attention.v_proj"...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `token_confidence`

Occurrences: 2

Context: ...tch_assignment_layers.\1.final_projection",     r"token_confidence.(\d+).token.0": r"token_confidence.\1.token", }  ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `torch`

Occurrences: 13

Context: ...rt argparse import gc import os import re  import torch from datasets import load_dataset  from transform...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `transformer_layers`

Occurrences: 25

Context: ...ncoder.projector",     r"self_attn.(\d+).Wqkv": r"transformer_layers.\1.self_attention.Wqkv",     r"self_attn.(\d+).ou...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ort torch from datasets import load_dataset  from transformers import (     AutoModelForKeypointDetection,     L...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `transformers.models.lightglue.configuration_lightglue`

Occurrences: 1

Context: ...ointMatching,     LightGlueImageProcessor, ) from transformers.models.lightglue.configuration_lightglue import LightGlueConfig   DEFAULT_CHECKPOINT_URL =...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...+).to_v": r"transformer_layers.\1.cross_attention.v_proj",     r"cross_attn.(\d+).to_out": r"transformer_l...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `value_bias`

Occurrences: 2

Context: ..., Wqkv_weight[:, 2]         query_bias, key_bias, value_bias = Wqkv_bias[:, 0], Wqkv_bias[:, 1], Wqkv_bias[:, ...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `value_weight`

Occurrences: 2

Context: ...reshape(256, 3)         query_weight, key_weight, value_weight = Wqkv_weight[:, 0], Wqkv_weight[:, 1], Wqkv_weig...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `verify_model_outputs`

Occurrences: 2

Context: ...return [[image2, image0], [image1, image1]]   def verify_model_outputs(model, device):     images = prepare_imgs()     p...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: .../{model_name}", commit_message="Add config")      write_image_processor(model_path, model_name, organization, push_to_hub...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...ias      return state_dict   @torch.no_grad() def write_model(     model_path,     checkpoint_url,     organiza...

[View in documentation](convert_lightglue_to_hf.py_docs.md)

