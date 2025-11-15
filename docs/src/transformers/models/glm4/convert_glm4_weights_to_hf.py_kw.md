# Keywords: convert_glm4_weights_to_hf.py

**File**: `src/transformers/models/glm4/convert_glm4_weights_to_hf.py`
**Keywords extracted**: 99

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",  ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ...equence(             [                 processors.ByteLevel(trim_offsets=False),                 processors.T...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `Glm4Config`

Occurrences: 3

Context: ...izers import processors  from transformers import Glm4Config, Glm4ForCausalLM, PreTrainedTokenizerFast   # fmt...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ... transformers import Glm4Config, Glm4ForCausalLM, PreTrainedTokenizerFast   # fmt: off # `None` means we drop the key STATE...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...l(trim_offsets=False),                 processors.TemplateProcessing(                     single="[gMASK]:0 <sop>:0 $A...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...      return all_weights      else:         raise ValueError("No .safetensors or .bin files found in the speci...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "input_dir",         type=str,         h...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `add_qkv_bias`

Occurrences: 1

Context: ...d_dim": "kv_channels",         "attention_bias": "add_qkv_bias",     }     similar_keys_to_keep = [         "num...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `all_weights`

Occurrences: 5

Context: ...os.listdir(input_dir) if x.endswith(".bin")]      all_weights = {}      if safetensor_files:         safetensor...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import os import re  import torch fro...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...lon",         "head_dim": "kv_channels",         "attention_bias": "add_qkv_bias",     }     similar_keys_to_keep ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...attention_heads",         "hidden_size",         "attention_dropout",         "use_cache",         "eos_token_id",   ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ained(input_dir, model_input_names=["input_ids", "attention_mask"])     if use_post_processor:         fast_tok._t...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `bin_files`

Occurrences: 5

Context: ...dir(input_dir) if x.endswith(".safetensors")]     bin_files = [os.path.join(input_dir, x) for x in os.listdir...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `convert_config`

Occurrences: 2

Context: ...w_dict[new_key] = value     return new_dict   def convert_config(original_config: dict):     key_mapping = {      ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `convert_glm4_model`

Occurrences: 2

Context: ...sets=False)],         )     return fast_tok   def convert_glm4_model(input_dir, output_dir, use_post_processor=False):...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `convert_glm4_tokenizer`

Occurrences: 2

Context: ...(**new_config_kwargs)     return new_config   def convert_glm4_tokenizer(input_dir, use_post_processor=False):     fast_to...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ... could not be mapped (check the mapping).")   def convert_state_dict(original_state_dict: dict, config: Glm4Config):  ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...eight":                     r"model.layers.\1.mlp.down_proj.weight", } # fmt: on   def load_weights(input_dir...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...weight":                                  r"model.embed_tokens.weight",     r"transformer.rotary_pos_emb.inv_fre...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...attention_dropout",         "use_cache",         "eos_token_id",         "pad_token_id",         "tie_word_embed...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `fast_tok`

Occurrences: 4

Context: ...kenizer(input_dir, use_post_processor=False):     fast_tok = PreTrainedTokenizerFast.from_pretrained(input_d...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `ffn_hidden_size`

Occurrences: 1

Context: ...padded_vocab_size",         "intermediate_size": "ffn_hidden_size",         "num_hidden_layers": "num_layers",     ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...                  None,     r"transformer.encoder.final_layernorm.weight":                                    r"mod...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...or=False):     fast_tok = PreTrainedTokenizerFast.from_pretrained(input_dir, model_input_names=["input_ids", "atten...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...eight":                     r"model.layers.\1.mlp.gate_up_proj.weight",     r"transformer.encoder.layers.(\d+).m...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...dict, config: Glm4Config):     new_dict = {}      head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...Config):     new_dict = {}      head_dim = config.hidden_size // config.num_attention_heads     query_size = co...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `input_dir`

Occurrences: 13

Context: ...down_proj.weight", } # fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path.join(input...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...st.from_pretrained(input_dir, model_input_names=["input_ids", "attention_mask"])     if use_post_processor:  ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...ayers keys     r"transformer.encoder.layers.(\d+).input_layernorm.weight":                       r"model.layers.\1....

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...      "vocab_size": "padded_vocab_size",         "intermediate_size": "ffn_hidden_size",         "num_hidden_layers":...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..._tokens.weight",     r"transformer.rotary_pos_emb.inv_freq":                                           None,...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...import argparse import json import os import re  import torch from safetensor...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...   if "qkv_proj." in new_key:             q_proj, k_proj, v_proj = (                 value[:query_size, .....

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 2

Context: ...   def convert_config(original_config: dict):     key_mapping = {         "vocab_size": "padded_vocab_size",   ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `kv_channels`

Occurrences: 1

Context: ...m_eps": "layernorm_epsilon",         "head_dim": "kv_channels",         "attention_bias": "add_qkv_bias",     }...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `kv_size`

Occurrences: 3

Context: ..._size = config.num_attention_heads * head_dim     kv_size = config.num_key_value_heads * head_dim      for ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `layernorm_epsilon`

Occurrences: 1

Context: ...beddings": "seq_length",         "rms_norm_eps": "layernorm_epsilon",         "head_dim": "kv_channels",         "att...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...:                                               r"lm_head.weight",      # Model keys     r"transformer.embe...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `load_file`

Occurrences: 2

Context: ...rt re  import torch from safetensors.torch import load_file from tokenizers import processors  from transform...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...        model = Glm4ForCausalLM(config)     model.load_state_dict(new_dict, strict=True, assign=True)     model.sav...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `load_weights`

Occurrences: 2

Context: ...ayers.\1.mlp.down_proj.weight", } # fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path....

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...bin_files:             tensors = torch.load(file, map_location="cpu")             all_weights.update(tensors)   ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `map_old_key_to_new`

Occurrences: 2

Context: ...n files found in the specified directory.")   def map_old_key_to_new(old_key):     for pattern, replacement in STATE_D...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...      "num_hidden_layers": "num_layers",         "max_position_embeddings": "seq_length",         "rms_norm_eps": "layernor...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...reTrainedTokenizerFast.from_pretrained(input_dir, model_input_names=["input_ids", "attention_mask"])     if use_post_...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `multi_query_attention`

Occurrences: 1

Context: ...attention_heads"]         if not original_config["multi_query_attention"]         else original_config["multi_query_group...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `multi_query_group_num`

Occurrences: 1

Context: ...i_query_attention"]         else original_config["multi_query_group_num"]     )     new_config_kwargs["rope_theta"] = 100...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `n_replace`

Occurrences: 2

Context: ...   return None         else:             new_key, n_replace = re.subn(pattern, replacement, old_key)         ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `new_config`

Occurrences: 2

Context: ... * getattr(original_config, "rope_ratio", 1)      new_config = Glm4Config(**new_config_kwargs)     return new_...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `new_config_kwargs`

Occurrences: 6

Context: ...ken_id",         "tie_word_embeddings",     ]     new_config_kwargs = {k: original_config[v] for k, v in key_mapping....

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `new_dict`

Occurrences: 8

Context: ...iginal_state_dict: dict, config: Glm4Config):     new_dict = {}      head_dim = config.hidden_size // config...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 9

Context: ...            return None         else:             new_key, n_replace = re.subn(pattern, replacement, old_ke...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...= {}      head_dim = config.hidden_size // config.num_attention_heads     query_size = config.num_attention_heads * hea...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ... "intermediate_size": "ffn_hidden_size",         "num_hidden_layers": "num_layers",         "max_position_embeddings"...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...m_attention_heads * head_dim     kv_size = config.num_key_value_heads * head_dim      for old_key, value in original_st...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ... "ffn_hidden_size",         "num_hidden_layers": "num_layers",         "max_position_embeddings": "seq_length"...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...ht":                  r"model.layers.\1.self_attn.o_proj.weight",     # qkv_proj will later be split in q|...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `old_key`

Occurrences: 6

Context: ...e specified directory.")   def map_old_key_to_new(old_key):     for pattern, replacement in STATE_DICT_MAPP...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `original_config`

Occurrences: 8

Context: ... = value     return new_dict   def convert_config(original_config: dict):     key_mapping = {         "vocab_size":...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 4

Context: ...d (check the mapping).")   def convert_state_dict(original_state_dict: dict, config: Glm4Config):     new_dict = {}    ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...turn fast_tok   def convert_glm4_model(input_dir, output_dir, use_post_processor=False):     # Load and conver...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `output_layer`

Occurrences: 1

Context: ...MAPPING = {     # CausalLM keys     r"transformer.output_layer.weight":                                         ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...    "use_cache",         "eos_token_id",         "pad_token_id",         "tie_word_embeddings",     ]     new_co...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `padded_vocab_size`

Occurrences: 1

Context: ...dict):     key_mapping = {         "vocab_size": "padded_vocab_size",         "intermediate_size": "ffn_hidden_size",...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...sor with special tokens",     )     args = parser.parse_args()     convert_glm4_model(args.input_dir, args.out...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ....weight",      r"transformer.encoder.layers.(\d+).post_attention_layernorm.weight":              r"model.layers.\1.post_atte...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `post_mlp_layernorm`

Occurrences: 2

Context: ...dwich keys     r"transformer.encoder.layers.(\d+).post_mlp_layernorm.weight":                    r"model.layers.\1.pos...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 2

Context: ...f use_post_processor:         fast_tok._tokenizer.post_processor = processors.Sequence(             [             ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 2

Context: ...m.weight",     r"transformer.encoder.layers.(\d+).post_self_attn_layernorm.weight":              r"model.layers.\1.post_self...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `processors`

Occurrences: 6

Context: ...ors.torch import load_file from tokenizers import processors  from transformers import Glm4Config, Glm4ForCaus...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...e          if "qkv_proj." in new_key:             q_proj, k_proj, v_proj = (                 value[:query_...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `qkv_proj`

Occurrences: 6

Context: ...r"model.layers.\1.self_attn.o_proj.weight",     # qkv_proj will later be split in q|k|v|_proj     r"transfor...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `query_key_value`

Occurrences: 1

Context: ...r"transformer.encoder.layers.(\d+).self_attention.query_key_value.(weight|bias)": r"model.layers.\1.self_attn.qkv_p...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `query_size`

Occurrences: 5

Context: ...fig.hidden_size // config.num_attention_heads     query_size = config.num_attention_heads * head_dim     kv_si...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ..."max_position_embeddings": "seq_length",         "rms_norm_eps": "layernorm_epsilon",         "head_dim": "kv_ch...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `rope_ratio`

Occurrences: 1

Context: ...ope_theta"] = 10000.0 * getattr(original_config, "rope_ratio", 1)      new_config = Glm4Config(**new_config_kw...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ti_query_group_num"]     )     new_config_kwargs["rope_theta"] = 10000.0 * getattr(original_config, "rope_rati...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `rotary_pos_emb`

Occurrences: 1

Context: ...  r"model.embed_tokens.weight",     r"transformer.rotary_pos_emb.inv_freq":                                       ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `safetensor_files`

Occurrences: 5

Context: ...# fmt: on   def load_weights(input_dir: str):     safetensor_files = [os.path.join(input_dir, x) for x in os.listdir...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...mport json import os import re  import torch from safetensors.torch import load_file from tokenizers import processor...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...nfig = convert_config(original_config)     config.save_pretrained(output_dir)      # Load and convert weights     o...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...ntion keys     r"transformer.encoder.layers.(\d+).self_attention.dense.weight":                  r"model.layers.\1...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dense.weight":                  r"model.layers.\1.self_attn.o_proj.weight",     # qkv_proj will later be spli...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ..."num_layers",         "max_position_embeddings": "seq_length",         "rms_norm_eps": "layernorm_epsilon",   ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `similar_keys_to_keep`

Occurrences: 2

Context: ...      "attention_bias": "add_qkv_bias",     }     similar_keys_to_keep = [         "num_attention_heads",         "hidde...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...[gMASK]:0 <sop>:0 $A:0 $B:1",                     special_tokens=[("[gMASK]", 151331), ("<sop>", 151333)],        ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...(         "--use_post_processor",         action="store_true",         help="Whether to apply post processor w...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ... "eos_token_id",         "pad_token_id",         "tie_word_embeddings",     ]     new_config_kwargs = {k: original_conf...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `tokenizers`

Occurrences: 1

Context: ...orch from safetensors.torch import load_file from tokenizers import processors  from transformers import Glm4C...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 4

Context: ... argparse import json import os import re  import torch from safetensors.torch import load_file from toke...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...load_file from tokenizers import processors  from transformers import Glm4Config, Glm4ForCausalLM, PreTrainedTok...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `trim_offsets`

Occurrences: 2

Context: ...           [                 processors.ByteLevel(trim_offsets=False),                 processors.TemplateProces...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...dden_size",         "attention_dropout",         "use_cache",         "eos_token_id",         "pad_token_id",...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `use_post_processor`

Occurrences: 6

Context: ...ew_config   def convert_glm4_tokenizer(input_dir, use_post_processor=False):     fast_tok = PreTrainedTokenizerFast.fr...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...kv_proj." in new_key:             q_proj, k_proj, v_proj = (                 value[:query_size, ...],     ...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ginal_config: dict):     key_mapping = {         "vocab_size": "padded_vocab_size",         "intermediate_size...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...t",      # Model keys     r"transformer.embedding.word_embeddings.weight":                                  r"model...

[View in documentation](convert_glm4_weights_to_hf.py_docs.md)

