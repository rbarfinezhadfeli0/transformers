# Keywords: convert_bert_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/bert/convert_bert_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 22

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ... argparse  import torch  from transformers import BertConfig, BertForPreTraining, load_tf_weights_in_bert from...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BertForPreTraining`

Occurrences: 2

Context: ...mport torch  from transformers import BertConfig, BertForPreTraining, load_tf_weights_in_bert from transformers.utils ...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...config_file, pytorch_dump_path):     # Initialise PyTorch model     config = BertConfig.from_json_file(bert...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...=None, type=str, required=True, help="Path to the TensorFlow checkpoint path."     )     parser.add_argument( ...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert BERT checkpoint."""  import argparse  import torch  from transformers import BertConfi...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch mod...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     model = BertForPreTraining(config...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...port logging   logging.set_verbosity_info()   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dum...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ... Initialise PyTorch model     config = BertConfig.from_json_file(bert_config_file)     print(f"Building PyTorch mo...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_bert`

Occurrences: 2

Context: ...ansformers import BertConfig, BertForPreTraining, load_tf_weights_in_bert from transformers.utils import logging   logging....

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tf_weights_in_bert from transformers.utils import logging   logging.set_verbosity_info()   def convert_tf_c...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(args.tf_ch...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ..._to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Initialise PyTorch model     config = Ber...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()   def convert_tf_checkpoint_to_pytorch(tf_check...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...del to {pytorch_dump_path}")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 4

Context: ...ity_info()   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, bert_config_file, pytorch_dump_path):     # Init...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...vert BERT checkpoint."""  import argparse  import torch  from transformers import BertConfig, BertForPreT...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...eckpoint."""  import argparse  import torch  from transformers import BertConfig, BertForPreTraining, load_tf_we...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... BertForPreTraining, load_tf_weights_in_bert from transformers.utils import logging   logging.set_verbosity_info()   d...

[View in documentation](convert_bert_original_tf_checkpoint_to_pytorch.py_docs.md)

