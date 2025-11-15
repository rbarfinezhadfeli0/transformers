# Keywords: convert_megatron_to_pytorch.py

**File**: `src/transformers/models/gpt_sw3/convert_megatron_to_pytorch.py`
**Keywords extracted**: 80

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--checkpoint_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...ath     if isfile(checkpoint_path):         raise FileNotFoundError(f"ERROR! could not find file {checkpoint_path}") ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `GPT2Config`

Occurrences: 2

Context: ...rt isfile  import torch  from transformers import GPT2Config   def recursive_print(name, val, spaces=0):     #...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# Copyright 2022 The HuggingFace Inc. team and the AI-Sweden team. All rights rese...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `Megatron`

Occurrences: 5

Context: ...# for compatibility with later versions of NVIDIA Megatron-LM.     # The inverse operation is performed insi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ... config_megatron["ffn_hidden_size"]     config_hf.activation_function = "gelu"     config_hf.resid_pdrop = 0.1     conf...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--checkpoint_path",         type=str,  ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `apply_query_key_layer_scaling`

Occurrences: 2

Context: ...megatron["init_method_std"]  # 0.02     config_hf.apply_query_key_layer_scaling = config_megatron["apply_query_key_layer_scaling"...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...PT-SW3 megatron checkpoints to pytorch"""  import argparse import os from os.path import isfile  import torc...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ... 0.1     config_hf.embd_pdrop = 0.1     config_hf.attn_pdrop = 0.1     config_hf.layer_norm_epsilon = config_m...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...egatron["hidden_size"] == 4096:         config_hf.bos_token_id = 1  # <|endoftext|>         config_hf.eos_token_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `c_attn`

Occurrences: 2

Context: ..._per_head)         sd_hf[f"transformer.h.{i}.attn.c_attn.weight"] = val1.transpose(0, 1).contiguous()     ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...norm.bias"]         sd_hf[f"transformer.h.{i}.mlp.c_fc.weight"] = sd_megatron[f"{pf}{i}.mlp.dense_h_to_4...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `c_proj`

Occurrences: 4

Context: ..."] = val2          sd_hf[f"transformer.h.{i}.attn.c_proj.weight"] = sd_megatron[f"{pf}{i}.self_attention.d...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...oder.layers."     for i in range(layers):         causal_mask = torch.tril(torch.ones((n_positions, n_positions...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ... config_hf   def main(args):     print(args)      checkpoint_path = args.checkpoint_path     save_path = args.save_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `config_hf`

Occurrences: 31

Context: ...rd_embeddings      return sd_hf   def copy_config(config_hf, config_megatron):     """Copy the config from Me...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `config_megatron`

Occurrences: 13

Context: ...gs      return sd_hf   def copy_config(config_hf, config_megatron):     """Copy the config from Megatron to hf.""" ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `consumed_samples`

Occurrences: 1

Context: ...help="e.g. megatron_gpt--val_loss=2.42-step=38000-consumed_samples=54720000",     )     parser.add_argument("--save_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `convert_megatron_checkpoint`

Occurrences: 2

Context: ...= param.view(*input_shape)     return param   def convert_megatron_checkpoint(sd_megatron, config):     """     Converts a Mega...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `copy_config`

Occurrences: 2

Context: ...eight"] = word_embeddings      return sd_hf   def copy_config(config_hf, config_megatron):     """Copy the conf...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...lu"     config_hf.resid_pdrop = 0.1     config_hf.embd_pdrop = 0.1     config_hf.attn_pdrop = 0.1     config_h...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `encoder_seq_length`

Occurrences: 1

Context: ...4000     config_hf.n_positions = config_megatron["encoder_seq_length"]     config_hf.n_embd = config_megatron["hidden_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...s_token_id = 1  # <|endoftext|>         config_hf.eos_token_id = 1  # <|endoftext|>         config_hf.pad_token_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `ffn_hidden_size`

Occurrences: 1

Context: ..._heads"]     config_hf.n_inner = config_megatron["ffn_hidden_size"]     config_hf.activation_function = "gelu"     ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...eight": sd_megatron["model.language_model.encoder.final_layernorm.weight"],         "transformer.ln_f.bias": sd_meg...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `fix_query_key_value_ordering`

Occurrences: 3

Context: ...e())     else:         print(msg, ":", val)   def fix_query_key_value_ordering(param, num_splits, num_heads, hidden_size):     #...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ..._key_value_ordering(param, num_splits, num_heads, hidden_size):     # Permutes layout of param tensor to [num_s...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `hidden_size_per_head`

Occurrences: 3

Context: ...= config.vocab_size     heads = config.n_head     hidden_size_per_head = config.n_embd // config.n_head      word_embedd...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `hyper_parameters`

Occurrences: 1

Context: ...oad the config.     config_megatron = checkpoint["hyper_parameters"]["cfg"]     config_hf = GPT2Config()     config_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `init_method_std`

Occurrences: 1

Context: ...   config_hf.initializer_range = config_megatron["init_method_std"]  # 0.02     config_hf.apply_query_key_layer_sca...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...gatron["layernorm_epsilon"]  # 1e-5     config_hf.initializer_range = config_megatron["init_method_std"]  # 0.02     ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...ormer.h.{i}.ln_1.weight"] = sd_megatron[f"{pf}{i}.input_layernorm.weight"]         sd_hf[f"transformer.h.{i}.ln_1.b...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...one more time to be read by HuggingFace GPT2.     input_shape = param.size()     # other versions store [num_he...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `isfile`

Occurrences: 2

Context: ...""  import argparse import os from os.path import isfile  import torch  from transformers import GPT2Confi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `language_model`

Occurrences: 5

Context: ....n_head      word_embeddings = sd_megatron["model.language_model.embedding.word_embeddings.weight"][:vocab_size, :...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ... 0.1     config_hf.attn_pdrop = 0.1     config_hf.layer_norm_epsilon = config_megatron["layernorm_epsilon"]  # 1e-5   ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `layernorm_epsilon`

Occurrences: 1

Context: ...  config_hf.layer_norm_epsilon = config_megatron["layernorm_epsilon"]  # 1e-5     config_hf.initializer_range = confi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...wants the matrix to weight embeddings.     sd_hf["lm_head.weight"] = word_embeddings      return sd_hf   de...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...osition_embeddings.weight"],         "transformer.ln_f.weight": sd_megatron["model.language_model.encode...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...del.     checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # Load the config....

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `masked_bias`

Occurrences: 1

Context: ...ausal_mask         sd_hf[f"transformer.h.{i}.attn.masked_bias"] = torch.tensor(-1e4, dtype=torch.bfloat16)     ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `megatron_gpt`

Occurrences: 1

Context: ...pe=str,         required=True,         help="e.g. megatron_gpt--val_loss=2.42-step=38000-consumed_samples=547200...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...= config.n_head     hidden_size_per_head = config.n_embd // config.n_head      word_embeddings = sd_megatr...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `n_head`

Occurrences: 3

Context: ...vocab_size = config.vocab_size     heads = config.n_head     hidden_size_per_head = config.n_embd // confi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `n_inner`

Occurrences: 1

Context: ...fig_megatron["num_attention_heads"]     config_hf.n_inner = config_megatron["ffn_hidden_size"]     config_h...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...ositions = config.n_positions     layers = config.n_layer     vocab_size = config.vocab_size     heads = co...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `n_positions`

Occurrences: 7

Context: ... to a HuggingFace GPT-SW3 checkpoint.     """     n_positions = config.n_positions     layers = config.n_layer ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `normalize_attention_scores`

Occurrences: 1

Context: ...y_query_key_layer_scaling"]  # True     config_hf.normalize_attention_scores = True     config_hf.use_cache = True      # This...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._layers"]     config_hf.n_head = config_megatron["num_attention_heads"]     config_hf.n_inner = config_megatron["ffn_hi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...f fix_query_key_value_ordering(param, num_splits, num_heads, hidden_size):     # Permutes layout of param ten...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...n_size"]     config_hf.n_layer = config_megatron["num_layers"]     config_hf.n_head = config_megatron["num_att...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `num_splits`

Occurrences: 4

Context: ...", val)   def fix_query_key_value_ordering(param, num_splits, num_heads, hidden_size):     # Permutes layout o...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `os.path`

Occurrences: 2

Context: ...nts to pytorch"""  import argparse import os from os.path import isfile  import torch  from transformers im...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `output_checkpoint_file`

Occurrences: 3

Context: ...ve_path)      # Store the state_dict to file.     output_checkpoint_file = os.path.join(save_path, "pytorch_model.bin")   ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...s_token_id = 1  # <|endoftext|>         config_hf.pad_token_id = 0  # <unk>     else:         config_hf.bos_toke...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ructure", action="store_true")     _args = parser.parse_args()     main(_args) ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ght": sd_megatron["model.language_model.embedding.position_embeddings.weight"],         "transformer.ln_f.weight": sd_m...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ormer.h.{i}.ln_2.weight"] = sd_megatron[f"{pf}{i}.post_attention_layernorm.weight"]         sd_hf[f"transformer.h.{i}.ln_2.b...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `print_checkpoint_structure`

Occurrences: 1

Context: ...he structure of converted state dict.     if args.print_checkpoint_structure:         recursive_print(None, sd_hf)      config...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...output_checkpoint_file = os.path.join(save_path, "pytorch_model.bin")     print(f'Saving checkpoint to "{output_c...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ...      val1 = sd_megatron[f"{pf}{i}.self_attention.query_key_value.weight"]         val1 = fix_query_key_value_order...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `recursive_print`

Occurrences: 3

Context: ... torch  from transformers import GPT2Config   def recursive_print(name, val, spaces=0):     # Format the message.  ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...fig_hf.activation_function = "gelu"     config_hf.resid_pdrop = 0.1     config_hf.embd_pdrop = 0.1     config_h...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `save_path`

Occurrences: 5

Context: ...)      checkpoint_path = args.checkpoint_path     save_path = args.save_path     if isfile(checkpoint_path): ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...to file.     print("Saving config")     config_hf.save_pretrained(save_path)      # Store the state_dict to file.  ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `saved_shape`

Occurrences: 2

Context: ...ore [num_heads * num_splits * hidden_size, :]     saved_shape = (num_heads, num_splits, hidden_size) + input_sh...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `sd_hf`

Occurrences: 20

Context: ...ding.word_embeddings.weight"][:vocab_size, :]     sd_hf = {         "transformer.wte.weight": word_embedd...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `sd_megatron`

Occurrences: 19

Context: ...   return param   def convert_megatron_checkpoint(sd_megatron, config):     """     Converts a Megatron checkpo...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ...norm.bias"]          val1 = sd_megatron[f"{pf}{i}.self_attention.query_key_value.weight"]         val1 = fix_query...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ..."GPT2LMHeadModel"]      sd_megatron = checkpoint["state_dict"]      # Convert.     print("Converting")     sd_...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ..._argument("--print-checkpoint-structure", action="store_true")     _args = parser.parse_args()     main(_args)...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...      recursive_print(None, sd_hf)      config_hf.tokenizer_class = "GPTSw3Tokenizer"      # Store the config to fi...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `torch`

Occurrences: 9

Context: ...arse import os from os.path import isfile  import torch  from transformers import GPT2Config   def recurs...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...os from os.path import isfile  import torch  from transformers import GPT2Config   def recursive_print(name, val...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...f.normalize_attention_scores = True     config_hf.use_cache = True      # This identifies the 6.7B (7B) model...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `val_loss`

Occurrences: 1

Context: ...  required=True,         help="e.g. megatron_gpt--val_loss=2.42-step=38000-consumed_samples=54720000",     )...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig.n_positions     layers = config.n_layer     vocab_size = config.vocab_size     heads = config.n_head    ...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      # Load the config.     config_megatron...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...ze_per_head = config.n_embd // config.n_head      word_embeddings = sd_megatron["model.language_model.embedding.wor...

[View in documentation](convert_megatron_to_pytorch.py_docs.md)

