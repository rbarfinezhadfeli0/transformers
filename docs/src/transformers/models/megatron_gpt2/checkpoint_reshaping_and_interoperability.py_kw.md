# Keywords: checkpoint_reshaping_and_interoperability.py

**File**: `src/transformers/models/megatron_gpt2/checkpoint_reshaping_and_interoperability.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ckpoint_path)   def main():     parser = argparse.ArgumentParser()     parser = add_checkpointing_args(parser)    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ackaging import version  from transformers import AutoTokenizer, GPT2Config from transformers.modeling_utils impo...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `HuggingFace`

Occurrences: 6

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `Megatron`

Occurrences: 30

Context: ..., type=str, default=None, help="Base directory of Megatron repository")     parser.add_argument(         "--...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `NVIDIA`

Occurrences: 5

Context: ..., :] for compatibility with later versions     of NVIDIA Megatron-LM. The inverse operation is performed i...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `SimpleNamespace`

Occurrences: 1

Context: ...ron_args["openai_gelu"] = True      margs = types.SimpleNamespace()     for k, v in megatron_args.items():         ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...None)     if megatron_args is None:         raise ValueError(             "Megatron-LM checkpoint does not con...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `WEIGHTS_INDEX_NAME`

Occurrences: 2

Context: ...PT2Config from transformers.modeling_utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from transformers.utils import chec...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `_vocab_size_with_padding`

Occurrences: 3

Context: ...from megatron.training.tokenizer.tokenizer import _vocab_size_with_padding         else:             from megatron.tokenizer...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `activation_function`

Occurrences: 9

Context: ...   if megatron_args.bias_gelu_fusion:             activation_function = "gelu_fast"         elif megatron_args.openai_g...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `add_argument`

Occurrences: 13

Context: ...   def add_checkpointing_args(parser):     parser.add_argument("--megatron-path", type=str, default=None, help="...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `add_checkpointing_args`

Occurrences: 2

Context: ...rmers.utils import check_torch_load_is_safe   def add_checkpointing_args(parser):     parser.add_argument("--megatron-path...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `add_megatron_checkpoint_args`

Occurrences: 2

Context: ...re", action="store_true")     return parser   def add_megatron_checkpoint_args(parser):     parser.add_argument(         "--targ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `add_transformers_checkpoint_args`

Occurrences: 2

Context: ...kpoint."         ),     )     return parser   def add_transformers_checkpoint_args(parser):     parser.add_argument(         "--toke...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `argparse`

Occurrences: 5

Context: ...ions and # limitations under the License.  import argparse import importlib.util import json import os impor...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ... resid_pdrop=0.1,         embd_pdrop=0.1,         attn_pdrop=0.1,         layer_norm_epsilon=1e-5,         ini...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `bias_gelu_fusion`

Occurrences: 4

Context: ...gatron_args is not None:         if megatron_args.bias_gelu_fusion:             activation_function = "gelu_fast"   ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ttn_weights=True,         use_cache=True,         bos_token_id=vocab_size - 1,         eos_token_id=vocab_size -...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `c_attn`

Occurrences: 6

Context: ...formers layers to split across tp ranks     "attn.c_attn.weight",     "attn.c_attn.bias",     "attn.c_proj...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `c_fc`

Occurrences: 3

Context: ...: ".attn.c_proj.",     "mlp.dense_h_to_4h": ".mlp.c_fc.",     "mlp.dense_4h_to_h": ".mlp.c_proj.", } tra...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `c_proj`

Occurrences: 7

Context: ...to_transformers = {     "attention.dense": ".attn.c_proj.",     "self_attention.dense": ".attn.c_proj.",  ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ... Insert a tensor of 1x1xDxD bias.                 causal_mask = torch.tril(torch.ones((n_positions, n_positions...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 5

Context: ...NAME, WEIGHTS_NAME from transformers.utils import check_torch_load_is_safe   def add_checkpointing_args(parser):     parser....

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `checkpoint_dir`

Occurrences: 11

Context: ...model_parallel_size == 1:                         checkpoint_dir = f"mp_rank_{j:02d}_{k:03d}"                     ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `checkpoint_name`

Occurrences: 7

Context: ...else f"mp_rank_{i:02d}_{pp_rank:03d}"         for checkpoint_name in ["model_optim_rng.pt", "model_rng.pt"]:       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `checkpoint_path`

Occurrences: 7

Context: ...  for i in range(1, num_checkpoints + 1):         checkpoint_path = os.path.join(path, f"pytorch_model-{i:05d}-of-{...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `checkpoint_version`

Occurrences: 13

Context: ...sformers_fix_query_key_value_ordering(     param, checkpoint_version, num_splits, num_heads, hidden_size ):     """   ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...    initializer_range=0.02,         summary_type="cls_index",         summary_use_proj=True,         summary_...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `convert_checkpoint_from_megatron_to_transformers`

Occurrences: 4

Context: ... repository")     parser.add_argument(         "--convert_checkpoint_from_megatron_to_transformers",         action="store_true",         help=(    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `convert_checkpoint_from_transformers_to_megatron`

Occurrences: 2

Context: ...ex located at {save_index_file}."         )   def convert_checkpoint_from_transformers_to_megatron(args):     """     Convert a checkpoint from Hugg...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `correct_bias`

Occurrences: 1

Context: ...            "weight_decay": 0.0,                 "correct_bias": False,                 "params": [],           ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `current_chunk`

Occurrences: 2

Context: ....bin")         check_torch_load_is_safe()         current_chunk = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `current_shape`

Occurrences: 4

Context: ...[num_heads * hidden_size * num_splits, :]         current_shape = (num_splits, num_heads, hidden_size) + input_sh...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `data_parallel_size`

Occurrences: 1

Context: ...rgs.target_pipeline_model_parallel_size,         "data_parallel_size": args.target_data_parallel_size,         "make_v...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `dictionary`

Occurrences: 2

Context: ...ct_by_path(d, path):     """     Get element from dictionary by path. If element is not present, recursively a...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `dummy_optim_state_dict`

Occurrences: 4

Context: ...e", dtype)      # save dummy optim state dict     dummy_optim_state_dict = {}     dummy_optim_state_dict["optimizer"] = { ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...vation_function,         resid_pdrop=0.1,         embd_pdrop=0.1,         attn_pdrop=0.1,         layer_norm_e...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...rue,         bos_token_id=vocab_size - 1,         eos_token_id=vocab_size - 1,         architectures=["GPT2LMHea...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `exist_ok`

Occurrences: 4

Context: ...e script      """     os.makedirs(args.save_path, exist_ok=True)     # Search in directory above this     sy...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `ffn_hidden_size`

Occurrences: 2

Context: ...um_attention_heads,         n_inner=megatron_args.ffn_hidden_size,         activation_function=activation_function,...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `filename_to_tensors`

Occurrences: 1

Context: ... index = None     for tensors in state_dict_split.filename_to_tensors.values():         shards = {tensor: state_dict[te...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `final_layernorm`

Occurrences: 3

Context: ...t_state_dict["transformer.ln_f.weight"] = params["final_layernorm.weight"].to(dtype)     output_state_dict["transfo...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `find_spec`

Occurrences: 1

Context: ...atron_path)      megatron_exists = importlib.util.find_spec("megatron") is not None     if megatron_exists:  ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rgs.tokenizer_name      tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)     tokenizer_class = type(tokeni...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `full_word_embed`

Occurrences: 4

Context: ...  if orig_vocab_size > padded_vocab_size:         full_word_embed = word_embedding[0:padded_vocab_size, :]     # Ex...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `gelu_fast`

Occurrences: 2

Context: ...s_gelu_fusion:             activation_function = "gelu_fast"         elif megatron_args.openai_gelu:         ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `gelu_new`

Occurrences: 4

Context: ...s.openai_gelu:             activation_function = "gelu_new"         else:             activation_function = ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `get_element_from_dict_by_path`

Occurrences: 12

Context: ...ppend(state_dict)     return tp_state_dicts   def get_element_from_dict_by_path(d, path):     """     Get element from dictionary...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `get_megatron_sharded_states`

Occurrences: 3

Context: ...update(current_chunk)     return state_dict   def get_megatron_sharded_states(args, tp_size, pp_size, pp_rank):     """     Get...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...param, checkpoint_version, num_splits, num_heads, hidden_size ):     """     Permutes layout of param tensor to...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `hidden_size_per_head`

Occurrences: 6

Context: ...config.n_head     # The hidden_size per head.     hidden_size_per_head = config.n_embd // config.n_head     n_positions ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort re import sys import types  import torch from huggingface_hub import split_torch_state_dict_into_shards from pa...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `importlib.util`

Occurrences: 2

Context: ...ations under the License.  import argparse import importlib.util import json import os import re import sys import...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `info`

Occurrences: 1

Context: ...ne, output_state_dict)      # Add tokenizer class info to config     # see https://github.com/huggingfac...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...rop=0.1,         layer_norm_epsilon=1e-5,         initializer_range=0.02,         summary_type="cls_index",         s...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...startswith("ln"):                     out_name = "input_layernorm" if op_name.endswith("1") else "post_attention_la...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...size (int): the hidden size per head     """      input_shape = param.size()     if checkpoint_version == 1.0: ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `is_sharded`

Occurrences: 1

Context: ...r] for tensor in tensors}     if state_dict_split.is_sharded:         index = {             "metadata": state_...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `json`

Occurrences: 2

Context: ...se.  import argparse import importlib.util import json import os import re import sys import types  impo...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...m_dict_by_path(         tp_state_dicts[0], "model.language_model.embedding.position_embeddings.weight"     )     o...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `latest_checkpointed_iteration`

Occurrences: 1

Context: ... tracker_filepath = os.path.join(args.save_path, "latest_checkpointed_iteration.txt")     with open(tracker_filepath, "w") as f: ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...            # The index of the layer.             layer_idx = int(m.group(1)) + pp_rank * num_layers         ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layer_name`

Occurrences: 22

Context: ...             # The name of the layer.             layer_name = f"transformer.h.{layer_idx}"              if op...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ...  embd_pdrop=0.1,         attn_pdrop=0.1,         layer_norm_epsilon=1e-5,         initializer_range=0.02,         sum...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layer_offset`

Occurrences: 2

Context: ...rgs.target_pipeline_model_parallel_size):         layer_offset = pp_rank * num_layers         if pp_rank > 0:   ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layer_re`

Occurrences: 4

Context: ...oat32     # The regex to extract layer names.     layer_re = re.compile(r"layers\.(\d+)\.([a-z0-9_.]+)\.([a-...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `layers_to_copy`

Occurrences: 2

Context: ...   pp_layer_id = layer + layer_offset             layers_to_copy = [                 layer_name for layer_name in ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...rint("Converting LM head")     output_state_dict["lm_head.weight"] = word_embeddings.to(dtype)      # It sh...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `ln_f`

Occurrences: 3

Context: ...0], str(path))     output_state_dict["transformer.ln_f.weight"] = params["final_layernorm.weight"].to(dt...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `ln_name`

Occurrences: 2

Context: ...if op_name.endswith("layernorm"):                 ln_name = "ln_1" if op_name.startswith("input") else "ln_...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `load_path`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--load_path",         type=str,         required=True,       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `make_vocab_size_divisible_by`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--make_vocab_size_divisible_by",         type=int,         default=128,         ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `map_location`

Occurrences: 4

Context: ...      current_chunk = torch.load(checkpoint_path, map_location="cpu", weights_only=True)         state_dict.upda...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `masked_bias`

Occurrences: 4

Context: ...sk                  # Insert a "dummy" tensor for masked_bias.                 masked_bias = torch.tensor(-1e4,...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ize=vocab_size,         n_positions=megatron_args.max_position_embeddings,         n_embd=megatron_args.hidden_size,       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `max_shard_size`

Occurrences: 8

Context: ...     ),     )     parser.add_argument(         "--max_shard_size",         type=str,         default="10GB",      ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron.core`

Occurrences: 1

Context: ... is not None     if megatron_exists:         from megatron.core import package_info          if version.parse(pac...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron.tokenizer.tokenizer`

Occurrences: 1

Context: ..._size_with_padding         else:             from megatron.tokenizer.tokenizer import _vocab_size_with_padding      else:       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron.training.tokenizer.tokenizer`

Occurrences: 1

Context: ...on__) >= version.parse("0.6.0"):             from megatron.training.tokenizer.tokenizer import _vocab_size_with_padding         else:    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron_args`

Occurrences: 23

Context: ..._path, map_location="cpu", weights_only=True)     megatron_args = state_dict.get("args", None)     if megatron_ar...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron_exists`

Occurrences: 2

Context: ...      sys.path.insert(0, args.megatron_path)      megatron_exists = importlib.util.find_spec("megatron") is not Non...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron_path`

Occurrences: 2

Context: ....dirname(__file__), os.path.pardir)))     if args.megatron_path is not None:         sys.path.insert(0, args.mega...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron_to_transformers`

Occurrences: 4

Context: ... # The simple map of names for "automated" rules. megatron_to_transformers = {     "attention.dense": ".attn.c_proj.",     "...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `megatron_to_transformers_fix_query_key_value_ordering`

Occurrences: 3

Context: ...e())     else:         print(msg, ":", val)   def megatron_to_transformers_fix_query_key_value_ordering(     param, checkpoint_version, num_splits, num_h...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `merge_transformers_sharded_states`

Occurrences: 2

Context: ...= param.view(*input_shape)     return param   def merge_transformers_sharded_states(path, num_checkpoints):     """     Merge sharded...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `model_optim_rng`

Occurrences: 2

Context: ...}_{pp_rank:03d}"         for checkpoint_name in ["model_optim_rng.pt", "model_rng.pt"]:             checkpoint_path...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `model_rng`

Occurrences: 2

Context: ...   for checkpoint_name in ["model_optim_rng.pt", "model_rng.pt"]:             checkpoint_path = os.path.join(...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...mport AutoTokenizer, GPT2Config from transformers.modeling_utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from tran...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `mp_rank_`

Occurrences: 6

Context: ...for i in range(tp_size):         sub_dir_name = f"mp_rank_{i:02d}" if pp_size == 1 else f"mp_rank_{i:02d}_{p...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `n_embd`

Occurrences: 4

Context: ...ns=megatron_args.max_position_embeddings,         n_embd=megatron_args.hidden_size,         n_layer=megatr...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `n_head`

Occurrences: 6

Context: ...        n_layer=megatron_args.num_layers,         n_head=megatron_args.num_attention_heads,         n_inne...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...n_head=megatron_args.num_attention_heads,         n_inner=megatron_args.ffn_hidden_size,         activation...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `n_layer`

Occurrences: 4

Context: ...        n_embd=megatron_args.hidden_size,         n_layer=megatron_args.num_layers,         n_head=megatron...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `n_positions`

Occurrences: 8

Context: ...PT2Config(         vocab_size=vocab_size,         n_positions=megatron_args.max_position_embeddings,         n_...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...ron_args.num_layers,         n_head=megatron_args.num_attention_heads,         n_inner=megatron_args.ffn_hidden_size,  ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_checkpoints`

Occurrences: 6

Context: ...ram   def merge_transformers_sharded_states(path, num_checkpoints):     """     Merge sharded checkpoints from tran...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_heads`

Occurrences: 17

Context: ...ering(     param, checkpoint_version, num_splits, num_heads, hidden_size ):     """     Permutes layout of pa...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ions = config.n_positions     num_layers = config.num_hidden_layers // pp_size      for pp_rank in range(pp_size):   ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...n_args.hidden_size,         n_layer=megatron_args.num_layers,         n_head=megatron_args.num_attention_heads...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `num_splits`

Occurrences: 17

Context: ...ey_value_ordering(     param, checkpoint_version, num_splits, num_heads, hidden_size ):     """     Permutes l...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `op_name`

Occurrences: 21

Context: ...         # The name of the operation.             op_name = m.group(2)             # Is it a weight or a bi...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `openai_gelu`

Occurrences: 4

Context: ...function = "gelu_fast"         elif megatron_args.openai_gelu:             activation_function = "gelu_new"    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `orig_vocab_size`

Occurrences: 8

Context: ...ded_vocab_size         if getattr(megatron_args, "orig_vocab_size", None) is None         else megatron_args.orig_v...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `out_name`

Occurrences: 12

Context: ... elif weight_or_bias == "weight":                 out_name = megatron_to_transformers[op_name]              ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `out_val`

Occurrences: 6

Context: ...attn.masked_bias"] = masked_bias                  out_val = megatron_to_transformers_fix_query_key_value_or...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `out_word_embed`

Occurrences: 3

Context: ... # Split into new tensor model parallel sizes     out_word_embed = torch.chunk(full_word_embed, args.target_tensor...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `output_state_dict`

Occurrences: 29

Context: ...    architectures=["GPT2LMHeadModel"],     )      output_state_dict = {}      checkpoint_version = state_dict.get("ch...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `package_info`

Occurrences: 2

Context: ...egatron_exists:         from megatron.core import package_info          if version.parse(package_info.__version_...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...ub import split_torch_state_dict_into_shards from packaging import version  from transformers import AutoToke...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `padded_vocab_size`

Occurrences: 8

Context: ...elu_new"     vocab_size = (         megatron_args.padded_vocab_size         if getattr(megatron_args, "orig_vocab_siz...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `padding_size`

Occurrences: 2

Context: ...elif orig_vocab_size < padded_vocab_size:         padding_size = padded_vocab_size - orig_vocab_size         ful...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `param_groups`

Occurrences: 1

Context: ...dict["optimizer"] = {         "step": 0,         "param_groups": [             {                 "lr": 0.0,     ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `params_dict`

Occurrences: 6

Context: ..._tensor_model_parallel_size):                     params_dict = get_element_from_dict_by_path(output_state_dict...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `params_dtype`

Occurrences: 1

Context: ...        dtype = torch.float32     setattr(margs, "params_dtype", dtype)      # save dummy optim state dict     d...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...formers_checkpoint_args(parser)     args = parser.parse_args()     if args.convert_checkpoint_from_megatron_to...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `path`

Occurrences: 39

Context: ...args(parser):     parser.add_argument("--megatron-path", type=str, default=None, help="Base directory of...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pipeline_model_parallel_size`

Occurrences: 2

Context: ...r_model_parallel_size     pp_size = megatron_args.pipeline_model_parallel_size     dtype = torch.float32     # The regex to extr...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pos_emb_dict`

Occurrences: 2

Context: ...(args.target_tensor_model_parallel_size):         pos_emb_dict = get_element_from_dict_by_path(             outp...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pos_embedding`

Occurrences: 2

Context: ...layer     print("converting embedding layer")     pos_embedding = state_dict["transformer.wpe.weight"].to(dtype) ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ... # Convert and store the position embeddings.     position_embeddings = get_element_from_dict_by_path(         tp_state...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `possible_sub_dirs`

Occurrences: 2

Context: ...ict     sub_dirs = os.listdir(args.load_path)     possible_sub_dirs = ["mp_rank_00", "mp_rank_00_000"]     for sub_di...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ... "input_layernorm" if op_name.endswith("1") else "post_attention_layernorm"                     layer_name = f"layers.{layer...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pp_layer_id`

Occurrences: 2

Context: ...      for layer in range(num_layers):             pp_layer_id = layer + layer_offset             layers_to_copy...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pp_rank`

Occurrences: 14

Context: ...t_megatron_sharded_states(args, tp_size, pp_size, pp_rank):     """     Get sharded checkpoints from NVIDIA...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pp_size`

Occurrences: 9

Context: ...   def get_megatron_sharded_states(args, tp_size, pp_size, pp_rank):     """     Get sharded checkpoints fr...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `print_checkpoint_structure`

Occurrences: 2

Context: ...he structure of converted state dict.     if args.print_checkpoint_structure:         recursive_print(None, output_state_dict)...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ...):         checkpoint_path = os.path.join(path, f"pytorch_model-{i:05d}-of-{num_checkpoints:05d}.bin")         ch...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `query_key_value`

Occurrences: 10

Context: ...yers to merge across tp ranks     "self_attention.query_key_value.weight",     "self_attention.query_key_value.bias...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `recursive_print`

Occurrences: 4

Context: ..."mlp.c_fc.bias",     "mlp.c_proj.weight", ]   def recursive_print(name, val, spaces=0):     """     Recursively pri...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `release_dir`

Occurrences: 4

Context: ...     # create `release` dir in args.load_path     release_dir = os.path.join(args.save_path, "release")     os....

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ... activation_function=activation_function,         resid_pdrop=0.1,         embd_pdrop=0.1,         attn_pdrop=0...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `save_index_file`

Occurrences: 3

Context: ...rgs.save_path, WEIGHTS_NAME)}")     else:         save_index_file = os.path.join(args.save_path, WEIGHTS_INDEX_NAME...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `save_path`

Occurrences: 9

Context: ...vert.",     )     parser.add_argument(         "--save_path",         type=str,         required=True,       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ig to file.     print("Saving config")     config.save_pretrained(args.save_path)      # Save tokenizer based on ar...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `saved_shape`

Occurrences: 4

Context: ...[num_heads * hidden_size * num_splits, :]         saved_shape = (num_heads, hidden_size, num_splits) + input_sh...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...=True,         summary_first_dropout=0.1,         scale_attn_weights=True,         use_cache=True,         bos_token_i...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `self_attention`

Occurrences: 9

Context: ... = {     "attention.dense": ".attn.c_proj.",     "self_attention.dense": ".attn.c_proj.",     "mlp.dense_h_to_4h":...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ...filename,         }      # Save the model     for shard_file, shard in shards.items():         torch.save(shar...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...            content = json.dumps(index, indent=2, sort_keys=True) + "\n"             f.write(content)        ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `split_torch_state_dict_into_shards`

Occurrences: 2

Context: ...t types  import torch from huggingface_hub import split_torch_state_dict_into_shards from packaging import version  from transformers ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `state_dict`

Occurrences: 17

Context: ...): the number of checkpoints to merge     """     state_dict = {}     for i in range(1, num_checkpoints + 1): ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `state_dict_split`

Occurrences: 5

Context: ...shard_size.isdigit() else args.max_shard_size     state_dict_split = split_torch_state_dict_into_shards(output_state...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...t_from_megatron_to_transformers",         action="store_true",         help=(             "If True, convert a ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `sub_dir`

Occurrences: 4

Context: ...b_dirs = ["mp_rank_00", "mp_rank_00_000"]     for sub_dir in possible_sub_dirs:         if sub_dir in sub_d...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `sub_dir_name`

Occurrences: 2

Context: ...e_dicts = []     for i in range(tp_size):         sub_dir_name = f"mp_rank_{i:02d}" if pp_size == 1 else f"mp_ra...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `sub_dirs`

Occurrences: 5

Context: ...n-LM checkpoint arguments from the state dict     sub_dirs = os.listdir(args.load_path)     possible_sub_dir...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `summary_activation`

Occurrences: 1

Context: ...ls_index",         summary_use_proj=True,         summary_activation=None,         summary_proj_to_labels=True,       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `summary_first_dropout`

Occurrences: 1

Context: ...one,         summary_proj_to_labels=True,         summary_first_dropout=0.1,         scale_attn_weights=True,         use...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 1

Context: ...oj=True,         summary_activation=None,         summary_proj_to_labels=True,         summary_first_dropout=0.1,         ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ...lon=1e-5,         initializer_range=0.02,         summary_type="cls_index",         summary_use_proj=True,      ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `summary_use_proj`

Occurrences: 1

Context: ...e=0.02,         summary_type="cls_index",         summary_use_proj=True,         summary_activation=None,         su...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `target_data_parallel_size`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--target_data_parallel_size",         type=int,         default=1,         he...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `target_params_dtype`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--target_params_dtype",         type=str,         default="fp32",      ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `target_pipeline_model_parallel_size`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--target_pipeline_model_parallel_size",         type=int,         default=1,         he...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `target_tensor_model_parallel_size`

Occurrences: 14

Context: ...args(parser):     parser.add_argument(         "--target_tensor_model_parallel_size",         type=int,         default=1,         he...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tensor_model_parallel_size`

Occurrences: 2

Context: ...kpoint_version", 0.0)     tp_size = megatron_args.tensor_model_parallel_size     pp_size = megatron_args.pipeline_model_parall...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tensor_parallel_params`

Occurrences: 4

Context: ... k for k, v in megatron_to_transformers.items()}  tensor_parallel_params = [     # megatron-lm layers to merge across tp r...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tensor_to_filename`

Occurrences: 1

Context: ...adata,             "weight_map": state_dict_split.tensor_to_filename,         }      # Save the model     for shard_fi...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tokenizer_class`

Occurrences: 4

Context: ...AutoTokenizer.from_pretrained(tokenizer_name)     tokenizer_class = type(tokenizer).__name__     config.tokenizer_c...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tokenizer_name`

Occurrences: 7

Context: ...args(parser):     parser.add_argument(         "--tokenizer_name",         type=str,         default=None,        ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tokenizer_type`

Occurrences: 1

Context: ...ab_size_divisible_by,         "rank": 0,         "tokenizer_type": "GPT2BPETokenizer",     }      if config.activa...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `torch`

Occurrences: 23

Context: ...port os import re import sys import types  import torch from huggingface_hub import split_torch_state_dic...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tp_rank`

Occurrences: 14

Context: ...from_dict_by_path(                 tp_state_dicts[tp_rank], "model.language_model.embedding.word_embeddings...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tp_size`

Occurrences: 8

Context: ...tate_dict   def get_megatron_sharded_states(args, tp_size, pp_size, pp_rank):     """     Get sharded check...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tp_state_dicts`

Occurrences: 11

Context: ...ank (int): the pipeline parallel rank     """     tp_state_dicts = []     for i in range(tp_size):         sub_dir...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `tracker_filepath`

Occurrences: 2

Context: ...rgs.load_path)      # Saving the tracker file     tracker_filepath = os.path.join(args.save_path, "latest_checkpoint...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...t_into_shards from packaging import version  from transformers import AutoTokenizer, GPT2Config from transformer...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `transformers.modeling_utils`

Occurrences: 1

Context: ...ransformers import AutoTokenizer, GPT2Config from transformers.modeling_utils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from tran...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...tils import WEIGHTS_INDEX_NAME, WEIGHTS_NAME from transformers.utils import check_torch_load_is_safe   def add_checkpo...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `transformers_to_megatron`

Occurrences: 3

Context: ..._fc.",     "mlp.dense_4h_to_h": ".mlp.c_proj.", } transformers_to_megatron = {v[1:-1]: k for k, v in megatron_to_transformer...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `transformers_to_megatron_fix_query_key_value_ordering`

Occurrences: 3

Context: ...= param.view(*input_shape)     return param   def transformers_to_megatron_fix_query_key_value_ordering(     param, checkpoint_version, num_splits, num_h...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `types`

Occurrences: 2

Context: ...import json import os import re import sys import types  import torch from huggingface_hub import split_t...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...out=0.1,         scale_attn_weights=True,         use_cache=True,         bos_token_id=vocab_size - 1,       ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `use_distributed_optimizer`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--use_distributed_optimizer",         action="store_true",         help=(    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `version`

Occurrences: 9

Context: ...orch_state_dict_into_shards from packaging import version  from transformers import AutoTokenizer, GPT2Conf...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...new"         activation_function = "gelu_new"     vocab_size = (         megatron_args.padded_vocab_size      ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `weight_decay`

Occurrences: 1

Context: ...0.0,                 "eps": 0.0,                 "weight_decay": 0.0,                 "correct_bias": False,    ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...etadata": state_dict_split.metadata,             "weight_map": state_dict_split.tensor_to_filename,         } ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `weight_or_bias`

Occurrences: 22

Context: ...          # Is it a weight or a bias?             weight_or_bias = m.group(3)              # The name of the layer...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `weights_only`

Occurrences: 4

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)         state_dict.update(current_chunk)   ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `word_emb_dict`

Occurrences: 2

Context: ...  pos_emb_dict["weight"] = pos_embedding          word_emb_dict = get_element_from_dict_by_path(             outp...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `word_embedding`

Occurrences: 5

Context: ...tate_dict["transformer.wpe.weight"].to(dtype)     word_embedding = state_dict["transformer.wte.weight"].to(dtype) ...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ...     # Convert and store the word embeddings.     word_embeddings = torch.cat(         [             get_element_fr...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

### `word_embeddings_for_head`

Occurrences: 1

Context: ...nt_from_dict_by_path(output_state_dict[i], "model.word_embeddings_for_head")                 params_dict["weight"] = out_wor...

[View in documentation](checkpoint_reshaping_and_interoperability.py_docs.md)

