# Keywords: convert_xlm_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/xlm/convert_xlm_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 28

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ... VOCAB_FILES_NAMES from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_in...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ..., v in config.items() if not isinstance(v, (torch.FloatTensor, numpy.ndarray))}      vocab = chkpt["dico_word2i...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...VOCAB_FILES_NAMES["vocab_file"]      print(f"Save PyTorch model to {pytorch_weights_dump_path}")     torch....

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `VOCAB_FILES_NAMES`

Occurrences: 2

Context: ...m transformers.models.xlm.tokenization_xlm import VOCAB_FILES_NAMES from transformers.utils import CONFIG_NAME, WEIGH...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--xlm_checkpoint_path", default=None, t...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...nse. """Convert OpenAI GPT checkpoint."""  import argparse import json  import numpy import torch  from tran...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_xlm_checkpoint_to_pytorch`

Occurrences: 2

Context: ...AME, logging   logging.set_verbosity_info()   def convert_xlm_checkpoint_to_pytorch(xlm_checkpoint_path, pytorch_dump_folder_path):  ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...OpenAI GPT checkpoint."""  import argparse import json  import numpy import torch  from transformers.mod...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...point     chkpt = torch.load(xlm_checkpoint_path, map_location="cpu", weights_only=True)      state_dict = chkpt...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...eckpoint."""  import argparse import json  import numpy import torch  from transformers.models.xlm.tokeni...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_xlm_checkpoint_to_pytorch(args.xlm_...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pred_layer`

Occurrences: 1

Context: ...}     for k, v in state_dict.items():         if "pred_layer" in k:             two_levels_state_dict[k] = v  ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 4

Context: ...pytorch_dump_folder_path + "/" + WEIGHTS_NAME     pytorch_config_dump_path = pytorch_dump_folder_path + "/" + CONFIG_NAME   ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...rt_xlm_checkpoint_to_pytorch(xlm_checkpoint_path, pytorch_dump_folder_path):     # Load checkpoint     chkpt = torch.load(xl...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_vocab_dump_path`

Occurrences: 2

Context: ... pytorch_dump_folder_path + "/" + CONFIG_NAME     pytorch_vocab_dump_path = pytorch_dump_folder_path + "/" + VOCAB_FILES_NA...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...i in vocab.items()}      # Save pytorch-model     pytorch_weights_dump_path = pytorch_dump_folder_path + "/" + WEIGHTS_NAME  ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...port CONFIG_NAME, WEIGHTS_NAME, logging   logging.set_verbosity_info()   def convert_xlm_checkpoint_to_pytorch(xlm_che...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 2

Context: ...path, map_location="cpu", weights_only=True)      state_dict = chkpt["model"]      # We have the base model on...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `tokenization_xlm`

Occurrences: 1

Context: ... numpy import torch  from transformers.models.xlm.tokenization_xlm import VOCAB_FILES_NAMES from transformers.utils ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ... import argparse import json  import numpy import torch  from transformers.models.xlm.tokenization_xlm im...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.xlm.tokenization_xlm`

Occurrences: 1

Context: ...arse import json  import numpy import torch  from transformers.models.xlm.tokenization_xlm import VOCAB_FILES_NAMES from transformers.utils ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...lm.tokenization_xlm import VOCAB_FILES_NAMES from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   loggi...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `two_levels_state_dict`

Occurrences: 4

Context: ...level deeper than the original XLM repository     two_levels_state_dict = {}     for k, v in state_dict.items():         ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...torch_dump_folder_path + "/" + VOCAB_FILES_NAMES["vocab_file"]      print(f"Save PyTorch model to {pytorch_wei...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...rch.load(xlm_checkpoint_path, map_location="cpu", weights_only=True)      state_dict = chkpt["model"]      # We ...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `xlm_checkpoint_path`

Occurrences: 4

Context: ...ty_info()   def convert_xlm_checkpoint_to_pytorch(xlm_checkpoint_path, pytorch_dump_folder_path):     # Load checkpoint...

[View in documentation](convert_xlm_original_pytorch_checkpoint_to_pytorch.py_docs.md)

