# Keywords: convert_llava_next_video_weights_to_hf.py

**File**: `src/transformers/models/llava_next_video/convert_llava_next_video_weights_to_hf.py`
**Keywords extracted**: 94

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ... import safe_open  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNext...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id", ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...n  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextImageProcessor, ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextImageProcessor,     LlavaNextVideoC...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 2

Context: ...ddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextImageProcessor,     LlavaNextVideoConfig,     LlavaNextVideoForC...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `LlavaNextVideoConfig`

Occurrences: 2

Context: ...  AutoTokenizer,     LlavaNextImageProcessor,     LlavaNextVideoConfig,     LlavaNextVideoForConditionalGeneration,     ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 2

Context: ...NextImageProcessor,     LlavaNextVideoConfig,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoProcessor,     LlavaNextVideoV...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `LlavaNextVideoProcessor`

Occurrences: 2

Context: ...,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoProcessor,     LlavaNextVideoVideoProcessor, )   KEYS_TO_MO...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `LlavaNextVideoVideoProcessor`

Occurrences: 2

Context: ...ionalGeneration,     LlavaNextVideoProcessor,     LlavaNextVideoVideoProcessor, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `NousResearch`

Occurrences: 1

Context: ...VA-NeXT-Video-34B-DPO"]:         text_model_id = "NousResearch/Nous-Hermes-2-Yi-34B"         video_token_id = 64...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...parse import glob import json from pathlib import Path  import torch from accelerate import init_empty_w...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...verwrite_text_config = {}     else:         raise ValueError("Incorrect checkpoint referenced. Text model-id n...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ... json from pathlib import Path  import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id",         help="Hub location...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...     "{% endfor %}"     "{% endfor %}"     "{% if add_generation_prompt %}"     "{{ 'ASSISTANT:' }}"     "{% endif %}" ) ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...use_fast=True, padding_side="left")     tokenizer.add_tokens(AddedToken("<video>", special=True, normalized=Fa...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...om/LLaVA-VL/LLaVA-NeXT/tree/inference """  import argparse import glob import json from pathlib import Path ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `chat_mistral`

Occurrences: 2

Context: ...n this image? [/INST]" assistant end with "</s> " chat_mistral = (     "{% for message in messages %}"     "{% i...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...         image_processor=image_processor,         chat_template=model2template[model_id],     )      config = Lla...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `chat_vicuna`

Occurrences: 3

Context: ...{{PROMPT}} ASSISTANT:" assistant end with "</s> " chat_vicuna = (     "{% for message in messages %}"     "{% i...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `chat_yi`

Occurrences: 3

Context: ... in this image?<|im_end|><|im_start|>assistant\n" chat_yi = (     "{% for message in messages %}"     "{{'<...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `convert_llava_to_hf`

Occurrences: 2

Context: ...o(torch.bfloat16)     return new_state_dict   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=F...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...tensor(key)      return original_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image token so we ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ..., }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...expansion_embeddings = model.language_model.model.embed_tokens.weight.data     mu = torch.mean(pre_expansion_emb...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...h}")         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...type(torch.bfloat16)     text_config = AutoConfig.from_pretrained(text_model_id)     text_config = text_config.to_d...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      return original_state_dict   def conver...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...A-NeXT/tree/inference """  import argparse import glob import json from pathlib import Path  import torc...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from safetensors import safe_o...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from sa...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 3

Context: ... )  # "<|im_start|>system\nAnswer the questions.<|im_end|><|im_start|>user\n<image>\nWhat is shown in this...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 5

Context: ... }}"     "{% endif %}"     "{% endfor %}" )  # "<|im_start|>system\nAnswer the questions.<|im_end|><|im_star...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 2

Context: ...oConfig(         text_config=text_config,         image_grid_pinpoints=image_processor.image_grid_pinpoints,         use...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `image_newline`

Occurrences: 2

Context: ...al_projector.linear_2",     "language_model.model.image_newline": "image_newline", }  # {{SYSTEM_PROMPT}} USER: <...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...rue, normalized=False), special_tokens=True)      image_processor = LlavaNextImageProcessor.from_pretrained(vision_...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 5

Context: ...ruct-v0.2"         video_token_id = 32000         image_token_id = 32001         overwrite_text_config = {}     el...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ... import Path  import torch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snap...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...inference """  import argparse import glob import json from pathlib import Path  import torch from accel...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...ion_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "language_model.mode...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...",     "vision_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "l...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...s-lab/LLaVA-NeXT-Video-34B-DPO": chat_yi, }   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = convert_state_dict_to_hf(state_dict)     model.load_state_dict(state_dict, assign=True, strict=True)      # See ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...do avg pooling, so no vision_resampler     "model.mm_projector": "multi_modal_projector",     "model": "model.mo...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `mm_vision_tower`

Occurrences: 1

Context: ...id not identified!")      vision_model_id = data["mm_vision_tower"]      torch.set_default_dtype(torch.bfloat16)   ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 13

Context: ...B-DPO": chat_yi, }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...so no vision_resampler     "model.mm_projector": "multi_modal_projector",     "model": "model.model",     "vision_model.m...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...t   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...nal tokens, namely <image>, <video> and <pad>     num_tokens = vocab_size + 3     model.resize_token_embedding...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `overwrite_text_config`

Occurrences: 4

Context: ...id = 32000         image_token_id = 32001         overwrite_text_config = {}     elif model_id in ["lmms-lab/LLaVA-NeXT-V...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...model     # Pad to 64 for performance reasons     pad_shape = 64     vocab_size = config.text_config.vocab_si...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...+ 3     model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)     model.language_model.model.embed_t...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...zer.from_pretrained(text_model_id, use_fast=True, padding_side="left")     tokenizer.add_tokens(AddedToken("<vid...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()      convert_llava_to_hf(args.model_id, args.py...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ..."""  import argparse import glob import json from pathlib import Path  import torch from accelerate import ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ... get mean/stdev this way to expand embeddings     pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...t_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config     filepath =...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...ew_state_dict   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config  ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `raise_exception`

Occurrences: 1

Context: ...[0]['text'] + '<\s> '}}"     "{% else %}"     "{{ raise_exception('Only user and assistant roles are supported!') }...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ownload(repo_id=model_id, filename="config.json", repo_type="model")     with open(filepath) as f:         da...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...d <pad>     num_tokens = vocab_size + 3     model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)     mod...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...wnload, snapshot_download from safetensors import safe_open  from transformers import (     AddedToken,     A...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...ub import hf_hub_download, snapshot_download from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...p_folder_path).mkdir(exist_ok=True)         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...ion_model_id = data["mm_vision_tower"]      torch.set_default_dtype(torch.bfloat16)     text_config = AutoConfig.from...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ghts from huggingface_hub import hf_hub_download, snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...Token("<video>", special=True, normalized=False), special_tokens=True)     tokenizer.add_tokens(AddedToken("<image...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...riginal_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...      torch.set_default_dtype(torch.bfloat16)     text_config = AutoConfig.from_pretrained(text_model_id)     t...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 5

Context: ...id == "lmms-lab/LLaVA-NeXT-Video-7B-32K":         text_model_id = "mistralai/Mistral-7B-Instruct-v0.2"         vi...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ined(text_model_id)     text_config = text_config.to_dict()     text_config.update(overwrite_text_config)  ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...glob import json from pathlib import Path  import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ..._download from safetensors import safe_open  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...er = AutoTokenizer.from_pretrained(text_model_id, use_fast=True, padding_side="left")     tokenizer.add_toke...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `use_image_newline_parameter`

Occurrences: 1

Context: ...nts=image_processor.image_grid_pinpoints,         use_image_newline_parameter=True,         video_token_id=video_token_id,     ...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ...ageProcessor.from_pretrained(vision_model_id)     video_processor = LlavaNextVideoVideoProcessor.from_pretrained(vi...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `video_token_id`

Occurrences: 5

Context: ...id = "mistralai/Mistral-7B-Instruct-v0.2"         video_token_id = 32000         image_token_id = 32001         ov...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...odal_projector",     "model": "model.model",     "vision_model.model": "vision_model",     "lm_head": "language_...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 3

Context: ... referenced. Text model-id not identified!")      vision_model_id = data["mm_vision_tower"]      torch.set_default_...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `vision_resampler`

Occurrences: 2

Context: ..._MAPPING = {     "model.vision_tower.": "",     ".vision_resampler": "",  # all lmms-lab models do avg pooling, so n...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...cessor, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision_tower.": "",     ".vision_resampler": "",  # all lmms-l...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...64 for performance reasons     pad_shape = 64     vocab_size = config.text_config.vocab_size      # this one h...

[View in documentation](convert_llava_next_video_weights_to_hf.py_docs.md)

