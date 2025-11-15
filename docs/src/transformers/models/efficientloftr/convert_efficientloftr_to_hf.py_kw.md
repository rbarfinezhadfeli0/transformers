# Keywords: convert_efficientloftr_to_hf.py

**File**: `src/transformers/models/efficientloftr/convert_efficientloftr_to_hf.py`
**Keywords extracted**: 79

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `EfficientLoFTRImageProcessor`

Occurrences: 3

Context: ...cientloftr.image_processing_efficientloftr import EfficientLoFTRImageProcessor from transformers.models.efficientloftr.modeling_...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--repo_id",         default=DEFAULT_MOD...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...tate_dict"]      print("Converting model...")     all_keys = list(original_state_dict.keys())     new_keys =...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import os import re  import torch from ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...expected_matching_scores_shape      torch.testing.assert_close(predicted_top10_matches_indices, expected_top10_m...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 1

Context: ...ayers.{0 if int(m.group(1)) == 2 else m.group(1)}.batch_norm",     r"matcher.fine_preprocess.layer(\d+)_outcon...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...e checkpoint at {model_repo}/{file_name}...")     checkpoint_path = hf_hub_download(repo_id=model_repo, filename=fi...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...po_id=f"{organization}/{model_name}",             commit_message="Add model",         )         config.push_to_hub...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...oup(1)) == 2 else m.group(1)}.out_conv3", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str]):     """     This fun...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `cross_attention`

Occurrences: 8

Context: ...feature_transformer.layers.{int(m.group(1)) // 2}.cross_attention.aggregation.q_aggregation",     r"matcher.loftr_c...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import gc import os import re  import torch from datasets import load_dataset from huggingface_hub import h...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `efficient_loftr_pth`

Occurrences: 1

Context: ...atching, )   DEFAULT_MODEL_REPO = "stevenbucaille/efficient_loftr_pth" DEFAULT_FILE = "eloftr.pth"   def prepare_imgs()...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...push_to_hub=False, ):     os.makedirs(model_path, exist_ok=True)     # -------------------------------------...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `expected_matches_shape`

Occurrences: 2

Context: ...values      expected_number_of_matches = 4800     expected_matches_shape = torch.Size((len(images), 2, expected_number_of_...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `expected_matching_scores_shape`

Occurrences: 2

Context: ...(len(images), 2, expected_number_of_matches))     expected_matching_scores_shape = torch.Size((len(images), 2, expected_number_of_...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `expected_number_of_matches`

Occurrences: 4

Context: ...p10_matching_scores = predicted_top10.values      expected_number_of_matches = 4800     expected_matches_shape = torch.Size((l...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `file_name`

Occurrences: 5

Context: ... write_model(     model_path,     model_repo,     file_name,     organization,     safe_serialization=True,  ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `fine_preprocess`

Occurrences: 5

Context: ...2}.cross_attention.mlp.layer_norm",     r"matcher.fine_preprocess.layer3_outconv": "refinement_layer.out_conv",    ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ....")     model = EfficientLoFTRForKeypointMatching.from_pretrained(model_path)     print("Model reloaded successfull...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import hf_hub_download  from transformers.models.efficientloftr.image_pr...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...port torch from datasets import load_dataset from huggingface_hub import hf_hub_download  from transformers.models....

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `image_processing_efficientloftr`

Occurrences: 1

Context: ...download  from transformers.models.efficientloftr.image_processing_efficientloftr import EfficientLoFTRImageProcessor from transfor...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...model_name, organization, push_to_hub=False):     image_processor = EfficientLoFTRImageProcessor()     image_proces...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...FTR model...")      device = "cuda" if torch.cuda.is_available() else "cpu"     with torch.device(device):      ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...",     r"matcher.loftr_coarse.layers.(\d*[02468]).k_proj": lambda m: f"efficientloftr.local_feature_transf...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ....layers.{int(m.group(1)) // 2}.self_attention.mlp.layer_norm",     r"matcher.loftr_coarse.layers.(\d*[13579])....

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...t os import re  import torch from datasets import load_dataset from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ficientLoFTRForKeypointMatching(config)     model.load_state_dict(state_dict)     print("Checkpoint loaded successf...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `local_feature_transformer`

Occurrences: 16

Context: ...d*[02468]).aggregate": lambda m: f"efficientloftr.local_feature_transformer.layers.{int(m.group(1)) // 2}.self_attention.aggr...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `loftr_coarse`

Occurrences: 16

Context: ...bone.stages.\1.blocks.\2.identity",     r"matcher.loftr_coarse.layers.(\d*[02468]).aggregate": lambda m: f"effic...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ... = torch.load(checkpoint_path, weights_only=True, map_location="cpu")["state_dict"]      print("Converting model...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `matching_scores`

Occurrences: 2

Context: ...hape[-1]     predicted_top10 = torch.topk(outputs.matching_scores[0, 0], k=10)     predicted_top10_matches_indices ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...h)     print("Model reloaded successfully.")      model_name = "efficientloftr"     if model_repo == DEFAULT_M...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...tput_dict   @torch.no_grad() def write_model(     model_path,     model_repo,     file_name,     organization,...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `model_repo`

Occurrences: 4

Context: ...ch.no_grad() def write_model(     model_path,     model_repo,     file_name,     organization,     safe_serial...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `modeling_efficientloftr`

Occurrences: 1

Context: ...Processor from transformers.models.efficientloftr.modeling_efficientloftr import (     EfficientLoFTRConfig,     EfficientL...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         state_dict[new_key] = ori...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...  all_keys = list(original_state_dict.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... model.to(device)     model.eval()     with torch.no_grad():         outputs = model(**inputs, output_hidde...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...s.{int(m.group(1)) // 2}.self_attention.attention.o_proj",     r"matcher.loftr_coarse.layers.(\d*[02468])....

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ...nload(repo_id=model_repo, filename=file_name)     original_state_dict = torch.load(checkpoint_path, weights_only=True, ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `out_conv`

Occurrences: 1

Context: ...ine_preprocess.layer3_outconv": "refinement_layer.out_conv",     r"matcher.fine_preprocess.layer(\d+)_outcon...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `out_conv_layers`

Occurrences: 4

Context: ...d+)_outconv.weight": lambda m: f"refinement_layer.out_conv_layers.{0 if int(m.group(1)) == 2 else m.group(1)}.out_c...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...puts = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_number_of_matches = outputs....

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...orch.no_grad():         outputs = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_numb...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... model to be uploaded.",     )      args = parser.parse_args()     write_model(         args.pytorch_dump_fold...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `predicted_number_of_matches`

Occurrences: 2

Context: ..._hidden_states=True, output_attentions=True)      predicted_number_of_matches = outputs.matches.shape[-1]     predicted_top10 =...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...ient_loftr_pth" DEFAULT_FILE = "eloftr.pth"   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 12

Context: ...   organization,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(model_path, exist_ok=Tr...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...vert.",     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=str,        ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `q_aggregation`

Occurrences: 2

Context: ...{int(m.group(1)) // 2}.self_attention.aggregation.q_aggregation",     r"matcher.loftr_coarse.layers.(\d*[02468])....

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...",     r"matcher.loftr_coarse.layers.(\d*[02468]).q_proj": lambda m: f"efficientloftr.local_feature_transf...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `rbr_dense`

Occurrences: 4

Context: ...KEY_MAPPING = {     r"matcher.backbone.layer(\d+).rbr_dense.conv": r"efficientloftr.backbone.stages.\1.blocks...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `rbr_identity`

Occurrences: 1

Context: ...v2.norm",     r"matcher.backbone.layer(\d+).(\d+).rbr_identity": r"efficientloftr.backbone.stages.\1.blocks.\2.i...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `refinement_layer`

Occurrences: 5

Context: ...,     r"matcher.fine_preprocess.layer3_outconv": "refinement_layer.out_conv",     r"matcher.fine_preprocess.layer(\d...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ..._name}...")     checkpoint_path = hf_hub_download(repo_id=model_repo, filename=file_name)     original_stat...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...cessor()     inputs = preprocessor(images=images, return_tensors="pt").to(device)     model.to(device)     model.e...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ... model_repo,     file_name,     organization,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(m...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `save_dir`

Occurrences: 2

Context: ...h_to_hub=push_to_hub)   def write_image_processor(save_dir, model_name, organization, push_to_hub=False):   ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...del directory.",     )     parser.add_argument("--save_model", action="store_true", help="Save model to local"...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ... ["EfficientLoFTRForKeypointMatching"]     config.save_pretrained(model_path)     print("Model config saved success...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `self_attention`

Occurrences: 8

Context: ...feature_transformer.layers.{int(m.group(1)) // 2}.self_attention.aggregation.q_aggregation",     r"matcher.loftr_c...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...int_path, weights_only=True, map_location="cpu")["state_dict"]      print("Converting model...")     all_keys ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ....out_conv3", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str]):     """     This function should be ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: ...rt argparse import gc import os import re  import torch from datasets import load_dataset from huggingfac...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `transformers.models.efficientloftr.image_processing_efficientloftr`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers.models.efficientloftr.image_processing_efficientloftr import EfficientLoFTRImageProcessor from transfor...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `transformers.models.efficientloftr.modeling_efficientloftr`

Occurrences: 1

Context: ...entloftr import EfficientLoFTRImageProcessor from transformers.models.efficientloftr.modeling_efficientloftr import (     EfficientLoFTRConfig,     EfficientL...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...",     r"matcher.loftr_coarse.layers.(\d*[02468]).v_proj": lambda m: f"efficientloftr.local_feature_transf...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `verify_model_outputs`

Occurrences: 2

Context: ...t[2]["image"]     return [[image2, image0]]   def verify_model_outputs(model, device):     images = prepare_imgs()     p...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...original_state_dict = torch.load(checkpoint_path, weights_only=True, map_location="cpu")["state_dict"]      prin...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: .../{model_name}", commit_message="Add config")      write_image_processor(model_path, model_name, organization, push_to_hub...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...)))     return output_dict   @torch.no_grad() def write_model(     model_path,     model_repo,     file_name,  ...

[View in documentation](convert_efficientloftr_to_hf.py_docs.md)

