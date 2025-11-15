# Keywords: convert_llava_onevision_weights_to_hf.py

**File**: `src/transformers/models/llava_onevision/convert_llava_onevision_weights_to_hf.py`
**Keywords extracted**: 118

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ... import safe_open  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaOnev...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id", ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...n  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaOnevisionConfig,    ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaOnevisionConfig,     LlavaOnevisionForC...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...f_hub_download, snapshot_download from PIL import Image from safetensors import safe_open  from transform...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `LlavaOnevisionConfig`

Occurrences: 2

Context: ...ddedToken,     AutoConfig,     AutoTokenizer,     LlavaOnevisionConfig,     LlavaOnevisionForConditionalGeneration,     ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `LlavaOnevisionForConditionalGeneration`

Occurrences: 3

Context: ...     AutoTokenizer,     LlavaOnevisionConfig,     LlavaOnevisionForConditionalGeneration,     LlavaOnevisionImageProcessor,     LlavaOnevi...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `LlavaOnevisionImageProcessor`

Occurrences: 2

Context: ...,     LlavaOnevisionForConditionalGeneration,     LlavaOnevisionImageProcessor,     LlavaOnevisionProcessor,     LlavaOnevisionV...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `LlavaOnevisionProcessor`

Occurrences: 3

Context: ...Generation,     LlavaOnevisionImageProcessor,     LlavaOnevisionProcessor,     LlavaOnevisionVideoProcessor,     SiglipVisi...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `LlavaOnevisionVideoProcessor`

Occurrences: 2

Context: ...nImageProcessor,     LlavaOnevisionProcessor,     LlavaOnevisionVideoProcessor,     SiglipVisionConfig, )   KEYS_TO_MODIFY_MAPPI...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rt gc import glob import json from pathlib import Path  import requests import torch from accelerate imp...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...type=str, required=True, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `RaushanTurganbay`

Occurrences: 1

Context: ...     filepath = hf_hub_download(         repo_id="RaushanTurganbay/test-image", filename="llava_onevision_pixel_valu...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...nProcessor,     LlavaOnevisionVideoProcessor,     SiglipVisionConfig, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ce,             )         else:             raise ValueError(f"Model {model_id} not supported")          asser...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `VizWiz`

Occurrences: 2

Context: ... benchmarks include VQAv2, GQA, TextVQA, SQA-IMG, VizWiz, MM-IMDb, MM-VQA, MM-IMDb-CN, MM-IMDb-EN, MM-"   ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ib import Path  import requests import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id",         help="Hub location...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... endif %}{{'<|im_end|>' + '\n'}}{% endfor %}{% if add_generation_prompt %}{{ '<|im_start|>assistant\n' }}{% endif %}"   d...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...ained(text_model_id, use_fast=True)     tokenizer.add_tokens(AddedToken("<image>", special=True, normalized=Fa...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ub.com/LLaVA-VL/LLaVA-NeXT/tree/main  """  import argparse import gc import glob import json from pathlib im...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...cache=True,     )      generated_text = processor.batch_decode(output_ids, skip_special_tokens=True)[0].strip() ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `cats_image`

Occurrences: 2

Context: ...ges.cocodataset.org/val2017/000000039769.jpg"     cats_image = Image.open(requests.get(url, stream=True).raw) ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...e_model.model.image_newline": "image_newline", }  chat_template = "{% for message in messages %}{{'<|im_start|>' ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `checkpoint_name`

Occurrences: 4

Context: ...)     print(outputs)      if push_to_hub:         checkpoint_name = model_id.split("/")[-1]         print(f"Pushing...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `convert_llava_to_hf`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return image   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=F...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...t"].clone()      return original_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image token so we ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...       pytorch_dump_folder_path, dtype="float16", device_map="auto"     )     processor = LlavaOnevisionProces...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...%}"   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...ct["lm_head.weight"] = original_state_dict["model.embed_tokens.weight"].clone()      return original_state_dict ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..._path}")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 9

Context: ...  # Not yet checked against reference             expected_slice = torch.tensor(                 [[-12.1953, -14.6...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `expected_text`

Occurrences: 9

Context: ..."lmms-lab/llava-onevision-qwen2-0.5b-si":         expected_text = "system\nYou are a helpful assistant.\nuser\n\n...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      tokenizer = AutoTokenizer.fro...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `generated_text`

Occurrences: 3

Context: ...ew_tokens=100,         use_cache=True,     )      generated_text = processor.batch_decode(output_ids, skip_special...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      # tied weights so lm.head is not saved....

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: .../tree/main  """  import argparse import gc import glob import json from pathlib import Path  import requ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...rt init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from PIL import Image from saf...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...      vision_config = SiglipVisionConfig(         hidden_size=1152,         image_size=384,         intermediat...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from PI...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 3

Context: ... }}{% endgeneration %}{% endfor %}{% endif %}{{'<|im_end|>' + '\n'}}{% endfor %}{% if add_generation_promp...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 5

Context: ...hat_template = "{% for message in messages %}{{'<|im_start|>' + message['role'] + '\n'}}{# Render all images...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `image_newline`

Occurrences: 2

Context: ...al_projector.linear_2",     "language_model.model.image_newline": "image_newline", }  chat_template = "{% for mes...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...rue, normalized=False), special_tokens=True)      image_processor = LlavaOnevisionImageProcessor.from_pretrained(vi...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ipVisionConfig(         hidden_size=1152,         image_size=384,         intermediate_size=4304,         num_...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `image_sizes`

Occurrences: 7

Context: ...al_pixel_values, inputs.pixel_values.half())      image_sizes = torch.tensor([[899, 1024]])     assert image_si...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...s     print("Single forward pass")     with torch.inference_mode():         inputs = inputs.to(device)         out...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...port requests import torch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snap...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...hidden_size=1152,         image_size=384,         intermediate_size=4304,         num_attention_heads=16,         num...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ..."""  import argparse import gc import glob import json from pathlib import Path  import requests import ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...ion_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "language_model.mode...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `llava_onevision_pixel_values`

Occurrences: 1

Context: ... repo_id="RaushanTurganbay/test-image", filename="llava_onevision_pixel_values.pt", repo_type="dataset"     )     original_pixel...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...",     "vision_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "l...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...to(torch.float16)     return new_state_dict   def load_image():     url = "https://github.com/haotian-liu/LLaV...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...{{ '<|im_start|>assistant\n' }}{% endif %}"   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = convert_state_dict_to_hf(state_dict)     model.load_state_dict(state_dict, assign=True)     model.eval()      pr...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...     original_pixel_values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclo...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...t_ids = model.generate(         **inputs,         max_new_tokens=100,         use_cache=True,     )      generated...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...ING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.mo...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `mm_vision_tower`

Occurrences: 1

Context: .../Qwen2-72B-Instruct"      vision_model_id = data["mm_vision_tower"]     torch.set_default_dtype(torch.float16)     ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 30

Context: ...\n' }}{% endif %}"   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...el.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.model",     "vision_model.m...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...t   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...size=384,         intermediate_size=4304,         num_attention_heads=16,         num_hidden_layers=26,  # drop the las...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ize=4304,         num_attention_heads=16,         num_hidden_layers=26,  # drop the last layer         patch_size=14,...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...         image_processor=image_processor,         num_image_tokens=729,         vision_feature_select_strategy="full...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...   vocab_size = config.text_config.vocab_size     num_tokens = vocab_size + 2     model.resize_token_embedding...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...n_pixel_values.pt", repo_type="dataset"     )     original_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 6

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...nt("Logits are ok!")      # verify generation     output_ids = model.generate(         **inputs,         max_n...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ... the vocab size already, so no need to resize     pad_shape = 64     vocab_size = config.text_config.vocab_si...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...+ 2     model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)     model.language_model.model.embed_t...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()      convert_llava_to_hf(args.model_id, args.py...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ..._hidden_layers=26,  # drop the last layer         patch_size=14,         vision_use_head=False,  # no head    ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t argparse import gc import glob import json from pathlib import Path  import requests import torch from ac...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...sert torch.allclose(original_pixel_values, inputs.pixel_values.half())      image_sizes = torch.tensor([[899, 10...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...ct(state_dict, assign=True)     model.eval()      pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...t_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config     filepath =...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ... return image   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config  ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ownload(repo_id=model_id, filename="config.json", repo_type="model")     # read json     with open(filepath) ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ...glob import json from pathlib import Path  import requests import torch from accelerate import init_empty_we...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...ab_size     num_tokens = vocab_size + 2     model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)     mod...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(torch.float16)      # verify inputs     ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...oad from PIL import Image from safetensors import safe_open  from transformers import (     AddedToken,     A...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...oad, snapshot_download from PIL import Image from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     processor.save_pret...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...sion_model_id = data["mm_vision_tower"]     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...nerated_text = processor.batch_decode(output_ids, skip_special_tokens=True)[0].strip()      print("Generated text:", re...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ghts from huggingface_hub import hf_hub_download, snapshot_download from PIL import Image from safetensors import saf...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...Token("<image>", special=True, normalized=False), special_tokens=True)     tokenizer.add_tokens(AddedToken("<video...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...riginal_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ..."]     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 5

Context: ...lmms-lab/llava-onevision-qwen2-0.5b-si"]:         text_model_id = "Qwen/Qwen2-0.5B-Instruct"     elif model_id in...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...,         vision_use_head=False,  # no head     ).to_dict()      config = LlavaOnevisionConfig(         tex...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 31

Context: ... from pathlib import Path  import requests import torch from accelerate import init_empty_weights from hu...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ort Image from safetensors import safe_open  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...    **inputs,         max_new_tokens=100,         use_cache=True,     )      generated_text = processor.batch...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...er = AutoTokenizer.from_pretrained(text_model_id, use_fast=True)     tokenizer.add_tokens(AddedToken("<image...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `use_image_newline_parameter`

Occurrences: 1

Context: ...t(),         vision_config=vision_config,         use_image_newline_parameter=True,     )      with init_empty_weights():      ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `video_processor`

Occurrences: 3

Context: ...ageProcessor.from_pretrained(vision_model_id)     video_processor = LlavaOnevisionVideoProcessor.from_pretrained(vi...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...,         chat_template=chat_template,     )      vision_config = SiglipVisionConfig(         hidden_size=1152,  ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ..._processor,         num_image_tokens=729,         vision_feature_select_strategy="full",         chat_template=chat_template,     ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...odal_projector",     "model": "model.model",     "vision_model.model": "vision_model",     "lm_head": "language_...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 3

Context: ...   text_model_id = "Qwen/Qwen2-72B-Instruct"      vision_model_id = data["mm_vision_tower"]     torch.set_default_d...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...Config, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_pro...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...rop the last layer         patch_size=14,         vision_use_head=False,  # no head     ).to_dict()      config = L...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...eady, so no need to resize     pad_shape = 64     vocab_size = config.text_config.vocab_size     num_tokens = ...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclose(original_pixel_va...

[View in documentation](convert_llava_onevision_weights_to_hf.py_docs.md)

