# Keywords: convert_got_ocr2_weights_to_hf.py

**File**: `src/transformers/models/got_ocr2/convert_got_ocr2_weights_to_hf.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ...erter from transformers.tokenization_utils import AddedToken   if is_vision_available():     from transformers...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...emp_dir=True)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `GotOcr2Converter`

Occurrences: 2

Context: ...el reloaded successfully.")     del model   class GotOcr2Converter(TikTokenConverter):     def __init__(         sel...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...mport gc import glob import os from typing import Optional  import regex as re import torch from huggingface...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ... GotOcr2ImageProcessor,     GotOcr2Processor,     PreTrainedTokenizerFast,     is_vision_available, ) from transformers.con...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 2

Context: ...) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokenization_utils import Added...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lass GotOcr2Converter(TikTokenConverter):     def __init__(         self,         vocab_file,         specia...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         default="stepfun-...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ..._init__(vocab_file, pattern=pattern)         self.additional_special_tokens = special_tokens         tokenizer = self.convert...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...t_base_path)     print("Converting model...")     all_keys = list(state_dict_old.keys())     new_keys = conv...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `allow_patterns`

Occurrences: 1

Context: ...ectory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {} ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import glob import os from typing impor...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...zer,             model_input_names=["input_ids", "attention_mask"],             model_max_length=model_max_length,...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ..._max_length,         pad_token=pad_token,         bos_token="<|endoftext|>",         eos_token="<|endoftext|>...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...tern: str,         model_max_length: int,         chat_template: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...xt|>",         eos_token="<|endoftext|>",         clean_up_tokenization_spaces=True,     )     tokenizer = converter.tokenizer  ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `conv_upsampler`

Occurrences: 1

Context: ...                lambda m: f"multi_modal_projector.conv_upsampler{int(m.group(1)) - 1}",     r"model.mm_projector_v...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...m_head", } # fmt: on  CONTEXT_LENGTH = 8000   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...ast,     is_vision_available, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokeni...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `decoded_output`

Occurrences: 3

Context: ..._sample=False, num_beams=1, max_new_tokens=4)     decoded_output = processor.decode(generate_ids[0, inputs["input_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ConditionalGeneration.from_pretrained(model_path, device_map="auto")     processor = GotOcr2Processor.from_pre...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `directory_path`

Occurrences: 2

Context: ...ict   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patte...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...ale=True,         rescale_factor=1 / 255,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...    size={"height": 1024, "width": 1024},         do_rescale=True,         rescale_factor=1 / 255,         do_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ... image_processor = GotOcr2ImageProcessor(         do_resize=True,         size={"height": 1024, "width": 1024...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...type)     generate_ids = model.generate(**inputs, do_sample=False, num_beams=1, max_new_tokens=4)     decoded...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...token,         bos_token="<|endoftext|>",         eos_token="<|endoftext|>",         clean_up_tokenization_sp...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...push_to_hub=False, ):     os.makedirs(model_path, exist_ok=True)      config = get_got_ocr2_config()     con...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ..._ids"].shape[1] :], skip_special_tokens=True)     expected_output = "\\title{\nR"     print("Decoded output:", deco...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `fixtures_got_ocr`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_got_ocr/resolve/main/image_ocr.jpg"     )      inputs = p...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ly.")     model = GotOcr2ForConditionalGeneration.from_pretrained(model_path, device_map="auto")     processor = Go...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...mat=True).to(model.device, dtype=model.dtype)     generate_ids = model.generate(**inputs, do_sample=False, num_b...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `get_got_ocr2_config`

Occurrences: 2

Context: ...tensor(key)      return original_state_dict   def get_got_ocr2_config():     config = GotOcr2Config()      return confi...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...                     original_state_dict[key] = f.get_tensor(key)      return original_state_dict   def get_go...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `glob`

Occurrences: 3

Context: ...er the License.  import argparse import gc import glob import os from typing import Optional  import reg...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rt Optional  import regex as re import torch from huggingface_hub import snapshot_download from safetensors import ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `im_end`

Occurrences: 1

Context: ... = (         ["<|endoftext|>", "<|im_start|>", "<|im_end|>"]         + [f"<|extra_{i}|>" for i in range(20...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...  special_tokens = (         ["<|endoftext|>", "<|im_start|>", "<|im_end|>"]         + [f"<|extra_{i}|>" for...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...actor=1 / 255,         do_normalize=True,         image_mean=[0.48145466, 0.4578275, 0.40821073],         imag...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `image_ocr`

Occurrences: 1

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/image_ocr.jpg"     )      inputs = processor(image, return_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...or(save_dir: str, push_to_hub: bool = False):     image_processor = GotOcr2ImageProcessor(         do_resize=True, ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...mean=[0.48145466, 0.4578275, 0.40821073],         image_std=[0.26862954, 0.26130258, 0.27577711],     )      ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...  if is_vision_available():     from transformers.image_utils import load_image   # fmt: off ORIGINAL_TO_CONVER...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 4

Context: ...urn config   def write_model(     model_path,     input_base_path,     push_to_hub=False, ):     os.makedirs(model_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--input_dir",         default="stepfun-ai/GOT-OCR2_0",       ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...output = processor.decode(generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True)     expe...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...otOcr2Processor,     PreTrainedTokenizerFast,     is_vision_available, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...                                                r"language_model.model.",     r"lm_head":                         ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...norm":                   r"vision_tower.layers.\1.layer_norm",     r"model.vision_tower_high.blocks.(\d+).attn...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...                  r"language_model.model.",     r"lm_head":                                                ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...lable():     from transformers.image_utils import load_image   # fmt: off ORIGINAL_TO_CONVERTED_KEY_MAPPING = ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `load_original_state_dict`

Occurrences: 2

Context: ...w_text.split("\n")))     return output_dict   def load_original_state_dict(model_id):     directory_path = snapshot_download...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     model = model.to(to...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ....generate(**inputs, do_sample=False, num_beams=1, max_new_tokens=4)     decoded_output = processor.decode(generate...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...del = GotOcr2ForConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `mm_projector_vary`

Occurrences: 1

Context: ...conv_upsampler{int(m.group(1)) - 1}",     r"model.mm_projector_vary" :                                    r"multi_mod...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `model_id`

Occurrences: 2

Context: ...return output_dict   def load_original_state_dict(model_id):     directory_path = snapshot_download(repo_id=...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 6

Context: ..._tokens: list[str],         pattern: str,         model_max_length: int,         chat_template: Optional[str] = None...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 7

Context: ...onfig()      return config   def write_model(     model_path,     input_base_path,     push_to_hub=False, ):  ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...net_(\d+)":                           lambda m: f"multi_modal_projector.conv_upsampler{int(m.group(1)) - 1}",     r"model...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `multimodal_projector`

Occurrences: 1

Context: ...                          r"multi_modal_projector.multimodal_projector",     r"model.":                                 ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ... state_dict = {}     for key in all_keys:         new_key = new_keys[key]         state_dict[new_key] = sta...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ...")     all_keys = list(state_dict_old.keys())     new_keys = convert_old_keys_to_new_keys(all_keys)     stat...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 4

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...e_ids = model.generate(**inputs, do_sample=False, num_beams=1, max_new_tokens=4)     decoded_output = process...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 3

Context: ...=model_id, allow_patterns=["*.safetensors"])      original_state_dict = {}     for path in glob.glob(f"{directory_path}...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...lders",     )     parser.add_argument(         "--output_dir",         default="GotOcr2",         help="Locati...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 5

Context: ...g>",             "<imgpad>",         ]     )      pad_token = "<|endoftext|>"     pad_token = AddedToken(pad_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...o the Hugging Face hub.",     )     args = parser.parse_args()     write_tokenizer(         tokenizer_path="qw...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...n_tower.pos_embed",     r"model.vision_tower_high.patch_embed.proj":                    r"vision_tower.patch_em...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...ion encoder mapping     r"model.vision_tower_high.pos_embed":                           r"vision_tower.pos_em...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 16

Context: ...e_model(     model_path,     input_base_path,     push_to_hub=False, ):     os.makedirs(model_path, exist_ok=Tr...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...lob import os from typing import Optional  import regex as re import torch from huggingface_hub import sn...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...model_id):     directory_path = snapshot_download(repo_id=model_id, allow_patterns=["*.safetensors"])      ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ... "width": 1024},         do_rescale=True,         rescale_factor=1 / 255,         do_normalize=True,         image...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...age_ocr.jpg"     )      inputs = processor(image, return_tensors="pt", format=True).to(model.device, dtype=model.d...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ... import snapshot_download from safetensors import safe_open  from transformers import (     GotOcr2Config,   ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `safetensors`

Occurrences: 3

Context: ...rom huggingface_hub import snapshot_download from safetensors import safe_open  from transformers import (     ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `save_dir`

Occurrences: 6

Context: ...     )   def write_tokenizer(tokenizer_path: str, save_dir: str, push_to_hub: bool = False):     model_max_l...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ... = ["GotOcr2ForConditionalGeneration"]     config.save_pretrained(model_path)     print("Model config saved success...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `single_word`

Occurrences: 1

Context: ...en, lstrip=False, rstrip=False, normalized=False, single_word=False)      converter = GotOcr2Converter(        ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...(generate_ids[0, inputs["input_ids"].shape[1] :], skip_special_tokens=True)     expected_output = "\\title{\nR"     pri...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...ex as re import torch from huggingface_hub import snapshot_download from safetensors import safe_open  from transform...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 5

Context: ...init__(         self,         vocab_file,         special_tokens: list[str],         pattern: str,         model_m...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...keys = convert_old_keys_to_new_keys(all_keys)     state_dict = {}     for key in all_keys:         new_key = n...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ..._LENGTH = 8000   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `state_dict_old`

Occurrences: 4

Context: ...from the checkpoint at {input_base_path}...")     state_dict_old = load_original_state_dict(input_base_path)     p...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...enizer import TikTokenConverter from transformers.tokenization_utils import AddedToken   if is_vision_available():    ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ....tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             model_input_names=["input_...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ...        **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, push_to_hub: bool = False): ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 2

Context: ...typing import Optional  import regex as re import torch from huggingface_hub import snapshot_download fro...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ..._download from safetensors import safe_open  from transformers import (     GotOcr2Config,     GotOcr2ForConditi...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...nedTokenizerFast,     is_vision_available, ) from transformers.convert_slow_tokenizer import TikTokenConverter from transformers.tokeni...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...t AddedToken   if is_vision_available():     from transformers.image_utils import load_image   # fmt: off ORIGINAL_TO_CONVER...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `transformers.tokenization_utils`

Occurrences: 1

Context: ...vert_slow_tokenizer import TikTokenConverter from transformers.tokenization_utils import AddedToken   if is_vision_available():    ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort argparse import gc import glob import os from typing import Optional  import regex as re import torch ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...orConditionalGeneration(config)     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `use_temp_dir`

Occurrences: 3

Context: ...   model.push_to_hub("stepfun-ai/GOT-OCR-2.0-hf", use_temp_dir=True)     del state_dict, model      # Safety che...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 9

Context: ...ower_high.pos_embed":                           r"vision_tower.pos_embed",     r"model.vision_tower_high.patch_e...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `vision_tower_high`

Occurrences: 10

Context: ...PING = {     # Vision encoder mapping     r"model.vision_tower_high.pos_embed":                           r"vision_to...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...nverter):     def __init__(         self,         vocab_file,         special_tokens: list[str],         patte...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `write_image_processor`

Occurrences: 2

Context: ...pfun-ai/GOT-OCR-2.0-hf", use_temp_dir=True)   def write_image_processor(save_dir: str, push_to_hub: bool = False):     im...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...config = GotOcr2Config()      return config   def write_model(     model_path,     input_base_path,     push_to...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...max_length,             **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, push_to_hub: ...

[View in documentation](convert_got_ocr2_weights_to_hf.py_docs.md)

