# Keywords: convert_myt5_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/myt5/convert_myt5_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...y shape {array.shape} mismatched")         except AssertionError as e:             e.args += (pointer.shape, array...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info(f"Skipping {'/'....

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2024 The MyT5 authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `T5Config`

Occurrences: 2

Context: ...import os  import torch  from transformers import T5Config, T5ForConditionalGeneration from transformers.uti...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...inter.shape != array.shape:                 raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...  name = txt_name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...mes:         name = txt_name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert MyT5 checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = T5ForConditionalGeneratio...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 3

Context: ...s.t5.convert_t5_original_tf_checkpoint_to_pytorch.convert_tf_checkpoint_to_pytorch def convert_tf_checkpoint_to_pytorch(tf_checkpoin...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `dense_relu_dense`

Occurrences: 1

Context: ... = pointer[1]             elif scope_names[0] == "dense_relu_dense":                 pointer = getattr(pointer, "lay...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `enc_dec_attention`

Occurrences: 1

Context: ... = pointer[0]             elif scope_names[0] == "enc_dec_attention":                 pointer = getattr(pointer, "lay...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...yer_norm")                 elif hasattr(pointer, "final_layer_norm"):                     pointer = getattr(pointer,...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ... # Initialise PyTorch model     config = T5Config.from_json_file(config_file)     print(f"Building PyTorch model f...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array.astype(np.float32))         tf_weights.pop(...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... "rms_norm":                 if hasattr(pointer, "layer_norm"):                     pointer = getattr(pointer,...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     tf_weights = {}     f...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...its":                 pointer = getattr(pointer, "lm_head")             elif scope_names[0] == "wi" and len...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_t5`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_t5(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ditionalGeneration from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 4

Context: ...        array = tf_weights[txt_name]          for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...point_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path):     # Initialise PyTorch model     config = T5C...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `rms_norm`

Occurrences: 1

Context: ... = pointer[2]             elif scope_names[0] == "rms_norm":                 if hasattr(pointer, "layer_norm...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)   if __name__ == "__main__":  ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 22

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "self_attention":                 pointer = getattr(pointer, "lay...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_t5(model, config, tf_c...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...info()   def load_tf_weights_in_t5(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 7

Context: ....train.list_variables(tf_path)     names = []     tf_weights = {}     for name, shape in init_vars:         lo...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import T5Config, T5ForConditio...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...""  import argparse import os  import torch  from transformers import T5Config, T5ForConditionalGeneration from ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.t5.convert_t5_original_tf_checkpoint_to_pytorch.convert_tf_checkpoint_to_pytorch`

Occurrences: 1

Context: ...ghts.keys())}.")     return model   # Copied from transformers.models.t5.convert_t5_original_tf_checkpoint_to_pytorch.convert_tf_checkpoint_to_pytorch def convert_tf_checkpoint_to_pytorch(tf_checkpoin...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... import T5Config, T5ForConditionalGeneration from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

### `txt_name`

Occurrences: 6

Context: ...d(name)         tf_weights[name] = array      for txt_name in names:         name = txt_name.split("/")     ...

[View in documentation](convert_myt5_original_tf_checkpoint_to_pytorch.py_docs.md)

