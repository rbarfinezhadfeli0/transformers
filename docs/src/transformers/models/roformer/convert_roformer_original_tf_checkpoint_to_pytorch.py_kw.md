# Keywords: convert_roformer_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/roformer/convert_roformer_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...y shape {array.shape} mismatched")         except AssertionError as e:             e.args += (pointer.shape, array...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info(f"Skipping {'/'....

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert RoFormer checkpoint."""  import argparse import os  import...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `RoFormerConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import RoFormerConfig, RoFormerForMaskedLM from transformers.utils impo...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...inter.shape == array.shape:                 raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...      name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...arrays):         name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert RoFormer checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = RoFormerForMaskedLM(confi...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dum...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...tialise PyTorch model     config = RoFormerConfig.from_json_file(bert_config_file)     print(f"Building PyTorch mo...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)     return model   def convert_tf_checkpoi...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_roformer`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_roformer(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name.replace(...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...oFormerForMaskedLM from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 6

Context: ...     continue         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...er, "weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ...nter, "bias")             elif scope_names[0] == "output_weights":                 pointer = getattr(pointer, "wei...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ..._to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch model     config = RoF...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_roformer(model, config...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path, _use_new_zipfile_serializat...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...   def load_tf_weights_in_roformer(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import RoFormerConfig, RoForme...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import RoFormerConfig, RoFormerForMaskedLM from t...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...s import RoFormerConfig, RoFormerForMaskedLM from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_roformer_original_tf_checkpoint_to_pytorch.py_docs.md)

