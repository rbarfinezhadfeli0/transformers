# Keywords: convert_superglue_to_hf.py

**File**: `src/transformers/models/superglue/convert_superglue_to_hf.py`
**Keywords extracted**: 98

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `AutoModelForKeypointDetection`

Occurrences: 2

Context: ...port load_dataset  from transformers import (     AutoModelForKeypointDetection,     SuperGlueConfig,     SuperGlueForKeypointMat...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `SuperGlue`

Occurrences: 3

Context: ...-------------------------------------------     # SuperGlue config     # ------------------------------------...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `SuperGlueConfig`

Occurrences: 2

Context: ...s import (     AutoModelForKeypointDetection,     SuperGlueConfig,     SuperGlueForKeypointMatching,     SuperGlueI...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `SuperGlueForKeypointMatching`

Occurrences: 4

Context: ...delForKeypointDetection,     SuperGlueConfig,     SuperGlueForKeypointMatching,     SuperGlueImageProcessor, )   def prepare_img...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `SuperGlueImageProcessor`

Occurrences: 3

Context: ...GlueConfig,     SuperGlueForKeypointMatching,     SuperGlueImageProcessor, )   def prepare_imgs():     dataset = load_datas...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `SuperGluePretrainedNetwork`

Occurrences: 1

Context: ...ault="https://raw.githubusercontent.com/magicleap/SuperGluePretrainedNetwork/master/models/weights/superglue_indoor.pth",     ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_url",         default="htt...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `add_keypoint_detector_state_dict`

Occurrences: 2

Context: ...new_keys, state_dict)     return state_dict   def add_keypoint_detector_state_dict(superglue_state_dict):     keypoint_detector = Au...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `all_keys`

Occurrences: 8

Context: ... return output_dict   def replace_state_dict_keys(all_keys, new_keys, original_state_dict):     state_dict =...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import gc import os import re  import torch from ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `attention_key`

Occurrences: 12

Context: ... = f"gnn.layers.{i}"         ## Attention         attention_key = f"{gnn_layer_key}.attention"         conv_keys....

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ... r"gnn.layers.(\d+).mlp.1": r"gnn.layers.\1.mlp.0.batch_norm",     r"gnn.layers.(\d+).mlp.3": r"gnn.layers.\1....

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 7

Context: ...ch.no_grad() def write_model(     model_path,     checkpoint_url,     safe_serialization=True,     push_to_hub=Fal...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...po_id=f"{organization}/{model_name}",             commit_message="Add model",         )      write_image_processor...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `conv_keys`

Occurrences: 6

Context: ...dim_in)             state_dict[key] = tensor      conv_keys = []     qkv_permute_keys = []     output_permute...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `conversion_mapping`

Occurrences: 2

Context: ..._old_keys_to_new_keys(state_dict_keys: list[str], conversion_mapping=ORIGINAL_TO_CONVERTED_KEY_MAPPING):     """     T...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `convert_conv_to_linear`

Occurrences: 2

Context: ...     converted_to_final_key_mapping = {}      def convert_conv_to_linear(keys):         for key in keys:             state...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 3

Context: ...al_proj": r"final_projection.final_proj", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str], conversion_mapping=OR...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ....contiguous().clone()     return state_dict   def convert_state_dict(state_dict, config):     converted_to_final_key_m...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `converted_to_final_key_mapping`

Occurrences: 4

Context: ...  def convert_state_dict(state_dict, config):     converted_to_final_key_mapping = {}      def convert_conv_to_linear(keys):      ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `datasets`

Occurrences: 1

Context: ... import gc import os import re  import torch from datasets import load_dataset  from transformers import (  ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `dim_in`

Occurrences: 6

Context: ...]             if len(shape) == 2:                 dim_in = shape[1]                 tensor = (            ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `dim_out`

Occurrences: 8

Context: ...key]             shape = tensor.shape             dim_out = shape[0]             if len(shape) == 2:       ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...push_to_hub=False, ):     os.makedirs(model_path, exist_ok=True)      # ------------------------------------...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_matches_shape`

Occurrences: 3

Context: ...      expected_max_number_keypoints = 865         expected_matches_shape = torch.Size((len(images), 2, expected_max_number...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_matches_values`

Occurrences: 3

Context: ...ges), 2, expected_max_number_keypoints))          expected_matches_values = torch.tensor(             [125, 630, 137, 138, ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_matching_scores_shape`

Occurrences: 3

Context: ...ages), 2, expected_max_number_keypoints))         expected_matching_scores_shape = torch.Size((len(images), 2, expected_max_number...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_matching_scores_values`

Occurrences: 3

Context: ...type=torch.int64, device=device         )         expected_matching_scores_values = torch.tensor(             [0.9899, 0.0033, 0.98...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_max_number_keypoints`

Occurrences: 6

Context: ...).item()      if "outdoor" in model_name:         expected_max_number_keypoints = 865         expected_matches_shape = torch.Size...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `expected_number_of_matches`

Occurrences: 3

Context: ..., 0, 0, 0.9841], device=device         )          expected_number_of_matches = 281     elif "indoor" in model_name:         ex...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `final_proj`

Occurrences: 3

Context: ...ayers.(\d+).mlp.3": r"gnn.layers.\1.mlp.1",     r"final_proj": r"final_projection.final_proj", }   def convert...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `final_projection`

Occurrences: 2

Context: ....3": r"gnn.layers.\1.mlp.1",     r"final_proj": r"final_projection.final_proj", }   def convert_old_keys_to_new_keys...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...keypoint_detector = AutoModelForKeypointDetection.from_pretrained("magic-leap-community/superpoint")     keypoint_d...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `gnn_layer_key`

Occurrences: 4

Context: ...i in range(len(config.gnn_layers_types)):         gnn_layer_key = f"gnn.layers.{i}"         ## Attention         ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `gnn_layers_types`

Occurrences: 2

Context: ...  # Attentional GNN     for i in range(len(config.gnn_layers_types)):         gnn_layer_key = f"gnn.layers.{i}"     ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...----------      config = SuperGlueConfig(         hidden_size=256,         keypoint_encoder_sizes=[32, 64, 128,...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...model_name, organization, push_to_hub=False):     image_processor = SuperGlueImageProcessor()     image_processor.s...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...")     device = torch.device("cuda" if torch.cuda.is_available() else "cpu")     with torch.device(device):     ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `keypoint_detector`

Occurrences: 3

Context: ...nt_detector_state_dict(superglue_state_dict):     keypoint_detector = AutoModelForKeypointDetection.from_pretrained("...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `keypoint_detector_state_dict`

Occurrences: 2

Context: ...pretrained("magic-leap-community/superpoint")     keypoint_detector_state_dict = keypoint_detector.state_dict()     for k, v in ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `keypoint_encoder`

Occurrences: 2

Context: ...RTED_KEY_MAPPING = {     r"kenc.encoder.(\d+)": r"keypoint_encoder.encoder.\1.old",     r"gnn.layers.(\d+).attn.proj...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `keypoint_encoder_key`

Occurrences: 5

Context: ...tput_permute_keys = []     # Keypoint Encoder     keypoint_encoder_key = "keypoint_encoder.encoder"     for i in range(1...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `keypoint_encoder_sizes`

Occurrences: 4

Context: ...encoder.encoder"     for i in range(1, len(config.keypoint_encoder_sizes) + 2):         old_conv_key = f"{keypoint_encoder...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...t os import re  import torch from datasets import load_dataset  from transformers import (     AutoModelForKeypo...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = SuperGlueForKeypointMatching(config)     model.load_state_dict(state_dict, strict=True)     print("Checkpoint lo...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...int_url}...")     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url)      print("Converting model...")...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `matching_scores`

Occurrences: 2

Context: ...0]     predicted_matching_scores_values = outputs.matching_scores[0, 0, :10]      predicted_number_of_matches = tor...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `matching_threshold`

Occurrences: 1

Context: ...s"] * 9,         sinkhorn_iterations=100,         matching_threshold=0.0,     )     config.architectures = ["SuperGlue...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...mage3, image2]]   def verify_model_outputs(model, model_name, device):     images = prepare_imgs()     preproc...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...tate_dict   @torch.no_grad() def write_model(     model_path,     checkpoint_url,     safe_serialization=True,...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_batch_norm_key`

Occurrences: 2

Context: ...t_encoder_key}.{(i - 1) * 3 + 1}.old"             new_batch_norm_key = f"{keypoint_encoder_key}.{new_index}.batch_norm...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_conv_key`

Occurrences: 4

Context: ... - 1) * 3}.old"         new_index = i - 1         new_conv_key = f"{keypoint_encoder_key}.{new_index}."         ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_index`

Occurrences: 3

Context: ...{keypoint_encoder_key}.{(i - 1) * 3}.old"         new_index = i - 1         new_conv_key = f"{keypoint_encode...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         state_dict[new_key] = ori...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_keys`

Occurrences: 6

Context: ...tput_dict   def replace_state_dict_keys(all_keys, new_keys, original_state_dict):     state_dict = {}     fo...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in co...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...").to(device)     model.to(device)     with torch.no_grad():         outputs = model(**inputs, output_hidde...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...-1)      def qkv_permute_weights_and_biases(keys, num_heads=4):         for key in keys:             tensor =...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `old_batch_norm_key`

Occurrences: 2

Context: ...n(config.keypoint_encoder_sizes) + 1:             old_batch_norm_key = f"{keypoint_encoder_key}.{(i - 1) * 3 + 1}.old"...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `old_conv_key`

Occurrences: 3

Context: ... len(config.keypoint_encoder_sizes) + 2):         old_conv_key = f"{keypoint_encoder_key}.{(i - 1) * 3}.old"    ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 6

Context: ...  def replace_state_dict_keys(all_keys, new_keys, original_state_dict):     state_dict = {}     for key in all_keys:   ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...puts = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_matches_values = outputs.mat...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...orch.no_grad():         outputs = model(**inputs, output_hidden_states=True, output_attentions=True)      predicted_matc...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `output_permute_keys`

Occurrences: 3

Context: ...     conv_keys = []     qkv_permute_keys = []     output_permute_keys = []     # Keypoint Encoder     keypoint_encoder_...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `output_permute_weights`

Occurrences: 2

Context: ...ut)             state_dict[key] = tensor      def output_permute_weights(keys, num_heads=4):         for key in keys:     ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...reprocessor to the hub",     )      args = parser.parse_args()     write_model(         args.pytorch_dump_fold...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `predicted_matches_values`

Occurrences: 2

Context: ..._hidden_states=True, output_attentions=True)      predicted_matches_values = outputs.matches[0, 0, :10]     predicted_matchi...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `predicted_matching_scores_values`

Occurrences: 2

Context: ...d_matches_values = outputs.matches[0, 0, :10]     predicted_matching_scores_values = outputs.matching_scores[0, 0, :10]      predict...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `predicted_number_of_matches`

Occurrences: 2

Context: ..._values = outputs.matching_scores[0, 0, :10]      predicted_number_of_matches = torch.sum(outputs.matches[0][0] != -1).item()  ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `prepare_imgs`

Occurrences: 2

Context: ...intMatching,     SuperGlueImageProcessor, )   def prepare_imgs():     dataset = load_dataset("hf-internal-testin...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 13

Context: ... checkpoint_url,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(model_path, exist_ok=Tr...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...vert.",     )     parser.add_argument(         "--pytorch_dump_folder_path",         default=None,         type=str,        ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `qkv_permute_keys`

Occurrences: 3

Context: ... state_dict[key] = tensor      conv_keys = []     qkv_permute_keys = []     output_permute_keys = []     # Keypoint ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `qkv_permute_weights_and_biases`

Occurrences: 2

Context: ..._dict[key] = state_dict[key].squeeze(-1)      def qkv_permute_weights_and_biases(keys, num_heads=4):         for key in keys:     ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `replace_state_dict_keys`

Occurrences: 3

Context: ...w_text.split("\n")))     return output_dict   def replace_state_dict_keys(all_keys, new_keys, original_state_dict):     sta...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...e hub...")         model.push_to_hub(             repo_id=f"{organization}/{model_name}",             commi...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...cessor()     inputs = preprocessor(images=images, return_tensors="pt").to(device)     model.to(device)     with to...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 4

Context: ...te_model(     model_path,     checkpoint_url,     safe_serialization=True,     push_to_hub=False, ):     os.makedirs(m...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `save_dir`

Occurrences: 2

Context: ...h_to_hub=push_to_hub)   def write_image_processor(save_dir, model_name, organization, push_to_hub=False):   ...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...del directory.",     )     parser.add_argument("--save_model", action="store_true", help="Save model to local"...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...res = ["SuperGlueForKeypointMatching"]     config.save_pretrained(model_path, push_to_hub=push_to_hub)     print("M...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `sinkhorn_iterations`

Occurrences: 1

Context: ...  gnn_layers_types=["self", "cross"] * 9,         sinkhorn_iterations=100,         matching_threshold=0.0,     )     co...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `state_dict`

Occurrences: 22

Context: ...eys(all_keys, new_keys, original_state_dict):     state_dict = {}     for key in all_keys:         new_key = n...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...final_proj", }   def convert_old_keys_to_new_keys(state_dict_keys: list[str], conversion_mapping=ORIGINAL_TO_CONVER...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `superglue_indoor`

Occurrences: 2

Context: ...t_url:         model_name += "_outdoor"     elif "superglue_indoor.pth" in checkpoint_url:         model_name += "_i...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `superglue_outdoor`

Occurrences: 1

Context: ...essfully.")      model_name = "superglue"     if "superglue_outdoor.pth" in checkpoint_url:         model_name += "_o...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `superglue_state_dict`

Occurrences: 3

Context: ...state_dict   def add_keypoint_detector_state_dict(superglue_state_dict):     keypoint_detector = AutoModelForKeypointDet...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `torch`

Occurrences: 20

Context: ...rt argparse import gc import os import re  import torch from datasets import load_dataset  from transform...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ort torch from datasets import load_dataset  from transformers import (     AutoModelForKeypointDetection,     S...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `verify_model_outputs`

Occurrences: 2

Context: ...return [[image1, image2], [image3, image2]]   def verify_model_outputs(model, model_name, device):     images = prepare_...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...       commit_message="Add model",         )      write_image_processor(model_path, model_name, organization, push_to_hub...

[View in documentation](convert_superglue_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...eturn superglue_state_dict   @torch.no_grad() def write_model(     model_path,     checkpoint_url,     safe_ser...

[View in documentation](convert_superglue_to_hf.py_docs.md)

