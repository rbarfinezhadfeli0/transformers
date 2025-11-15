# Keywords: convert_gpt_oss_weights_to_hf.py

**File**: `src/transformers/models/gpt_oss/convert_gpt_oss_weights_to_hf.py`
**Keywords extracted**: 176

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... f, indent=2)   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...file as safe_load  from transformers import (     GenerationConfig,     GptOssConfig,     GptOssForCausalLM,     Pre...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `GptOss`

Occurrences: 1

Context: ...mxfp4:         print("Loading the checkpoint in a GptOss model for unpacked format")         with torch.de...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `GptOssConfig`

Occurrences: 3

Context: ...m transformers import (     GenerationConfig,     GptOssConfig,     GptOssForCausalLM,     PreTrainedTokenizerFa...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `GptOssConverter`

Occurrences: 2

Context: ...for n in cs]     return dict(zip(bs, cs))   class GptOssConverter(TikTokenConverter):     def extract_vocab_merges_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...rt os from pathlib import Path from typing import Optional  import regex as re import tiktoken import torch ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `Path`

Occurrences: 2

Context: ...port gc import json import os from pathlib import Path from typing import Optional  import regex as re i...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...fig,     GptOssConfig,     GptOssForCausalLM,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer impor...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `TikTokenConverter`

Occurrences: 3

Context: ...) from transformers.convert_slow_tokenizer import TikTokenConverter   # fmt: off # If a weight needs to be split in t...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `Union`

Occurrences: 1

Context: ...dle array of types like ["object", "object"] from Union[dict, list] #}         {%- if param_spec.type | l...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... in merges]         return vocab, merges      def __init__(         self,         vocab_file,         model_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--input_dir",         default="/fsx/moh...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...l_call.name %}         {%- elif loop.last and not add_generation_prompt %}             {#- Only render the CoT if the fin...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 2

Context: ... = tiktoken.get_encoding(vocab_file)         self.additional_special_tokens = {}         # Complete list of Harmony special t...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `all_keys`

Occurrences: 3

Context: ...ase_path, file)))      print("Converting ..")     all_keys = final_.keys()     new_keys = convert_old_keys_t...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import gc import json import os from pathlib impo...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length=model_max_length,...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `available_builtin_tools`

Occurrences: 5

Context: ...s %}         {{- "# Tools\n\n" }}         {%- set available_builtin_tools = namespace(browser=false, python=false) %}      ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `beta_fast`

Occurrences: 1

Context: ...op("rope_parameters_factor", 32.0)),             "beta_fast": float(original_config.pop("rope_ntk_beta", 32.0...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `beta_slow`

Occurrences: 1

Context: ..._config.pop("rope_ntk_beta", 32.0)),             "beta_slow": float(original_config.pop("rope_ntk_alpha", 1.0...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...          tokenizer_object=tokenizer,             bos_token="<|startoftext|>",             eos_token="<|retur...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...generation_config = GenerationConfig(             bos_token_id=199998,  # <|startoftext|>             do_sample=...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `bpe_ranks`

Occurrences: 7

Context: ...        self.pattern = tokenizer._pat_str         bpe_ranks = tokenizer._mergeable_ranks         byte_encoder...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `browser_tool`

Occurrences: 2

Context: ... {%- endmacro -%}  {%- macro render_builtin_tools(browser_tool, python_tool) -%}     {%- if browser_tool %}     ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `build_system_message`

Occurrences: 2

Context: ...==================================== #} {%- macro build_system_message() -%}     {%- if model_identity is not defined %}...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `builtin_tools`

Occurrences: 3

Context: ...emplate also accepts the   following kwargs:   - "builtin_tools": A list, can contain "browser" and/or "python". ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...   bpe_ranks = tokenizer._mergeable_ranks         byte_encoder = bytes_to_unicode()          def token_bytes_to_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `bytes_to_unicode`

Occurrences: 3

Context: ...d from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 11

Context: ...ocab_file,         model_max_length: int,         chat_template: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `chat_template_path`

Occurrences: 2

Context: ...         print("Saving chat template...")         chat_template_path = os.path.join(save_dir, "chat_template.json")   ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `content_type`

Occurrences: 2

Context: ...annel|>commentary " }}             {{- (tool_call.content_type if tool_call.content_type is defined else "json")...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `convert_moe_packed_tensors`

Occurrences: 2

Context: ...,     -2.0,     -3.0,     -4.0,     -6.0, ]   def convert_moe_packed_tensors(     blocks,     scales,     *,     dtype: torch....

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `convert_old_keys_to_new_keys`

Occurrences: 2

Context: ...       r"layers.\1.mlp.router", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """ ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter   # fmt: off # If a weig...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `create_safetensors_index`

Occurrences: 2

Context: ...rd_id:05d}-of-{num_shards:05d}.safetensors"))     create_safetensors_index(safetensors_index, num_shards, model_path)   def ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `current_parameter`

Occurrences: 1

Context: ...  for key in all_keys:         # Post-process the current_parameter.         new_key = new_keys.get(key, key)        ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `developer_message`

Occurrences: 5

Context: ...r" or messages[0].role == "system" %}     {%- set developer_message = messages[0].content %}     {%- set loop_message...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained(model_path, dtype=torch.bfloat16, device_map="auto")     print("Model reloaded successfully.")...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...s_token_id=199998,  # <|startoftext|>             do_sample=True,             eos_token_id=[200002, 199999], ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...k.(\d+).mlp.mlp2_weight": r"layers.\1.mlp.experts.down_proj",     r"block.(\d+).mlp.mlp2_bias":   r"layers.\1...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `down_proj_bias`

Occurrences: 1

Context: ...k.(\d+).mlp.mlp2_bias":   r"layers.\1.mlp.experts.down_proj_bias",     r"block.(\d+).mlp.norm.scale":        r"lay...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `element_size`

Occurrences: 1

Context: ... size = state_dict[key].numel() * state_dict[key].element_size()         if shard_size_counter + size > max_shar...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ad.weight",     r"embedding":                   r"embed_tokens",     # special key, wqkv needs to be split after...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...         bos_token="<|startoftext|>",             eos_token="<|return|>" if chat_template else "<|endoftext|>...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...):     os.makedirs(model_path, exist_ok=True)     eos_token_id = 199999 if not instruct else 200002     pad_toke...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...,     mxfp4=False, ):     os.makedirs(model_path, exist_ok=True)     eos_token_id = 199999 if not instruct e...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `extract_vocab_merges_from_model`

Occurrences: 1

Context: ...class GptOssConverter(TikTokenConverter):     def extract_vocab_merges_from_model(self, tiktoken_url: str):         tokenizer = tik...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... if it's saved correctly.")     GptOssForCausalLM.from_pretrained(model_path, dtype=torch.bfloat16, device_map="aut...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `future_final_message`

Occurrences: 4

Context: ...sis messages in inference. #}             {%- set future_final_message = namespace(found=false) %}             {%- for f...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `future_message`

Occurrences: 3

Context: ...e = namespace(found=false) %}             {%- for future_message in loop_messages[loop.index:] %}                 ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...k.(\d+).mlp.mlp1_weight": r"layers.\1.mlp.experts.gate_up_proj",     r"block.(\d+).mlp.mlp1_bias":   r"layers.\1...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `gate_up_proj_bias`

Occurrences: 1

Context: ...k.(\d+).mlp.mlp1_bias":   r"layers.\1.mlp.experts.gate_up_proj_bias",     r"block.(\d+).mlp.mlp2_weight": r"layers.\1...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...     print("Saving generation config...")         generation_config = GenerationConfig(             bos_token_id=1999...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `get_encoding`

Occurrences: 2

Context: ... tiktoken_url: str):         tokenizer = tiktoken.get_encoding(tiktoken_url)         self.pattern = tokenizer._p...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `has_object_variants`

Occurrences: 3

Context: ...lex unions and fallback to any #}         {%- set has_object_variants = false -%}         {%- for variant in param_spec...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...("qkv_proj", new_key):             q_len = config.head_dim * config.num_attention_heads             k_len = ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `idx_hi`

Occurrences: 3

Context: ...     idx_lo = (blk & 0x0F).to(torch.long)         idx_hi = (blk >> 4).to(torch.long)          sub = out[r0...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `idx_lo`

Occurrences: 3

Context: ...r0:r1]          # nibble indices -> int64         idx_lo = (blk & 0x0F).to(torch.long)         idx_hi = (b...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `individual`

Occurrences: 1

Context: ...     # Old format: construct rope_parameters from individual keys with defaults matching GptOssConfig         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `inner_type`

Occurrences: 4

Context: ...             {%- else -%}                 {%- set inner_type = render_typescript_type(param_spec['items'], req...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `input_base_path`

Occurrences: 6

Context: ...return out   def write_model(     model_path,     input_base_path,     safe_serialization=True,     instruct=False,...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--input_dir",         default="/fsx/mohamed/oai-hf/tests/120b...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...="<|endoftext|>",             model_input_names=["input_ids", "attention_mask"],             model_max_length...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...r"block.(\d+).attn.norm.scale":       r"layers.\1.input_layernorm.weight",      r"block.(\d+).mlp.mlp1_weight": r"l...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `is_nullable`

Occurrences: 1

Context: ...nder_typescript_type(param_spec, required_params, is_nullable=false) -%}     {%- if param_spec.type == "array" ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `json`

Occurrences: 8

Context: ...er the License.  import argparse import gc import json import os from pathlib import Path from typing im...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `k_key`

Occurrences: 2

Context: ...e.sub(r"qkv_proj", "q_proj", new_key)             k_key = re.sub(r"qkv_proj", "k_proj", new_key)         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `k_len`

Occurrences: 3

Context: ...head_dim * config.num_attention_heads             k_len = config.head_dim * config.num_key_value_heads   ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...new_key)             k_key = re.sub(r"qkv_proj", "k_proj", new_key)             v_key = re.sub(r"qkv_proj"...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `last_tool_call`

Occurrences: 5

Context: ..." }} {%- endif %}  {#- Render messages #} {%- set last_tool_call = namespace(name=none) %} {%- for message in loop...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `line_end`

Occurrences: 1

Context: ...n" }}         {{- "// `【{cursor}†L{line_start}(-L{line_end})?】`, for example: `【6†L9-L11】` or `【8†L3】`.\n" }...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `line_start`

Occurrences: 1

Context: ...lowing format:\n" }}         {{- "// `【{cursor}†L{line_start}(-L{line_end})?】`, for example: `【6†L9-L11】` or `...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...rm.weight",     r"unembedding.weight":          r"lm_head.weight",     r"embedding":                   r"em...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...ktoken import torch from safetensors.torch import load_file as safe_load  from transformers import (     Gene...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...  model = GptOssForCausalLM(config)         model.load_state_dict(state_dict, strict=True, assign=True)         pri...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `loop_messages`

Occurrences: 4

Context: ...oper_message = messages[0].content %}     {%- set loop_messages = messages[1:] %} {%- else %}     {%- set develop...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `math`

Occurrences: 2

Context: ...DO this needs to be documented     """     import math      scales = scales.to(torch.int32) - 127      a...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `max_shard_size`

Occurrences: 2

Context: ...     from safetensors.torch import save_file      max_shard_size = 4800000000  # 4.8 GB     os.makedirs(model_path...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `model_identity`

Occurrences: 4

Context: ...list, can contain "browser" and/or "python".   - "model_identity": A string that optionally describes the model id...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...           pad_token="<|endoftext|>",             model_input_names=["input_ids", "attention_mask"],             mode...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...init__(         self,         vocab_file,         model_max_length: int,         chat_template: Optional[str] = None...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `model_path`

Occurrences: 14

Context: ...ontiguous()     return out   def write_model(     model_path,     input_base_path,     safe_serialization=True...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `modules_to_not_convert`

Occurrences: 1

Context: ...            "quant_method": "mxfp4",             "modules_to_not_convert": [                 "model.layers.*.self_attn",  ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `namespace_name`

Occurrences: 4

Context: ...{%- endmacro -%}  {%- macro render_tool_namespace(namespace_name, tools) -%}     {{- "## " + namespace_name + "\n\...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 26

Context: ...    # Post-process the current_parameter.         new_key = new_keys.get(key, key)         if "lm_head" not...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `new_keys`

Occurrences: 2

Context: ..."Converting ..")     all_keys = final_.keys()     new_keys = convert_old_keys_to_new_keys(all_keys)      sta...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `new_text`

Occurrences: 6

Context: ...    old_text = "\n".join(state_dict_keys)         new_text = old_text         for pattern, replacement in OR...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ey):             q_len = config.head_dim * config.num_attention_heads             k_len = config.head_dim * config.num_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_experts`

Occurrences: 1

Context: ...())      num_local_experts = original_config.pop("num_experts")      # Handle both old and new config formats f...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...eads             k_len = config.head_dim * config.num_key_value_heads             q, k, v = (                 final_[ke...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_lines`

Occurrences: 2

Context: ... `cursor` starting at line number `loc`, showing `num_lines` lines.\n" }}         {{- "// Valid link ids are ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...put_base_path) / "config.json").read_text())      num_local_experts = original_config.pop("num_experts")      # Handl...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `num_shards`

Occurrences: 5

Context: ...tal_sharded_dict[shard_id] = shard_state_dict     num_shards = len(total_sharded_dict) - 1     for shard_id, s...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...ock.(\d+).attn.out":        r"layers.\1.self_attn.o_proj",     r"block.(\d+).attn.sinks":      r"layers.\1...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `old_text`

Occurrences: 3

Context: ... = {}     if state_dict_keys is not None:         old_text = "\n".join(state_dict_keys)         new_text = o...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 8

Context: ...struct else 200002     pad_token_id = 199999      original_config = json.loads((Path(input_base_path) / "config.jso...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 1

Context: ...arn",             "truncate": False,             "original_max_position_embeddings": 4096,         }      config = GptOssConfig(    ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ly rename using     the key mappings.     """     output_dict = {}     if state_dict_keys is not None:         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...lders",     )     parser.add_argument(         "--output_dir",         default="/fsx/mohamed/oai-hf/tests/120b...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...f chat_template else "<|endoftext|>",             pad_token="<|endoftext|>",             model_input_names=["...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...token_id = 199999 if not instruct else 200002     pad_token_id = 199999      original_config = json.loads((Path(...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `param_name`

Occurrences: 3

Context: ...             {{- "(_: {\n" }}             {%- for param_name, param_spec in tool.parameters.properties.items()...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `param_spec`

Occurrences: 44

Context: ...============= #} {%- macro render_typescript_type(param_spec, required_params, is_nullable=false) -%}     {%- ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... full precision model.",     )      args = parser.parse_args()     write_model(         model_path=args.output...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort argparse import gc import json import os from pathlib import Path from typing import Optional  import r...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `piece_l`

Occurrences: 4

Context: ...or index in range(1, len(token)):                 piece_l, piece_r = token[:index], token[index:]          ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `piece_r`

Occurrences: 4

Context: ...in range(1, len(token)):                 piece_l, piece_r = token[:index], token[index:]                 if...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...r"block.(\d+).mlp.norm.scale":        r"layers.\1.post_attention_layernorm.weight",     r"block.(\d+).mlp.gate":        r"la...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `prefix_shape`

Occurrences: 4

Context: ..._VALUES, dtype=dtype, device=blocks.device)      *prefix_shape, G, B = blocks.shape     rows_total = math.prod(p...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `prop_name`

Occurrences: 3

Context: ... -%}             {{- "{\n" }}             {%- for prop_name, prop_spec in param_spec.properties.items() -%}  ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `prop_spec`

Occurrences: 2

Context: ...      {{- "{\n" }}             {%- for prop_name, prop_spec in param_spec.properties.items() -%}             ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `python_tool`

Occurrences: 2

Context: ...-%}  {%- macro render_builtin_tools(browser_tool, python_tool) -%}     {%- if browser_tool %}         {{- "## b...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `q_key`

Occurrences: 2

Context: ...[k_len + q_len :, ...],             )             q_key = re.sub(r"qkv_proj", "q_proj", new_key)         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...   if re.search("qkv_proj", new_key):             q_len = config.head_dim * config.num_attention_heads   ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...       )             q_key = re.sub(r"qkv_proj", "q_proj", new_key)             k_key = re.sub(r"qkv_proj"...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `qkv_proj`

Occurrences: 5

Context: ...ock.(\d+).attn.qkv":        r"layers.\1.self_attn.qkv_proj",     r"block.(\d+).attn.out":        r"layers.\1...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `quant_method`

Occurrences: 1

Context: ...      config.quantization_config = {             "quant_method": "mxfp4",             "modules_to_not_convert": ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...g the checkpoint in mxfp4 format")         config.quantization_config = {             "quant_method": "mxfp4",         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `raise_exception`

Occurrences: 4

Context: ...sage|>" in message.content %}                 {{- raise_exception("You have passed a message containing <|channel|>...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...son.loads((Path(input_base_path) / "config.json").read_text())      num_local_experts = original_config.pop("...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `reasoning_effort`

Occurrences: 4

Context: ...hat optionally describes the model identity.   - "reasoning_effort": A string that describes the reasoning effort, d...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `regex`

Occurrences: 1

Context: ...b import Path from typing import Optional  import regex as re import tiktoken import torch from safetenso...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `render_builtin_tools`

Occurrences: 2

Context: ..." + namespace_name }} {%- endmacro -%}  {%- macro render_builtin_tools(browser_tool, python_tool) -%}     {%- if browser...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `render_tool_namespace`

Occurrences: 2

Context: ... }}     {%- endif -%} {%- endmacro -%}  {%- macro render_tool_namespace(namespace_name, tools) -%}     {{- "## " + namesp...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `render_typescript_type`

Occurrences: 5

Context: ...==================================== #} {%- macro render_typescript_type(param_spec, required_params, is_nullable=false) -...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `required_params`

Occurrences: 3

Context: ...= #} {%- macro render_typescript_type(param_spec, required_params, is_nullable=false) -%}     {%- if param_spec.typ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rope_ntk_alpha`

Occurrences: 1

Context: ...          "beta_slow": float(original_config.pop("rope_ntk_alpha", 1.0)),             "rope_type": "yarn",        ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rope_ntk_beta`

Occurrences: 1

Context: ...          "beta_fast": float(original_config.pop("rope_ntk_beta", 32.0)),             "beta_slow": float(original...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 11

Context: ...     # Handle both old and new config formats for rope_parameters     if "rope_parameters" in original_config:     ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rope_parameters_factor`

Occurrences: 1

Context: ...             "factor": float(original_config.pop("rope_parameters_factor", 32.0)),             "beta_fast": float(original...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...al_config.pop("rope_parameters")         # Ensure rope_type is set         if "rope_type" not in rope_paramet...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rows_per_chunk`

Occurrences: 3

Context: ...  *,     dtype: torch.dtype = torch.bfloat16,     rows_per_chunk: int = 32768 * 1024, ) -> torch.Tensor:     """  ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `rows_total`

Occurrences: 6

Context: ...vice)      *prefix_shape, G, B = blocks.shape     rows_total = math.prod(prefix_shape) * G      blocks = block...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `safe_load`

Occurrences: 2

Context: ... torch from safetensors.torch import load_file as safe_load  from transformers import (     GenerationConfig,...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 6

Context: ...e_model(     model_path,     input_base_path,     safe_serialization=True,     instruct=False,     mxfp4=False, ):    ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 2

Context: ...ort regex as re import tiktoken import torch from safetensors.torch import load_file as safe_load  from transformers ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `safetensors_index`

Occurrences: 11

Context: ...d_state_dict = {}     total_sharded_dict = {}     safetensors_index = {}     safetensors_index["metadata"] = {"total_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `save_dir`

Occurrences: 4

Context: ...     )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: bool = False):     # Updated Harm...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `save_file`

Occurrences: 2

Context: ...t, model_path):     from safetensors.torch import save_file      max_shard_size = 4800000000  # 4.8 GB     os...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...          print("Saving the model")         model.save_pretrained(model_path, safe_serialization=safe_serialization...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `save_sharded_model`

Occurrences: 2

Context: ...       config.save_pretrained(model_path)         save_sharded_model(state_dict, model_path)         del state_dict   ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ..."layers.(\d+).attention.wqkv.weight": r"layers.\1.self_attn.q|k|v|_proj.weight" ORIGINAL_TO_CONVERTED_KEY_MAP...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `shard_id`

Occurrences: 9

Context: ...th, exist_ok=True)     shard_size_counter = 0     shard_id = 0     shard_state_dict = {}     total_sharded_d...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `shard_size_counter`

Occurrences: 4

Context: ...GB     os.makedirs(model_path, exist_ok=True)     shard_size_counter = 0     shard_id = 0     shard_state_dict = {}   ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `shard_state_dict`

Occurrences: 7

Context: ...)     shard_size_counter = 0     shard_id = 0     shard_state_dict = {}     total_sharded_dict = {}     safetensors_...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...sors`."     )     parser.add_argument(         "--special_tokens",         default=None,         type=list[str],  ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 4

Context: ... special tokens as per o200k_harmony spec         special_tokens_map = {             "<|startoftext|>": 199998,       ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...eys = convert_old_keys_to_new_keys(all_keys)      state_dict = {}     for key in all_keys:         # Post-proc...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `state_dict_keys`

Occurrences: 3

Context: ...", } # fmt: on   def convert_old_keys_to_new_keys(state_dict_keys: Optional[dict] = None):     """     This functio...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...d_argument(         "--instruct",         action="store_true",         help="Whether the model is an instruct ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `strftime_now`

Occurrences: 1

Context: ... cutoff: 2024-06\n" }}     {{- "Current date: " + strftime_now("%Y-%m-%d") + "\n\n" }}     {%- if reasoning_effo...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tiktoken`

Occurrences: 3

Context: ...typing import Optional  import regex as re import tiktoken import torch from safetensors.torch import load_f...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tiktoken_url`

Occurrences: 2

Context: ...r):     def extract_vocab_merges_from_model(self, tiktoken_url: str):         tokenizer = tiktoken.get_encoding(...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `token_bytes_to_string`

Occurrences: 4

Context: ...   byte_encoder = bytes_to_unicode()          def token_bytes_to_string(b):             return "".join([byte_encoder[ord(...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tokenizer_object`

Occurrences: 1

Context: ....tokenizer = PreTrainedTokenizerFast(             tokenizer_object=tokenizer,             bos_token="<|startoftext|>...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tokenizer_path`

Occurrences: 3

Context: ...        **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: bool = False):    ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tool_call`

Occurrences: 9

Context: ...t assistant tool call name #}             {%- set tool_call = message.tool_calls[0] %}             {%- if too...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `tool_calls`

Occurrences: 3

Context: ...{%- endif %}         {%- endif %}         {%- if "tool_calls" in message %}             {#- We need very caref...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...oftext|>             temperature=1.0,             top_p=1.0,         )         generation_config.save_pre...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 20

Context: ...tional  import regex as re import tiktoken import torch from safetensors.torch import load_file as safe_l...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `total_sharded_dict`

Occurrences: 5

Context: ... 0     shard_id = 0     shard_state_dict = {}     total_sharded_dict = {}     safetensors_index = {}     safetensors_i...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `total_size`

Occurrences: 2

Context: ..._index = {}     safetensors_index["metadata"] = {"total_size": 0}     safetensors_index["weight_map"] = {}    ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tensors.torch import load_file as safe_load  from transformers import (     GenerationConfig,     GptOssConfig, ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ...sForCausalLM,     PreTrainedTokenizerFast, ) from transformers.convert_slow_tokenizer import TikTokenConverter   # fmt: off # If a weig...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode`

Occurrences: 1

Context: ...  json.dump(safetensors_index, f)   # Copied from transformers.models.gpt2.tokenization_gpt2.bytes_to_unicode def bytes_to_unicode():     """     Returns list ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port json import os from pathlib import Path from typing import Optional  import regex as re import tiktok...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `unpacked_tensors`

Occurrences: 2

Context: ...ew_key.replace(".blocks", "")                     unpacked_tensors = convert_moe_packed_tensors(blocks, scales, dtyp...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `used_ids`

Occurrences: 2

Context: ...while skipping IDs already present above.         used_ids = set(special_tokens_map.values())         for k ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `v_key`

Occurrences: 2

Context: ...e.sub(r"qkv_proj", "k_proj", new_key)             v_key = re.sub(r"qkv_proj", "v_proj", new_key)         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...new_key)             v_key = re.sub(r"qkv_proj", "v_proj", new_key)             state_dict[q_key] = q.cont...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `view_source`

Occurrences: 1

Context: ...lines?: number, // default: -1\n" }}         {{- "view_source?: boolean, // default: false\n" }}         {{- "s...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 4

Context: ..., merges      def __init__(         self,         vocab_file,         model_max_length: int,         chat_temp...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `weight_map`

Occurrences: 5

Context: ...data"] = {"total_size": 0}     safetensors_index["weight_map"] = {}     for key in state_dict.keys():         ...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `write_model`

Occurrences: 2

Context: ...ermute(0, 2, 1).contiguous()     return out   def write_model(     model_path,     input_base_path,     safe_se...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

### `write_tokenizer`

Occurrences: 2

Context: ...max_length,             **kwargs,         )   def write_tokenizer(tokenizer_path: str, save_dir: str, instruct: boo...

[View in documentation](convert_gpt_oss_weights_to_hf.py_docs.md)

