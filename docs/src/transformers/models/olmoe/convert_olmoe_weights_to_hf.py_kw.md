# Keywords: convert_olmoe_weights_to_hf.py

**File**: `src/transformers/models/olmoe/convert_olmoe_weights_to_hf.py`
**Keywords extracted**: 123

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...(output_path)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...a: ``` from transformers import OlmoeForCausalLM, AutoTokenizer import torch model = OlmoeForCausalLM.from_pretra...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `GPTNeoXTokenizerFast`

Occurrences: 3

Context: ...models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast   def compute_intermediate_size(n, ffn_dim_multip...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `OLMo`

Occurrences: 8

Context: ...OLMoE checkpoint using https://github.com/allenai/OLMo/blob/7d63fe09d23cf23714da5aa633a44a90180195da/scr...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `OlmoeConfig`

Occurrences: 3

Context: ...nizers import Tokenizer  from transformers import OlmoeConfig, OlmoeForCausalLM from transformers.models.gpt_ne...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `OlmoeForCausalLM`

Occurrences: 5

Context: ...e 3. Load model via: ``` from transformers import OlmoeForCausalLM, AutoTokenizer import torch model = OlmoeForCausa...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 4

Context: ... json import os import shutil from pathlib import Path  import torch import yaml from tokenizers import ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `Tokenizer`

Occurrences: 2

Context: ...  import torch import yaml from tokenizers import Tokenizer  from transformers import OlmoeConfig, OlmoeForCa...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `_write_tokenizer`

Occurrences: 2

Context: ...ect()      if tokenizer_path is not None:         _write_tokenizer(model_path, config, tokenizer_path, fix_eos_token...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         required=True,   ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `anywhere`

Occurrences: 1

Context: ...at allows users to send and receive payments from anywhere in the world. Bitcoin is also known as a cryptocu...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...el(torch.tensor([[0, 1]]).cuda()) ``` """  import argparse import gc import json import os import shutil fro...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `att_proj`

Occurrences: 1

Context: ...            loaded[f"transformer.blocks.{layer_i}.att_proj.weight"], fused_dims, dim=0         )         sta...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `attn_norm`

Occurrences: 1

Context: ...rm.weight": loaded[f"transformer.blocks.{layer_i}.attn_norm.weight"],             f"model.layers.{layer_i}.po...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `attn_out`

Occurrences: 1

Context: ...oj.weight": loaded[f"transformer.blocks.{layer_i}.attn_out.weight"],             f"model.layers.{layer_i}.se...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `base_tokenizer`

Occurrences: 5

Context: ...XTokenizerFast.__name__} to {output_path}.")      base_tokenizer = Tokenizer.from_file(str(input_tokenizer_path)) ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...al_tokens=False),         unk_token=None,         bos_token=None,     )      tokenizer.save_pretrained(output...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ad_token_id=olmoe_config["pad_token_id"],         bos_token_id=None,         eos_token_id=olmoe_config["eos_toke...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `clip_qkv`

Occurrences: 2

Context: ..."weight_tying"],         rope_theta=base,         clip_qkv=olmoe_config.get("clip_qkv"),     )     config.sa...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `compute_intermediate_size`

Occurrences: 1

Context: ...n_gpt_neox_fast import GPTNeoXTokenizerFast   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     re...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `config_path`

Occurrences: 2

Context: ...  os.makedirs(tmp_model_path, exist_ok=True)      config_path = Path(input_base_path) / "config.yaml"     olmoe...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `convert_olmoe_weights_to_hf`

Occurrences: 1

Context: ...niklas/transformers/src/transformers/models/olmoe/convert_olmoe_weights_to_hf.py --input_dir /data/niklas/llm/checkpoints/olmoe...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...= olmoe_config["n_heads"]     dim = olmoe_config["d_model"]     dims_per_head = dim // n_heads     base = 1...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `dim_per_expert`

Occurrences: 8

Context: ...yer_i}.ffn.router.layer.weight"].shape[0]         dim_per_expert = loaded[f"transformer.blocks.{layer_i}.ffn.exper...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `dims_per_head`

Occurrences: 5

Context: ...["n_heads"]     dim = olmoe_config["d_model"]     dims_per_head = dim // n_heads     base = 10000.0     inv_freq ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...t[f"model.layers.{layer_i}.mlp.experts.{expert_i}.down_proj.weight"] = loaded[                 f"transformer....

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...    # Unsharded     state_dict = {         "model.embed_tokens.weight": loaded["transformer.wte.weight"],       ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...ence_length"]      vocab_size = olmoe_config.get("embedding_size", olmoe_config["vocab_size"])      if olmoe_confi...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...         tokenizer_object=base_tokenizer,         eos_token=base_tokenizer.decode([eos_token_id], skip_specia...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 11

Context: ...]      if fix_eos_token_id:         olmoe_config["eos_token_id"] = 50279      n_layers = olmoe_config["n_layers"...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...x_eos_token_id=True):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_pat...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `expert_i`

Occurrences: 10

Context: ...erts.mlp.w1"].shape[0] // num_experts         for expert_i in range(num_experts):             state_dict[f"m...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `ff_norm`

Occurrences: 1

Context: ...d[                 f"transformer.blocks.{layer_i}.ff_norm.weight"             ],         }          num_exp...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `ff_out`

Occurrences: 1

Context: ..."],         "lm_head.weight": loaded["transformer.ff_out.weight"],         "model.norm.weight": loaded["tr...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `ffn_dim_multiplier`

Occurrences: 2

Context: ...XTokenizerFast   def compute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((i...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `fix_eos_token_id`

Occurrences: 8

Context: ...th, tokenizer_path=None, safe_serialization=True, fix_eos_token_id=True):     os.makedirs(model_path, exist_ok=True)...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `from_checkpoint`

Occurrences: 1

Context: ... olmo.model import OLMo import torch model = OLMo.from_checkpoint("/data/niklas/llm/checkpoints/olmoe-step1200000-u...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `from_file`

Occurrences: 1

Context: ... {output_path}.")      base_tokenizer = Tokenizer.from_file(str(input_tokenizer_path))      eos_token_id = co...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...toTokenizer import torch model = OlmoeForCausalLM.from_pretrained("../transformers/olmoe", dtype=torch.bfloat16).cu...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `fused_dims`

Occurrences: 2

Context: ...odel-{layer_i + 1}-of-{n_layers + 1}.bin"         fused_dims = [dim, dims_per_head * num_key_value_heads, dims...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...t[f"model.layers.{layer_i}.mlp.experts.{expert_i}.gate_proj.weight"] = loaded[                 f"transformer....

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `get_vocab_size`

Occurrences: 1

Context: ...nfig.eos_token_id is not None else base_tokenizer.get_vocab_size() - 1     pad_token_id = config.pad_token_id if c...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...Config, OlmoeForCausalLM from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenize...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...moeConfig(         vocab_size=vocab_size,         hidden_size=dim,         intermediate_size=dim_per_expert,   ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `index_dict`

Occurrences: 5

Context: ...cpu", weights_only=True)      param_count = 0     index_dict = {"weight_map": {}}     for layer_i in range(n_l...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 5

Context: ... json.dump(text, f)   def write_model(model_path, input_base_path, tokenizer_path=None, safe_serialization=True, fi...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 3

Context: ...ers/models/olmoe/convert_olmoe_weights_to_hf.py --input_dir /data/niklas/llm/checkpoints/olmoe-8x1b-newhp-new...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...er.weight"],             f"model.layers.{layer_i}.input_layernorm.weight": loaded[f"transformer.blocks.{layer_i}.at...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `input_tokenizer_path`

Occurrences: 2

Context: ...izer(     output_path: Path, config: OlmoeConfig, input_tokenizer_path: Path, fix_eos_token_id: bool = True ) -> None:  ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...size=vocab_size,         hidden_size=dim,         intermediate_size=dim_per_expert,         num_hidden_layers=n_layer...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ..._per_head = dim // n_heads     base = 10000.0     inv_freq = 1.0 / (base ** (torch.arange(0, dims_per_head, ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `json`

Occurrences: 6

Context: ...checkpoints/olmoe-step1200000-unsharded/tokenizer.json --output_dir olmoe 3. Load model via: ``` from tr...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.k_norm.weight": loaded[f"transformer.blocks.{layer_i}.k_...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.k_proj.weight": k_proj_weight,             f"model.layer...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `k_proj_weight`

Occurrences: 2

Context: ...ead * num_key_value_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(             loaded[...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `layer_i`

Occurrences: 27

Context: ...t = 0     index_dict = {"weight_map": {}}     for layer_i in range(n_layers):         filename = f"pytorch_...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...ight": loaded["transformer.wte.weight"],         "lm_head.weight": loaded["transformer.ff_out.weight"],    ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...         "model.norm.weight": loaded["transformer.ln_f.weight"],     }      for k, v in state_dict.items...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...h.load(os.path.join(input_base_path, "model.pt"), map_location="cpu", weights_only=True)      param_count = 0   ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...in inputs.items()} out = model.generate(**inputs, max_length=64) print(tokenizer.decode(out[0])) # > # Bitcoin...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ..., dims_per_head, 2).float() / dims_per_head))     max_position_embeddings = olmoe_config["max_sequence_length"]      vocab_...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...ead))     max_position_embeddings = olmoe_config["max_sequence_length"]      vocab_size = olmoe_config.get("embedding_s...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 6

Context: ...s f:         json.dump(text, f)   def write_model(model_path, input_base_path, tokenizer_path=None, safe_seria...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `multi_query_attention`

Occurrences: 1

Context: ...v_heads"]  # for GQA / MQA     elif olmoe_config["multi_query_attention"]:  # compatibility with other checkpoints       ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `multiple_of`

Occurrences: 4

Context: ...ompute_intermediate_size(n, ffn_dim_multiplier=1, multiple_of=256):     return multiple_of * ((int(ffn_dim_mult...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `n_heads`

Occurrences: 5

Context: ...0279      n_layers = olmoe_config["n_layers"]     n_heads = olmoe_config["n_heads"]     dim = olmoe_config[...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `n_kv_heads`

Occurrences: 2

Context: ...e_config["vocab_size"])      if olmoe_config.get("n_kv_heads", None) is not None:         num_key_value_heads ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `n_layers`

Occurrences: 7

Context: ...        olmoe_config["eos_token_id"] = 50279      n_layers = olmoe_config["n_layers"]     n_heads = olmoe_co...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `no_fix_eos_token_id`

Occurrences: 1

Context: ...nizer",     )     parser.add_argument(         "--no_fix_eos_token_id",         action="store_false",         dest="fix...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...pert,         num_hidden_layers=n_layers,         num_attention_heads=n_heads,         num_key_value_heads=num_key_valu...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ...ff_norm.weight"             ],         }          num_experts = loaded[f"transformer.blocks.{layer_i}.ffn.route...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        intermediate_size=dim_per_expert,         num_hidden_layers=n_layers,         num_attention_heads=n_heads,   ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...nfig.get("n_kv_heads", None) is not None:         num_key_value_heads = olmoe_config["n_kv_heads"]  # for GQA / MQA    ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.o_proj.weight": loaded[f"transformer.blocks.{layer_i}.at...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `olmo.model`

Occurrences: 1

Context: ...ll in RAM).  Compare with OLMo codebase: ``` from olmo.model import OLMo import torch model = OLMo.from_checkp...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `olmoe_config`

Occurrences: 15

Context: ..._path = Path(input_base_path) / "config.yaml"     olmoe_config = yaml.safe_load(config_path.read_text())["model"...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...ints/olmoe-step1200000-unsharded/tokenizer.json --output_dir olmoe 3. Load model via: ``` from transformers im...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...mtree(tmp_model_path)   def _write_tokenizer(     output_path: Path, config: OlmoeConfig, input_tokenizer_path:...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...os_token_id], skip_special_tokens=False),         pad_token=base_tokenizer.decode([pad_token_id], skip_specia...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...ition_embeddings=max_position_embeddings,         pad_token_id=olmoe_config["pad_token_id"],         bos_token_i...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `param_count`

Occurrences: 4

Context: ...pt"), map_location="cpu", weights_only=True)      param_count = 0     index_dict = {"weight_map": {}}     for l...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ave using `safetensors`."     )     args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport gc import json import os import shutil from pathlib import Path  import torch import yaml from tokeni...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...rm.weight"],             f"model.layers.{layer_i}.post_attention_layernorm.weight": loaded[                 f"transformer.bl...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ... layer_i in range(n_layers):         filename = f"pytorch_model-{layer_i + 1}-of-{n_layers + 1}.bin"         fuse...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...],             f"model.layers.{layer_i}.self_attn.q_norm.weight": loaded[f"transformer.blocks.{layer_i}.q_...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ... {             f"model.layers.{layer_i}.self_attn.q_proj.weight": q_proj_weight,             f"model.layer...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `q_proj_weight`

Occurrences: 2

Context: ...ads, dims_per_head * num_key_value_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(     ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `read_json`

Occurrences: 1

Context: ... n / 3)) + multiple_of - 1) // multiple_of)   def read_json(path):     with open(path, "r") as f:         ret...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...ml"     olmoe_config = yaml.safe_load(config_path.read_text())["model"]      if fix_eos_token_id:         olm...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...sformers/olmoe") inputs = tokenizer("Bitcoin is", return_tensors="pt") inputs = {k: v.cuda() for k, v in inputs.it...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ..._embeddings=olmoe_config["weight_tying"],         rope_theta=base,         clip_qkv=olmoe_config.get("clip_qkv...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...    state_dict[f"model.layers.{layer_i}.self_attn.rotary_emb.inv_freq"] = inv_freq          for k, v in state_...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...ase_path) / "config.yaml"     olmoe_config = yaml.safe_load(config_path.read_text())["model"]      if fix_eos...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...model_path, input_base_path, tokenizer_path=None, safe_serialization=True, fix_eos_token_id=True):     os.makedirs(mod...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...kv=olmoe_config.get("clip_qkv"),     )     config.save_pretrained(tmp_model_path)      # Make space so we can load ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 7

Context: ...ate_dict = {             f"model.layers.{layer_i}.self_attn.q_proj.weight": q_proj_weight,             f"mode...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...t argparse import gc import json import os import shutil from pathlib import Path  import torch import yam...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...  eos_token=base_tokenizer.decode([eos_token_id], skip_special_tokens=False),         pad_token=base_tokenizer.decode([...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 11

Context: ...roj.weight"], fused_dims, dim=0         )         state_dict = {             f"model.layers.{layer_i}.self_att...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...         "--no_fix_eos_token_id",         action="store_false",         dest="fix_eos_token_id",         help="...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...os_token_id=olmoe_config["eos_token_id"],         tie_word_embeddings=olmoe_config["weight_tying"],         rope_theta=...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tmp_model_path`

Occurrences: 8

Context: ...):     os.makedirs(model_path, exist_ok=True)     tmp_model_path = os.path.join(model_path, "tmp")     os.makedirs...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tokenization_gpt_neox_fast`

Occurrences: 1

Context: ...lmoeForCausalLM from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast   def compute_interme...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tokenizer_json_path`

Occurrences: 3

Context: ...wds-final-annealFrom1200000_step23842-unsharded --tokenizer_json_path /data/niklas/llm/checkpoints/olmoe-step1200000-un...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ...79      tokenizer = GPTNeoXTokenizerFast(         tokenizer_object=base_tokenizer,         eos_token=base_tokenizer....

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 4

Context: ...f)   def write_model(model_path, input_base_path, tokenizer_path=None, safe_serialization=True, fix_eos_token_id=T...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ...athlib import Path  import torch import yaml from tokenizers import Tokenizer  from transformers import OlmoeC...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 13

Context: ...ers import OlmoeForCausalLM, AutoTokenizer import torch model = OlmoeForCausalLM.from_pretrained("../tran...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 1

Context: ...   # Write configs     index_dict["metadata"] = {"total_size": param_count * 2}     write_json(index_dict, os....

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...00_step23842-unsharded --model-only 2. Convert to transformers rm -rf olmoe; mkdir olmoe; python /data/niklas/tr...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `transformers.models.gpt_neox.tokenization_gpt_neox_fast`

Occurrences: 1

Context: ...formers import OlmoeConfig, OlmoeForCausalLM from transformers.models.gpt_neox.tokenization_gpt_neox_fast import GPTNeoXTokenizerFast   def compute_interme...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...ad_token_id], skip_special_tokens=False),         unk_token=None,         bos_token=None,     )      tokenize...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...t[f"model.layers.{layer_i}.mlp.experts.{expert_i}.up_proj.weight"] = loaded[                 f"transformer....

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...t,             f"model.layers.{layer_i}.self_attn.v_proj.weight": v_proj_weight,             f"model.layer...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `v_proj_weight`

Occurrences: 2

Context: ...alue_heads]         q_proj_weight, k_proj_weight, v_proj_weight = torch.split(             loaded[f"transformer.b...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ddings = olmoe_config["max_sequence_length"]      vocab_size = olmoe_config.get("embedding_size", olmoe_config...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 3

Context: ...nly=True)      param_count = 0     index_dict = {"weight_map": {}}     for layer_i in range(n_layers):        ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `weight_tying`

Occurrences: 1

Context: ...n_id"],         tie_word_embeddings=olmoe_config["weight_tying"],         rope_theta=base,         clip_qkv=olmo...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...input_base_path, "model.pt"), map_location="cpu", weights_only=True)      param_count = 0     index_dict = {"wei...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `write_json`

Occurrences: 2

Context: ...ath, "r") as f:         return json.load(f)   def write_json(text, path):     with open(path, "w") as f:      ...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...path, "w") as f:         json.dump(text, f)   def write_model(model_path, input_base_path, tokenizer_path=None,...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

### `yaml`

Occurrences: 4

Context: ...til from pathlib import Path  import torch import yaml from tokenizers import Tokenizer  from transforme...

[View in documentation](convert_olmoe_weights_to_hf.py_docs.md)

