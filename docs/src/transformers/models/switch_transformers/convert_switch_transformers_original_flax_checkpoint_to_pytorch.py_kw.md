# Keywords: convert_switch_transformers_original_flax_checkpoint_to_pytorch.py

**File**: `src/transformers/models/switch_transformers/convert_switch_transformers_original_flax_checkpoint_to_pytorch.py`
**Keywords extracted**: 112

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 2

Context: ... architecture"             " (e.g. initializing a BertForSequenceClassification model from a FlaxBertForPreTraining model).\n- Th...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `EncDecAttention`

Occurrences: 1

Context: ...tention/",     "/encoder_decoder_attention/": "/1/EncDecAttention/",     "value": "v",     "query": "q",     "key":...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `FlaxBertForPreTraining`

Occurrences: 1

Context: ...zing a BertForSequenceClassification model from a FlaxBertForPreTraining model).\n- This"             f" IS NOT expected i...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `FlaxBertForSequenceClassification`

Occurrences: 1

Context: ...equenceClassification model from a"             " FlaxBertForSequenceClassification model)."         )     else:         logger.warni...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...del"""      try:         import torch     except (ImportError, ModuleNotFoundError):         logger.error(     ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `MlpBlock`

Occurrences: 1

Context: ..._LAYERS": "num_sparse_decoder_layers",     "dense.MlpBlock.activations": "feed_forward_proj", }   def conver...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...ry:         import torch     except (ImportError, ModuleNotFoundError):         logger.error(             "Loading a Fl...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 9

Context: ...l, flax_state):     """Load flax checkpoints in a PyTorch model"""      try:         import torch     excep...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `SelfAttention`

Occurrences: 9

Context: ...MOE_LAYER_NAME_MAPPING = {     "/attention/": "/0/SelfAttention/",     "/self_attention/": "/0/SelfAttention/",  ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `SwitchTransformers`

Occurrences: 2

Context: ...config json file corresponding to the pre-trained SwitchTransformers model. \nThis specifies the"             " model ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `SwitchTransformersConfig`

Occurrences: 3

Context: ... t5x import checkpoints  from transformers import SwitchTransformersConfig, SwitchTransformersForConditionalGeneration from ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `SwitchTransformersForConditionalGeneration`

Occurrences: 2

Context: ...rom transformers import SwitchTransformersConfig, SwitchTransformersForConditionalGeneration from transformers.utils import logging   logger =...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...model_dict[flax_key].shape:                 raise ValueError(                     f"Flax checkpoint seems to b...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--switch_t5x_checkpoint_path",         ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...original repository to JAX/FLAX model."""  import argparse import re  import jax import jax.numpy as jnp imp...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `base_model_prefix`

Occurrences: 7

Context: ... load_model_with_head_into_base_model = (pt_model.base_model_prefix in flax_state) and (         pt_model.base_model_...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `batch_stats`

Occurrences: 2

Context: ...ax_key_tuple[:-1] + ("running_var",)          if "batch_stats" in flax_state:             flax_key = ".".join(f...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `checkpoints`

Occurrences: 4

Context: ...nder the License.  """Convert SwitchTransformersX checkpoints from the original repository to JAX/FLAX model.""...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 3

Context: ..._checkpoint_to_pytorch(     flax_checkpoint_path, config_file, gin_file=None, pytorch_dump_path="./", num_exper...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...ed   ",     )     parser.add_argument(         "--config_name", default=None, type=str, required=False, help="C...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `convert_flax_checkpoint_to_pytorch`

Occurrences: 2

Context: ...ransformersConfig(**args)     return config   def convert_flax_checkpoint_to_pytorch(     flax_checkpoint_path, config_file, gin_file=...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `convert_gin_to_config`

Occurrences: 2

Context: ...pBlock.activations": "feed_forward_proj", }   def convert_gin_to_config(gin_file, num_experts):     # Convert a google st...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `d_ff`

Occurrences: 1

Context: ..._kv",     "EMBED_DIM": "d_model",     "MLP_DIM": "d_ff",     "NUM_SELECTED_EXPERTS": "num_selected_exper...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `d_kv`

Occurrences: 1

Context: ...",     "NUM_HEADS": "num_heads",     "HEAD_DIM": "d_kv",     "EMBED_DIM": "d_model",     "MLP_DIM": "d_f...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...heads",     "HEAD_DIM": "d_kv",     "EMBED_DIM": "d_model",     "MLP_DIM": "d_ff",     "NUM_SELECTED_EXPERT...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `decoder_norm`

Occurrences: 1

Context: ...ed",     "encoder_norm": "final_layer_norm",     "decoder_norm": "final_layer_norm",     "relpos_bias/rel_embedd...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `encoder_decoder_attention`

Occurrences: 1

Context: ...   "/self_attention/": "/0/SelfAttention/",     "/encoder_decoder_attention/": "/1/EncDecAttention/",     "value": "v",     "...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ... seems wrong     "token_embedder": "shared",     "encoder_norm": "final_layer_norm",     "decoder_norm": "final_...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `expert_weihts`

Occurrences: 2

Context: ...   num_experts = s_dict[key].shape[0]             expert_weihts = s_dict[key]             for idx in range(num_ex...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `feed_forward_proj`

Occurrences: 1

Context: ...coder_layers",     "dense.MlpBlock.activations": "feed_forward_proj", }   def convert_gin_to_config(gin_file, num_exp...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... "token_embedder": "shared",     "encoder_norm": "final_layer_norm",     "decoder_norm": "final_layer_norm",     "re...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flatten_dict`

Occurrences: 4

Context: ...import numpy as np from flax.traverse_util import flatten_dict, unflatten_dict from t5x import checkpoints  from...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax`

Occurrences: 7

Context: ...x import jax.numpy as jnp import numpy as np from flax.traverse_util import flatten_dict, unflatten_dict...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax.traverse_util`

Occurrences: 1

Context: ...x import jax.numpy as jnp import numpy as np from flax.traverse_util import flatten_dict, unflatten_dict from t5x impo...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_checkpoint_path`

Occurrences: 3

Context: ...fig   def convert_flax_checkpoint_to_pytorch(     flax_checkpoint_path, config_file, gin_file=None, pytorch_dump_path="....

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_key`

Occurrences: 12

Context: ...flax_key_tuple) in pt_model_dict          # adapt flax_key to prepare for loading from/to base model only   ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_key_tuple`

Occurrences: 27

Context: ...missing_keys = set(pt_model_dict.keys())      for flax_key_tuple, flax_tensor in flax_state_dict.items():         ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_params`

Occurrences: 10

Context: ... flax weights from : {flax_checkpoint_path}")     flax_params = checkpoints.load_t5x_checkpoint(flax_checkpoint...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_state`

Occurrences: 8

Context: ... def load_flax_weights_in_pytorch_model(pt_model, flax_state):     """Load flax checkpoints in a PyTorch model...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_state_dict`

Occurrences: 2

Context: ...p.bfloat16 else params, flax_state         )      flax_state_dict = flatten_dict(flax_state)     pt_model_dict = pt...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_tensor`

Occurrences: 13

Context: ...et(pt_model_dict.keys())      for flax_key_tuple, flax_tensor in flax_state_dict.items():         has_base_mode...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...t all weights to fp32 if the are bf16 since torch.from_numpy can-not handle bf16         # and bf16 is not ful...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  else:         config = SwitchTransformersConfig.from_pretrained(config_file)      pt_model = SwitchTransformersFo...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `from_pt`

Occurrences: 1

Context: ...# should not include what is already done by the `from_pt` argument MOE_LAYER_NAME_MAPPING = {     "/attent...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `gin_file`

Occurrences: 8

Context: ...feed_forward_proj", }   def convert_gin_to_config(gin_file, num_experts):     # Convert a google style confi...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `has_base_model_prefix`

Occurrences: 2

Context: ..., flax_tensor in flax_state_dict.items():         has_base_model_prefix = flax_key_tuple[0] == pt_model.base_model_prefix...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `https`

Occurrences: 3

Context: ...d Flax to be installed. Please see"             " https://pytorch.org/ and https://flax.readthedocs.io/en...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `jax.numpy`

Occurrences: 1

Context: ..."""  import argparse import re  import jax import jax.numpy as jnp import numpy as np from flax.traverse_util...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `key_components`

Occurrences: 8

Context: ...030         for key in pt_model_dict:             key_components = key.split(".")             name = None         ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `key_to_check`

Occurrences: 2

Context: ...ts = key_components[:-3] + [name]                 key_to_check = ".".join(key_components)                 specia...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 5

Context: ...ut": "o",     "pre_self_attention_layer_norm": "0/layer_norm",     "pre_cross_attention_layer_norm": "1/layer_...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `layer_to_block_of_layer`

Occurrences: 5

Context: ... list(s_dict.keys())     for key in keys:         layer_to_block_of_layer = r".*/layers_(\d+)"         new_key = key       ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...s/w/": "router/classifier/",     "logits_dense": "lm_head", }   def rename_keys(s_dict):     # 1. in HF T5,...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `load_base_model_into_model_with_head`

Occurrences: 2

Context: ...k.split(".")[0] for k in pt_model_dict}     )     load_base_model_into_model_with_head = (pt_model.base_model_prefix not in flax_state) ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `load_flax_weights_in_pytorch_model`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_flax_weights_in_pytorch_model(pt_model, flax_state):     """Load flax checkpoin...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `load_model_with_head_into_base_model`

Occurrences: 2

Context: ...e)     pt_model_dict = pt_model.state_dict()      load_model_with_head_into_base_model = (pt_model.base_model_prefix in flax_state) and ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...   unexpected_keys.append(flax_key)      pt_model.load_state_dict(pt_model_dict)      # re-transform missing_keys t...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ditionalGeneration from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `logits_dense`

Occurrences: 1

Context: ...roer/roer_weights/w/": "router/classifier/",     "logits_dense": "lm_head", }   def rename_keys(s_dict):     # 1...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `missing`

Occurrences: 2

Context: ...del_dict}     )      # keep track of unexpected & missing keys     unexpected_keys = []     missing_keys = ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 7

Context: ...ected & missing keys     unexpected_keys = []     missing_keys = set(pt_model_dict.keys())      for flax_key_tup...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 17

Context: ...er_to_block_of_layer = r".*/layers_(\d+)"         new_key = key         if re.match(layer_to_block_of_layer...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...LAYERS": "num_layers",     "NUM_DECODER_LAYERS": "num_decoder_layers",     "NUM_HEADS": "num_heads",     "HEAD_DIM": "...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_experts`

Occurrences: 9

Context: ....keys()):         if "expert" in key:             num_experts = s_dict[key].shape[0]             expert_weihts ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ..._LAYERS": "num_decoder_layers",     "NUM_HEADS": "num_heads",     "HEAD_DIM": "d_kv",     "EMBED_DIM": "d_mod...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ..._TO_CONFIG_MAPPING = {     "NUM_ENCODER_LAYERS": "num_layers",     "NUM_DECODER_LAYERS": "num_decoder_layers",...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_selected_experts`

Occurrences: 1

Context: ...  "MLP_DIM": "d_ff",     "NUM_SELECTED_EXPERTS": "num_selected_experts",     "NUM_ENCODER_SPARSE_LAYERS": "num_sparse_en...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_sparse_decoder_layers`

Occurrences: 1

Context: ...ncoder_layers",     "NUM_DECODER_SPARSE_LAYERS": "num_sparse_decoder_layers",     "dense.MlpBlock.activations": "feed_forward...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_sparse_encoder_layers`

Occurrences: 1

Context: ...ected_experts",     "NUM_ENCODER_SPARSE_LAYERS": "num_sparse_encoder_layers",     "NUM_DECODER_SPARSE_LAYERS": "num_sparse_de...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... import argparse import re  import jax import jax.numpy as jnp import numpy as np from flax.traverse_util...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...  # 2. Convert other classic mappings         for old_key, temp_key in MOE_LAYER_NAME_MAPPING.items():     ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...alse, help="Number of experts")     args = parser.parse_args()     convert_flax_checkpoint_to_pytorch(        ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pre_attention_layer_norm`

Occurrences: 1

Context: ...cross_attention_layer_norm": "1/layer_norm",     "pre_attention_layer_norm": "0/layer_norm",  # previously 1, but seems wron...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pre_cross_attention_layer_norm`

Occurrences: 1

Context: ..._self_attention_layer_norm": "0/layer_norm",     "pre_cross_attention_layer_norm": "1/layer_norm",     "pre_attention_layer_norm":...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pre_mlp_layer_norm`

Occurrences: 2

Context: ...p/", new_key)                 new_key = re.sub(r"/pre_mlp_layer_norm/", r"/1/layer_norm/", new_key)              elif ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pre_self_attention_layer_norm`

Occurrences: 1

Context: ...query": "q",     "key": "k",     "out": "o",     "pre_self_attention_layer_norm": "0/layer_norm",     "pre_cross_attention_layer_...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pt_model`

Occurrences: 21

Context: ...y_info()   def load_flax_weights_in_pytorch_model(pt_model, flax_state):     """Load flax checkpoints in a P...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pt_model_dict`

Occurrences: 14

Context: ...   flax_state_dict = flatten_dict(flax_state)     pt_model_dict = pt_model.state_dict()      load_model_with_head...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ...model."     )     parser.add_argument(         "--pytorch_dump_folder_path", default=None, type=str, required=True, help="Pa...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 3

Context: ...flax_checkpoint_path, config_file, gin_file=None, pytorch_dump_path="./", num_experts=8 ):     # Initialise PyTorch m...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `raw_gin`

Occurrences: 3

Context: ...as re      with open(gin_file, "r") as f:         raw_gin = f.read()      regex_match = re.findall(r"(.*) =...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `regex`

Occurrences: 1

Context: ...tyle config to the hugging face format     import regex as re      with open(gin_file, "r") as f:        ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `regex_match`

Occurrences: 2

Context: ..._file, "r") as f:         raw_gin = f.read()      regex_match = re.findall(r"(.*) = ([0-9.]*)", raw_gin)     ar...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `rel_embedding`

Occurrences: 1

Context: ...coder_norm": "final_layer_norm",     "relpos_bias/rel_embedding": "block/0/layer/0/SelfAttention/relative_attenti...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `relative_attention_bias`

Occurrences: 7

Context: ...as/rel_embedding": "block/0/layer/0/SelfAttention/relative_attention_bias/weight",     "router/router_weights/w/": "router/...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `relpos_bias`

Occurrences: 1

Context: ...rm",     "decoder_norm": "final_layer_norm",     "relpos_bias/rel_embedding": "block/0/layer/0/SelfAttention/re...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...ssifier/",     "logits_dense": "lm_head", }   def rename_keys(s_dict):     # 1. in HF T5, we have block.{x}.lay...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `require_base_model_prefix`

Occurrences: 2

Context: ...ey_tuple[0] == pt_model.base_model_prefix         require_base_model_prefix = ".".join((pt_model.base_model_prefix,) + flax_k...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `roer_weights`

Occurrences: 1

Context: ...uter_weights/w/": "router/classifier/",     "roer/roer_weights/w/": "router/classifier/",     "logits_dense": "l...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `router_weights`

Occurrences: 1

Context: ...tion/relative_attention_bias/weight",     "router/router_weights/w/": "router/classifier/",     "roer/roer_weights...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 1

Context: ...         flax_key_tuple = flax_key_tuple[:-1] + ("running_mean",)         elif "var" in flax_key_tuple[-1]:     ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 1

Context: ...         flax_key_tuple = flax_key_tuple[:-1] + ("running_var",)          if "batch_stats" in flax_state:      ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `s_dict`

Occurrences: 16

Context: ...   "logits_dense": "lm_head", }   def rename_keys(s_dict):     # 1. in HF T5, we have block.{x}.layer.{y}....

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...Torch model to {pytorch_dump_path}")     pt_model.save_pretrained(pytorch_dump_path)   if __name__ == "__main__":  ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...= {     "/attention/": "/0/SelfAttention/",     "/self_attention/": "/0/SelfAttention/",     "/encoder_decoder_att...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_flax_weights_in_pytorch_model(pt_mod...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `special_pt_names`

Occurrences: 4

Context: ...re keys requiring further transformation.         special_pt_names = {}         # New `weight_norm` from https://git...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ten_dict(flax_state)     pt_model_dict = pt_model.state_dict()      load_model_with_head_into_base_model = (pt...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `temp_key`

Occurrences: 2

Context: ...nvert other classic mappings         for old_key, temp_key in MOE_LAYER_NAME_MAPPING.items():             if...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `token_embedder`

Occurrences: 1

Context: ...ayer_norm",  # previously 1, but seems wrong     "token_embedder": "shared",     "encoder_norm": "final_layer_norm...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ts in a PyTorch model"""      try:         import torch     except (ImportError, ModuleNotFoundError):   ...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... unflatten_dict from t5x import checkpoints  from transformers import SwitchTransformersConfig, SwitchTransforme...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., SwitchTransformersForConditionalGeneration from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `traverse_util`

Occurrences: 1

Context: ...ort jax.numpy as jnp import numpy as np from flax.traverse_util import flatten_dict, unflatten_dict from t5x impo...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `tree_map`

Occurrences: 2

Context: ...hts     is_type_bf16 = flatten_dict(jax.tree_util.tree_map(lambda x: x.dtype == jnp.bfloat16, flax_state)).v...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `tree_util`

Occurrences: 2

Context: ... bf16 weights     is_type_bf16 = flatten_dict(jax.tree_util.tree_map(lambda x: x.dtype == jnp.bfloat16, flax_...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 4

Context: ...    # keep track of unexpected & missing keys     unexpected_keys = []     missing_keys = set(pt_model_dict.keys())...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `unflatten_dict`

Occurrences: 2

Context: ...s np from flax.traverse_util import flatten_dict, unflatten_dict from t5x import checkpoints  from transformers im...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

### `weight_norm`

Occurrences: 1

Context: ...ion.         special_pt_names = {}         # New `weight_norm` from https://github.com/huggingface/transformers...

[View in documentation](convert_switch_transformers_original_flax_checkpoint_to_pytorch.py_docs.md)

