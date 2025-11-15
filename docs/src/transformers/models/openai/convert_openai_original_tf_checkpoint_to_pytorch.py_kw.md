# Keywords: convert_openai_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/openai/convert_openai_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 40

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ...ig, OpenAIGPTModel from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_in...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...d tf pre-trained weights in a pytorch model (from NumPy arrays here)"""     import re      import numpy a...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `OpenAIGPTConfig`

Occurrences: 3

Context: ...import os  import torch  from transformers import OpenAIGPTConfig, OpenAIGPTModel from transformers.utils import CO...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...e} mismatched")          logger.info(f"Initialize PyTorch weight {name}")         pointer.data = torch.from...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...         required=True,         help="Path to the TensorFlow checkpoint path.",     )     parser.add_argument(...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ight.shape != init_params[1].shape:         raise ValueError(             f"tokens_embed.weight.shape: {model....

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--openai_checkpoint_folder_path",      ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert OpenAI GPT checkpoint."""  import argparse import json import os  import torch  from transfo...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_openai_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_openai_checkpoint_to_pytorch(openai_checkpoint_folder_path, openai_config_file...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...nfig()     else:         config = OpenAIGPTConfig.from_json_file(openai_config_file)     model = OpenAIGPTModel(co...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ...    )      model.tokens_embed.weight.data = torch.from_numpy(init_params[1])     model.positions_embed.weight....

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf_weights_in_openai_gpt(mod...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_param`

Occurrences: 2

Context: ... {model.tokens_embed.weight.shape} does not match init_param[1].shape:"             f" {init_params[1].shape}"...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_params`

Occurrences: 21

Context: ....cumsum([np.prod(shape) for shape in shapes])     init_params = [np.load(openai_checkpoint_folder_path + f"/par...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 6

Context: ...OpenAI GPT checkpoint."""  import argparse import json import os  import torch  from transformers import...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_openai_gpt`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf_weights_in_openai_gpt(model, config, openai_checkpoint_folder_path):   ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 4

Context: ...me.split("/")         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+\...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `n_transfer`

Occurrences: 2

Context: ...ame, array in zip(names, init_params):  # names[1:n_transfer], init_params[1:n_transfer]):         name = name...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `names_handle`

Occurrences: 2

Context: ...parameters_names.json", "r", encoding="utf-8") as names_handle:         names = json.load(names_handle)     with...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...m NumPy arrays here)"""     import re      import numpy as np      if ".ckpt" in openai_checkpoint_folder...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `openai_checkpoint_folder_path`

Occurrences: 12

Context: ... def load_tf_weights_in_openai_gpt(model, config, openai_checkpoint_folder_path):     """Load tf pre-trained weights in a pytorch...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `openai_config_file`

Occurrences: 5

Context: ...ckpoint_to_pytorch(openai_checkpoint_folder_path, openai_config_file, pytorch_dump_folder_path):     # Construct model...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parameters_names`

Occurrences: 1

Context: ...      with open(openai_checkpoint_folder_path + "/parameters_names.json", "r", encoding="utf-8") as names_handle:   ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `params_shapes`

Occurrences: 1

Context: ...)     with open(openai_checkpoint_folder_path + "/params_shapes.json", "r", encoding="utf-8") as shapes_handle:  ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...architecture."         ),     )     args = parser.parse_args()     convert_openai_checkpoint_to_pytorch(      ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `positions_embed`

Occurrences: 4

Context: ..." {init_params[1].shape}"         )      if model.positions_embed.weight.shape != init_params[0].shape:         rai...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 3

Context: ...pytorch_dump_folder_path + "/" + WEIGHTS_NAME     pytorch_config_dump_path = pytorch_dump_folder_path + "/" + CONFIG_NAME   ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...penai_checkpoint_folder_path, openai_config_file, pytorch_dump_folder_path):     # Construct model     if openai_config_file...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...kpoint_folder_path)      # Save pytorch-model     pytorch_weights_dump_path = pytorch_dump_folder_path + "/" + WEIGHTS_NAME  ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 8

Context: ...llmatch(r"[A-Za-z]+\d+", m_name):                 scope_names = re.split(r"(\d+)", m_name)             else:   ...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...port CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `shapes_handle`

Occurrences: 2

Context: ... "/params_shapes.json", "r", encoding="utf-8") as shapes_handle:         shapes = json.load(shapes_handle)     of...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...pytorch_weights_dump_path}")     torch.save(model.state_dict(), pytorch_weights_dump_path)     print(f"Save co...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...", encoding="utf-8") as f:         f.write(config.to_json_string())   if __name__ == "__main__":     parser = argp...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tokens_embed`

Occurrences: 4

Context: ...ns map those of the init parameters.     if model.tokens_embed.weight.shape != init_params[1].shape:         rai...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...""  import argparse import json import os  import torch  from transformers import OpenAIGPTConfig, OpenAI...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rgparse import json import os  import torch  from transformers import OpenAIGPTConfig, OpenAIGPTModel from trans...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rmers import OpenAIGPTConfig, OpenAIGPTModel from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   loggi...

[View in documentation](convert_openai_original_tf_checkpoint_to_pytorch.py_docs.md)

