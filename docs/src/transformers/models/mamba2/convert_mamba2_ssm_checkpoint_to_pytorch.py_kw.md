# Keywords: convert_mamba2_ssm_checkpoint_to_pytorch.py

**File**: `src/transformers/models/mamba2/convert_mamba2_ssm_checkpoint_to_pytorch.py`
**Keywords extracted**: 67

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `GPTNeoXTokenizerFast`

Occurrences: 2

Context: ...torch import save_model  from transformers import GPTNeoXTokenizerFast, LlamaTokenizerFast, Mamba2Config, Mamba2ForCausa...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...tf-8 # Copyright 2024 state-spaces/mamba2 org and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...l  from transformers import GPTNeoXTokenizerFast, LlamaTokenizerFast, Mamba2Config, Mamba2ForCausalLM   def load_state...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...rt partial from os import path from typing import Optional  import torch from safetensors import safe_open f...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         "--mamba2_checkpoint_direc...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... `mamba2_ssm` package to be installed."""  import argparse import json from functools import partial from os...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...ings = config_ssm["tie_embeddings"]     hf_config.bos_token_id = config_dict["bos_token_id"]     hf_config.pad_t...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `ckpt_name`

Occurrences: 6

Context: ...ict_from_safetensors(mamba2_checkpoint_path: str, ckpt_name: str) -> dict[str, torch.Tensor]:     # Load weig...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `config`

Occurrences: 6

Context: ...> dict[str, torch.Tensor]:     # Load weights and config from paths     original_state_dict = {}     with ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_dict`

Occurrences: 7

Context: ...h to a different dict depending on model type     config_dict = mamba2_model_dict      # Set important values f...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...token_id": 1,         "eos_token_id": 2,         "config_name": "params.json",         "load_state_dict": parti...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...pe]      # Load and save config based on name     config_path = path.join(mamba2_checkpoint_path, mamba2_model_...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `config_ssm`

Occurrences: 8

Context: ..._only=True)   def convert_ssm_config_to_hf_config(config_ssm: dict, mamba2_model_dict: dict) -> Mamba2Config: ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `convert_mamba2_checkpoint_file_to_huggingface_model_file`

Occurrences: 2

Context: ..._and_save_tokenizer, "mamba_ssm"),     }, }   def convert_mamba2_checkpoint_file_to_huggingface_model_file(     mamba2_checkpoint_path: str,     mamba2_mode...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `convert_ssm_config_to_hf_config`

Occurrences: 2

Context: ...me), map_location="cpu", weights_only=True)   def convert_ssm_config_to_hf_config(config_ssm: dict, mamba2_model_dict: dict) -> Mam...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...    },     "mamba_ssm": {         "hidden_size": "d_model",         "num_hidden_layers": "n_layer",        ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `either`

Occurrences: 2

Context: ..., # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. # See the License for the spe...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...en_id = config_dict["pad_token_id"]     hf_config.eos_token_id = config_dict["eos_token_id"]      # Padded vocab...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `fp32`

Occurrences: 3

Context: ...p_path     dtype = torch.float32 if precision == "fp32" else (torch.bfloat16 if precision == "bf16" else...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ba_ssm":         tokenizer = GPTNeoXTokenizerFast.from_pretrained("state-spaces/mamba-130m-hf", padding_side="left"...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...kenizer_class(tokenizer_model_path, legacy=False, from_slow=True)     elif mamba2_model_type == "mamba_ssm": ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `functools`

Occurrences: 1

Context: ...e installed."""  import argparse import json from functools import partial from os import path from typing im...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `get_tensor`

Occurrences: 1

Context: ...odel.")             original_state_dict[newk] = f.get_tensor(k).clone()     return original_state_dict   def l...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `head_dim`

Occurrences: 1

Context: ...nfig.hidden_size * hf_config.expand) // hf_config.head_dim     hf_config.num_hidden_layers = config_ssm[conf...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `hf_config`

Occurrences: 17

Context: ...rom mamba_ssm to a Mamba2Config from here."""     hf_config = Mamba2Config()      # Switch to a different dic...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 3

Context: ...amba2_checkpoint_path=mamba2_checkpoint_path)     hf_model = Mamba2ForCausalLM(hf_config)     hf_model.load_...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...recalculate other resulting entries     hf_config.hidden_size = config_ssm[config_dict["hidden_size"]]     hf_c...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 4

Context: ...ckage to be installed."""  import argparse import json from functools import partial from os import path...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `json_file`

Occurrences: 2

Context: ... with open(config_path, "r", encoding="utf-8") as json_file:         config = json.load(json_file)     hf_con...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `load_and_save_tokenizer`

Occurrences: 6

Context: ...cab_size = vocab_size      return hf_config   def load_and_save_tokenizer(     mamba2_model_type: str,     output_dir: str,...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 4

Context: ...2,         "config_name": "params.json",         "load_state_dict": partial(load_state_dict_from_safetensors, ckpt_...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict_from_safetensors`

Occurrences: 2

Context: ...enizerFast, Mamba2Config, Mamba2ForCausalLM   def load_state_dict_from_safetensors(mamba2_checkpoint_path: str, ckpt_name: str) -> d...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict_from_torch`

Occurrences: 2

Context: ...r(k).clone()     return original_state_dict   def load_state_dict_from_torch(mamba2_checkpoint_path: str, ckpt_name: str) -> d...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `mamba_ssm`

Occurrences: 8

Context: ... Mamba2Config:     """Convert a Mamba2Config from mamba_ssm to a Mamba2Config from here."""     hf_config = M...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...oad(path.join(mamba2_checkpoint_path, ckpt_name), map_location="cpu", weights_only=True)   def convert_ssm_confi...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `n_groups`

Occurrences: 5

Context: ...m[config_dict["num_hidden_layers"]]     hf_config.n_groups = config_ssm.get(config_dict["n_groups"], 1)     ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...n_size": "d_model",         "num_hidden_layers": "n_layer",         "n_groups": "ngroups",         "bos_tok...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...idden_size": "dim",         "num_hidden_layers": "n_layers",         "n_groups": "n_groups",         "bos_to...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...fig_ssm[config_dict["hidden_size"]]     hf_config.num_heads = (hf_config.hidden_size * hf_config.expand) // h...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...onfig.expand) // hf_config.head_dim     hf_config.num_hidden_layers = config_ssm[config_dict["num_hidden_layers"]]   ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `original_state_dict`

Occurrences: 5

Context: ...or]:     # Load weights and config from paths     original_state_dict = {}     with safe_open(path.join(mamba2_checkpoi...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `output_dir`

Occurrences: 9

Context: ...d_save_tokenizer(     mamba2_model_type: str,     output_dir: str,     tokenizer_model_path: Optional[str] = N...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...en_id = config_dict["bos_token_id"]     hf_config.pad_token_id = config_dict["pad_token_id"]     hf_config.eos_t...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `pad_vocab_size_multiple`

Occurrences: 5

Context: ...els     vocab_size = config_ssm["vocab_size"]     pad_vocab_size_multiple = config_ssm["pad_vocab_size_multiple"]     if (v...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...ast.from_pretrained("state-spaces/mamba-130m-hf", padding_side="left")      # Save tokenizer     if tokenizer is...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...estral` tokenizer file.",     )     args = parser.parse_args()      convert_mamba2_checkpoint_file_to_huggingf...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `partial`

Occurrences: 5

Context: ...import argparse import json from functools import partial from os import path from typing import Optional  ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `path`

Occurrences: 5

Context: ...json from functools import partial from os import path from typing import Optional  import torch from sa...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `paths`

Occurrences: 1

Context: ...torch.Tensor]:     # Load weights and config from paths     original_state_dict = {}     with safe_open(p...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 1

Context: ...ict(original_state_dict)      # Save new model to pytorch_dump_path     dtype = torch.float32 if precision == "fp32" ...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 2

Context: ...": partial(load_state_dict_from_torch, ckpt_name="pytorch_model.bin"),         "load_and_save_tokenizer": partial...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `safe_open`

Occurrences: 2

Context: ...rt Optional  import torch from safetensors import safe_open from safetensors.torch import save_model  from tr...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `safetensors`

Occurrences: 5

Context: ...th from typing import Optional  import torch from safetensors import safe_open from safetensors.torch import sa...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...port torch from safetensors import safe_open from safetensors.torch import save_model  from transformers import GPTNe...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `save_model`

Occurrences: 2

Context: ...rs import safe_open from safetensors.torch import save_model  from transformers import GPTNeoXTokenizerFast, L...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...r     if tokenizer is not None:         tokenizer.save_pretrained(output_dir)   _MAMBA2_MODELS_DICT = {     "codest...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `tie_embeddings`

Occurrences: 1

Context: ...)     hf_config.tie_word_embeddings = config_ssm["tie_embeddings"]     hf_config.bos_token_id = config_dict["bos_t...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ssm.get(config_dict["n_groups"], 1)     hf_config.tie_word_embeddings = config_ssm["tie_embeddings"]     hf_config.bos_...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 2

Context: ...one and mamba2_model_type == "codestral":         tokenizer_class = LlamaTokenizerFast         tokenizer = tokenize...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `tokenizer_model_path`

Occurrences: 8

Context: ... mamba2_model_type: str,     output_dir: str,     tokenizer_model_path: Optional[str] = None, ) -> None:     tokenizer =...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 8

Context: ...s import path from typing import Optional  import torch from safetensors import safe_open from safetensor...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be in...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `typing`

Occurrences: 1

Context: ...functools import partial from os import path from typing import Optional  import torch from safetensors im...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ut 32 is also very common in different models     vocab_size = config_ssm["vocab_size"]     pad_vocab_size_mul...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ..._checkpoint_path, ckpt_name), map_location="cpu", weights_only=True)   def convert_ssm_config_to_hf_config(confi...

[View in documentation](convert_mamba2_ssm_checkpoint_to_pytorch.py_docs.md)

