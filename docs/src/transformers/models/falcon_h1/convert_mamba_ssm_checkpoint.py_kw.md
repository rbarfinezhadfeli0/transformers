# Keywords: convert_mamba_ssm_checkpoint.py

**File**: `src/transformers/models/falcon_h1/convert_mamba_ssm_checkpoint.py`
**Keywords extracted**: 102

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 2

Context: ... argparse  import torch  from transformers import AutoModelForCausalLM, AutoTokenizer, FalconH1Config, FalconH1ForCausal...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...h  from transformers import AutoModelForCausalLM, AutoTokenizer, FalconH1Config, FalconH1ForCausalLM   CONVERSION...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 TII and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "-i",         "--mamba_ssm_checkpoint_di...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... `mamba2_ssm` package to be installed."""  import argparse  import torch  from transformers import AutoModel...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ...,         mamba_d_ssm=model.config.d_ssm,         attention_bias=model.config.use_bias,         projectors_bias=mo...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attention_in_multiplier`

Occurrences: 2

Context: ...er=model.config.attention_out_multiplier,         attention_in_multiplier=model.config.attention_in_multiplier,         ssm...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attention_out_multiplier`

Occurrences: 2

Context: ...y_multiplier=model.config.key_multiplier,         attention_out_multiplier=model.config.attention_out_multiplier,         at...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_out_proj`

Occurrences: 1

Context: ...layernorm",     "ssm_proj": "mamba.in_proj",     "attn_out_proj": "o_proj",     ".norm.": ".input_layernorm.",   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `attn_proj`

Occurrences: 4

Context: ...essing for attention layers         if "self_attn.attn_proj" in new_key:             num_heads = new_config.n...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `chunk_size`

Occurrences: 1

Context: ....use_cache,         mamba_chunk_size=model.config.chunk_size,         num_attention_heads=model.config.num_hea...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ....config.expand,         mamba_d_conv=model.config.conv_kernel,         mamba_n_groups=model.config.n_groups,   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `conversion_key`

Occurrences: 3

Context: ...ct.items():         new_key = old_key         for conversion_key, conversion_value in CONVERSION_MAPPING.items(): ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `conversion_value`

Occurrences: 2

Context: ...    new_key = old_key         for conversion_key, conversion_value in CONVERSION_MAPPING.items():             if con...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `convert_falcon_h1_to_hf`

Occurrences: 2

Context: ..._proj.",     "norm_f": "final_layernorm", }   def convert_falcon_h1_to_hf(input_model_path, output_path):     tokenizer = A...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `d_ssm`

Occurrences: 1

Context: ...config.rms_norm,         mamba_d_ssm=model.config.d_ssm,         attention_bias=model.config.use_bias,   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...G = {     "backbone": "model",     "embeddings": "embed_tokens",     "mixer.": "",     "mixer_ssm": "mamba",    ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `embedding_multiplier`

Occurrences: 2

Context: ...ltiplier=model.config.lm_head_multiplier,         embedding_multiplier=model.config.embedding_multiplier,         mlp_mu...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...  pad_token_id=model.config.pad_token_id,         eos_token_id=model.config.eos_token_id,         mamba_expand=m...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `expansion_factor`

Occurrences: 1

Context: ...e=True)      intermediate_size = int(model.config.expansion_factor * model.config.hidden_size)      if intermediate_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `feed_forward`

Occurrences: 1

Context: ...mba",     "mixer_attn": "self_attn",     "mlp.": "feed_forward.",     "mlp_norm": "pre_ff_layernorm",     "ssm_p...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `final_layernorm`

Occurrences: 1

Context: ...sm_out_proj.": ".mamba.out_proj.",     "norm_f": "final_layernorm", }   def convert_falcon_h1_to_hf(input_model_pat...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...path, output_path):     tokenizer = AutoTokenizer.from_pretrained(input_model_path)      model = AutoModelForCausal...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...e_heads=model.config.num_key_value_heads,         head_dim=model.config.head_dim_mha,         lm_head_multip...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `head_dim_mha`

Occurrences: 1

Context: ...um_key_value_heads,         head_dim=model.config.head_dim_mha,         lm_head_multiplier=model.config.lm_head_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...mba_conv_bias=model.config.use_conv_bias,         hidden_act=model.config.hidden_act,         use_cache=model....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ... int(model.config.expansion_factor * model.config.hidden_size)      if intermediate_size % 2 != 0:         inte...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...norm": "pre_ff_layernorm",     "ssm_proj": "mamba.in_proj",     "attn_out_proj": "o_proj",     ".norm.": "....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `input_layernorm`

Occurrences: 4

Context: ...",     "attn_out_proj": "o_proj",     ".norm.": ".input_layernorm.",     ".mamba.input_layernorm.": ".mamba.norm.",...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `input_model_path`

Occurrences: 3

Context: ...final_layernorm", }   def convert_falcon_h1_to_hf(input_model_path, output_path):     tokenizer = AutoTokenizer.from...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...type=torch.bfloat16, trust_remote_code=True)      intermediate_size = int(model.config.expansion_factor * model.confi...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...ead_dim = new_config.head_dim             q_proj, k_proj, v_proj = old_value.split(                 [     ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `key_multiplier`

Occurrences: 2

Context: ...multipliers=model.config.mlp_multipliers,         key_multiplier=model.config.key_multiplier,         attention_ou...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ...config.use_mlp,         rms_norm_eps=model.config.layer_norm_epsilon,         pad_token_id=model.config.pad_token_id, ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `lm_head_multiplier`

Occurrences: 2

Context: ...      head_dim=model.config.head_dim_mha,         lm_head_multiplier=model.config.lm_head_multiplier,         embeddin...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ausalLM(new_config)      del model      new_model.load_state_dict(new_state_dict, strict=True, assign=True)      ne...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_chunk_size`

Occurrences: 1

Context: ...        use_cache=model.config.use_cache,         mamba_chunk_size=model.config.chunk_size,         num_attention_he...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_conv_bias`

Occurrences: 1

Context: ...   projectors_bias=model.config.use_bias,         mamba_conv_bias=model.config.use_conv_bias,         hidden_act=mo...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_d_conv`

Occurrences: 1

Context: ...        mamba_expand=model.config.expand,         mamba_d_conv=model.config.conv_kernel,         mamba_n_groups=...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_d_ssm`

Occurrences: 1

Context: ...    mamba_rms_norm=model.config.rms_norm,         mamba_d_ssm=model.config.d_ssm,         attention_bias=model....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_d_state`

Occurrences: 1

Context: ...     intermediate_size=intermediate_size,         mamba_d_state=model.config.state_size,         num_hidden_layer...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_expand`

Occurrences: 1

Context: ...  eos_token_id=model.config.eos_token_id,         mamba_expand=model.config.expand,         mamba_d_conv=model.c...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_n_groups`

Occurrences: 1

Context: ...   mamba_d_conv=model.config.conv_kernel,         mamba_n_groups=model.config.n_groups,         mamba_n_heads=mode...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_n_heads`

Occurrences: 1

Context: ...    mamba_n_groups=model.config.n_groups,         mamba_n_heads=model.config.num_heads,         mamba_norm_before...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_norm_before_gate`

Occurrences: 1

Context: ...    mamba_n_heads=model.config.num_heads,         mamba_norm_before_gate=model.config.norm_before_gate,         mamba_rms_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_rms_norm`

Occurrences: 1

Context: ...efore_gate=model.config.norm_before_gate,         mamba_rms_norm=model.config.rms_norm,         mamba_d_ssm=model....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssm`

Occurrences: 2

Context: ...n be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_ssm_checkpoint_directory`

Occurrences: 2

Context: ...    parser.add_argument(         "-i",         "--mamba_ssm_checkpoint_directory",         type=str,         required=True,       ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mamba_use_mlp`

Occurrences: 1

Context: ...en_layers=model.config.num_hidden_layers,         mamba_use_mlp=model.config.use_mlp,         rms_norm_eps=model....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mixer_attn`

Occurrences: 1

Context: ...     "mixer.": "",     "mixer_ssm": "mamba",     "mixer_attn": "self_attn",     "mlp.": "feed_forward.",     "...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mixer_ssm`

Occurrences: 1

Context: ...beddings": "embed_tokens",     "mixer.": "",     "mixer_ssm": "mamba",     "mixer_attn": "self_attn",     "ml...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mlp_multipliers`

Occurrences: 2

Context: ...iplier=model.config.embedding_multiplier,         mlp_multipliers=model.config.mlp_multipliers,         key_multipl...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `mlp_norm`

Occurrences: 1

Context: ...": "self_attn",     "mlp.": "feed_forward.",     "mlp_norm": "pre_ff_layernorm",     "ssm_proj": "mamba.in_p...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `n_groups`

Occurrences: 1

Context: ....conv_kernel,         mamba_n_groups=model.config.n_groups,         mamba_n_heads=model.config.num_heads,   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `new_config`

Occurrences: 5

Context: ... intermediate_size + (intermediate_size % 2)      new_config = FalconH1Config(         vocab_size=model.config...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `new_key`

Occurrences: 11

Context: ...key, old_value in old_state_dict.items():         new_key = old_key         for conversion_key, conversion_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `new_model`

Occurrences: 3

Context: ...old_value      with torch.device("meta"):         new_model = FalconH1ForCausalLM(new_config)      del model ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `new_state_dict`

Occurrences: 6

Context: ...   )      old_state_dict = model.state_dict()     new_state_dict = {}      for old_key, old_value in old_state_dic...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...eads,         mamba_norm_before_gate=model.config.norm_before_gate,         mamba_rms_norm=model.config.rms_norm,   ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `norm_f`

Occurrences: 1

Context: ...",     ".ssm_out_proj.": ".mamba.out_proj.",     "norm_f": "final_layernorm", }   def convert_falcon_h1_to...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...mamba_chunk_size=model.config.chunk_size,         num_attention_heads=model.config.num_heads_mha,         num_key_value...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nfig.n_groups,         mamba_n_heads=model.config.num_heads,         mamba_norm_before_gate=model.config.norm...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_heads_mha`

Occurrences: 1

Context: ...nk_size,         num_attention_heads=model.config.num_heads_mha,         num_key_value_heads=model.config.num_key...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...   mamba_d_state=model.config.state_size,         num_hidden_layers=model.config.num_hidden_layers,         mamba_use...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_key_value_heads`

Occurrences: 3

Context: ...tention_heads=model.config.num_heads_mha,         num_key_value_heads=model.config.num_key_value_heads,         head_di...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `num_kv_heads`

Occurrences: 3

Context: ...eads = new_config.num_attention_heads             num_kv_heads = new_config.num_key_value_heads             head...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...ssm_proj": "mamba.in_proj",     "attn_out_proj": "o_proj",     ".norm.": ".input_layernorm.",     ".mamba....

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...del.state_dict()     new_state_dict = {}      for old_key, old_value in old_state_dict.items():         new...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `old_state_dict`

Occurrences: 2

Context: ...   rope_theta=model.config.rope_theta,     )      old_state_dict = model.state_dict()     new_state_dict = {}     ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `old_value`

Occurrences: 3

Context: ..._dict()     new_state_dict = {}      for old_key, old_value in old_state_dict.items():         new_key = old_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ....": ".mamba.norm.",     ".ssm_out_proj.": ".mamba.out_proj.",     "norm_f": "final_layernorm", }   def conve...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...,     )     parser.add_argument(         "-o", "--output_dir", type=str, required=True, help="Path to director...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `output_path`

Occurrences: 3

Context: ...}   def convert_falcon_h1_to_hf(input_model_path, output_path):     tokenizer = AutoTokenizer.from_pretrained(i...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...norm_eps=model.config.layer_norm_epsilon,         pad_token_id=model.config.pad_token_id,         eos_token_id=m...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nverted output model to."     )     args = parser.parse_args()      convert_falcon_h1_to_hf(         args.mamb...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 1

Context: ...n",     "mlp.": "feed_forward.",     "mlp_norm": "pre_ff_layernorm",     "ssm_proj": "mamba.in_proj",     "attn_out_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `projectors_bias`

Occurrences: 1

Context: ...    attention_bias=model.config.use_bias,         projectors_bias=model.config.use_bias,         mamba_conv_bias=mo...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...        help="Path to a directory containing the `pytorch_model.bin` mamba_ssm checkpoint file to be converted.",...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...       head_dim = new_config.head_dim             q_proj, k_proj, v_proj = old_value.split(               ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `rms_norm`

Occurrences: 1

Context: ..._before_gate,         mamba_rms_norm=model.config.rms_norm,         mamba_d_ssm=model.config.d_ssm,         ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...      mamba_use_mlp=model.config.use_mlp,         rms_norm_eps=model.config.layer_norm_epsilon,         pad_toke...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `rope_theta`

Occurrences: 2

Context: ...ltiplier=model.config.ssm_out_multiplier,         rope_theta=model.config.rope_theta,     )      old_state_dic...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...te_dict, strict=True, assign=True)      new_model.save_pretrained(output_path)     tokenizer.save_pretrained(output...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... "",     "mixer_ssm": "mamba",     "mixer_attn": "self_attn",     "mlp.": "feed_forward.",     "mlp_norm": "p...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_in_multiplier`

Occurrences: 2

Context: ...multipliers=model.config.ssm_multipliers,         ssm_in_multiplier=model.config.ssm_in_multiplier,         ssm_out_m...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_multipliers`

Occurrences: 2

Context: ...ier=model.config.attention_in_multiplier,         ssm_multipliers=model.config.ssm_multipliers,         ssm_in_mult...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_out_multiplier`

Occurrences: 2

Context: ...ultiplier=model.config.ssm_in_multiplier,         ssm_out_multiplier=model.config.ssm_out_multiplier,         rope_the...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_out_proj`

Occurrences: 1

Context: ... ".mamba.input_layernorm.": ".mamba.norm.",     ".ssm_out_proj.": ".mamba.out_proj.",     "norm_f": "final_layer...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `ssm_proj`

Occurrences: 1

Context: ...rward.",     "mlp_norm": "pre_ff_layernorm",     "ssm_proj": "mamba.in_proj",     "attn_out_proj": "o_proj",...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...fig.rope_theta,     )      old_state_dict = model.state_dict()     new_state_dict = {}      for old_key, old_v...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `state_size`

Occurrences: 1

Context: ...rmediate_size,         mamba_d_state=model.config.state_size,         num_hidden_layers=model.config.num_hidde...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...      vocab_size=model.config.vocab_size,         tie_word_embeddings=model.config.tie_word_embeddings,         hidden_...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `torch`

Occurrences: 3

Context: ...kage to be installed."""  import argparse  import torch  from transformers import AutoModelForCausalLM, A...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be in...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `trust_remote_code`

Occurrences: 1

Context: ...retrained(input_model_path, dtype=torch.bfloat16, trust_remote_code=True)      intermediate_size = int(model.config.e...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `use_bias`

Occurrences: 2

Context: ...config.d_ssm,         attention_bias=model.config.use_bias,         projectors_bias=model.config.use_bias,  ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...      hidden_act=model.config.hidden_act,         use_cache=model.config.use_cache,         mamba_chunk_size=...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `use_conv_bias`

Occurrences: 1

Context: ...ig.use_bias,         mamba_conv_bias=model.config.use_conv_bias,         hidden_act=model.config.hidden_act,     ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `use_mlp`

Occurrences: 1

Context: ...hidden_layers,         mamba_use_mlp=model.config.use_mlp,         rms_norm_eps=model.config.layer_norm_eps...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...= new_config.head_dim             q_proj, k_proj, v_proj = old_value.split(                 [             ...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ze % 2)      new_config = FalconH1Config(         vocab_size=model.config.vocab_size,         tie_word_embeddi...

[View in documentation](convert_mamba_ssm_checkpoint.py_docs.md)

