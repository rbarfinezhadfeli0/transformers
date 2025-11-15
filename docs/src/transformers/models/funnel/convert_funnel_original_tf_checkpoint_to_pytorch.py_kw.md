# Keywords: convert_funnel_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/funnel/convert_funnel_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 57

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...= getattr(pointer, m_name)                 except AttributeError:                     print(f"Skipping {'/'.join(n...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FunnelBaseModel`

Occurrences: 2

Context: ...import os  import torch  from transformers import FunnelBaseModel, FunnelConfig, FunnelModel from transformers.mode...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FunnelConfig`

Occurrences: 2

Context: ... torch  from transformers import FunnelBaseModel, FunnelConfig, FunnelModel from transformers.models.funnel.mode...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FunnelModel`

Occurrences: 2

Context: ...ransformers import FunnelBaseModel, FunnelConfig, FunnelModel from transformers.models.funnel.modeling_funnel i...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FunnelPositionwiseFFN`

Occurrences: 2

Context: ...transformers.models.funnel.modeling_funnel import FunnelPositionwiseFFN, FunnelRelMultiheadAttention from transformers.ut...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `FunnelRelMultiheadAttention`

Occurrences: 2

Context: ...nel.modeling_funnel import FunnelPositionwiseFFN, FunnelRelMultiheadAttention from transformers.utils import logging   logger =...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...      name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...arrays):         name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert Funnel checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `base_model`

Occurrences: 4

Context: ..._checkpoint_path, config_file, pytorch_dump_path, base_model):     # Initialise PyTorch model     config = Fun...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `block_idx`

Occurrences: 5

Context: ...x < config.num_hidden_layers:                     block_idx = 0                     while layer_index >= conf...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `block_sizes`

Occurrences: 2

Context: ...0                     while layer_index >= config.block_sizes[block_idx]:                         layer_index -...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path, base_model):     # Initialise...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = FunnelBaseModel(config) i...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...= torch.from_numpy(array)      return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_pat...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...nitialise PyTorch model     config = FunnelConfig.from_json_file(config_file)     print(f"Building PyTorch model f...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...transpose(array)             pointer.data = torch.from_numpy(array)      return model   def convert_tf_checkpo...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `k_head`

Occurrences: 1

Context: ...s.append(array)      _layer_map = {         "k": "k_head",         "q": "q_head",         "v": "v_head",  ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 7

Context: ....fullmatch(r"layer_\d+", m_name):                 layer_index = int(re.search(r"layer_(\d+)", m_name).groups()[...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_funnel`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_funnel(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...MultiheadAttention from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `lookup_table`

Occurrences: 1

Context: ...amma": "weight",         "beta": "bias",         "lookup_table": "weight",         "word_embedding": "word_embed...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 8

Context: ...inter = model         skipped = False         for m_name in name[1:]:             if not isinstance(pointe...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `modeling_funnel`

Occurrences: 1

Context: ...nfig, FunnelModel from transformers.models.funnel.modeling_funnel import FunnelPositionwiseFFN, FunnelRelMultiheadA...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ups()[0])                 if layer_index < config.num_hidden_layers:                     block_idx = 0               ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...del (no decoder) or not."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(         a...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `post_proj`

Occurrences: 1

Context: ...": "q_head",         "v": "v_head",         "o": "post_proj",         "layer_1": "linear_1",         "layer_2...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...point_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path, base_model):     # Initialise PyTorch model     ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `q_head`

Occurrences: 1

Context: ...ayer_map = {         "k": "k_head",         "q": "q_head",         "v": "v_head",         "o": "post_proj"...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_kernel`

Occurrences: 1

Context: ...headAttention):                 pointer = pointer.r_kernel                 break             elif m_name in ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `rel_attn`

Occurrences: 1

Context: ...inear_1",         "layer_2": "linear_2",         "rel_attn": "attention",         "ff": "ffn",         "kern...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_funnel(model, config, ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...ser.add_argument(         "--base_model", action="store_true", help="Whether you want just the base model (no ...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...()   def load_tf_weights_in_funnel(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import FunnelBaseModel, Funnel...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...""  import argparse import os  import torch  from transformers import FunnelBaseModel, FunnelConfig, FunnelModel...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.funnel.modeling_funnel`

Occurrences: 1

Context: ...t FunnelBaseModel, FunnelConfig, FunnelModel from transformers.models.funnel.modeling_funnel import FunnelPositionwiseFFN, FunnelRelMultiheadA...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...PositionwiseFFN, FunnelRelMultiheadAttention from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `v_head`

Occurrences: 1

Context: ...": "k_head",         "q": "q_head",         "v": "v_head",         "o": "post_proj",         "layer_1": "l...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `word_embedding`

Occurrences: 1

Context: ...bias",         "lookup_table": "weight",         "word_embedding": "word_embeddings",         "input": "embeddings...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...okup_table": "weight",         "word_embedding": "word_embeddings",         "input": "embeddings",     }      for n...

[View in documentation](convert_funnel_original_tf_checkpoint_to_pytorch.py_docs.md)

