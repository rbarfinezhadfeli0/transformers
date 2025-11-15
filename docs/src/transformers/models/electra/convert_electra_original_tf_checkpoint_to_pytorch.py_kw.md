# Keywords: convert_electra_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/electra/convert_electra_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 1

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v             # which are not...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...ter.data = torch.from_numpy(array)         except AttributeError as e:             print(f"Skipping {original_name...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ElectraConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import ElectraConfig, ElectraForMaskedLM, ElectraForPreTraining from t...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ElectraForPreTraining`

Occurrences: 2

Context: ...formers import ElectraConfig, ElectraForMaskedLM, ElectraForPreTraining from transformers.utils import logging   logger =...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...r.shape != array.shape:                     raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 1

Context: ...int(original_name, name)             # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 1

Context: ...       # print(original_name, name)             # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert ELECTRA checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path, discriminator_or_generator): ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")      if discriminator_or_generator ==...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...e, e)             continue     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_pat...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `dense_prediction`

Occurrences: 1

Context: ...a/")              name = name.replace("dense_1", "dense_prediction")             name = name.replace("generator_pred...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `discriminator_or_generator`

Occurrences: 10

Context: ...hts_in_electra(model, config, tf_checkpoint_path, discriminator_or_generator="discriminator"):     """Load tf checkpoints in a...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...itialise PyTorch model     config = ElectraConfig.from_json_file(config_file)     print(f"Building PyTorch model f...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ..., original_name)             pointer.data = torch.from_numpy(array)         except AttributeError as e:       ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `generator_lm_head`

Occurrences: 1

Context: ...ame.replace("generator_predictions/output_bias", "generator_lm_head/bias")              name = name.split("/")       ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `generator_predictions`

Occurrences: 1

Context: ...nse_prediction")             name = name.replace("generator_predictions/output_bias", "generator_lm_head/bias")          ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ... using pretrained model             if any(n in ["global_step", "temperature"] for n in name):                 ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_electra`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_electra(model, config, tf_checkpoint_path, discriminator_...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ctraForPreTraining from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 6

Context: ...tinue             pointer = model             for m_name in name:                 if re.fullmatch(r"[A-Za-...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...el."""     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `original_name`

Occurrences: 5

Context: ...   for name, array in zip(names, arrays):         original_name: str = name          try:             if isinstan...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 2

Context: ...       name = name.replace("generator_predictions/output_bias", "generator_lm_head/bias")              name = n...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ..., "bias")                 elif scope_names[0] == "output_weights":                     pointer = getattr(pointer, ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ..."'generator'."         ),     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(         a...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...point_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path, discriminator_or_generator):     # Initialise Py...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...ch(r"[A-Za-z]+_\d+", m_name):                     scope_names = re.split(r"_(\d+)", m_name)                 els...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_electra(model, config,...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...)   def load_tf_weights_in_electra(model, config, tf_checkpoint_path, discriminator_or_generator="discriminator"):    ...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import ElectraConfig, ElectraF...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import ElectraConfig, ElectraForMaskedLM, Electra...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...g, ElectraForMaskedLM, ElectraForPreTraining from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_electra_original_tf_checkpoint_to_pytorch.py_docs.md)

