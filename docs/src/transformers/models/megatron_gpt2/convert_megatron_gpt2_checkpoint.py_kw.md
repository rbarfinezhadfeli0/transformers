# Keywords: convert_megatron_gpt2_checkpoint.py

**File**: `src/transformers/models/megatron_gpt2/convert_megatron_gpt2_checkpoint.py`
**Keywords extracted**: 108

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...Create the argument parser.     parser = argparse.ArgumentParser()     parser.add_argument("--print-checkpoint-str...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t zipfile  import torch  from transformers import AutoTokenizer, GPT2Config   ###################################...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...rk, e.g., # https://github.com/microsoft/Megatron-DeepSpeed/ then chances are that you need to have that one ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...have to be transposed one more time to be read by HuggingFace GPT2.     input_shape = param.size()     if check...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...version script you're getting an exception: #     ModuleNotFoundError: No module named 'megatron.model.enums' # you nee...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...for backward compatibility     print(f"Extracting PyTorch state dictionary from {args.path_to_checkpoint}")...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... n_positions != config.n_positions:         raise ValueError(             f"pos_embeddings.max_sequence_length...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ZipFile`

Occurrences: 1

Context: ...checkpoint.endswith(".zip"):         with zipfile.ZipFile(args.path_to_checkpoint, "r") as checkpoint:     ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `activation_function`

Occurrences: 6

Context: ...     if ds_args.bias_gelu_fusion:                 activation_function = "gelu_fast"             elif ds_args.openai_gel...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--print-checkpoint-structure", action="store_tru...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ath, i.e., /path/to/Megatron-DeepSpeed/ #  import argparse import os import re import zipfile  import torch ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...drop=0.1,             embd_pdrop=0.1,             attn_pdrop=0.1,             layer_norm_epsilon=1e-5,        ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `bias_gelu_fusion`

Occurrences: 1

Context: ...   if ds_args is not None:             if ds_args.bias_gelu_fusion:                 activation_function = "gelu_fast...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...hts=True,             use_cache=True,             bos_token_id=50256,             eos_token_id=50256,         ) ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `c_attn`

Occurrences: 4

Context: ...            output_state_dict[layer_name + ".attn.c_attn.weight"] = out_val             else:  # bias     ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `c_fc`

Occurrences: 4

Context: ...  # New format         "mlp.dense_h_to_4h": ".mlp.c_fc.",         "mlp.dense_4h_to_h": ".mlp.c_proj.",  ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `c_proj`

Occurrences: 7

Context: ...ransformers = {         "attention.dense": ".attn.c_proj.",         "self_attention.dense": ".attn.c_proj....

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ... Insert a tensor of 1x1xDxD bias.                 causal_mask = torch.tril(torch.ones((n_positions, n_positions...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `checkpoint_version`

Occurrences: 11

Context: ...", val)   def fix_query_key_value_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permu...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...initializer_range=0.02,             summary_type="cls_index",             summary_use_proj=True,             ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `config_file`

Occurrences: 3

Context: ...file)",     )     parser.add_argument(         "--config_file",         default="",         type=str,         h...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `convert_megatron_checkpoint`

Occurrences: 2

Context: ...###########################################   def convert_megatron_checkpoint(args, input_state_dict, config):     # The conver...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ds_args`

Occurrences: 16

Context: ...   # old versions did not store training args     ds_args = input_state_dict.get("args", None)     if ds_ar...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...unction,             resid_pdrop=0.1,             embd_pdrop=0.1,             attn_pdrop=0.1,             laye...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...True,             bos_token_id=50256,             eos_token_id=50256,         )     else:         config = GPT2C...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ffn_hidden_size`

Occurrences: 1

Context: ..._attention_heads         config.n_inner = ds_args.ffn_hidden_size         # pprint(config)      # The number of hea...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `final_layernorm`

Occurrences: 3

Context: ...ernorm - handle both old and new formats.     if "final_layernorm.weight" in transformer:         # Old format     ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `final_norm`

Occurrences: 3

Context: ...] = transformer["final_layernorm.bias"]     elif "final_norm.weight" in transformer:         # New format     ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `fix_query_key_value_ordering`

Occurrences: 5

Context: ...e())     else:         print(msg, ":", val)   def fix_query_key_value_ordering(param, checkpoint_version, num_splits, num_heads,...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...,         )     else:         config = GPT2Config.from_json_file(args.config_file)      config.architectures = ["G...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ai-community/gpt2"      tokenizer = AutoTokenizer.from_pretrained(tokenizer_model_name)     tokenizer_class = type(...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `gelu_fast`

Occurrences: 1

Context: ...lu_fusion:                 activation_function = "gelu_fast"             elif ds_args.openai_gelu:           ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...enai_gelu:                 activation_function = "gelu_new"             else:                 activation_fun...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout of param tensor to [num_s...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `hidden_size_per_head`

Occurrences: 5

Context: ...config.n_head     # The hidden_size per head.     hidden_size_per_head = config.n_embd // config.n_head     # Megatron-L...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `info`

Occurrences: 1

Context: ...ne, output_state_dict)      # Add tokenizer class info to config     # see https://github.com/huggingfac...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...             layer_norm_epsilon=1e-5,             initializer_range=0.02,             summary_type="cls_index",      ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...one more time to be read by HuggingFace GPT2.     input_shape = param.size()     if checkpoint_version == 1.0: ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `input_state_dict`

Occurrences: 9

Context: ...#########   def convert_megatron_checkpoint(args, input_state_dict, config):     # The converted output model.     o...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...model"]     # The language model.     lm = model["language_model"]     # The embeddings.     embeddings = lm["embe...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...ntinue          # The index of the layer.         layer_idx = int(m.group(1))         # The name of the opera...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_name`

Occurrences: 17

Context: ...group(3)         # The name of the layer.         layer_name = f"transformer.h.{layer_idx}"          # Handle ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...dswith("layernorm") or weight_or_bias.startswith("layer_norm"):             if weight_or_bias.startswith("laye...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ...drop=0.1,             attn_pdrop=0.1,             layer_norm_epsilon=1e-5,             initializer_range=0.02,        ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_norm_weight`

Occurrences: 2

Context: ...New format: layers.X.self_attention.layernorm_qkv.layer_norm_weight                 if op_name == "self_attention.lay...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layer_re`

Occurrences: 2

Context: ...er"]      # The regex to extract layer names.     layer_re = re.compile(r"layers\.(\d+)\.([a-z0-9_.]+)\.([a-...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layernorm_mlp`

Occurrences: 3

Context: ...    "mlp.dense_4h_to_h": ".mlp.c_proj.",         "layernorm_mlp.fc1": ".mlp.c_fc.",  # New format         "layern...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `layernorm_qkv`

Occurrences: 4

Context: ...            # New format: layers.X.self_attention.layernorm_qkv.layer_norm_weight                 if op_name == "...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...trix to weight embeddings.     output_state_dict["lm_head.weight"] = word_embeddings      # It should be do...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ln_f`

Occurrences: 4

Context: ...Old format         output_state_dict["transformer.ln_f.weight"] = transformer["final_layernorm.weight"] ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `ln_name`

Occurrences: 6

Context: ...elf_attention.layernorm_qkv":                     ln_name = "ln_1"  # Pre-attention layer norm             ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...      input_state_dict = torch.load(pytorch_dict, map_location="cpu", weights_only=True)     else:         input...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `masked_bias`

Occurrences: 8

Context: ...sk                  # Insert a "dummy" tensor for masked_bias.                 masked_bias = torch.tensor(-1e4,...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...d_vocab_size         config.n_positions = ds_args.max_position_embeddings         config.n_embd = ds_args.hidden_size      ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `max_sequence_length`

Occurrences: 2

Context: ...]     # Read the causal mask dimension (seqlen). [max_sequence_length, hidden_size]     n_positions = pos_embeddings.si...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `megatron_to_transformers`

Occurrences: 5

Context: ...he simple map of names for "automated" rules.     megatron_to_transformers = {         "attention.dense": ".attn.c_proj.",  ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `model_optim_rng`

Occurrences: 1

Context: ...         with checkpoint.open("release/mp_rank_00/model_optim_rng.pt") as pytorch_dict:                 input_state...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `n_embd`

Occurrences: 3

Context: ... = ds_args.max_position_embeddings         config.n_embd = ds_args.hidden_size         config.n_layer = ds...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `n_head`

Occurrences: 4

Context: ...onfig.n_layer = ds_args.num_layers         config.n_head = ds_args.num_attention_heads         config.n_in...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...head = ds_args.num_attention_heads         config.n_inner = ds_args.ffn_hidden_size         # pprint(config...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `n_layer`

Occurrences: 3

Context: ...onfig.n_embd = ds_args.hidden_size         config.n_layer = ds_args.num_layers         config.n_head = ds_a...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `n_positions`

Occurrences: 16

Context: ...b_size = ds_args.padded_vocab_size         config.n_positions = ds_args.max_position_embeddings         config....

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...s_args.num_layers         config.n_head = ds_args.num_attention_heads         config.n_inner = ds_args.ffn_hidden_size ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...e_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout of param ten...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...args.hidden_size         config.n_layer = ds_args.num_layers         config.n_head = ds_args.num_attention_hea...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `num_splits`

Occurrences: 6

Context: ...ery_key_value_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout o...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `op_name`

Occurrences: 19

Context: ...(1))         # The name of the operation.         op_name = m.group(2)         # Is it a weight or a bias? ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `openai_gelu`

Occurrences: 1

Context: ...n_function = "gelu_fast"             elif ds_args.openai_gelu:                 activation_function = "gelu_new"...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `out_name`

Occurrences: 4

Context: ...ransformers:                 continue             out_name = megatron_to_transformers[op_name]             o...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `out_val`

Occurrences: 12

Context: ...attn.masked_bias"] = masked_bias                  out_val = fix_query_key_value_ordering(val, checkpoint_ve...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `output_checkpoint_file`

Occurrences: 3

Context: ...asename)      # Store the state_dict to file.     output_checkpoint_file = os.path.join(basename, "pytorch_model.bin")    ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `output_state_dict`

Occurrences: 28

Context: ...t, config):     # The converted output model.     output_state_dict = {}      # old versions did not store training a...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `padded_vocab_size`

Occurrences: 1

Context: ...rs(ds_args))          config.vocab_size = ds_args.padded_vocab_size         config.n_positions = ds_args.max_position...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `param_name`

Occurrences: 2

Context: ....startswith("input") else "ln_2"                  param_name = "weight" if weight_or_bias == "layer_norm_weigh...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the pre-trained model.",     )     args = parser.parse_args()      # Extract the basename.     basename = os....

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `path_to_checkpoint`

Occurrences: 6

Context: ...n="store_true")     parser.add_argument(         "path_to_checkpoint",         type=str,         help="Path to the che...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `pos_embeddings`

Occurrences: 4

Context: ...rd_embeddings      # The position embeddings.     pos_embeddings = embeddings["position_embeddings"]["weight"]    ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...tion embeddings.     pos_embeddings = embeddings["position_embeddings"]["weight"]     # Read the causal mask dimension ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `pprint`

Occurrences: 4

Context: ...izes are already in the checkpoint         # from pprint import pprint         # pprint(vars(ds_args))    ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `print_checkpoint_structure`

Occurrences: 1

Context: ...he structure of converted state dict.     if args.print_checkpoint_structure:         recursive_print(None, output_state_dict)...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `pytorch_dict`

Occurrences: 2

Context: ....open("release/mp_rank_00/model_optim_rng.pt") as pytorch_dict:                 input_state_dict = torch.load(py...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... output_checkpoint_file = os.path.join(basename, "pytorch_model.bin")     print(f'Saving checkpoint to "{output_c...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `query_key_value`

Occurrences: 4

Context: ...         elif (             op_name == "attention.query_key_value" or op_name == "self_attention.query_key_value"  ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `recursive_print`

Occurrences: 3

Context: ...###########################################   def recursive_print(name, val, spaces=0):     # Format the message.  ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...ivation_function=activation_function,             resid_pdrop=0.1,             embd_pdrop=0.1,             attn...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ig to file.     print("Saving config")     config.save_pretrained(basename)      # Save tokenizer based on args    ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `saved_shape`

Occurrences: 4

Context: ...[num_heads * hidden_size * num_splits, :]         saved_shape = (num_heads, hidden_size, num_splits) + input_sh...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...           summary_first_dropout=0.1,             scale_attn_weights=True,             use_cache=True,             bos...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `self_attention`

Occurrences: 8

Context: ...     "attention.dense": ".attn.c_proj.",         "self_attention.dense": ".attn.c_proj.",         "self_attention....

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...enizer.save_pretrained(basename)      # Store the state_dict to file.     output_checkpoint_file = os.path.joi...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `store_true`

Occurrences: 1

Context: ..._argument("--print-checkpoint-structure", action="store_true")     parser.add_argument(         "path_to_check...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `summary_activation`

Occurrences: 1

Context: ...",             summary_use_proj=True,             summary_activation=None,             summary_proj_to_labels=True,   ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `summary_first_dropout`

Occurrences: 1

Context: ...         summary_proj_to_labels=True,             summary_first_dropout=0.1,             scale_attn_weights=True,        ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 1

Context: ...             summary_activation=None,             summary_proj_to_labels=True,             summary_first_dropout=0.1,     ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ...,             initializer_range=0.02,             summary_type="cls_index",             summary_use_proj=True,  ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `summary_use_proj`

Occurrences: 1

Context: ...            summary_type="cls_index",             summary_use_proj=True,             summary_activation=None,       ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...kenizer.from_pretrained(tokenizer_model_name)     tokenizer_class = type(tokenizer).__name__     config.tokenizer_c...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `tokenizer_model_name`

Occurrences: 4

Context: ...tokenizer_type == "GPT2BPETokenizer":             tokenizer_model_name = "openai-community/gpt2"         elif tokenizer_...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `tokenizer_name_or_path`

Occurrences: 1

Context: ...omHF":             tokenizer_model_name = ds_args.tokenizer_name_or_path         else:             raise ValueError(f"Unre...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `tokenizer_type`

Occurrences: 6

Context: ...issues/13906)     if ds_args is not None:         tokenizer_type = ds_args.tokenizer_type         if tokenizer_typ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `torch`

Occurrences: 15

Context: ...gparse import os import re import zipfile  import torch  from transformers import AutoTokenizer, GPT2Conf...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...atron-LM # PYTHONPATH=/tmp/Megatron-LM python src/transformers/models/megatron_gpt2/convert_megatron_gpt2_checkp...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...             scale_attn_weights=True,             use_cache=True,             bos_token_id=50256,            ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...t         # pprint(vars(ds_args))          config.vocab_size = ds_args.padded_vocab_size         config.n_posi...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `weight_or_bias`

Occurrences: 19

Context: ...up(2)         # Is it a weight or a bias?         weight_or_bias = m.group(3)         # The name of the layer.    ...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...ct = torch.load(pytorch_dict, map_location="cpu", weights_only=True)     else:         input_state_dict = torch....

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ...= lm["embedding"]      # The word embeddings.     word_embeddings = embeddings["word_embeddings"]["weight"]     # T...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...ed/ #  import argparse import os import re import zipfile  import torch  from transformers import AutoToken...

[View in documentation](convert_megatron_gpt2_checkpoint.py_docs.md)

