# Keywords: convert_gpt2_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/gpt2/convert_gpt2_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 33

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ...2Config, GPT2Model from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_in...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `GPT2Config`

Occurrences: 3

Context: ...import os  import torch  from transformers import GPT2Config, GPT2Model from transformers.utils import CONFIG_...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rt re          import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...inter.shape != array.shape:                 raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--gpt2_checkpoint_path", default=None, ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert OpenAI GPT checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_gpt2_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_gpt2_checkpoint_to_pytorch(gpt2_checkpoint_path, gpt2_config_file, pytorch_d...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...PT2Config()     else:         config = GPT2Config.from_json_file(gpt2_config_file)     model = GPT2Model(config)  ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)     return model   def convert_gpt2_checkp...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_gpt2(model, co...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_gpt2`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_gpt2(model, config, gpt2_checkpoint_path):     """Load...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 4

Context: ...me.split("/")         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+\...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...odel = GPT2Model(config)      # Load weights from numpy     load_tf_weights_in_gpt2(model, config, gpt2_c...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...architecture."         ),     )     args = parser.parse_args()     convert_gpt2_checkpoint_to_pytorch(args.gpt...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 3

Context: ...pytorch_dump_folder_path + "/" + WEIGHTS_NAME     pytorch_config_dump_path = pytorch_dump_folder_path + "/" + CONFIG_NAME   ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...o_pytorch(gpt2_checkpoint_path, gpt2_config_file, pytorch_dump_folder_path):     # Construct model     if gpt2_config_file =...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...t2_checkpoint_path)      # Save pytorch-model     pytorch_weights_dump_path = pytorch_dump_folder_path + "/" + WEIGHTS_NAME  ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...llmatch(r"[A-Za-z]+\d+", m_name):                 scope_names = re.split(r"(\d+)", m_name)             else:   ...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...port CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...pytorch_weights_dump_path}")     torch.save(model.state_dict(), pytorch_weights_dump_path)     print(f"Save co...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...del"""     try:         import re          import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(gpt2_checkpoint_path)     logge...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...", encoding="utf-8") as f:         f.write(config.to_json_string())   if __name__ == "__main__":     parser = argp...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import GPT2Config, GPT2Model f...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import GPT2Config, GPT2Model from transformers.ut...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...om transformers import GPT2Config, GPT2Model from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   loggi...

[View in documentation](convert_gpt2_original_tf_checkpoint_to_pytorch.py_docs.md)

