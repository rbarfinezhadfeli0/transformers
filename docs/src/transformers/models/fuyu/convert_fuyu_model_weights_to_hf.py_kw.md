# Keywords: convert_fuyu_model_weights_to_hf.py

**File**: `src/transformers/models/fuyu/convert_fuyu_model_weights_to_hf.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ..._folder_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `FlatDict`

Occurrences: 1

Context: ...pu", weights_only=True)     state_dict = flatdict.FlatDict(model_state_dict_base["model"], ".")     state_di...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `FuyuConfig`

Occurrences: 2

Context: ...t flatdict import torch  from transformers import FuyuConfig, FuyuForCausalLM, LlamaTokenizer   try:     from ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `FuyuForCausalLM`

Occurrences: 4

Context: ...mport torch  from transformers import FuyuConfig, FuyuForCausalLM, LlamaTokenizer   try:     from transformers impo...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `FuyuTokenizer`

Occurrences: 2

Context: ...: ```py from transformers import FuyuForCausalLM, FuyuTokenizer  model = FuyuForCausalLM.from_pretrained("/path/t...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...      tokenizer_class = LlamaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ... transformers import FuyuConfig, FuyuForCausalLM, LlamaTokenizer   try:     from transformers import LlamaTokenize...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...lamaTokenizer   try:     from transformers import LlamaTokenizerFast      tokenizer_class = LlamaTokenizerFast except ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `ada_lib_path`

Occurrences: 5

Context: ...convert_fuyu_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     sy...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `adept`

Occurrences: 1

Context: ...      help="Location of original source code from adept to deserialize .pt checkpoint",     )     parser....

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `adept_vocab`

Occurrences: 1

Context: ...gs()     spm_path = os.path.join(args.input_dir, "adept_vocab.model")      convert_fuyu_checkpoint(         pyt...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os import sys import warnings  import flat...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...,     )     tokenizer = tokenizer_class(spm_path, bos_token="|ENDOFTEXT|", eos_token="|ENDOFTEXT|")     token...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `convert_fuyu_checkpoint`

Occurrences: 2

Context: ...ct[key] = value     return model_state_dict   def convert_fuyu_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...embedding.word_embeddings": "language_model.model.embed_tokens",     "vit_encoder.linear_encoder": "vision_embed...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...okenizer_class(spm_path, bos_token="|ENDOFTEXT|", eos_token="|ENDOFTEXT|")     tokenizer.save_pretrained(args...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `flatdict`

Occurrences: 2

Context: ...arse import os import sys import warnings  import flatdict import torch  from transformers import FuyuConfig...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM, FuyuTokenizer  model = FuyuForCausalLM.from_pretrained("/path/to/models/") tokenizer = FuyuTokenizer.fro...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `image_patch_projection`

Occurrences: 3

Context: ...EYS_TO_REMOVE = {     "rotary_emb.inv_freq",     "image_patch_projection",     "image_patch_projection.weight",     "image...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--input_dir",         help="Location of Fuyu weights, which c...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ...ed_tokens", }  KEYS_TO_REMOVE = {     "rotary_emb.inv_freq",     "image_patch_projection",     "image_patch_...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...for key, value in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 5

Context: ...PPING = {     "self_attention": "self_attn",     "language_model.encoder": "language_model.model",     "word_embed...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `linear_encoder`

Occurrences: 1

Context: ...guage_model.model.embed_tokens",     "vit_encoder.linear_encoder": "vision_embed_tokens", }  KEYS_TO_REMOVE = {   ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...,     "word_embeddings_for_head": "language_model.lm_head",     "language_model.embedding.word_embeddings":...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...transformers_config).to(torch.bfloat16)     model.load_state_dict(state_dict)     model.save_pretrained(pytorch_dum...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...model_state_dict_base = torch.load(pt_model_path, map_location="cpu", weights_only=True)     state_dict = flatdi...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `model_optim_rng`

Occurrences: 1

Context: ...--pt_model_path",         help="Location of Fuyu `model_optim_rng.pt`",     )     parser.add_argument(         "--o...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 3

Context: ...bias", }   def rename_state_dict(state_dict):     model_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `model_state_dict_base`

Occurrences: 2

Context: ...=False):     sys.path.insert(0, ada_lib_path)     model_state_dict_base = torch.load(pt_model_path, map_location="cpu", w...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...g.pt`",     )     parser.add_argument(         "--output_dir",         help="Location to write HF model and to...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to save using `safetensors`.")     args = parser.parse_args()     spm_path = os.path.join(args.input_dir, "ad...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `pt_model_path`

Occurrences: 5

Context: ...heckpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     sys.path.insert(0...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...rn model_state_dict   def convert_fuyu_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ...ight",     "image_patch_projection.bias", }   def rename_state_dict(state_dict):     model_state_dict = {}     for ke...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ..."vision_embed_tokens", }  KEYS_TO_REMOVE = {     "rotary_emb.inv_freq",     "image_patch_projection",     "ima...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...ch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     sys.path.insert(0, ada_lib_path)     ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...)     model.load_state_dict(state_dict)     model.save_pretrained(pytorch_dump_folder_path, safe_serialization=safe...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...ll in RAM). """   KEYS_TO_MODIFY_MAPPING = {     "self_attention": "self_attn",     "language_model.encoder": "lan...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...KEYS_TO_MODIFY_MAPPING = {     "self_attention": "self_attn",     "language_model.encoder": "language_model.m...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...afetensors`.")     args = parser.parse_args()     spm_path = os.path.join(args.input_dir, "adept_vocab.model...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...patch_projection.bias", }   def rename_state_dict(state_dict):     model_state_dict = {}     for key, value in...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ... from transformers import LlamaTokenizerFast      tokenizer_class = LlamaTokenizerFast except ImportError as e:    ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...mport sys import warnings  import flatdict import torch  from transformers import FuyuConfig, FuyuForCaus...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port warnings  import flatdict import torch  from transformers import FuyuConfig, FuyuForCausalLM, LlamaTokenize...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `transformers_config`

Occurrences: 3

Context: ...  state_dict = rename_state_dict(state_dict)      transformers_config = FuyuConfig()     model = FuyuForCausalLM(transf...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `vision_embed_tokens`

Occurrences: 1

Context: ...embed_tokens",     "vit_encoder.linear_encoder": "vision_embed_tokens", }  KEYS_TO_REMOVE = {     "rotary_emb.inv_freq"...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `vit_encoder`

Occurrences: 1

Context: ...dings": "language_model.model.embed_tokens",     "vit_encoder.linear_encoder": "vision_embed_tokens", }  KEYS_T...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...ense. import argparse import os import sys import warnings  import flatdict import torch  from transformers ...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...e = torch.load(pt_model_path, map_location="cpu", weights_only=True)     state_dict = flatdict.FlatDict(model_st...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...age_model.lm_head",     "language_model.embedding.word_embeddings": "language_model.model.embed_tokens",     "vit_e...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

### `word_embeddings_for_head`

Occurrences: 1

Context: ...uage_model.encoder": "language_model.model",     "word_embeddings_for_head": "language_model.lm_head",     "language_model.e...

[View in documentation](convert_fuyu_model_weights_to_hf.py_docs.md)

