# Keywords: convert_vipllava_weights_to_hf.py

**File**: `src/transformers/models/vipllava/convert_vipllava_weights_to_hf.py`
**Keywords extracted**: 60

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...t hf_hub_download  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     CLIPImage...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...put_hub_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--text_model_...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...d  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     CLIPImageProcessor,     L...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoTokenizer,     CLIPImageProcessor,     LlavaProcessor,     ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `LlavaProcessor`

Occurrences: 2

Context: ...g,     AutoTokenizer,     CLIPImageProcessor,     LlavaProcessor,     VipLlavaConfig,     VipLlavaForConditionalGe...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `VipLlavaConfig`

Occurrences: 2

Context: ...,     CLIPImageProcessor,     LlavaProcessor,     VipLlavaConfig,     VipLlavaForConditionalGeneration, )   KEYS_T...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `VipLlavaForConditionalGeneration`

Occurrences: 2

Context: ...ssor,     LlavaProcessor,     VipLlavaConfig,     VipLlavaForConditionalGeneration, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--text_model_id",         help="Hub loc...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...alized=False), special_tokens=True)     tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = CL...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...izer.from_pretrained(text_model_id)     tokenizer.add_tokens(AddedToken("<image>", special=True, normalized=Fa...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `clip_layernorm`

Occurrences: 1

Context: ...linear.2": "linear_2",     "multi_modal_projector.clip_layernorm": "multi_modal_projector.projector_layernorm", } ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `convert_llava_weights_to_hf`

Occurrences: 1

Context: ...orm", }   # Copied from transformers.models.llava.convert_llava_weights_to_hf.convert_state_dict_to_hf def convert_state_dict_t...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 3

Context: ...sformers.models.llava.convert_llava_weights_to_hf.convert_state_dict_to_hf def convert_state_dict_to_hf(state_dict):     new...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `convert_vipllava_llama_to_hf`

Occurrences: 2

Context: ...dict[key] = value     return new_state_dict   def convert_vipllava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image token so we ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...expansion_embeddings = model.language_model.model.embed_tokens.weight.data     mu = torch.mean(pre_expansion_emb...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `final_linear`

Occurrences: 2

Context: ...jector.2": "multi_modal_projector.linear_2",     "final_linear.0": "linear_1",     "final_linear.2": "linear_2",...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      tokenizer = AutoTokenizer.fro...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rgparse  import torch from huggingface_hub import hf_hub_download  from transformers import (     AddedToken,     A...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...r the License. import argparse  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...r.add_special_tokens({"pad_token": "<pad>"})      image_processor = CLIPImageProcessor.from_pretrained(vision_model...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 7

Context: ...ion_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "language_model.mode...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...",     "vision_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "l...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict_to_hf(state_dict)      model.load_state_dict(state_dict, strict=True, assign=True)      pre_ex...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...n")      state_dict = torch.load(state_dict_path, map_location="cpu", weights_only=True)     state_dict = conver...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...ING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.mo...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 1

Context: ... of the original model. The filename needs to be `model_state_dict.bin`",     )     args = parser.parse_args()     c...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 7

Context: ...el.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.model",     "vision_model.m...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ..._hf def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `old_state_dict_id`

Occurrences: 4

Context: ...(text_model_id, vision_model_id, output_hub_path, old_state_dict_id):     torch.set_default_dtype(torch.float16)     ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 5

Context: ...llava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, old_state_dict_id):     torch.set_default_dtype(...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...fig)      # Pad to 64 for performance reasons     pad_shape = 64      state_dict_path = hf_hub_download(old_s...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...l_tokens=True)     tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = CLIPImageProce...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ipLlavaConfig(text_config=text_config)     config.pad_token_id = 32001      with torch.device("meta"):         m...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... `model_state_dict.bin`",     )     args = parser.parse_args()     convert_vipllava_llama_to_hf(         args....

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...e_dict(state_dict, strict=True, assign=True)      pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `projector_layernorm`

Occurrences: 1

Context: ...projector.clip_layernorm": "multi_modal_projector.projector_layernorm", }   # Copied from transformers.models.llava.con...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...000:].shape[0])),         dim=0,     )      model.push_to_hub(output_hub_path)     processor.push_to_hub(output...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...d an image token so we resize the model     model.resize_token_embeddings(config.text_config.vocab_size + 2, pad_shape)    ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...d, output_hub_path, old_state_dict_id):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Token("<image>", special=True, normalized=False), special_tokens=True)     tokenizer.add_special_tokens({"pad_toke...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...ert_state_dict_to_hf def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `state_dict_path`

Occurrences: 2

Context: ...4 for performance reasons     pad_shape = 64      state_dict_path = hf_hub_download(old_state_dict_id, "model_state...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      ...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 5

Context: ...new_state_dict   def convert_vipllava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, old_state_dict...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...ations under the License. import argparse  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `transformers.models.llava.convert_llava_weights_to_hf.convert_state_dict_to_hf`

Occurrences: 1

Context: ...projector.projector_layernorm", }   # Copied from transformers.models.llava.convert_llava_weights_to_hf.convert_state_dict_to_hf def convert_state_dict_to_hf(state_dict):     new...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...odal_projector",     "model": "model.model",     "vision_model.model": "vision_model",     "lm_head": "language_...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 4

Context: ...  def convert_vipllava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, old_state_dict_id):     torch.s...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...ration, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_pro...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... model.resize_token_embeddings(config.text_config.vocab_size + 2, pad_shape)     model.language_model.model.em...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(state_dict_path, map_location="cpu", weights_only=True)     state_dict = convert_state_dict_to_hf(s...

[View in documentation](convert_vipllava_weights_to_hf.py_docs.md)

