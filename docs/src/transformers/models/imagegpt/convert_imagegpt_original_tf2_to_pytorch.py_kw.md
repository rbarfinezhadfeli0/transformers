# Keywords: convert_imagegpt_original_tf2_to_pytorch.py

**File**: `src/transformers/models/imagegpt/convert_imagegpt_original_tf2_to_pytorch.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...t pointer.shape == array.shape             except AssertionError as e:                 e.args += (pointer.shape, a...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ...mageGPTForCausalLM from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_in...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `ImageGPTConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import ImageGPTConfig, ImageGPTForCausalLM from transformers.utils impo...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rt re          import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...     name = name.split("/")          # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...model/"         name = name.split("/")          # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--imagegpt_checkpoint_path",         de...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."Convert OpenAI Image GPT checkpoints."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `c_attn`

Occurrences: 1

Context: ...oj"]:                 pointer = getattr(pointer, "c_attn")                 pointer = getattr(pointer, "wei...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `c_proj`

Occurrences: 2

Context: ...== 3 and name[1] == "attn" and scope_names[0] == "c_proj":                 pointer = getattr(pointer, scop...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `convert_imagegpt_checkpoint_to_pytorch`

Occurrences: 2

Context: ...= torch.from_numpy(array)      return model   def convert_imagegpt_checkpoint_to_pytorch(imagegpt_checkpoint_path, model_size, pytorch_dum...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 8

Context: ...         pointer.data[:, : config.n_embd] = torch.from_numpy(array.reshape(config.n_embd, config.n_embd)).T   ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_imagegpt(model...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]                 for n in name             )    ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `imagegpt_checkpoint_path`

Occurrences: 6

Context: ...   def load_tf_weights_in_imagegpt(model, config, imagegpt_checkpoint_path):     """     Load tf checkpoints in a pytorch mo...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...")             elif scope_names[0] in ["q_proj", "k_proj", "v_proj"]:                 pointer = getattr(po...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []      for ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...tet":                 pointer = getattr(pointer, "lm_head")                 pointer = getattr(pointer, "wei...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `load_tf_weights_in_imagegpt`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_imagegpt(model, config, imagegpt_checkpoint_path):     """...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 4

Context: ...er = getattr(pointer, "transformer")          for m_name in name:             if re.fullmatch(r"[A-Za-z]+\...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `model_size`

Occurrences: 4

Context: ...t_checkpoint_to_pytorch(imagegpt_checkpoint_path, model_size, pytorch_dump_folder_path):     # Construct confi...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `n_embd`

Occurrences: 15

Context: ...== "q_proj":             pointer.data[:, : config.n_embd] = torch.from_numpy(array.reshape(config.n_embd, ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `n_head`

Occurrences: 3

Context: ...024, 8, 36), "large": (1536, 16, 48)}     n_embd, n_head, n_layer = MODELS[model_size]  # set model hyperp...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `n_layer`

Occurrences: 3

Context: ...36), "large": (1536, 16, 48)}     n_embd, n_head, n_layer = MODELS[model_size]  # set model hyperparameters...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...geGPTForCausalLM(config)      # Load weights from numpy     load_tf_weights_in_imagegpt(model, config, im...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_imagegpt_checkpoint_to_pytorch(    ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 3

Context: ...pytorch_dump_folder_path + "/" + WEIGHTS_NAME     pytorch_config_dump_path = pytorch_dump_folder_path + "/" + CONFIG_NAME   ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ..._to_pytorch(imagegpt_checkpoint_path, model_size, pytorch_dump_folder_path):     # Construct configuration depending on size...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...pt_checkpoint_path)      # Save pytorch-model     pytorch_weights_dump_path = pytorch_dump_folder_path + "/" + WEIGHTS_NAME  ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...r, "weight")             elif scope_names[0] in ["q_proj", "k_proj", "v_proj"]:                 pointer = ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 16

Context: ...llmatch(r"[A-Za-z]+\d+", m_name):                 scope_names = re.split(r"(\d+)", m_name)             else:   ...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...port CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...pytorch_weights_dump_path}")     torch.save(model.state_dict(), pytorch_weights_dump_path)     print(f"Save co...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...   """     try:         import re          import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(imagegpt_checkpoint_path)     l...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...", encoding="utf-8") as f:         f.write(config.to_json_string())   if __name__ == "__main__":     parser = argp...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ...heckpoints."""  import argparse import os  import torch  from transformers import ImageGPTConfig, ImageGP...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import ImageGPTConfig, ImageGPTForCausalLM from t...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...s import ImageGPTConfig, ImageGPTForCausalLM from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   loggi...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...     elif scope_names[0] in ["q_proj", "k_proj", "v_proj"]:                 pointer = getattr(pointer, "c_...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...e[-1] == "wte":             pointer.data[: config.vocab_size - 1, :] = torch.from_numpy(array)         elif na...

[View in documentation](convert_imagegpt_original_tf2_to_pytorch.py_docs.md)

