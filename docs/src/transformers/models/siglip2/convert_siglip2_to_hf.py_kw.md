# Keywords: convert_siglip2_to_hf.py

**File**: `src/transformers/models/siglip2/convert_siglip2_to_hf.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 3

Context: ...import Image, ImageDraw  from transformers import GemmaTokenizerFast, Siglip2Config, Siglip2ImageProcessorFast, Siglip...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ngface_hub import hf_hub_download from PIL import Image, ImageDraw  from transformers import GemmaTokeniz...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `ImageDraw`

Occurrences: 2

Context: ...hub import hf_hub_download from PIL import Image, ImageDraw  from transformers import GemmaTokenizerFast, Sig...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ...y else k         if isinstance(v, collections.abc.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="siglip2...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...rom_pretrained(         gemma_checkpoint,         add_bos_token=False,         add_eos_token=True,         paddin...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `add_eos_token`

Occurrences: 1

Context: ..._checkpoint,         add_bos_token=False,         add_eos_token=True,         padding_side="right",         do_lo...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../google-research/big_vision/tree/main """  import argparse import collections import os import re  import nu...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...  outputs = model(**inputs)         torch.testing.assert_close(outputs.logits_per_text, EXPECTED_OUTPUTS[model_n...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...e,         # important: make tokenizer NOT return attention_mask since original one doesn't require it         mod...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `big_vision`

Occurrences: 1

Context: ...ository.  URL: https://github.com/google-research/big_vision/tree/main """  import argparse import collections...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `center_x`

Occurrences: 4

Context: ...color="red")     draw = ImageDraw.Draw(image)     center_x = image.width // 2     center_y = image.height //...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `center_y`

Occurrences: 4

Context: ...w.Draw(image)     center_x = image.width // 2     center_y = image.height // 2     radius = min(center_x, ce...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: .../big_vision/tree/main """  import argparse import collections import os import re  import numpy as np import to...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `common_options`

Occurrences: 3

Context: ...size = int(patch[-2:])     num_patches = 256      common_options = COMMON_CONFIG_PARAMS[variant]     vision_config...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...e(qkv_biases, axis=0)     return state_dict   def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `convert_siglip2_checkpoint`

Occurrences: 2

Context: ...--------------------------   @torch.no_grad() def convert_siglip2_checkpoint(model_name, pytorch_dump_folder_path, verify_logi...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `create_image`

Occurrences: 4

Context: ...-------------------------------------------   def create_image(width, height):     """     Helper function to cr...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `do_lower_case`

Occurrences: 1

Context: ...token=True,         padding_side="right",         do_lower_case=True,         # important: make tokenizer NOT ret...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...=max_num_patches,         do_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],        ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ... 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         res...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...         max_num_patches=max_num_patches,         do_resize=True,         do_normalize=True,         image_me...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `dst_dir`

Occurrences: 5

Context: ... if pytorch_dump_folder_path is not None:         dst_dir = os.path.join(pytorch_dump_folder_path, model_na...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 4

Context: ...",     # Vision norm     r"params/img/Transformer/encoder_norm/scale":                                          ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...                                     r"text_model.final_layer_norm.weight",     r"params/txt/Encoder_0/encoder_norm/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 3

Context: ...-------------------------------------------   def flatten_nested_dict(params: dict, parent_key: str = "", sep: str = "/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...hape(-1)          new_state_dict[new_key] = torch.from_numpy(parameter)      # load HuggingFace model     prin...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ogle/gemma-7b"     tokenizer = GemmaTokenizerFast.from_pretrained(         gemma_checkpoint,         add_bos_token=...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `gemma_checkpoint`

Occurrences: 2

Context: ...okenizerFast:     # Load pretrained tokenizer     gemma_checkpoint = "google/gemma-7b"     tokenizer = GemmaTokenize...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   COMMON_CONFIG_PARAMS = {     "base": ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `get_siglip2_config`

Occurrences: 2

Context: ...-------------------------------------------   def get_siglip2_config(model_name: str) -> Siglip2Config:     """     Cr...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `get_siglip2_image_processor`

Occurrences: 2

Context: ...s=["input_ids"],     )     return tokenizer   def get_siglip2_image_processor(patch_size: int, max_num_patches: int) -> Siglip2...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `get_siglip2_tokenizer`

Occurrences: 2

Context: ...config=text_config,     )     return config   def get_siglip2_tokenizer() -> GemmaTokenizerFast:     # Load pretrained to...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...py as np import torch from huggingface_hub import hf_hub_download from PIL import Image, ImageDraw  from transforme...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `hf_keys`

Occurrences: 2

Context: ...      original_keys = list(state_dict.keys())     hf_keys = convert_old_keys_to_new_keys(original_keys)    ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...  COMMON_CONFIG_PARAMS = {     "base": {         "hidden_size": 768,         "intermediate_size": 3072,        ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...s import re  import numpy as np import torch from huggingface_hub import hf_hub_download from PIL import Image, Ima...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...o_resize=True,         do_normalize=True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...m_patches: int) -> Siglip2ImageProcessorFast:     image_processor = Siglip2ImageProcessorFast(         patch_size=p...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...True,         image_mean=[0.5, 0.5, 0.5],         image_std=[0.5, 0.5, 0.5],         do_rescale=True,        ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...                    r"vision_model.head.attention.in_proj_bias",     # Text embeddings     r"params/txt/Embed_0/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ...                    r"vision_model.head.attention.in_proj_weight",     r"params/img/MAPHead_0/MultiHeadDotProductA...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ne doesn't require it         model_input_names=["input_ids"],     )     return tokenizer   def get_siglip2_i...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...   "base": {         "hidden_size": 768,         "intermediate_size": 3072,         "num_hidden_layers": 12,         ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...any(k in new_key for k in ("out_proj", "q_proj", "k_proj", "v_proj", "position_embedding")):             p...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...    model = Siglip2Model(config).eval()     model.load_state_dict(new_state_dict)      # Create processor     print...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ..., Siglip2Processor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `logit_bias`

Occurrences: 1

Context: ...                                                r"logit_bias", } # fmt: on   # -------------------------------...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...                                                r"logit_scale",     r"params/b":                               ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `logits_per_text`

Occurrences: 1

Context: ...nputs)         torch.testing.assert_close(outputs.logits_per_text, EXPECTED_OUTPUTS[model_name], atol=1e-3, rtol=1e...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ts = processor(text=text, images=images, padding="max_length", max_length=64, return_tensors="pt")         out...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `max_num_patches`

Occurrences: 4

Context: ... def get_siglip2_image_processor(patch_size: int, max_num_patches: int) -> Siglip2ImageProcessorFast:     image_pro...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `merge_qkv_for_head`

Occurrences: 2

Context: ...[new_name] = weight_i     return state_dict   def merge_qkv_for_head(state_dict: dict, config: Siglip2Config) -> dict:...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...ask since original one doesn't require it         model_input_names=["input_ids"],     )     return tokenizer   def g...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `model_name`

Occurrences: 14

Context: ...------------------------   def get_siglip2_config(model_name: str) -> Siglip2Config:     """     Create a conf...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `new_key`

Occurrences: 11

Context: ...tems = []     for k, v in params.items():         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `new_name`

Occurrences: 2

Context: ...i, weight_i in enumerate(weight):                 new_name = key.replace("encoderblock", f"encoderblock_{i}"...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ... convert_old_keys_to_new_keys(original_keys)      new_state_dict = {}     for original_key in original_keys:      ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...----------------------------------------   @torch.no_grad() def convert_siglip2_checkpoint(model_name, pyto...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...: 3072,         "num_hidden_layers": 12,         "num_attention_heads": 12,     },     "large": {         "hidden_size"...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ... 768,         "intermediate_size": 3072,         "num_hidden_layers": 12,         "num_attention_heads": 12,     },  ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...e.split("-")     patch_size = int(patch[-2:])     num_patches = 256      common_options = COMMON_CONFIG_PARAMS[...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...se import collections import os import re  import numpy as np import torch from huggingface_hub import hf...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `original_key`

Occurrences: 3

Context: ...s(original_keys)      new_state_dict = {}     for original_key in original_keys:         new_key = hf_keys[origi...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `original_keys`

Occurrences: 3

Context: ...rint("Renaming and transforming weights...")      original_keys = list(state_dict.keys())     hf_keys = convert_o...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...                    r"vision_model.head.attention.out_proj.weight",     r"params/img/MAPHead_0/MultiHeadDotP...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ..._token=False,         add_eos_token=True,         padding_side="right",         do_lower_case=True,         # im...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `parent_key`

Occurrences: 3

Context: ...---------   def flatten_nested_dict(params: dict, parent_key: str = "", sep: str = "/") -> dict:     """     F...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_siglip2_checkpoint(args.model_name,...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...                        r"vision_model.embeddings.patch_embedding.weight",     r"params/img/embedding/bias":       ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... _, variant, patch, _ = model_name.split("-")     patch_size = int(patch[-2:])     num_patches = 256      comm...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `pos_embedding`

Occurrences: 2

Context: ...mbeddings.patch_embedding.bias",     r"params/img/pos_embedding":                                                ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 5

Context: ...                        r"vision_model.embeddings.position_embedding.weight",     # Vision encoder     r"params/img/Tr...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...                                   r"vision_model.post_layernorm.weight",     r"params/img/Transformer/encoder_nor...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `prepare_inputs`

Occurrences: 2

Context: ...h=image.width // 20,     )     return image   def prepare_inputs():     """     Prepare inputs for the model.     ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...me, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...grad() def convert_siglip2_checkpoint(model_name, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """ ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...       if any(k in new_key for k in ("out_proj", "q_proj", "k_proj", "v_proj", "position_embedding")):    ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `qkv_biases`

Occurrences: 3

Context: ...process q/k/v weights and biases     qkv_weights, qkv_biases = [], []     for name in ["query", "key", "value"...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `qkv_weights`

Occurrences: 3

Context: ...  # Read and process q/k/v weights and biases     qkv_weights, qkv_biases = [], []     for name in ["query", "k...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...  if not os.path.exists(checkpoint):         org, repo_id, *filepath = checkpoint.split("/")         checkp...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...[0.5, 0.5, 0.5],         do_rescale=True,         rescale_factor=1 / 255,         resample=Image.Resampling.BILINE...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ages=images, padding="max_length", max_length=64, return_tensors="pt")         outputs = model(**inputs)         t...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...odel {model_name} to {dst_dir}...")         model.save_pretrained(dst_dir)         print(f"Saving processor to {dst...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...a-z]*/kernel":   r"vision_model.encoder.layers.\1.self_attn.\2_proj.weight",     r"params/img/Transformer/enc...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   COMMON_...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `split_encoderblock_layers`

Occurrences: 2

Context: ...append((new_key, v))     return dict(items)   def split_encoderblock_layers(state_dict: dict) -> dict:     """     Split the ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 22

Context: ...eturn dict(items)   def split_encoderblock_layers(state_dict: dict) -> dict:     """     Split the encoderbloc...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...urn state_dict   def convert_old_keys_to_new_keys(state_dict_keys: list) -> dict:     """     This function should ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...ument(         "--verify_logits",         action="store_true",         help="Whether to verify logits against ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ... num_patches,         **common_options,     }     text_config = {         "vocab_size": 256_000,         **comm...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `text_model`

Occurrences: 16

Context: ...                                                r"text_model.embeddings.token_embedding.weight",     r"params/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...                          r"text_model.embeddings.token_embedding.weight",     r"params/txt/pos_embedding":        ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ns import os import re  import numpy as np import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...b_download from PIL import Image, ImageDraw  from transformers import GemmaTokenizerFast, Siglip2Config, Siglip2...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rocessorFast, Siglip2Model, Siglip2Processor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ew_key for k in ("out_proj", "q_proj", "k_proj", "v_proj", "position_embedding")):             parameter =...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, verify_logits=True, push_to_hub=False):     """     Copy/paste/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...ommon_options = COMMON_CONFIG_PARAMS[variant]     vision_config = {         "patch_size": patch_size,         "nu...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `vision_model`

Occurrences: 26

Context: ...                                                r"vision_model.embeddings.patch_embedding.weight",     r"params/...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ommon_options,     }     text_config = {         "vocab_size": 256_000,         **common_options,     }     co...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

### `weight_i`

Occurrences: 2

Context: ...  weight = state_dict.pop(key)             for i, weight_i in enumerate(weight):                 new_name = ...

[View in documentation](convert_siglip2_to_hf.py_docs.md)

