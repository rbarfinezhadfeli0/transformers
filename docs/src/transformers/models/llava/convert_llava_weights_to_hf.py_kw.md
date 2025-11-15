# Keywords: convert_llava_weights_to_hf.py

**File**: `src/transformers/models/llava/convert_llava_weights_to_hf.py`
**Keywords extracted**: 94

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... import safe_open  from transformers import (     AddedToken,     AutoConfig,     AutoImageProcessor,     Auto...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...put_hub_path)   def main():     parser = argparse.ArgumentParser(         epilog=EPILOG_TXT,         formatter_cla...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...n  from transformers import (     AddedToken,     AutoConfig,     AutoImageProcessor,     AutoTokenizer,     L...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoImageProcessor,     AutoTokenizer,     LlavaConfig,     LlavaFor...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...oken,     AutoConfig,     AutoImageProcessor,     AutoTokenizer,     LlavaConfig,     LlavaForConditionalGenerati...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `LlavaConfig`

Occurrences: 2

Context: ...g,     AutoImageProcessor,     AutoTokenizer,     LlavaConfig,     LlavaForConditionalGeneration,     LlavaProc...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ...rocessor,     AutoTokenizer,     LlavaConfig,     LlavaForConditionalGeneration,     LlavaProcessor,     SiglipVisionConfig, )   ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `LlavaLlamaForCausalLM`

Occurrences: 2

Context: ...rom llava.model.language_model.llava_llama import LlavaLlamaForCausalLM      # load model     kwargs = {"device_map": "au...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `LlavaProcessor`

Occurrences: 2

Context: ...avaConfig,     LlavaForConditionalGeneration,     LlavaProcessor,     SiglipVisionConfig, )   EPILOG_TXT = """Exam...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...ilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_m...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...ForConditionalGeneration,     LlavaProcessor,     SiglipVisionConfig, )   EPILOG_TXT = """Example:     python transfor...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...rse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_model_id",         help="Hub loc...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... # qwen already has a pad token         tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = Au...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...izer.from_pretrained(text_model_id)     tokenizer.add_tokens(AddedToken("<image>", special=True, normalized=Fa...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...sions and # limitations under the License. import argparse import glob  import torch from huggingface_hub im...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `convert_llava_llama_to_hf`

Occurrences: 2

Context: ...dict[key] = value     return new_state_dict   def convert_llava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `convert_llava_weights_to_hf`

Occurrences: 1

Context: ...python transformers/src/transformers/models/llava/convert_llava_weights_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...-384 lmms-lab/llava-next-interleave-qwen-0.5b def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image token so we ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...LlamaForCausalLM      # load model     kwargs = {"device_map": "auto", "dtype": torch.float16}     model = Lla...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ..., }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...ct["lm_head.weight"] = original_state_dict["model.embed_tokens.weight"].clone()      if "model.image_newline" in...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `file_exists`

Occurrences: 2

Context: ...rt glob  import torch from huggingface_hub import file_exists, hf_hub_download, snapshot_download from safetens...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...rgumentParser(         epilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     p...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ... torch.float16}     model = LlavaLlamaForCausalLM.from_pretrained("liuhaotian/llava-v1.5-7b", **kwargs)      # load...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      # tied weights so lm.head is not saved....

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `get_vision_tower`

Occurrences: 1

Context: ...7b", **kwargs)      # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.s...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...tations under the License. import argparse import glob  import torch from huggingface_hub import file_ex...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt torch from huggingface_hub import file_exists, hf_hub_download, snapshot_download from safetensors import safe_o...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `hf_models`

Occurrences: 1

Context: ...tate dict     torch.save(model.state_dict(), "tmp/hf_models/llava-v1.5-7b/model_state_dict.bin") """  KEYS_TO...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...  vision_config = SiglipVisionConfig(             hidden_size=1152,             image_size=384,             int...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...e. import argparse import glob  import torch from huggingface_hub import file_exists, hf_hub_download, snapshot_dow...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `image_newline`

Occurrences: 2

Context: ...odel.embed_tokens.weight"].clone()      if "model.image_newline" in original_state_dict:         # not used in th...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...r.add_special_tokens({"pad_token": "<pad>"})      image_processor = AutoImageProcessor.from_pretrained(vision_model...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...Config(             hidden_size=1152,             image_size=384,             intermediate_size=4304,         ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...te     if "Qwen" in text_model_id:         config.image_token_id = 151646         if "siglip" in vision_model_id: ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...ize=1152,             image_size=384,             intermediate_size=4304,             num_attention_heads=16,        ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...th Python:      import torch     from llava.model.language_model.llava_llama import LlavaLlamaForCausalLM      # l...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `llava.model.language_model.llava_llama`

Occurrences: 1

Context: ...dict file with Python:      import torch     from llava.model.language_model.llava_llama import LlavaLlamaForCausalLM      # load model   ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `llava_llama`

Occurrences: 1

Context: ... import torch     from llava.model.language_model.llava_llama import LlavaLlamaForCausalLM      # load model   ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...",     "vision_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "l...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `load_model`

Occurrences: 1

Context: ... # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.save(model.sta...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...tor.2": "multi_modal_projector.linear_2", }   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = convert_state_dict_to_hf(state_dict)     model.load_state_dict(state_dict, strict=True, assign=True)      pre_ex...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...         state_dict = torch.load(state_dict_path, map_location="cpu", weights_only=True)     else:         state...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `merge_type`

Occurrences: 1

Context: ... not used in the original implementation because "merge_type=flat"         del original_state_dict["model.imag...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...do avg pooling, so no vision_resampler     "model.mm_projector": "multi_modal_projector",     "model": "model.mo...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...ector.linear_2", }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 4

Context: ...(model.state_dict(), "tmp/hf_models/llava-v1.5-7b/model_state_dict.bin") """  KEYS_TO_MODIFY_MAPPING = {     "model....

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...so no vision_resampler     "model.mm_projector": "multi_modal_projector",     "model": "model.model",     "vision_model.m...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ....5b def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...,             intermediate_size=4304,             num_attention_heads=16,             num_hidden_layers=26,            ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,             num_attention_heads=16,             num_hidden_layers=26,             patch_size=14,             vision...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `old_state_dict_id`

Occurrences: 7

Context: ...14-336 --output_hub_path org/llava-v1.5-7b-conv --old_state_dict_id liuhaotian/llava-v1.5-7b  Example for creating th...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 8

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 6

Context: ...sion_model_id openai/clip-vit-large-patch14-336 --output_hub_path org/llava-v1.5-7b-conv --old_state_dict_id liuhao...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...e model and pad to 64 for performance reasons     pad_shape = 64     vocab_size = config.text_config.vocab_si...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ... pad token         tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = AutoImageProce...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ision_feature_layer = -1     else:         config.pad_token_id = 32001         config.image_token_id = 32000    ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... `model_state_dict.bin`",     )     args = parser.parse_args()     convert_llava_llama_to_hf(args.text_model_i...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...16,             num_hidden_layers=26,             patch_size=14,             vision_use_head=False,         )....

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...e_dict(state_dict, strict=True, assign=True)      pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ize:].shape[0])),         dim=0,     )      model.push_to_hub(output_hub_path)     processor.push_to_hub(output...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...ab_size = config.text_config.vocab_size     model.resize_token_embeddings(config.text_config.vocab_size + 2, pad_shape)    ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...wnload, snapshot_download from safetensors import safe_open  from transformers import (     AddedToken,     A...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 4

Context: ...e_exists, hf_hub_download, snapshot_download from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...d, output_hub_path, old_state_dict_id):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...gingface_hub import file_exists, hf_hub_download, snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Token("<image>", special=True, normalized=False), special_tokens=True)     if "Qwen" not in text_model_id:  # qwen...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...del()      # Save state dict     torch.save(model.state_dict(), "tmp/hf_models/llava-v1.5-7b/model_state_dict....

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `state_dict_path`

Occurrences: 2

Context: ...d_state_dict_id, "model_state_dict.bin"):         state_dict_path = hf_hub_download(old_state_dict_id, "model_state...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 8

Context: ...ers/models/llava/convert_llava_weights_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_model_id openai/cli...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...=14,             vision_use_head=False,         ).to_dict()     else:         vision_config = None      con...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ... the License. import argparse import glob  import torch from huggingface_hub import file_exists, hf_hub_d...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ..._download from safetensors import safe_open  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...sor)      if "siglip" in vision_model_id:         vision_config = SiglipVisionConfig(             hidden_size=115...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...ature_select_strategy = "full"             config.vision_feature_layer = -1     else:         config.pad_token_id = 3200...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ...f "siglip" in vision_model_id:             config.vision_feature_select_strategy = "full"             config.vision_feature_layer ...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...odal_projector",     "model": "model.model",     "vision_model.model": "vision_model",     "lm_head": "language_...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 7

Context: ...s_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_model_id openai/clip-vit-large-patch14-336 --output_hub_pa...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_resampler`

Occurrences: 2

Context: ..._MAPPING = {     "model.vision_tower.": "",     ".vision_resampler": "",  # all lmms-lab models do avg pooling, so n...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ....bin") """  KEYS_TO_MODIFY_MAPPING = {     "model.vision_tower.": "",     ".vision_resampler": "",  # all lmms-l...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...layers=26,             patch_size=14,             vision_use_head=False,         ).to_dict()     else:         visi...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...64 for performance reasons     pad_shape = 64     vocab_size = config.text_config.vocab_size     model.resize_...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(state_dict_path, map_location="cpu", weights_only=True)     else:         state_dict = load_origina...

[View in documentation](convert_llava_weights_to_hf.py_docs.md)

