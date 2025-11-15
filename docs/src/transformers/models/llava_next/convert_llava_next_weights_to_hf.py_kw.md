# Keywords: convert_llava_next_weights_to_hf.py

**File**: `src/transformers/models/llava_next/convert_llava_next_weights_to_hf.py`
**Keywords extracted**: 112

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... import safe_open  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNext...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id", ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...n  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextConfig,     Llav...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextConfig,     LlavaNextForConditional...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...f_hub_download, snapshot_download from PIL import Image from safetensors import safe_open  from transform...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `LlavaNextConfig`

Occurrences: 2

Context: ...ddedToken,     AutoConfig,     AutoTokenizer,     LlavaNextConfig,     LlavaNextForConditionalGeneration,     Llava...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `LlavaNextForConditionalGeneration`

Occurrences: 3

Context: ...nfig,     AutoTokenizer,     LlavaNextConfig,     LlavaNextForConditionalGeneration,     LlavaNextImageProcessor,     LlavaNextProces...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `LlavaNextImageProcessor`

Occurrences: 2

Context: ...onfig,     LlavaNextForConditionalGeneration,     LlavaNextImageProcessor,     LlavaNextProcessor, )   KEYS_TO_MODIFY_MAPPI...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `LlavaNextProcessor`

Occurrences: 3

Context: ...ionalGeneration,     LlavaNextImageProcessor,     LlavaNextProcessor, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `NousResearch`

Occurrences: 1

Context: ...haotian/llava-v1.6-34b":         text_model_id = "NousResearch/Nous-Hermes-2-Yi-34B"         image_token_id = 64...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rt gc import glob import json from pathlib import Path  import requests import torch from accelerate imp...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...type=str, required=True, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ce,             )         else:             raise ValueError(f"Model {model_id} not supported")          asser...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `VizWiz`

Occurrences: 1

Context: ... the edges of the chart, and include VQA v2, GQA, VizWiz, TextVQA, MMBench-CN, MME, and others. The chart ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...ib import Path  import requests import torch from accelerate import init_empty_weights from huggingface_hub im...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--model_id",         help="Hub location...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...'t have a padding token set yet         tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = Ll...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...d(text_model_id, use_fast=use_fast)     tokenizer.add_tokens(AddedToken("<image>", special=True, normalized=Fa...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... logits are tested with torch==2.1.2. """  import argparse import gc import glob import json from pathlib im...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...cache=True,     )      generated_text = processor.batch_decode(output_ids, skip_special_tokens=True)[0].strip() ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `cats_image`

Occurrences: 2

Context: ...ges.cocodataset.org/val2017/000000039769.jpg"     cats_image = Image.open(requests.get(url, stream=True).raw) ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `checkpoint_name`

Occurrences: 4

Context: ...)     print(outputs)      if push_to_hub:         checkpoint_name = model_id.split("/")[-1]         print(f"Pushing...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `convert_llava_to_hf`

Occurrences: 2

Context: ...get(url, stream=True).raw)     return image   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=F...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...tensor(key)      return original_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image token so we ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...eration.from_pretrained(pytorch_dump_folder_path, device_map="auto")     processor = LlavaNextProcessor.from_p...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ..., }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...expansion_embeddings = model.language_model.model.embed_tokens.weight.data     mu = torch.mean(pre_expansion_emb...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `end_header_id`

Occurrences: 3

Context: ...8b":         prompt = "<|start_header_id|>system<|end_header_id|>\n\nYou are a helpful language and vision assist...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `eot_id`

Occurrences: 2

Context: ... with a variety of tasks using natural language.<|eot_id|><|start_header_id|><|start_header_id|>user<|end_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..._path}")     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_fold...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `expected_slice`

Occurrences: 8

Context: ...= "liuhaotian/llava-v1.6-mistral-7b":             expected_slice = torch.tensor(                 [[-4.8555, -4.699...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `expected_text`

Occurrences: 8

Context: ...id == "liuhaotian/llava-v1.6-mistral-7b":         expected_text = '[INST]  \nWhat is shown in this image? [/INST]...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      use_fast = model_id != "liuha...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `generated_text`

Occurrences: 3

Context: ...ew_tokens=100,         use_cache=True,     )      generated_text = processor.batch_decode(output_ids, skip_special...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      return original_state_dict   def conver...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...rch==2.1.2. """  import argparse import gc import glob import json from pathlib import Path  import requ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 5

Context: ...rt init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from PIL import Image from saf...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snapshot_download from PI...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 4

Context: ...mpt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_start|>user\n<image>\nWhat is shown in this...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 9

Context: ... "liuhaotian/llava-v1.6-34b":         prompt = "<|im_start|>system\nAnswer the questions.<|im_end|><|im_star...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 2

Context: ...       text_config=text_config.to_dict(),         image_grid_pinpoints=image_processor.image_grid_pinpoints,         use...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `image_newline`

Occurrences: 2

Context: ...al_projector.linear_2",     "language_model.model.image_newline": "image_newline", }   def load_original_state_di...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...r.add_special_tokens({"pad_token": "<pad>"})      image_processor = LlavaNextImageProcessor.from_pretrained(vision_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `image_sizes`

Occurrences: 7

Context: ...[0].tolist() == inputs.input_ids[0].tolist()      image_sizes = torch.tensor([[899, 1024]])     assert image_si...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 13

Context: ...id = "mistralai/Mistral-7B-Instruct-v0.2"         image_token_id = 32000     elif model_id == "liuhaotian/llava-v1...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `inference_mode`

Occurrences: 1

Context: ...s     print("Single forward pass")     with torch.inference_mode():         inputs = inputs.to(device)         out...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...port requests import torch from accelerate import init_empty_weights from huggingface_hub import hf_hub_download, snap...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...  assert original_input_ids[0].tolist() == inputs.input_ids[0].tolist()      elif model_id == "liuhaotian/lla...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `json`

Occurrences: 4

Context: ..."""  import argparse import gc import glob import json from pathlib import Path  import requests import ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...ion_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "language_model.mode...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...",     "vision_model.model": "vision_model",     "lm_head": "language_model.lm_head",     "model.model": "l...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...to(torch.float16)     return new_state_dict   def load_image():     url = "https://github.com/haotian-liu/LLaV...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...el.model.image_newline": "image_newline", }   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... = convert_state_dict_to_hf(state_dict)     model.load_state_dict(state_dict, assign=True)     model.eval()      pr...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 3

Context: ...     original_pixel_values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclo...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...dar.jpg" --query "What is shown in this image?" --max_new_tokens 100 --temperature 0  Note: logits are tested with...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...ING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.mo...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `mm_vision_tower`

Occurrences: 1

Context: ...ge_token_id = 151646      vision_model_id = data["mm_vision_tower"]      torch.set_default_dtype(torch.float16)    ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 43

Context: ..."image_newline", }   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...el.vision_tower.": "",     "model.mm_projector": "multi_modal_projector",     "model": "model.model",     "vision_model.m...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...t   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `num_tokens`

Occurrences: 3

Context: ...rtoftext|>, <|endoftext|> and <image>             num_tokens = vocab_size + 3         else:             # this...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `original_input_ids`

Occurrences: 8

Context: ...a_1_6_input_ids.pt", repo_type="dataset")         original_input_ids = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...va_1_6_pixel_values.pt", repo_type="dataset")     original_pixel_values = torch.load(filepath, map_location="cpu", weight...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `output_ids`

Occurrences: 4

Context: ...nt("Logits are ok!")      # verify generation     output_ids = model.generate(         **inputs,         max_n...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...a-next-72b", "lmms-lab/llava-next-110b"]:         pad_shape = 64         vocab_size = config.text_config.voca...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...        model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)         model.language_model.model.emb...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...en set yet         tokenizer.add_special_tokens({"pad_token": "<pad>"})      image_processor = LlavaNextImage...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()      convert_llava_to_hf(args.model_id, args.py...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t argparse import gc import glob import json from pathlib import Path  import requests import torch from ac...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...sert torch.allclose(original_pixel_values, inputs.pixel_values.half())      if model_id == "liuhaotian/llava-v1....

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...ct(state_dict, assign=True)     model.eval()      pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...t_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config     filepath =...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ... return image   def convert_llava_to_hf(model_id, pytorch_dump_folder_path, push_to_hub=False):     # load original config  ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 5

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `repo_type`

Occurrences: 4

Context: ...ownload(repo_id=model_id, filename="config.json", repo_type="model")     # read json     with open(filepath) ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 3

Context: ...glob import json from pathlib import Path  import requests import torch from accelerate import init_empty_we...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...        num_tokens = vocab_size + 2         model.resize_token_embeddings(num_tokens, pad_to_multiple_of=pad_shape)        ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt")      # verify inputs     filepath = hf_hub_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `run_llava`

Occurrences: 1

Context: ...iginal logits is the following: python llava/eval/run_llava.py --model-path "liuhaotian/llava-v1.6-mistral-7b...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...oad from PIL import Image from safetensors import safe_open  from transformers import (     AddedToken,     A...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...oad, snapshot_download from PIL import Image from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)     processor.save_pret...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...ion_model_id = data["mm_vision_tower"]      torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...nerated_text = processor.batch_decode(output_ids, skip_special_tokens=True)[0].strip()      print("Generated text:", re...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ghts from huggingface_hub import hf_hub_download, snapshot_download from PIL import Image from safetensors import saf...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...Token("<image>", special=True, normalized=False), special_tokens=True)      if model_id in ("liuhaotian/llava-v1.6...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `start_header_id`

Occurrences: 4

Context: ...ms-lab/llama3-llava-next-8b":         prompt = "<|start_header_id|>system<|end_header_id|>\n\nYou are a helpful lan...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...riginal_state_dict   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in s...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...]      torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 9

Context: ...id == "liuhaotian/llava-v1.6-mistral-7b":         text_model_id = "mistralai/Mistral-7B-Instruct-v0.2"         im...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ... LlavaNextConfig(         text_config=text_config.to_dict(),         image_grid_pinpoints=image_processor.i...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 30

Context: ...100 --temperature 0  Note: logits are tested with torch==2.1.2. """  import argparse import gc import glo...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ort Image from safetensors import safe_open  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...    **inputs,         max_new_tokens=100,         use_cache=True,     )      generated_text = processor.batch...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ... = AutoConfig.from_pretrained(text_model_id)      use_fast = model_id != "liuhaotian/llava-v1.6-34b"     tok...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `use_image_newline_parameter`

Occurrences: 1

Context: ...nts=image_processor.image_grid_pinpoints,         use_image_newline_parameter=True,         image_token_id=image_token_id,     ...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...odal_projector",     "model": "model.model",     "vision_model.model": "vision_model",     "lm_head": "language_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 2

Context: ...5-110B-Chat"         image_token_id = 151646      vision_model_id = data["mm_vision_tower"]      torch.set_default_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...cessor, )   KEYS_TO_MODIFY_MAPPING = {     "model.vision_tower.": "",     "model.mm_projector": "multi_modal_pro...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...llava-next-110b"]:         pad_shape = 64         vocab_size = config.text_config.vocab_size         if model_...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...values = torch.load(filepath, map_location="cpu", weights_only=True)     assert torch.allclose(original_pixel_va...

[View in documentation](convert_llava_next_weights_to_hf.py_docs.md)

