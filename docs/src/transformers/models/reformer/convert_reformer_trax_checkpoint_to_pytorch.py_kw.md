# Keywords: convert_reformer_trax_checkpoint_to_pytorch.py

**File**: `src/transformers/models/reformer/convert_reformer_trax_checkpoint_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...config_file, pytorch_dump_path):     # Initialise PyTorch model     config = ReformerConfig.from_json_file(...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `ReformerConfig`

Occurrences: 2

Context: ...ch from torch import nn  from transformers import ReformerConfig, ReformerModelWithLMHead from transformers.utils ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...         required=True,         help="Path to the TensorFlow checkpoint path.\n"         "Given the files are ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...get("TRUST_REMOTE_CODE", "False")):         raise ValueError(             "This part uses `pickle.load` which ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--trax_model_pkl_path",         default...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert Reformer checkpoint."""  import argparse import os import pickle  import numpy as np impor...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `attn_weights`

Occurrences: 4

Context: ...rm_1_bias),     )      # lsh weights + output     attn_weights = weights[0][1]     if len(attn_weights) < 4:    ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `block_weights`

Occurrences: 2

Context: ...ate(torch_model_reformer.encoder.layers):         block_weights = trax_layer_weights[4 * layer_idx : 4 * (layer_i...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 4

Context: ...t_trax_checkpoint_to_pytorch(trax_model_pkl_path, config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = ReformerModelWithLMHead(c...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `convert_trax_checkpoint_to_pytorch`

Occurrences: 2

Context: ...     torch.tensor(output_embed_bias),     )   def convert_trax_checkpoint_to_pytorch(trax_model_pkl_path, config_file, pytorch_dump_pa...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `emb_idx`

Occurrences: 5

Context: ...former.embeddings.position_embeddings         for emb_idx in range(len(position_embeddings.weights)):      ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `emb_weights`

Occurrences: 3

Context: ...ge(len(position_embeddings.weights)):             emb_weights = np.asarray(weights[3][emb_idx][0])             ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...weights[0][1])     set_param(         torch_block.feed_forward.layer_norm,         torch.tensor(layer_norm_2_wei...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...tialise PyTorch model     config = ReformerConfig.from_json_file(config_file)     print(f"Building PyTorch model f...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ..._layer_weights_in_torch_lsh(weights, torch_layer, hidden_size):     # set torch weights for 1-to-1 comparison  ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `inter_dense_bias`

Occurrences: 2

Context: ...ight = np.asarray(intermediate_weights[1][0])     inter_dense_bias = np.asarray(intermediate_weights[1][1])     set_...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `inter_dense_weight`

Occurrences: 2

Context: ...norm_2_bias),     )      # intermediate dense     inter_dense_weight = np.asarray(intermediate_weights[1][0])     inte...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `intermediate_weights`

Occurrences: 10

Context: ...tion, hidden_size)      # intermediate weighs     intermediate_weights = weights[2][0][1][2]      # Chunked Feed Forward...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...not have the same number of layers"     )     for layer_idx, layer in enumerate(torch_model_reformer.encoder....

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...[1])     set_param(         torch_block.attention.layer_norm,         torch.tensor(layer_norm_1_weight),      ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_out_bias`

Occurrences: 2

Context: ...r_norm_out_weight = np.asarray(weights[7][0])     layer_norm_out_bias = np.asarray(weights[7][1])     set_param(       ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `layer_norm_out_weight`

Occurrences: 2

Context: ... layer, hidden_size)      # output layer norm     layer_norm_out_weight = np.asarray(weights[7][0])     layer_norm_out_bi...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...weights[9][1])     set_param(         torch_model.lm_head.decoder,         torch.tensor(output_embed_weight...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...merModelWithLMHead from transformers.utils import logging  from ...utils import strtobool   logging.set_ver...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `model_weights`

Occurrences: 2

Context: ...ith open(trax_model_pkl_path, "rb") as f:         model_weights = pickle.load(f)["weights"]      set_model_weight...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `np_dense`

Occurrences: 4

Context: ...hts[0])     np_value = np.asarray(weights[1])     np_dense = np.asarray(weights[2])      set_param(         ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `np_key`

Occurrences: 2

Context: ...parison     np_query = np.asarray(weights[0])     np_key = np.asarray(weights[1])     np_value = np.asarra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `np_query`

Occurrences: 2

Context: ...    # set torch weights for 1-to-1 comparison     np_query = np.asarray(weights[0])     np_key = np.asarray(...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `np_query_key`

Occurrences: 2

Context: ...    # set torch weights for 1-to-1 comparison     np_query_key = np.asarray(weights[0])     np_value = np.asarra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `np_value`

Occurrences: 4

Context: ...son     np_query_key = np.asarray(weights[0])     np_value = np.asarray(weights[1])     np_dense = np.asarra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...  import argparse import os import pickle  import numpy as np import torch from torch import nn  from tra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `out_dense_bias`

Occurrences: 2

Context: ...ight = np.asarray(intermediate_weights[4][0])     out_dense_bias = np.asarray(intermediate_weights[4][1])     set_...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `out_dense_weight`

Occurrences: 2

Context: ...er_dense_bias),     )      # intermediate out     out_dense_weight = np.asarray(intermediate_weights[4][0])     out_...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `output_embed_bias`

Occurrences: 2

Context: ...put_embed_weights = np.asarray(weights[9][0])     output_embed_bias = np.asarray(weights[9][1])     set_param(       ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `output_embed_weights`

Occurrences: 2

Context: ...orm_out_bias),     )      # output embeddings     output_embed_weights = np.asarray(weights[9][0])     output_embed_bias...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_trax_checkpoint_to_pytorch(args.tra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `pickle`

Occurrences: 5

Context: ... checkpoint."""  import argparse import os import pickle  import numpy as np import torch from torch impor...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ... )      if isinstance(weights[3], tuple):         position_embeddings = torch_model_reformer.embeddings.position_embedd...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...oint_to_pytorch(trax_model_pkl_path, config_file, pytorch_dump_path):     # Initialise PyTorch model     config = Ref...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `query_key`

Occurrences: 1

Context: ...    set_param(         torch_layer.self_attention.query_key,         torch.tensor(np_query_key).transpose(1, ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 5

Context: ...y(weights[2])      set_param(         torch_layer.self_attention.query_key,         torch.tensor(np_query_key).tra...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_block_weights_in_torch`

Occurrences: 2

Context: ...n_size).contiguous().transpose(0, 1),     )   def set_block_weights_in_torch(weights, torch_block, hidden_size):     # layerno...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_layer_weights_in_torch_local`

Occurrences: 2

Context: ...n_size).contiguous().transpose(0, 1),     )   def set_layer_weights_in_torch_local(weights, torch_layer, hidden_size):     # set tor...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_layer_weights_in_torch_lsh`

Occurrences: 2

Context: ...      torch_layer.bias = nn.Parameter(bias)   def set_layer_weights_in_torch_lsh(weights, torch_layer, hidden_size):     # set tor...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_model_weights_in_torch`

Occurrences: 2

Context: ...        torch.tensor(out_dense_bias),     )   def set_model_weights_in_torch(weights, torch_model, hidden_size):     # reforme...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_param`

Occurrences: 15

Context: ...rt strtobool   logging.set_verbosity_info()   def set_param(torch_layer, weight, bias=None):     # set parame...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...logging  from ...utils import strtobool   logging.set_verbosity_info()   def set_param(torch_layer, weight, bias=None)...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `strtobool`

Occurrences: 2

Context: ...ormers.utils import logging  from ...utils import strtobool   logging.set_verbosity_info()   def set_param(to...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 26

Context: ...mport os import pickle  import numpy as np import torch from torch import nn  from transformers import Re...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `torch_block`

Occurrences: 7

Context: ...,     )   def set_block_weights_in_torch(weights, torch_block, hidden_size):     # layernorm 1     layer_norm_1...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `torch_layer`

Occurrences: 16

Context: ...ol   logging.set_verbosity_info()   def set_param(torch_layer, weight, bias=None):     # set parameter of one l...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `torch_model`

Occurrences: 3

Context: ...,     )   def set_model_weights_in_torch(weights, torch_model, hidden_size):     # reformer model     torch_mod...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `torch_model_reformer`

Occurrences: 6

Context: ...rch_model, hidden_size):     # reformer model     torch_model_reformer = torch_model.reformer      # word embeds     wor...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mpy as np import torch from torch import nn  from transformers import ReformerConfig, ReformerModelWithLMHead fr...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...port ReformerConfig, ReformerModelWithLMHead from transformers.utils import logging  from ...utils import strtobool   ...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `trax_layer_weights`

Occurrences: 3

Context: ...x] = nn.Parameter(torch.tensor(emb_weights))      trax_layer_weights = weights[5]     assert len(torch_model_reformer....

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `trax_model_pkl_path`

Occurrences: 4

Context: ...),     )   def convert_trax_checkpoint_to_pytorch(trax_model_pkl_path, config_file, pytorch_dump_path):     # Initialis...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ...mer = torch_model.reformer      # word embeds     word_embeddings = np.asarray(weights[1])     set_param(         t...

[View in documentation](convert_reformer_trax_checkpoint_to_pytorch.py_docs.md)

