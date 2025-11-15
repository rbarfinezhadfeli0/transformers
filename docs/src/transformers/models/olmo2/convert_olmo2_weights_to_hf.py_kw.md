# Keywords: convert_olmo2_weights_to_hf.py

**File**: `src/transformers/models/olmo2/convert_olmo2_weights_to_hf.py`
**Keywords extracted**: 130

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...(output_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... ```py from transformers import Olmo2ForCausalLM, AutoTokenizer  model = Olmo2ForCausalLM.from_pretrained("/outpu...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `GPT2TokenizerFast`

Occurrences: 3

Context: ...formers.models.gpt2.tokenization_gpt2_fast import GPT2TokenizerFast   """ Sample usage:  ``` python src/transformers/...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 EleutherAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `Olmo2Config`

Occurrences: 3

Context: ...nizers import Tokenizer  from transformers import Olmo2Config, Olmo2ForCausalLM from transformers.models.gpt2.t...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `Olmo2ForCausalLM`

Occurrences: 4

Context: ... Tokenizer  from transformers import Olmo2Config, Olmo2ForCausalLM from transformers.models.gpt2.tokenization_gpt2_f...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 7

Context: ... json import os import shutil from pathlib import Path from typing import Any  import torch import yaml ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...get("attention_layer_norm", False):         raise RuntimeError("OLMo2 checkpoints must have attention layer norm...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `Tokenizer`

Occurrences: 4

Context: ...  import torch import yaml from tokenizers import Tokenizer  from transformers import Olmo2Config, Olmo2ForCa...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...issions and # limitations under the License. from __future__ import annotations  import argparse import gc imp...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `_write_tokenizer`

Occurrences: 2

Context: ...  gc.collect()      if include_tokenizer:         _write_tokenizer(model_path, config, input_base_path, tokenizer_pa...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         required=True,   ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...tations under the License. from __future__ import annotations  import argparse import gc import json import os ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. from __future__ import annotations  import argparse import gc import json import os import shutil fro...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `att_proj`

Occurrences: 1

Context: ...            loaded[f"transformer.blocks.{layer_i}.att_proj.weight"], fused_dims, dim=0         )         up_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `attention_layer_norm`

Occurrences: 1

Context: ...ad_text())["model"]      if not olmo2_config.get("attention_layer_norm", False):         raise RuntimeError("OLMo2 check...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `attn_norm`

Occurrences: 1

Context: ...d[                 f"transformer.blocks.{layer_i}.attn_norm.weight"             ],             f"model.layers...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `attn_out`

Occurrences: 1

Context: ...oj.weight": loaded[f"transformer.blocks.{layer_i}.attn_out.weight"],             f"model.layers.{layer_i}.se...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `base_tokenizer`

Occurrences: 7

Context: ...     if input_tokenizer_path is not None:         base_tokenizer = Tokenizer.from_file(str(input_tokenizer_path)) ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ad_token_id=olmo2_config["pad_token_id"],         bos_token_id=None,         eos_token_id=olmo2_config["eos_toke...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `checkpoint_dir`

Occurrences: 2

Context: ...  output_path: Path,     config: Olmo2Config,     checkpoint_dir: str,     input_tokenizer_path: Path | None, ) ->...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 1

Context: ...l, so we need to load them all in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 4

Context: ...  os.makedirs(tmp_model_path, exist_ok=True)      config_path = Path(input_base_path) / "config.yaml"     olmo2...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...= olmo2_config["n_heads"]     dim = olmo2_config["d_model"]     dims_per_head = dim // n_heads     base = o...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 5

Context: ...["n_heads"]     dim = olmo2_config["d_model"]     dims_per_head = dim // n_heads     base = olmo2_config["rope_th...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ..._weight,             f"model.layers.{layer_i}.mlp.down_proj.weight": loaded[f"transformer.blocks.{layer_i}.ff...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...th weight-tying     state_dict = {         "model.embed_tokens.weight": loaded["transformer.wte.weight"],       ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...ence_length"]      vocab_size = olmo2_config.get("embedding_size", olmo2_config["vocab_size"])      if olmo2_confi...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...         tokenizer_object=base_tokenizer,         eos_token=base_tokenizer.decode([eos_token_id], skip_specia...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...) // 2      if fix_eos_token_id and olmo2_config["eos_token_id"] == 0:         # Fixing a bug in OLMo where eos ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ... tmp_cleanup=True, ):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_pat...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `ff_norm`

Occurrences: 1

Context: ...d[                 f"transformer.blocks.{layer_i}.ff_norm.weight"             ],         }          state_d...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `ff_out`

Occurrences: 3

Context: ...oj.weight": loaded[f"transformer.blocks.{layer_i}.ff_out.weight"],             f"model.layers.{layer_i}.ml...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `ff_proj`

Occurrences: 1

Context: ...            loaded[f"transformer.blocks.{layer_i}.ff_proj.weight"], 2, dim=0         )         state_dict =...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 2

Context: ...l in RAM). """   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `fix_eos_token_id`

Occurrences: 5

Context: ...nizer_path=None,     safe_serialization=True,     fix_eos_token_id=True,     tmp_cleanup=True, ):     os.makedirs(mo...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `from_file`

Occurrences: 2

Context: ...h is not None:         base_tokenizer = Tokenizer.from_file(str(input_tokenizer_path))     else:         conf...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...CausalLM, AutoTokenizer  model = Olmo2ForCausalLM.from_pretrained("/output/path") tokenizer = AutoTokenizer.from_pr...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `fused_dims`

Occurrences: 2

Context: ...uff         # TODO: multi query attention         fused_dims = [dim, dims_per_head * num_key_value_heads, dims...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...eight"],             f"model.layers.{layer_i}.mlp.gate_proj.weight": gate_proj_weight,             f"model.la...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `gate_proj_weight`

Occurrences: 2

Context: ...sed_dims, dim=0         )         up_proj_weight, gate_proj_weight = torch.chunk(             loaded[f"transformer.b...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `get_vocab_size`

Occurrences: 1

Context: ...nfig.eos_token_id is not None else base_tokenizer.get_vocab_size() - 1     pad_token_id = config.pad_token_id if c...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...mo2Config(         vocab_size=vocab_size,         hidden_size=dim,         intermediate_size=intermediate_size,...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `include_tokenizer`

Occurrences: 5

Context: ...e_model(     model_path,     input_base_path,     include_tokenizer=True,     tokenizer_path=None,     safe_serializa...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 5

Context: ...cpu", weights_only=True)      param_count = 0     index_dict: dict[str, Any] = {"weight_map": {}}     for laye...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 6

Context: ...p(text, f)   def write_model(     model_path,     input_base_path,     include_tokenizer=True,     tokenizer_path=N...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...dels/olmo2/convert_olmo2_weights_to_hf.py \     --input_dir /path/to/downloaded/olmo2/weights --model_size 7B...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 3

Context: ...config: Olmo2Config,     checkpoint_dir: str,     input_tokenizer_path: Path | None, ) -> None:     print(f"Saving a {GP...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...get("mlp_hidden_size", None) is not None:         intermediate_size = olmo2_config["mlp_hidden_size"] // 2     else: ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...n_heads     base = olmo2_config["rope_theta"]     inv_freq = 1.0 / (base ** (torch.arange(0, dims_per_head, ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `is_file`

Occurrences: 1

Context: ....         if Path(tokenizer_config["identifier"]).is_file():             base_tokenizer = Tokenizer.from_fi...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `json`

Occurrences: 5

Context: ...ort annotations  import argparse import gc import json import os import shutil from pathlib import Path ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.k_norm.weight": loaded[f"transformer.blocks.{layer_i}.k_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.k_proj.weight": k_proj_weight,             f"model.layer...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `k_proj_weight`

Occurrences: 2

Context: ...ead * num_key_value_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(             loaded[...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 22

Context: ...dict: dict[str, Any] = {"weight_map": {}}     for layer_i in range(n_layers):         filename = f"pytorch_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...eight_tying"],         rms_norm_eps=olmo2_config["layer_norm_eps"],         rope_theta=base,     )     config.save...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ght": loaded["transformer.ln_f.weight"],         "lm_head.weight": loaded["transformer.ff_out.weight"]     ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...         "model.norm.weight": loaded["transformer.ln_f.weight"],         "lm_head.weight": loaded["trans...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...h.load(os.path.join(input_base_path, "model.pt"), map_location="cpu", weights_only=True)      param_count = 0   ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ..., dims_per_head, 2).float() / dims_per_head))     max_position_embeddings = olmo2_config["max_sequence_length"]      vocab_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...ead))     max_position_embeddings = olmo2_config["max_sequence_length"]      vocab_size = olmo2_config.get("embedding_s...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `mlp_hidden_size`

Occurrences: 2

Context: ...model.bin.index.json"))      if olmo2_config.get("mlp_hidden_size", None) is not None:         intermediate_size = ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...         intermediate_size = (dim * olmo2_config["mlp_ratio"]) // 2      if fix_eos_token_id and olmo2_config...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...        json.dump(text, f)   def write_model(     model_path,     input_base_path,     include_tokenizer=True,...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `model_size`

Occurrences: 1

Context: ...  --input_dir /path/to/downloaded/olmo2/weights --model_size 7B --output_dir /output/path ```  Thereafter, mod...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `multi_query_attention`

Occurrences: 1

Context: ...v_heads"]  # for GQA / MQA     elif olmo2_config["multi_query_attention"]:  # compatibility with other checkpoints       ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 4

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...ue")      n_layers = olmo2_config["n_layers"]     n_heads = olmo2_config["n_heads"]     dim = olmo2_config[...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...2_config["vocab_size"])      if olmo2_config.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 7

Context: ...o2 checkpoints must set norm_after to True")      n_layers = olmo2_config["n_layers"]     n_heads = olmo2_co...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `no_fix_eos_token_id`

Occurrences: 1

Context: ...nizer",     )     parser.add_argument(         "--no_fix_eos_token_id",         action="store_false",         dest="fix...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `no_safe_serialization`

Occurrences: 1

Context: ...sion.",     )     parser.add_argument(         "--no_safe_serialization",         action="store_false",         dest="saf...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `no_tmp_cleanup`

Occurrences: 1

Context: ...care.",     )     parser.add_argument(         "--no_tmp_cleanup",         action="store_false",         dest="tmp...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `no_tokenizer`

Occurrences: 1

Context: ...l.pt.",     )     parser.add_argument(         "--no_tokenizer",         action="store_false",         dest="inc...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `norm_after`

Occurrences: 2

Context: ...tention layer norm")     if not olmo2_config.get("norm_after", False):         raise RuntimeError("OLMo2 check...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...size,         num_hidden_layers=n_layers,         num_attention_heads=n_heads,         num_key_value_heads=num_key_valu...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     intermediate_size=intermediate_size,         num_hidden_layers=n_layers,         num_attention_heads=n_heads,   ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...nfig.get("n_kv_heads", None) is not None:         num_key_value_heads = olmo2_config["n_kv_heads"]  # for GQA / MQA    ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.o_proj.weight": loaded[f"transformer.blocks.{layer_i}.at...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...ath/to/downloaded/olmo2/weights --model_size 7B --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...mtree(tmp_model_path)   def _write_tokenizer(     output_path: Path,     config: Olmo2Config,     checkpoint_di...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...os_token_id], skip_special_tokens=False),         pad_token=base_tokenizer.decode([pad_token_id], skip_specia...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...ition_embeddings=max_position_embeddings,         pad_token_id=olmo2_config["pad_token_id"],         bos_token_i...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `param_count`

Occurrences: 4

Context: ...pt"), map_location="cpu", weights_only=True)      param_count = 0     index_dict: dict[str, Any] = {"weight_map...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ve using `safetensors`.",     )     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport gc import json import os import shutil from pathlib import Path from typing import Any  import torch ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...proj_weight,             f"model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                 f"transformer.bl...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...          ],             f"model.layers.{layer_i}.post_feedforward_layernorm.weight": loaded[                 f"transformer.bl...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ... layer_i in range(n_layers):         filename = f"pytorch_model-{layer_i + 1}-of-{n_layers + 1}.bin"         # Un...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.q_norm.weight": loaded[f"transformer.blocks.{layer_i}.q_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... {             f"model.layers.{layer_i}.self_attn.q_proj.weight": q_proj_weight,             f"model.layer...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `q_proj_weight`

Occurrences: 2

Context: ...ads, dims_per_head * num_key_value_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(     ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 1

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `read_text`

Occurrences: 2

Context: ...ml"     olmo2_config = yaml.safe_load(config_path.read_text())["model"]      if not olmo2_config.get("attenti...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ..._embeddings=olmo2_config["weight_tying"],         rms_norm_eps=olmo2_config["layer_norm_eps"],         rope_thet...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...er_head = dim // n_heads     base = olmo2_config["rope_theta"]     inv_freq = 1.0 / (base ** (torch.arange(0, ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.rotary_emb.inv_freq"] = inv_freq          for k, v in state_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 2

Context: ...ase_path) / "config.yaml"     olmo2_config = yaml.safe_load(config_path.read_text())["model"]      if not olm...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...lude_tokenizer=True,     tokenizer_path=None,     safe_serialization=True,     fix_eos_token_id=True,     tmp_cleanup=...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ..._eps"],         rope_theta=base,     )     config.save_pretrained(tmp_model_path)      # Make space so we can load ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...ate_dict = {             f"model.layers.{layer_i}.self_attn.q_proj.weight": q_proj_weight,             f"mode...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...t argparse import gc import json import os import shutil from pathlib import Path from typing import Any  ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...  eos_token=base_tokenizer.decode([eos_token_id], skip_special_tokens=False),         pad_token=base_tokenizer.decode([...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...r_i}.ff_proj.weight"], 2, dim=0         )         state_dict = {             f"model.layers.{layer_i}.self_att...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `store_false`

Occurrences: 4

Context: ...gument(         "--no_tokenizer",         action="store_false",         dest="include_tokenizer",         help=...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...os_token_id=olmo2_config["eos_token_id"],         tie_word_embeddings=olmo2_config["weight_tying"],         rms_norm_ep...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tmp_cleanup`

Occurrences: 5

Context: ...erialization=True,     fix_eos_token_id=True,     tmp_cleanup=True, ):     os.makedirs(model_path, exist_ok=Tru...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 9

Context: ...):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_path, "tmp")     os.makedirs...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 4

Context: ...th = Path(checkpoint_dir) / "config.yaml"         tokenizer_config = yaml.safe_load(config_path.read_text())["tokeni...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tokenizer_json_path`

Occurrences: 2

Context: ...izer.",     )     parser.add_argument(         "--tokenizer_json_path",         type=Path,         default=None,       ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...en_id      tokenizer = GPT2TokenizerFast(         tokenizer_object=base_tokenizer,         eos_token=base_tokenizer....

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ... input_base_path,     include_tokenizer=True,     tokenizer_path=None,     safe_serialization=True,     fix_eos_to...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ... typing import Any  import torch import yaml from tokenizers import Tokenizer  from transformers import Olmo2C...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...athlib import Path from typing import Any  import torch import yaml from tokenizers import Tokenizer  fro...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ...   # Write configs     index_dict["metadata"] = {"total_size": param_count * 2}     write_json(index_dict, os....

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...mport yaml from tokenizers import Tokenizer  from transformers import Olmo2Config, Olmo2ForCausalLM from transfo...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2_fast`

Occurrences: 1

Context: ...formers import Olmo2Config, Olmo2ForCausalLM from transformers.models.gpt2.tokenization_gpt2_fast import GPT2TokenizerFast   """ Sample usage:  ```...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt os import shutil from pathlib import Path from typing import Any  import torch import yaml from tokeniz...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...eight"],             f"model.layers.{layer_i}.mlp.up_proj.weight": up_proj_weight,             f"model.laye...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `up_proj_weight`

Occurrences: 2

Context: ...roj.weight"], fused_dims, dim=0         )         up_proj_weight, gate_proj_weight = torch.chunk(             load...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.v_proj.weight": v_proj_weight,             f"model.layer...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `v_proj_weight`

Occurrences: 2

Context: ...alue_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(             loaded[f"transformer.b...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ddings = olmo2_config["max_sequence_length"]      vocab_size = olmo2_config.get("embedding_size", olmo2_config...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 3

Context: ...aram_count = 0     index_dict: dict[str, Any] = {"weight_map": {}}     for layer_i in range(n_layers):        ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `weight_tying`

Occurrences: 1

Context: ...n_id"],         tie_word_embeddings=olmo2_config["weight_tying"],         rms_norm_eps=olmo2_config["layer_norm_...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...input_base_path, "model.pt"), map_location="cpu", weights_only=True)      param_count = 0     index_dict: dict[s...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...path, "w") as f:         json.dump(text, f)   def write_model(     model_path,     input_base_path,     include...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

### `yaml`

Occurrences: 6

Context: ... Path from typing import Any  import torch import yaml from tokenizers import Tokenizer  from transforme...

[View in documentation](convert_olmo2_weights_to_hf.py_docs.md)

