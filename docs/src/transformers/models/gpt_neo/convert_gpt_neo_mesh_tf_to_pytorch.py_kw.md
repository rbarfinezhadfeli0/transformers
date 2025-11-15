# Keywords: convert_gpt_neo_mesh_tf_to_pytorch.py

**File**: `src/transformers/models/gpt_neo/convert_gpt_neo_mesh_tf_to_pytorch.py`
**Keywords extracted**: 59

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `GPTNeoConfig`

Occurrences: 2

Context: ...h import torch.nn as nn  from transformers import GPTNeoConfig, GPTNeoForCausalLM from transformers.utils import...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2021 The Eleuther AI and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rt re          import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f pointer.shape != array.shape:             raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert GPT Neo checkpoint."""  import argparse import json import os  import torch import torch....

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...bed_dropout=config_json["embed_dropout"],         attention_dropout=config_json["attn_dropout"],     )     print(f"Bu...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `attention_types`

Occurrences: 2

Context: ...         num_heads=config_json["n_head"],         attention_types=config_json["attention_types"],         max_posit...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `attn_dropout`

Occurrences: 1

Context: ...dropout"],         attention_dropout=config_json["attn_dropout"],     )     print(f"Building PyTorch model from ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `c_fc`

Occurrences: 5

Context: .../b")             name = name.replace("conv1d_main/c_fc/kernel", "c_fc/w")             name = name.replac...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `c_proj`

Occurrences: 5

Context: .../b")             name = name.replace("conv1d_main/c_proj/kernel", "c_proj/w")             name = name.repl...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `compute_output_bias`

Occurrences: 1

Context: ...2", "ln_2")             name = name.replace("attn/compute_output_bias/o_b", "attn/attention/out_proj/b")             na...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `config_json`

Occurrences: 9

Context: ...ch_dump_path):     # Initialise PyTorch model     config_json = json.load(open(config_file, "r"))     config = ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ..."],     )     print(f"Building PyTorch model from configuration: {config}")     model = GPTNeoForCausalLM(config)...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...set_output_embeddings(lin)     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_pat...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `embed_dropout`

Occurrences: 2

Context: ...resid_dropout=config_json["res_dropout"],         embed_dropout=config_json["embed_dropout"],         attention_d...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...orch weight {name}")         pointer.data = torch.from_numpy(array)      # init the final linear layer using w...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_gpt_neo(model,...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ... []     for name, shape in init_vars:         if "global_step" not in name and "adam" not in name:             ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `gpt_neo_checkpoint_path`

Occurrences: 2

Context: ...)   def load_tf_weights_in_gpt_neo(model, config, gpt_neo_checkpoint_path):     """Load tf checkpoints in a pytorch model""...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ig_file, "r"))     config = GPTNeoConfig(         hidden_size=config_json["n_embd"],         num_layers=config_...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...rt GPT Neo checkpoint."""  import argparse import json import os  import torch import torch.nn as nn  fr...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...    name = name.replace("attn/k", "attn/attention/k_proj/w")             name = name.replace("attn/v", "at...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `load_tf_weights_in_gpt_neo`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_gpt_neo(model, config, gpt_neo_checkpoint_path):     """L...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ... "adam" not in name:             array = tf.train.load_variable(tf_path, name)             array = tf.dtypes.cast...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ... GPTNeoForCausalLM from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 4

Context: ...)         pointer = model.transformer         for m_name in name:             if re.fullmatch(r"[A-Za-z]+\...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ion_types=config_json["attention_types"],         max_position_embeddings=config_json["n_positions"],         resid_dropout...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ... = GPTNeoConfig(         hidden_size=config_json["n_embd"],         num_layers=config_json["n_layer"],    ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...g_json["n_layer"],         num_heads=config_json["n_head"],         attention_types=config_json["attention...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...g_json["n_embd"],         num_layers=config_json["n_layer"],         num_heads=config_json["n_head"],      ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...s"],         max_position_embeddings=config_json["n_positions"],         resid_dropout=config_json["res_dropout...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...       num_layers=config_json["n_layer"],         num_heads=config_json["n_head"],         attention_types=co...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...       hidden_size=config_json["n_embd"],         num_layers=config_json["n_layer"],         num_heads=config_...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...    name = name.replace("attn/o", "attn/attention/out_proj/w")             name = name.replace("norm_1", "ln...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...point_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path):     # Initialise PyTorch model     config_json ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...    name = name.replace("attn/q", "attn/attention/q_proj/w")             name = name.replace("attn/k", "at...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `res_dropout`

Occurrences: 1

Context: ...n_positions"],         resid_dropout=config_json["res_dropout"],         embed_dropout=config_json["embed_dropo...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `resid_dropout`

Occurrences: 1

Context: ...on_embeddings=config_json["n_positions"],         resid_dropout=config_json["res_dropout"],         embed_dropout...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)   if __name__ == "__main__":  ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 11

Context: ...llmatch(r"[A-Za-z]+\d+", m_name):                 scope_names = re.split(r"(\d+)", m_name)             else:   ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...)[0], bias=False)     lin.weight = embs     model.set_output_embeddings(lin)     return model   def convert_tf_checkpoint...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...del"""     try:         import re          import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 4

Context: ...turn model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, config_file, pytorch_dump_path):     # Initialis...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(gpt_neo_checkpoint_path)     lo...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...""  import argparse import json import os  import torch import torch.nn as nn  from transformers import G...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...gparse import json import os  import torch import torch.nn as nn  from transformers import GPTNeoConfig, GPT...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port os  import torch import torch.nn as nn  from transformers import GPTNeoConfig, GPTNeoForCausalLM from trans...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rmers import GPTNeoConfig, GPTNeoForCausalLM from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...    name = name.replace("attn/v", "attn/attention/v_proj/w")             name = name.replace("attn/o", "at...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ing embeddings             array = array[: config.vocab_size]          if pointer.shape != array.shape:       ...

[View in documentation](convert_gpt_neo_mesh_tf_to_pytorch.py_docs.md)

