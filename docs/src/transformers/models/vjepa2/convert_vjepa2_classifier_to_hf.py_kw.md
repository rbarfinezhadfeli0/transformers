# Keywords: convert_vjepa2_classifier_to_hf.py

**File**: `src/transformers/models/vjepa2/convert_vjepa2_classifier_to_hf.py`
**Keywords extracted**: 70

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--model_name", type=st...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...rd import VideoReader from huggingface_hub import HfApi, hf_hub_download  from transformers import VJEPA2...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `NoTwis`

Occurrences: 1

Context: ...    "result": (35, 0.32875, "['Inward', '35som', 'NoTwis', 'TUCK']"),     },     "vjepa2-vitg-fpc32-384-di...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `VJEPA2ForVideoClassification`

Occurrences: 2

Context: ... HfApi, hf_hub_download  from transformers import VJEPA2ForVideoClassification, VJEPA2VideoProcessor   device = torch.device("cu...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...bel) == model_params["num_labels"]:         raise ValueError(             f"Number of labels in id2label mappi...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `VideoReader`

Occurrences: 2

Context: ...mport numpy as np import torch from decord import VideoReader from huggingface_hub import HfApi, hf_hub_downloa...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--model_name", type=str, required=True)     pars...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import json import os import re  import numpy as ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `base_dir`

Occurrences: 2

Context: ...tion passed")      output_dir = os.path.join(args.base_dir, args.model_name)     model.save_pretrained(outpu...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `base_model`

Occurrences: 6

Context: ...aset     "vjepa2-vitl-fpc16-256-ssv2": {         "base_model": "facebook/vjepa2-vitl-fpc64-256",         "chec...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...(".kv.", ".v.")] = v      return state_dict   def convert_old_keys_to_new_keys(state_dict):     """     This function should be ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `converted_models`

Occurrences: 1

Context: ...ser.add_argument("--base_dir", type=str, default="converted_models/")     parser.add_argument("--repo_org", type=str...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ... if not api.repo_exists(repo_id):             api.create_repo(repo_id, repo_type="model")         api.upload_fo...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `cross_attention_block`

Occurrences: 3

Context: ...      r"pooler.query_tokens",     r"module.pooler.cross_attention_block.norm(\d+).":      r"pooler.cross_attention_layer....

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `cross_attention_layer`

Occurrences: 3

Context: ....cross_attention_block.norm(\d+).":      r"pooler.cross_attention_layer.layer_norm\1.",     r"module.pooler.cross_attenti...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ....xattn.(q|k|v).":  r"pooler.cross_attention_layer.cross_attn.\1_proj.",     r"module.pooler.cross_attention_bl...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...ssifier.", } # fmt: on   def get_id2label_mapping(dataset_name: str) -> dict[int, str]:     path = hf_hub_downlo...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `decord`

Occurrences: 1

Context: ...s import re  import numpy as np import torch from decord import VideoReader from huggingface_hub import Hf...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `expected_id`

Occurrences: 3

Context: ....item()         label = id2label[top_idx]         expected_id, expected_prob, expected_label = model_params["re...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `expected_label`

Occurrences: 3

Context: ...abel[top_idx]         expected_id, expected_prob, expected_label = model_params["result"]          if not top_idx ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `expected_prob`

Occurrences: 3

Context: ...   label = id2label[top_idx]         expected_id, expected_prob, expected_label = model_params["result"]         ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ..._id, repo_type="model")         api.upload_folder(folder_path=output_dir, repo_id=repo_id, repo_type="model")  ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `frame_indexes`

Occurrences: 2

Context: ...inputs         video_reader = get_video()         frame_indexes = np.arange(0, 128, 128 / model_params["frames_pe...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `frames_per_clip`

Occurrences: 7

Context: ...l-16x2x3.pt",         "num_labels": 174,         "frames_per_clip": 16,         "dataset": "something-something-v2"...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...      )      model = VJEPA2ForVideoClassification.from_pretrained(         model_params["base_model"],         num_...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `get_batch`

Occurrences: 1

Context: ...["frames_per_clip"])         video = video_reader.get_batch(frame_indexes).asnumpy()         inputs = process...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `get_id2label_mapping`

Occurrences: 2

Context: ...                r"classifier.", } # fmt: on   def get_id2label_mapping(dataset_name: str) -> dict[int, str]:     path = ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `get_video`

Occurrences: 2

Context: ...a" if torch.cuda.is_available() else "cpu")   def get_video():     path = hf_hub_download(         repo_id="n...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...rt VideoReader from huggingface_hub import HfApi, hf_hub_download  from transformers import VJEPA2ForVideoClassific...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ... import torch from decord import VideoReader from huggingface_hub import HfApi, hf_hub_download  from transformers ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...ssor   device = torch.device("cuda" if torch.cuda.is_available() else "cpu")   def get_video():     path = hf_hu...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...ations under the License.  import argparse import json import os import re  import numpy as np import to...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 2

Context: ... state_dict_qkv_split = split_qkv(state_dict)     key_mapping = convert_old_keys_to_new_keys(state_dict_qkv_spl...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ....norm(\d+).":      r"pooler.cross_attention_layer.layer_norm\1.",     r"module.pooler.cross_attention_block.xa...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...state_dict_qkv_split.items()}      result = model.load_state_dict(converted_state_dict2, strict=False)     if resul...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ... classifier checkpoint     checkpoint = torch.hub.load_state_dict_from_url(model_params["checkpoint"])     state_dict = chec...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...e.Namespace):     model_params = CLASSIFIERS[args.model_name]     id2label = get_id2label_mapping(model_params...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `model_params`

Occurrences: 11

Context: ...ut_dict   def main(args: argparse.Namespace):     model_params = CLASSIFIERS[args.model_name]     id2label = get...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...ict = {}     old_text = "\n".join(state_dict)     new_text = old_text     for pattern, replacement in ORIGIN...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...       model.to(device).eval()         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...s.com/vjepa2/evals/ssv2-vitl-16x2x3.pt",         "num_labels": 174,         "frames_per_clip": 16,         "da...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... argparse import json import os import re  import numpy as np import torch from decord import VideoReader...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ...he key mappings.     """     output_dict = {}     old_text = "\n".join(state_dict)     new_text = old_text  ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...      r"pooler.self_attention_layers.\1.self_attn.out_proj.",     r"module.pooler.blocks.(\d+).mlp.fc(\d+)."...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     old_text = "\n".join(state_dict)     new...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...prob}")         print("Verification passed")      output_dir = os.path.join(args.base_dir, args.model_name)   ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...fication", action="store_true")     args = parser.parse_args()      main(args) ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...rocessor.save_pretrained(output_dir)      if args.push_to_hub:         api = HfApi()         repo_id = f"{args....

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `query_tokens`

Occurrences: 2

Context: ..._TO_CONVERTED_KEY_MAPPING = {     r"module.pooler.query_tokens":                          r"pooler.query_tokens"...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `repo_exists`

Occurrences: 1

Context: ...s.repo_org}/{args.model_name}"         if not api.repo_exists(repo_id):             api.create_repo(repo_id, re...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ... get_video():     path = hf_hub_download(         repo_id="nateraw/kinetics-mini",         filename="val/bo...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `repo_org`

Occurrences: 2

Context: ...:         api = HfApi()         repo_id = f"{args.repo_org}/{args.model_name}"         if not api.repo_exist...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `repo_type`

Occurrences: 4

Context: ...l/bowling/-WH-lxmGJVY_000005_000015.mp4",         repo_type="dataset",     )     video_reader = VideoReader(p...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...exes).asnumpy()         inputs = processor(video, return_tensors="pt").to(device)          # run model         mod...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...th.join(args.base_dir, args.model_name)     model.save_pretrained(output_dir)     processor.save_pretrained(output_...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `self_attention_layers`

Occurrences: 4

Context: ....blocks.(\d+).norm(\d+).":               r"pooler.self_attention_layers.\1.layer_norm\2.",     r"module.pooler.blocks.(\d...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...).":            r"pooler.self_attention_layers.\1.self_attn.\2_proj.",     r"module.pooler.blocks.(\d+).attn....

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `skip_verification`

Occurrences: 2

Context: ...dict: {result.unexpected_keys}")      if not args.skip_verification:         # get inputs         video_reader = get_...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `split_qkv`

Occurrences: 2

Context: ... v in id2label.items()}     return id2label   def split_qkv(state_dict):     state_dict = state_dict.copy()  ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `state_dict`

Occurrences: 16

Context: ...abel.items()}     return id2label   def split_qkv(state_dict):     state_dict = state_dict.copy()     keys = l...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `state_dict_qkv_split`

Occurrences: 3

Context: ...   state_dict = checkpoint["classifiers"][0]      state_dict_qkv_split = split_qkv(state_dict)     key_mapping = convert...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...     parser.add_argument("--push_to_hub", action="store_true")     parser.add_argument("--skip_verification", ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `top_idx`

Occurrences: 6

Context: ...softmax(outputs.logits, dim=-1)         top_prob, top_idx = probs.topk(1)         top_prob, top_idx = top_p...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `top_prob`

Occurrences: 5

Context: ...s = torch.softmax(outputs.logits, dim=-1)         top_prob, top_idx = probs.topk(1)         top_prob, top_id...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...on import os import re  import numpy as np import torch from decord import VideoReader from huggingface_h...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ggingface_hub import HfApi, hf_hub_download  from transformers import VJEPA2ForVideoClassification, VJEPA2VideoP...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...onverted_state_dict2, strict=False)     if result.unexpected_keys:         raise ValueError(f"Error loading state d...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `upload_folder`

Occurrences: 1

Context: ...eate_repo(repo_id, repo_type="model")         api.upload_folder(folder_path=output_dir, repo_id=repo_id, repo_typ...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

### `video_reader`

Occurrences: 4

Context: ...0015.mp4",         repo_type="dataset",     )     video_reader = VideoReader(path)     return video_reader   CLA...

[View in documentation](convert_vjepa2_classifier_to_hf.py_docs.md)

