# Keywords: convert_idefics3_weights_to_hf.py

**File**: `src/transformers/models/idefics3/convert_idefics3_weights_to_hf.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...private=True)   def main():     parser = argparse.ArgumentParser(         epilog=EPILOG_TXT,         formatter_cla...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     Idefics3Config,     Idefics3ForConditionalGe...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...defics3ImageProcessor,     Idefics3Processor,     LlamaConfig, )   EPILOG_TXT = """Example:     python transfor...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...ilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--origin...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ....  import argparse import json  import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...rse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--original_model_id",         help="Hub...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `additional_embedding`

Occurrences: 1

Context: ...("model.embed_tokens.weight", "model.embed_tokens.additional_embedding.weight"),         "model.text_model.embed_tokens....

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `additional_fc`

Occurrences: 1

Context: ...s.weight",     ),     (("lm_head.linear.weight", "additional_fc.weight"), "lm_head.weight"), )  WEIGHTS_TO_DROP =...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `additional_vocab_size`

Occurrences: 1

Context: ... config_json.pop("vocab_size") + config_json.pop("additional_vocab_size")      image_token_id = config_json.pop("image_to...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import json  import torch from accelerate import ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `config_json`

Occurrences: 14

Context: ...json")     with open(filepath, "r") as f:         config_json = json.load(f)      # Setup the vision config    ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `convert_idefics3_hub_to_hf`

Occurrences: 2

Context: ...ab_size=vocab_size,     )     return config   def convert_idefics3_hub_to_hf(original_model_id, output_hub_path, push_to_hub):...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...never used     "model.vision_model.head", )   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     old_stat...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 2

Context: ...ion_config.pop("vision_model_name", None)     if "embed_dim" in vision_config:         vision_config["hidden_...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...g order), (new weight name)     (         ("model.embed_tokens.weight", "model.embed_tokens.additional_embedding...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...rgumentParser(         epilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     p...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eration     original_model = AutoModelForCausalLM.from_pretrained(         original_model_id, trust_remote_code=Tru...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...dict.pop(weight)      return new_state_dict   def get_config(checkpoint):     # We load the config then recrea...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt init_empty_weights from huggingface_hub import hf_hub_download  from transformers import (     AutoModelForCausa...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...bed_dim" in vision_config:         vision_config["hidden_size"] = vision_config.pop("embed_dim")      config_js...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...l doesn't use the Idefics3 processing objects     image_processor = Idefics3ImageProcessor()     tokenizer = AutoTo...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...) + config_json.pop("additional_vocab_size")      image_token_id = config_json.pop("image_token_id", config_json["...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ... import json  import torch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ...ld_state_dict_keys:         if old_key.endswith(".inv_freq") or any(w in old_key for w in WEIGHTS_TO_DROP): ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...ations under the License.  import argparse import json  import torch from accelerate import init_empty_w...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...      continue          key = old_key         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...rg/idefics3 """   KEYS_TO_MODIFY_MAPPING = {     "lm_head.weight": "lm_head.linear.weight",     "model.laye...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...efics3ForConditionalGeneration(config)      model.load_state_dict(new_state_dict, strict=True, assign=True)      mo...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `merge_weights`

Occurrences: 2

Context: ...ct[key] = weight      return new_state_dict   def merge_weights(state_dict, new_state_dict):     old_weight_names...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `modality_projection`

Occurrences: 2

Context: ..."model.norm": "model.text_model.norm",     "model.modality_projection": "model.connector.modality_projection", }   WEIG...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...         key = old_key         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 17

Context: ...)   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     old_state_dict_keys = set(state_dict.key...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `new_weight_name`

Occurrences: 8

Context: ...    # Merge the weights     for weights_to_merge, new_weight_name in WEIGHTS_TO_MERGE_MAPPING:         for weight_t...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...  # for key, value in state_dict.items():     for old_key in old_state_dict_keys:         if old_key.endswi...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `old_state_dict_keys`

Occurrences: 2

Context: ...ct_to_hf(state_dict):     new_state_dict = {}     old_state_dict_keys = set(state_dict.keys())      # Flattened list of...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `old_weight_names`

Occurrences: 2

Context: ...ef merge_weights(state_dict, new_state_dict):     old_weight_names = set(state_dict.keys())      # Merge the weights...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `original_model`

Occurrences: 2

Context: ...ed we map to Idefics3ForConditionalGeneration     original_model = AutoModelForCausalLM.from_pretrained(         o...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `original_model_id`

Occurrences: 7

Context: ...dels/idefics3/convert_idefics3_weights_to_hf.py --original_model_id HuggingFaceM4/Idefics3-8B-Llama3 --output_hub_pat...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `original_weights_to_merge`

Occurrences: 2

Context: ...n the original state dict to merge them later     original_weights_to_merge = [w for weights in WEIGHTS_TO_MERGE_MAPPING for ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 8

Context: ...ginal_model_id HuggingFaceM4/Idefics3-8B-Llama3 --output_hub_path org/idefics3 """   KEYS_TO_MODIFY_MAPPING = {    ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e hub after conversion.",     )     args = parser.parse_args()     convert_idefics3_hub_to_hf(args.original_mo...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...cs3_hub_to_hf(original_model_id, output_hub_path, push_to_hub):     # The original model maps to AutoModelForCa...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ad the config file     filepath = hf_hub_download(repo_id=checkpoint, filename="config.json")     with open...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._state_dict, strict=True, assign=True)      model.save_pretrained(output_hub_path)     processor.save_pretrained(ou...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `scale_factor`

Occurrences: 4

Context: ... config_json.pop("tie_word_embeddings", True)     scale_factor = config_json.pop("scale_factor", 2)     vocab_si...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 15

Context: ...ion_model.head", )   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     old_state_dict_keys...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="If set, the model will be pushed ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...    # We load the config then recreate to use the text_config      # download the config file     filepath = hf...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `text_model`

Occurrences: 3

Context: ...m_head.linear.weight",     "model.layers": "model.text_model.layers",     "model.norm": "model.text_model.norm...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...se_cache = config_json.pop("use_cache", True)     tie_word_embeddings = config_json.pop("tie_word_embeddings", True)   ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...the License.  import argparse import json  import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...salLM.from_pretrained(         original_model_id, trust_remote_code=True, dtype=torch.bfloat16     )     # The origin...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...age_token_id", config_json["vocab_size"] - 2)     use_cache = config_json.pop("use_cache", True)     tie_word...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...= json.load(f)      # Setup the vision config     vision_config = config_json.pop("vision_config")     vision_con...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ... a vision head, but this is never used     "model.vision_model.head", )   def convert_state_dict_to_hf(state_dic...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `vision_model_name`

Occurrences: 1

Context: ..._json.pop("vision_config")     vision_config.pop("vision_model_name", None)     if "embed_dim" in vision_config:     ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ... vision_config.pop("embed_dim")      config_json["vocab_size"] = config_json.pop("vocab_size") + config_json.p...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `weight_to_merge`

Occurrences: 6

Context: ...ght_name in WEIGHTS_TO_MERGE_MAPPING:         for weight_to_merge in weights_to_merge:             print(weight_to_...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

### `weights_to_merge`

Occurrences: 4

Context: ...ate_dict.keys())      # Merge the weights     for weights_to_merge, new_weight_name in WEIGHTS_TO_MERGE_MAPPING:    ...

[View in documentation](convert_idefics3_weights_to_hf.py_docs.md)

