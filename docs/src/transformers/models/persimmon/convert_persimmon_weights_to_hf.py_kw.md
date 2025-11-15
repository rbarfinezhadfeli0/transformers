# Keywords: convert_persimmon_weights_to_hf.py

**File**: `src/transformers/models/persimmon/convert_persimmon_weights_to_hf.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ..._folder_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `FlatDict`

Occurrences: 1

Context: ...pu", weights_only=True)     state_dict = flatdict.FlatDict(model_state_dict_base["model"], ".")     state_di...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...      tokenizer_class = LlamaTokenizerFast except ImportError as e:     warnings.warn(e)     warnings.warn(    ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...t flatdict import torch  from transformers import LlamaTokenizer, PersimmonConfig, PersimmonForCausalLM   try:    ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...onForCausalLM   try:     from transformers import LlamaTokenizerFast      tokenizer_class = LlamaTokenizerFast except ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `PersimmonConfig`

Occurrences: 2

Context: ...t torch  from transformers import LlamaTokenizer, PersimmonConfig, PersimmonForCausalLM   try:     from transformer...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `PersimmonForCausalLM`

Occurrences: 4

Context: ...nsformers import LlamaTokenizer, PersimmonConfig, PersimmonForCausalLM   try:     from transformers import LlamaTokenize...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `PersimmonTokenizer`

Occurrences: 2

Context: ...py from transformers import PersimmonForCausalLM, PersimmonTokenizer  model = PersimmonForCausalLM.from_pretrained("/o...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `ada_lib_path`

Occurrences: 5

Context: ...rt_persimmon_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     im...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         help="Location of...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `adept_vocab`

Occurrences: 1

Context: ...gs()     spm_path = os.path.join(args.input_dir, "adept_vocab.model")      convert_persimmon_checkpoint(       ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import os import warnings  import flatdict import...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...,     )     tokenizer = tokenizer_class(spm_path, bos_token="|ENDOFTEXT|", eos_token="|ENDOFTEXT|")     token...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...CausalLM(transformers_config, eos_token_id=71013, bos_token_id=71013).to(torch.bfloat16)     model.load_state_di...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `convert_persimmon_checkpoint`

Occurrences: 2

Context: ...ct[key] = value     return model_state_dict   def convert_persimmon_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `convert_persimmon_weights_to_hf`

Occurrences: 1

Context: ...ease.tar python src/transformers/models/persimmon/convert_persimmon_weights_to_hf.py  --input_dir /path/to/downloaded/persimmon/wei...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...language_model.embedding.word_embeddings": "model.embed_tokens", }  KEYS_TO_REMOVE = "rotary_emb.inv_freq"   def...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...okenizer_class(spm_path, bos_token="|ENDOFTEXT|", eos_token="|ENDOFTEXT|")     tokenizer.save_pretrained(args...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...model = PersimmonForCausalLM(transformers_config, eos_token_id=71013, bos_token_id=71013).to(torch.bfloat16)    ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `flatdict`

Occurrences: 2

Context: ...import argparse import os import warnings  import flatdict import torch  from transformers import LlamaToken...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... PersimmonTokenizer  model = PersimmonForCausalLM.from_pretrained("/output/path") tokenizer = PersimmonTokenizer.fr...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...s/persimmon/convert_persimmon_weights_to_hf.py  --input_dir /path/to/downloaded/persimmon/weights/ --output_d...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ...el.embed_tokens", }  KEYS_TO_REMOVE = "rotary_emb.inv_freq"   def rename_state_dict(state_dict):     model_s...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...for key, value in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...PPING = {     "self_attention": "self_attn",     "language_model.encoder": "model",     "word_embeddings_for_head"...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...coder": "model",     "word_embeddings_for_head": "lm_head",     "language_model.embedding.word_embeddings":...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ... bos_token_id=71013).to(torch.bfloat16)     model.load_state_dict(state_dict)     model.save_pretrained(pytorch_dum...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...model_state_dict_base = torch.load(pt_model_path, map_location="cpu", weights_only=True)     state_dict = flatdi...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `model_optim_rng`

Occurrences: 1

Context: ...model_path",         help="Location of Persimmon `model_optim_rng.pt`",     )     parser.add_argument(         "--o...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 3

Context: ...nv_freq"   def rename_state_dict(state_dict):     model_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `model_state_dict_base`

Occurrences: 2

Context: ...ort sys      sys.path.insert(0, ada_lib_path)     model_state_dict_base = torch.load(pt_model_path, map_location="cpu", w...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...in state_dict.items():         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...nput_dir /path/to/downloaded/persimmon/weights/ --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to save using `safetensors`.")     args = parser.parse_args()     spm_path = os.path.join(args.input_dir, "ad...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `pt_model_path`

Occurrences: 5

Context: ...heckpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     import sys      s...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...del_state_dict   def convert_persimmon_checkpoint(pytorch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `rename_state_dict`

Occurrences: 2

Context: ..., }  KEYS_TO_REMOVE = "rotary_emb.inv_freq"   def rename_state_dict(state_dict):     model_state_dict = {}     for ke...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...ings": "model.embed_tokens", }  KEYS_TO_REMOVE = "rotary_emb.inv_freq"   def rename_state_dict(state_dict):   ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...ch_dump_folder_path, ada_lib_path, pt_model_path, safe_serialization=False):     import sys      sys.path.insert(0, ad...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...)     model.load_state_dict(state_dict)     model.save_pretrained(pytorch_dump_folder_path, safe_serialization=safe...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...ll in RAM). """   KEYS_TO_MODIFY_MAPPING = {     "self_attention": "self_attn",     "language_model.encoder": "mod...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...KEYS_TO_MODIFY_MAPPING = {     "self_attention": "self_attn",     "language_model.encoder": "model",     "wor...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `spm_path`

Occurrences: 2

Context: ...afetensors`.")     args = parser.parse_args()     spm_path = os.path.join(args.input_dir, "adept_vocab.model...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 6

Context: ...E = "rotary_emb.inv_freq"   def rename_state_dict(state_dict):     model_state_dict = {}     for key, value in...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ... from transformers import LlamaTokenizerFast      tokenizer_class = LlamaTokenizerFast except ImportError as e:    ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...import os import warnings  import flatdict import torch  from transformers import LlamaTokenizer, Persimm...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...port warnings  import flatdict import torch  from transformers import LlamaTokenizer, PersimmonConfig, Persimmon...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `transformers_config`

Occurrences: 3

Context: ...  state_dict = rename_state_dict(state_dict)      transformers_config = PersimmonConfig()     model = PersimmonForCausa...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...der the License. import argparse import os import warnings  import flatdict import torch  from transformers ...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...e = torch.load(pt_model_path, map_location="cpu", weights_only=True)     state_dict = flatdict.FlatDict(model_st...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...r_head": "lm_head",     "language_model.embedding.word_embeddings": "model.embed_tokens", }  KEYS_TO_REMOVE = "rota...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

### `word_embeddings_for_head`

Occurrences: 1

Context: ...ttn",     "language_model.encoder": "model",     "word_embeddings_for_head": "lm_head",     "language_model.embedding.word_e...

[View in documentation](convert_persimmon_weights_to_hf.py_docs.md)

