# Keywords: convert_albert_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/albert/convert_albert_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 21

---

## Keyword Index

### `AlbertConfig`

Occurrences: 2

Context: ...torch  from ...utils import logging from . import AlbertConfig, AlbertForPreTraining, load_tf_weights_in_albert ...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AlbertForPreTraining`

Occurrences: 2

Context: ....utils import logging from . import AlbertConfig, AlbertForPreTraining, load_tf_weights_in_albert   logging.set_verbosit...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...config_file, pytorch_dump_path):     # Initialise PyTorch model     config = AlbertConfig.from_json_file(al...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...=None, type=str, required=True, help="Path to the TensorFlow checkpoint path."     )     parser.add_argument( ...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `albert_config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, albert_config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...License. """Convert ALBERT checkpoint."""  import argparse  import torch  from ...utils import logging from ...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = AlbertForPreTraining(conf...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...ts_in_albert   logging.set_verbosity_info()   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, albert_config_file, pytorch_d...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...nitialise PyTorch model     config = AlbertConfig.from_json_file(albert_config_file)     print(f"Building PyTorch ...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_albert`

Occurrences: 2

Context: ...from . import AlbertConfig, AlbertForPreTraining, load_tf_weights_in_albert   logging.set_verbosity_info()   def convert_tf_c...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port argparse  import torch  from ...utils import logging from . import AlbertConfig, AlbertForPreTraining,...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...o_pytorch(tf_checkpoint_path, albert_config_file, pytorch_dump_path):     # Initialise PyTorch model     config = Alb...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rPreTraining, load_tf_weights_in_albert   logging.set_verbosity_info()   def convert_tf_checkpoint_to_pytorch(tf_check...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 4

Context: ...ity_info()   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, albert_config_file, pytorch_dump_path):     # In...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...rt ALBERT checkpoint."""  import argparse  import torch  from ...utils import logging from . import Alber...

[View in documentation](convert_albert_original_tf_checkpoint_to_pytorch.py_docs.md)

