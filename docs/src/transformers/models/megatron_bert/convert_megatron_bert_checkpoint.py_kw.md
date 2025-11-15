# Keywords: convert_megatron_bert_checkpoint.py

**File**: `src/transformers/models/megatron_bert/convert_megatron_bert_checkpoint.py`
**Keywords extracted**: 78

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...Create the argument parser.     parser = argparse.ArgumentParser()     parser.add_argument("--print-checkpoint-str...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...rk, e.g., # https://github.com/microsoft/Megatron-DeepSpeed/ then chances are that you need to have that one ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...have to be transposed one more time to be read by HuggingFace BERT.     input_shape = param.size()     if check...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...     output_state_dict["cls.predictions.transform.LayerNorm.weight"] = lm_head["layernorm.weight"]     output...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `Megatron`

Occurrences: 13

Context: ...ou need to tell python where to find the clone of Megatron-LM, e.g.: # # cd /tmp # git clone https://github....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `MegatronBertConfig`

Occurrences: 3

Context: ...t zipfile  import torch  from transformers import MegatronBertConfig   ###############################################...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...version script you're getting an exception: #     ModuleNotFoundError: No module named 'megatron.model.enums' # you nee...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...for backward compatibility     print(f'Extracting PyTorch state dictionary from "{args.path_to_checkpoint}"...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `ZipFile`

Occurrences: 1

Context: ...checkpoint.endswith(".zip"):         with zipfile.ZipFile(args.path_to_checkpoint, "r") as checkpoint:     ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--print-checkpoint-structure", action="store_tru...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ath, i.e., /path/to/Megatron-DeepSpeed/ #  import argparse import os import re import zipfile  import torch ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `attention_qkv_weight`

Occurrences: 8

Context: ...ep track of the attention/query/value tensor.     attention_qkv_weight = None      # Extract the layers.     for key, va...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `binary_head`

Occurrences: 4

Context: ...   # The classifier from Megatron (for MLNI).     binary_head = model["binary_head"]      # Store the classifie...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `checkpoint_version`

Occurrences: 9

Context: ...", val)   def fix_query_key_value_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permu...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `config_file`

Occurrences: 3

Context: ... checkpoint")     parser.add_argument(         "--config_file",         default="",         type=str,         h...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `convert_megatron_bert_checkpoint`

Occurrences: 1

Context: ...n-LM python src/transformers/models/megatron_bert/convert_megatron_bert_checkpoint.py ... # # if you already have it cloned elsewher...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `convert_megatron_checkpoint`

Occurrences: 2

Context: ...###########################################   def convert_megatron_checkpoint(args, input_state_dict, config):     # The conver...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `ds_args`

Occurrences: 12

Context: ...   # old versions did not store training args     ds_args = input_state_dict.get("args", None)     if ds_ar...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `ffn_hidden_size`

Occurrences: 2

Context: ..._heads         config.intermediate_size = ds_args.ffn_hidden_size if "ffn_hidden_size" in ds_args else 4 * ds_args....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...ate_dict["bert.encoder.ln.weight"] = transformer["final_layernorm.weight"]     output_state_dict["bert.encoder.ln.b...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `fix_query_key_value_ordering`

Occurrences: 3

Context: ...e())     else:         print(msg, ":", val)   def fix_query_key_value_ordering(param, checkpoint_version, num_splits, num_heads,...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...l()     else:         config = MegatronBertConfig.from_json_file(args.config_file)      # Convert.     print("Conv...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout of param tensor to [num_s...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `hidden_size_per_head`

Occurrences: 3

Context: ...tention_heads     # The hidden_size per head.     hidden_size_per_head = config.hidden_size // heads     # Megatron-LM c...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...one more time to be read by HuggingFace BERT.     input_shape = param.size()     if checkpoint_version == 1.0: ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `input_state_dict`

Occurrences: 9

Context: ...#########   def convert_megatron_checkpoint(args, input_state_dict, config):     # The converted output model.     o...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...eads = ds_args.num_attention_heads         config.intermediate_size = ds_args.ffn_hidden_size if "ffn_hidden_size" in...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `k_bias`

Occurrences: 2

Context: ...hidden_size : 1 * config.hidden_size]             k_bias = out_val[1 * config.hidden_size : 2 * config.hid...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...model"]     # The language model.     lm = model["language_model"]     # The embeddings.     embeddings = lm["embe...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ... break          # The index of the layer.         layer_idx = int(m.group(1))         # The name of the opera...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `layer_name`

Occurrences: 9

Context: ...roup(3)          # The name of the layer.         layer_name = f"bert.encoder.layer.{layer_idx}"          # Fo...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `layer_re`

Occurrences: 2

Context: ...er"]      # The regex to extract layer names.     layer_re = re.compile(r"layers\.(\d+)\.([a-z0-9_.]+)\.([a-...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...      # The LM head from Megatron (for RACE).     lm_head = model["lm_head"]      # The transform matrix.  ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `ln_name`

Occurrences: 2

Context: ...    if op_name.endswith("layernorm"):             ln_name = "attention.ln" if op_name.startswith("input") e...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...      input_state_dict = torch.load(pytorch_dict, map_location="cpu", weights_only=True)     else:         input...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...b_size = ds_args.padded_vocab_size         config.max_position_embeddings = ds_args.max_position_embeddings         config....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `megatron_bert`

Occurrences: 1

Context: ...H=/tmp/Megatron-LM python src/transformers/models/megatron_bert/convert_megatron_bert_checkpoint.py ... # # if yo...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `megatron_to_transformers`

Occurrences: 2

Context: ...he simple map of names for "automated" rules.     megatron_to_transformers = {         "attention.dense": ".attention.output...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `model_optim_rng`

Occurrences: 1

Context: ...         with checkpoint.open("release/mp_rank_00/model_optim_rng.pt") as pytorch_dict:                 input_state...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...hidden_layers = ds_args.num_layers         config.num_attention_heads = ds_args.num_attention_heads         config.inte...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...e_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout of param ten...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ....hidden_size = ds_args.hidden_size         config.num_hidden_layers = ds_args.num_layers         config.num_attention...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...n_size         config.num_hidden_layers = ds_args.num_layers         config.num_attention_heads = ds_args.num_...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `num_splits`

Occurrences: 6

Context: ...ery_key_value_ordering(param, checkpoint_version, num_splits, num_heads, hidden_size):     # Permutes layout o...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `op_name`

Occurrences: 8

Context: ...(1))         # The name of the operation.         op_name = m.group(2)         # Is it a weight or a bias? ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `out_name`

Occurrences: 2

Context: ...weight_or_bias in ["weight", "bias"]:             out_name = megatron_to_transformers[op_name]             o...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `out_val`

Occurrences: 6

Context: ...ert attention_qkv_weight is None, ""              out_val = fix_query_key_value_ordering(val, checkpoint_ve...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `output_checkpoint_file`

Occurrences: 3

Context: ...asename)      # Store the state_dict to file.     output_checkpoint_file = os.path.join(basename, "pytorch_model.bin")    ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `output_state_dict`

Occurrences: 28

Context: ...t, config):     # The converted output model.     output_state_dict = {}      # old versions did not store training a...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `padded_vocab_size`

Occurrences: 1

Context: ...okenizer_type         config.vocab_size = ds_args.padded_vocab_size         config.max_position_embeddings = ds_args....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the pre-trained model.",     )     args = parser.parse_args()      # Extract the basename.     basename = os....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `path_to_checkpoint`

Occurrences: 6

Context: ...e", action="store_true")     parser.add_argument("path_to_checkpoint", type=str, help="Path to the ZIP file containing...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `pos_embeddings`

Occurrences: 4

Context: ...rd_embeddings      # The position embeddings.     pos_embeddings = embeddings["position_embeddings"]["weight"]    ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...tion embeddings.     pos_embeddings = embeddings["position_embeddings"]["weight"]     assert pos_embeddings.size(0) == ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `pprint`

Occurrences: 4

Context: ...izes are already in the checkpoint         # from pprint import pprint         # pprint(vars(ds_args))    ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `print_checkpoint_structure`

Occurrences: 1

Context: ...he structure of converted state dict.     if args.print_checkpoint_structure:         recursive_print(None, output_state_dict)...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `pytorch_dict`

Occurrences: 2

Context: ....open("release/mp_rank_00/model_optim_rng.pt") as pytorch_dict:                 input_state_dict = torch.load(py...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... output_checkpoint_file = os.path.join(basename, "pytorch_model.bin")     print(f'Saving checkpoint to "{output_c...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `q_bias`

Occurrences: 2

Context: ...r_head)             # Split the bias.             q_bias = out_val[0 * config.hidden_size : 1 * config.hid...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `query_key_value`

Occurrences: 4

Context: ...         elif (             op_name == "attention.query_key_value" or op_name == "self_attention.query_key_value"  ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `recursive_print`

Occurrences: 3

Context: ...###########################################   def recursive_print(name, val, spaces=0):     # Format the message.  ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ig to file.     print("Saving config")     config.save_pretrained(basename)      # Store the state_dict to file.   ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `saved_shape`

Occurrences: 4

Context: ...[num_heads * hidden_size * num_splits, :]         saved_shape = (num_heads, hidden_size, num_splits) + input_sh...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `self_attention`

Occurrences: 3

Context: ...tion.dense": ".attention.output.dense.",         "self_attention.dense": ".attention.output.dense.",         "mlp....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `seq_relationship`

Occurrences: 2

Context: ... Store the classifier.     output_state_dict["cls.seq_relationship.weight"] = binary_head["weight"]     output_state...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...config.save_pretrained(basename)      # Store the state_dict to file.     output_checkpoint_file = os.path.joi...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `store_true`

Occurrences: 1

Context: ..._argument("--print-checkpoint-structure", action="store_true")     parser.add_argument("path_to_checkpoint", t...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `token_type_embeddings`

Occurrences: 1

Context: ...mbeddings.     output_state_dict["bert.embeddings.token_type_embeddings.weight"] = tokentype_embeddings      # The transf...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `tokenizer_type`

Occurrences: 2

Context: ...t         # pprint(vars(ds_args))          config.tokenizer_type = ds_args.tokenizer_type         config.vocab_siz...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `tokentype_embeddings`

Occurrences: 3

Context: ..._embeddings      # The token-type embeddings.     tokentype_embeddings = embeddings["tokentype_embeddings"]["weight"]   ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `torch`

Occurrences: 5

Context: ...gparse import os import re import zipfile  import torch  from transformers import MegatronBertConfig   ##...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...atron-LM # PYTHONPATH=/tmp/Megatron-LM python src/transformers/models/megatron_bert/convert_megatron_bert_checkp...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `v_bias`

Occurrences: 2

Context: ...hidden_size : 2 * config.hidden_size]             v_bias = out_val[2 * config.hidden_size : 3 * config.hid...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...izer_type = ds_args.tokenizer_type         config.vocab_size = ds_args.padded_vocab_size         config.max_po...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `weight_or_bias`

Occurrences: 6

Context: ...up(2)         # Is it a weight or a bias?         weight_or_bias = m.group(3)          # The name of the layer.   ...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `weights_only`

Occurrences: 2

Context: ...ct = torch.load(pytorch_dict, map_location="cpu", weights_only=True)     else:         input_state_dict = torch....

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ...= lm["embedding"]      # The word embeddings.     word_embeddings = embeddings["word_embeddings"]["weight"]     # T...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...ed/ #  import argparse import os import re import zipfile  import torch  from transformers import MegatronB...

[View in documentation](convert_megatron_bert_checkpoint.py_docs.md)

