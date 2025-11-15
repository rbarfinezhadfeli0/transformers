# Keywords: convert_aria_weights_to_hf.py

**File**: `src/transformers/models/aria/convert_aria_weights_to_hf.py`
**Keywords extracted**: 85

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... import safe_open  from transformers import (     AddedToken,     AriaForConditionalGeneration,     AriaProces...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...eate_pr=True)   def main():     parser = argparse.ArgumentParser(         epilog=EPILOG_TXT,         formatter_cla...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AriaConfig`

Occurrences: 1

Context: ...auto_map = {         "AutoConfig": "modeling_aria.AriaConfig",         "AutoModelForCausalLM": "modeling_aria....

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AriaForConditionalGeneration`

Occurrences: 3

Context: ...n  from transformers import (     AddedToken,     AriaForConditionalGeneration,     AriaProcessor,     AutoConfig,     AutoToken...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AriaProcessor`

Occurrences: 2

Context: ...AddedToken,     AriaForConditionalGeneration,     AriaProcessor,     AutoConfig,     AutoTokenizer, )   EPILOG_TX...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AriaTextForCausalLM`

Occurrences: 2

Context: ... from aria.model.language_model.aria_llama import AriaTextForCausalLM      # load model     kwargs = {"device_map": "au...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...aForConditionalGeneration,     AriaProcessor,     AutoConfig,     AutoTokenizer, )   EPILOG_TXT = """Example: ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...eneration,     AriaProcessor,     AutoConfig,     AutoTokenizer, )   EPILOG_TXT = """Example:     python transfor...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...ilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_m...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...rse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_model_id",         default="rhym...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...<pad>"})     tokenizer.chat_template = "{% if not add_generation_prompt is defined %}{% set add_generation_prompt = false...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...alized=False), special_tokens=True)     tokenizer.add_special_tokens({"pad_token": "<pad>"})     tokenizer.chat_templa...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...d_token": "<pad>",         },     )     tokenizer.add_tokens(AddedToken("<|img|>", special=True, normalized=Fa...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...sions and # limitations under the License. import argparse import glob  import torch from huggingface_hub im...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `aria.model.language_model.aria_llama`

Occurrences: 1

Context: ...dict file with Python:      import torch     from aria.model.language_model.aria_llama import AriaTextForCausalLM      # load model     ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `aria_llama`

Occurrences: 1

Context: ...  import torch     from aria.model.language_model.aria_llama import AriaTextForCausalLM      # load model     ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size = 1152     config.vision_config.attention_heads = 16     config.pad_token_id = 2     config.image...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...te_size = config.moe_intermediate_size     config.auto_map = {         "AutoConfig": "modeling_aria.AriaConf...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...cial_tokens({"pad_token": "<pad>"})     tokenizer.chat_template = "{% if not add_generation_prompt is defined %}{...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `convert_aria_llama_to_hf`

Occurrences: 2

Context: ...h.zeros((1152,))      return new_state_dict   def convert_aria_llama_to_hf(text_model_id, vision_model_id, output_hub_path, ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `convert_aria_weights_to_hf`

Occurrences: 1

Context: ... python transformers/src/transformers/models/aria/convert_aria_weights_to_hf.py --text_model_id rhymes-ai/Aria --vision_model_...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...tensor(key)      return original_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `create_pr`

Occurrences: 2

Context: ...g to hub")     model.push_to_hub(output_hub_path, create_pr=True)     processor.push_to_hub(output_hub_path, ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...aTextForCausalLM      # load model     kwargs = {"device_map": "auto", "dtype": torch.float16}     model = Ari...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ..., }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...r.from_pretrained(         text_model_id,         extra_special_tokens={             "image_token": "<|img|>",          ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ...n_tower",     "ln_ffn": "layer_norm",     "ffn": "feed_forward",     "ln_kv": "layer_norm_kv", }   def load_orig...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `fim_prefix`

Occurrences: 1

Context: ...item['text'] }}{% elif item['type'] == 'image' %}<fim_prefix><|img|><fim_suffix>{% endif %}{% endfor %}{% endi...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `fim_suffix`

Occurrences: 1

Context: ...lif item['type'] == 'image' %}<fim_prefix><|img|><fim_suffix>{% endif %}{% endfor %}{% endif %}<|im_end|>\n{% ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...rgumentParser(         epilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     p...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...": torch.float16}     model = AriaTextForCausalLM.from_pretrained("rhymes-ai/Aria", **kwargs)      # load vision to...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      return original_state_dict   def conver...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `get_vision_tower`

Occurrences: 1

Context: ...ia", **kwargs)      # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.s...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...tations under the License. import argparse import glob  import torch from huggingface_hub import snapsho...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `hf_models`

Occurrences: 1

Context: ...tate dict     torch.save(model.state_dict(), "tmp/hf_models/aria/model_state_dict.bin") """  KEYS_TO_MODIFY_M...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...retrained(text_model_id)     config.vision_config.hidden_size = 1152     config.vision_config.attention_heads =...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...e. import argparse import glob  import torch from huggingface_hub import snapshot_download from safetensors import ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...|><fim_suffix>{% endif %}{% endfor %}{% endif %}<|im_end|>\n{% endfor %}{% if add_generation_prompt %}<|im...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...false %}{% endif %}{% for message in messages %}<|im_start|>{{ message['role'] }}\n{% if message['content'] ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...l_id,         extra_special_tokens={             "image_token": "<|img|>",             "pad_token": "<pad>",   ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...heads = 16     config.pad_token_id = 2     config.image_token_id = 9     config.intermediate_size = config.moe_int...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...n_id = 2     config.image_token_id = 9     config.intermediate_size = config.moe_intermediate_size     config.auto_ma...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...ith Python:      import torch     from aria.model.language_model.aria_llama import AriaTextForCausalLM      # load...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...wer.vision_model": "vision_tower",     "ln_ffn": "layer_norm",     "ffn": "feed_forward",     "ln_kv": "layer_...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `layer_norm_kv`

Occurrences: 1

Context: ...r_norm",     "ffn": "feed_forward",     "ln_kv": "layer_norm_kv", }   def load_original_state_dict(model_id):    ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `ln_ffn`

Occurrences: 1

Context: ..."vision_tower.vision_model": "vision_tower",     "ln_ffn": "layer_norm",     "ffn": "feed_forward",     "l...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `ln_kv`

Occurrences: 1

Context: ...n": "layer_norm",     "ffn": "feed_forward",     "ln_kv": "layer_norm_kv", }   def load_original_state_di...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `load_model`

Occurrences: 1

Context: ... # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.save(model.sta...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...d_forward",     "ln_kv": "layer_norm_kv", }   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = convert_state_dict_to_hf(state_dict)     model.load_state_dict(state_dict, strict=False, assign=True)      # pri...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `local_aria`

Occurrences: 2

Context: ...int("Saving models")     # model.save_pretrained("local_aria", safe_serialization=False)     # processor.save_...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 2

Context: ..."layer_norm_kv", }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 2

Context: ...orch.save(model.state_dict(), "tmp/hf_models/aria/model_state_dict.bin") """  KEYS_TO_MODIFY_MAPPING = {     "vision...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `modeling_aria`

Occurrences: 2

Context: ...ze     config.auto_map = {         "AutoConfig": "modeling_aria.AriaConfig",         "AutoModelForCausalLM": "mod...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...oken_id = 9     config.intermediate_size = config.moe_intermediate_size     config.auto_map = {         "AutoConfig": "mo...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 5

Context: ...t   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `old_state_dict_id`

Occurrences: 5

Context: ...hymes-ai/Aria --output_hub_path m-ric/Aria_hf_2 --old_state_dict_id rhymes-ai/Aria  Example for creating the old stat...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 6

Context: ...rhymes-ai/Aria --vision_model_id rhymes-ai/Aria --output_hub_path m-ric/Aria_hf_2 --old_state_dict_id rhymes-ai/Ari...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...           "image_token": "<|img|>",             "pad_token": "<pad>",         },     )     tokenizer.add_tok...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...fig.vision_config.attention_heads = 16     config.pad_token_id = 2     config.image_token_id = 9     config.inte...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... `model_state_dict.bin`",     )     args = parser.parse_args()     convert_aria_llama_to_hf(args.text_model_id...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...ict[key] = value     new_state_dict["vision_tower.post_layernorm.weight"] = torch.zeros((1152,))     new_state_dic...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ocal_aria")     print("Pushing to hub")     model.push_to_hub(output_hub_path, create_pr=True)     processor.pu...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ... import snapshot_download from safetensors import safe_open  from transformers import (     AddedToken,     A...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...odels")     # model.save_pretrained("local_aria", safe_serialization=False)     # processor.save_pretrained("local_ari...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...rom huggingface_hub import snapshot_download from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...n=True)      # print("Saving models")     # model.save_pretrained("local_aria", safe_serialization=False)     # pro...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...d, output_hub_path, old_state_dict_id):     torch.set_default_dtype(torch.float16)      tokenizer = AutoTokenizer.fro...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...rt glob  import torch from huggingface_hub import snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Token("<|img|>", special=True, normalized=False), special_tokens=True)     tokenizer.add_special_tokens({"pad_toke...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...del()      # Save state dict     torch.save(model.state_dict(), "tmp/hf_models/aria/model_state_dict.bin") """...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 7

Context: ...rmers/models/aria/convert_aria_weights_to_hf.py --text_model_id rhymes-ai/Aria --vision_model_id rhymes-ai/Aria -...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ... the License. import argparse import glob  import torch from huggingface_hub import snapshot_download fro...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ..._download from safetensors import safe_open  from transformers import (     AddedToken,     AriaForConditionalGe...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...oConfig.from_pretrained(text_model_id)     config.vision_config.hidden_size = 1152     config.vision_config.atten...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ..."""  KEYS_TO_MODIFY_MAPPING = {     "vision_tower.vision_model": "vision_tower",     "ln_ffn": "layer_norm",    ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 4

Context: ...weights_to_hf.py --text_model_id rhymes-ai/Aria --vision_model_id rhymes-ai/Aria --output_hub_path m-ric/Aria_hf_2 ...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 4

Context: ...e_dict.bin") """  KEYS_TO_MODIFY_MAPPING = {     "vision_tower.vision_model": "vision_tower",     "ln_ffn": "lay...

[View in documentation](convert_aria_weights_to_hf.py_docs.md)

