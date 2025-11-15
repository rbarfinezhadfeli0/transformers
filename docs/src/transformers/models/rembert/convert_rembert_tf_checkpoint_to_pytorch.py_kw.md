# Keywords: convert_rembert_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/rembert/convert_rembert_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 44

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...y shape {array.shape} mismatched")         except AssertionError as e:             e.args += (pointer.shape, array...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info("Skipping {}".fo...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `RemBertConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import RemBertConfig, RemBertModel from transformers.utils import logg...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `RemBertModel`

Occurrences: 2

Context: ...rt torch  from transformers import RemBertConfig, RemBertModel from transformers.utils import logging   logging....

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...inter.shape != array.shape:                 raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 3

Context: ...      if any(deny in name for deny in ("adam_v", "adam_m", "output_embedding", "cls")):             # logg...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 3

Context: ...on time         if any(deny in name for deny in ("adam_v", "adam_m", "output_embedding", "cls")):         ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert RemBERT checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 2

Context: ...bert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {str(config)}")     model = RemBertModel(config)...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_rembert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_rembert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dum...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...itialise PyTorch model     config = RemBertConfig.from_json_file(bert_config_file)     print(f"Building PyTorch mo...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)     return model   def convert_rembert_tf_...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_rembert(model,...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_rembert`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_rembert(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...nfig, RemBertModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 6

Context: ...     continue         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `output_embedding`

Occurrences: 1

Context: ...ny(deny in name for deny in ("adam_v", "adam_m", "output_embedding", "cls")):             # logger.info("Skipping lo...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ...nter, "bias")             elif scope_names[0] == "output_weights":                 pointer = getattr(pointer, "wei...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_rembert_tf_checkpoint_to_pytorch(ar...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ..._to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch model     config = Rem...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `rembert_config_file`

Occurrences: 2

Context: ... path."     )     parser.add_argument(         "--rembert_config_file",         default=None,         type=str,        ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...)   def load_tf_weights_in_rembert(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import RemBertConfig, RemBertM...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import RemBertConfig, RemBertModel from transform...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers import RemBertConfig, RemBertModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_rembert_tf_checkpoint_to_pytorch.py_docs.md)

