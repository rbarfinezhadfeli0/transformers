# Keywords: convert_bert_original_tf2_checkpoint_to_pytorch.py

**File**: `src/transformers/models/bert/convert_bert_original_tf2_checkpoint_to_pytorch.py`
**Keywords extracted**: 44

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--tf_checkpoi...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...flow as tf import torch  from transformers import BertConfig, BertModel from transformers.utils import logging...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...mport torch  from transformers import BertConfig, BertModel from transformers.utils import logging   logging....

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...ch, as published on the official (now deprecated) GitHub: https://github.com/tensorflow/models/tree/v2.3.0...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...f layer_num == 3:                     # embedding LayerNorm                     trace.extend(["embeddings", "...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...e used to convert a head-less TF2.x Bert model to PyTorch, as published on the official (now deprecated) Gi...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 3

Context: ...ript is only working with an older version of the TensorFlow models repository (<= v2.3.0).       Models train...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...     if len(set(layer_depth)) != 1:         raise ValueError(f"Found layer names with different depths (layer ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--tf_checkpoint_path", type=str, requir...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... are not compatible with this script. """  import argparse import os import re  import tensorflow as tf impo...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 2

Context: ... path."     )     parser.add_argument(         "--bert_config_file",         type=str,         required=True,       ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `checkpoint`

Occurrences: 4

Context: ...int_path)     logger.info(f"Converting TensorFlow checkpoint from {tf_path}")     # Load weights from TF model...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 3

Context: ...ert_tf2_checkpoint_to_pytorch(tf_checkpoint_path, config_path, pytorch_dump_path):     # Instantiate model     ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `convert_tf2_checkpoint_to_pytorch`

Occurrences: 2

Context: ...to PyTorch layer {trace}")     return model   def convert_tf2_checkpoint_to_pytorch(tf_checkpoint_path, config_path, pytorch_dump_pat...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...g from {config_path}...")     config = BertConfig.from_json_file(config_path)     model = BertModel(config)      #...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ... == array.shape:             pointer.data = torch.from_numpy(array)         else:             raise ValueError...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 13

Context: ...= []     arrays = []     layer_depth = []     for full_name, shape in init_vars:         # logger.info(f"Load...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def load_tf2_weights_in_bert(model, t...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...== "_CHECKPOINTABLE_OBJECT_GRAPH" or name[0] in ["global_step", "save_counter"]:             logger.info(f"Skip...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `layer_depth`

Occurrences: 7

Context: ...ables(tf_path)     names = []     arrays = []     layer_depth = []     for full_name, shape in init_vars:      ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 14

Context: ...startswith("layer_with_weights"):                 layer_num = int(m_name.split("-")[-1])                 if l...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `layer_with_weights`

Occurrences: 2

Context: ...r _name in name:             if _name.startswith("layer_with_weights"):                 depth += 1             else:  ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     layer...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `load_tf2_weights_in_bert`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def load_tf2_weights_in_bert(model, tf_checkpoint_path, config):     tf_path =...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...pth)         # read data         array = tf.train.load_variable(tf_path, full_name)         names.append("/".join...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...tConfig, BertModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 18

Context: ...pointer = model         trace = []         for i, m_name in enumerate(name):             if m_name == ".AT...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...        elif layer_num > 3 and layer_num < config.num_hidden_layers + 4:                     # encoder layers        ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...must include filename).",     )     args = parser.parse_args()     convert_tf2_checkpoint_to_pytorch(args.tf_c...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ord_embeddings                     # layer_num 1: position_embeddings                     # layer_num 2: token_type_emb...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...point_to_pytorch(tf_checkpoint_path, config_path, pytorch_dump_path):     # Instantiate model     logger.info(f"Loadi...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `save_counter`

Occurrences: 1

Context: ...ABLE_OBJECT_GRAPH" or name[0] in ["global_step", "save_counter"]:             logger.info(f"Skipping non-model l...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def loa...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ... to {pytorch_dump_path}...")     torch.save(model.state_dict(), pytorch_dump_path)   if __name__ == "__main__"...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...icial (now deprecated) GitHub: https://github.com/tensorflow/models/tree/v2.3.0/official/nlp/bert  TF2.x uses ...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 7

Context: ...r(__name__)   def load_tf2_weights_in_bert(model, tf_checkpoint_path, config):     tf_path = os.path.abspath(tf_checkp...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...s_in_bert(model, tf_checkpoint_path, config):     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 3

Context: ...ion_embeddings                     # layer_num 2: token_type_embeddings                     continue                 elif...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...port os import re  import tensorflow as tf import torch  from transformers import BertConfig, BertModel f...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rt re  import tensorflow as tf import torch  from transformers import BertConfig, BertModel from transformers.ut...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...om transformers import BertConfig, BertModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ...bedding layers                     # layer_num 0: word_embeddings                     # layer_num 1: position_embed...

[View in documentation](convert_bert_original_tf2_checkpoint_to_pytorch.py_docs.md)

