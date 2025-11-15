# Keywords: convert_canine_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/canine/convert_canine_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info(f"Skipping {'/'....

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CanineConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import CanineConfig, CanineModel, CanineTokenizer from transformers.u...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CanineModel`

Occurrences: 2

Context: ...ort torch  from transformers import CanineConfig, CanineModel, CanineTokenizer from transformers.utils import l...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CanineTokenizer`

Occurrences: 2

Context: ...om transformers import CanineConfig, CanineModel, CanineTokenizer from transformers.utils import logging   logger =...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HashBucketCodepointEmbedders`

Occurrences: 1

Context: ...der"         # remove "embeddings" middle name of HashBucketCodepointEmbedders         elif name[1] == "embeddings":            ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ... name[0] == "final_char_encoder" and name[1] in ["LayerNorm", "conv"]:             name = ["projection"] + na...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f pointer.shape != array.shape:             raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...      name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...arrays):         name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path",         default=...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert CANINE checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `autoregressive_decoder`

Occurrences: 1

Context: ...al_step",                 "cls",                 "autoregressive_decoder",                 "char_output_weights",         ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `char_output_weights`

Occurrences: 1

Context: ...       "autoregressive_decoder",                 "char_output_weights",             ]             for n in name        ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `chars_to_molecules`

Occurrences: 1

Context: ...] == "initial_char_encoder":             name = ["chars_to_molecules"] + name[-2:]         # rename final convolutiona...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 2

Context: ...l.eval()      print(f"Building PyTorch model from configuration: {config}")      # Load weights from tf checkpoin...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, pytorch_dump_path):     # Ini...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `final_char_encoder`

Occurrences: 1

Context: ...utional projection layer         elif name[0] == "final_char_encoder" and name[1] in ["LayerNorm", "conv"]:           ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)     return model   def convert_tf_checkpoi...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...   "AdamWeightDecayOptimizer_1",                 "global_step",                 "cls",                 "autoreg...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `initial_char_encoder`

Occurrences: 1

Context: ...utional projection layer         elif name[1] == "initial_char_encoder":             name = ["chars_to_molecules"] + nam...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_canine`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_canine(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...l, CanineTokenizer from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 8

Context: ..."] + name[1:]         pointer = model         for m_name in name:             if (re.fullmatch(r"[A-Za-z]+...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ...nter, "bias")             elif scope_names[0] == "output_weights":                 pointer = getattr(pointer, "wei...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...h model will be placed.",     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 7

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, pytorch_dump_path):     # Initialize PyTorch model     config = Can...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)      # Save tokenizer files   ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 10

Context: ...e)) and "Embedder" not in m_name:                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `segment_embeddings`

Occurrences: 2

Context: ...            name.remove(name[1])         # rename segment_embeddings to token_type_embeddings         elif name[1] == ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_canine(model, config, ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...()   def load_tf_weights_in_canine(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...e(name[1])         # rename segment_embeddings to token_type_embeddings         elif name[1] == "segment_embeddings":    ...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import CanineConfig, CanineMod...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import CanineConfig, CanineModel, CanineTokenizer...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t CanineConfig, CanineModel, CanineTokenizer from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_canine_original_tf_checkpoint_to_pytorch.py_docs.md)

