# Keywords: convert_convbert_original_tf1_checkpoint_to_pytorch.py

**File**: `src/transformers/models/convbert/convert_convbert_original_tf1_checkpoint_to_pytorch.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `ConvBertConfig`

Occurrences: 2

Context: ...ttrgetter  import torch  from transformers import ConvBertConfig, ConvBertModel from transformers.utils import log...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `ConvBertModel`

Occurrences: 2

Context: ...t torch  from transformers import ConvBertConfig, ConvBertModel from transformers.utils import logging   logger =...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...  try:         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...dings/token_type_embeddings",         "embeddings.LayerNorm.weight": "electra/embeddings/LayerNorm/gamma",   ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...cense. """Convert ConvBERT checkpoint."""  import argparse import os from operator import attrgetter  import...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `attrgetter`

Occurrences: 2

Context: ..."  import argparse import os from operator import attrgetter  import torch  from transformers import ConvBertC...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `conv_attn_kernel`

Occurrences: 2

Context: ...       f"electra/encoder/layer_{j}/attention/self/conv_attn_kernel/kernel"         )         param_mapping[f"encoder...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `conv_attn_key`

Occurrences: 4

Context: ...       f"electra/encoder/layer_{j}/attention/self/conv_attn_key/depthwise_kernel"         )         param_mapping...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `conv_attn_point`

Occurrences: 2

Context: ...       f"electra/encoder/layer_{j}/attention/self/conv_attn_point/kernel"         )         param_mapping[f"encoder...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `conv_kernel_layer`

Occurrences: 2

Context: ... param_mapping[f"encoder.layer.{j}.attention.self.conv_kernel_layer.weight"] = (             f"electra/encoder/layer_...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `conv_out_layer`

Occurrences: 2

Context: ... param_mapping[f"encoder.layer.{j}.attention.self.conv_out_layer.weight"] = (             f"electra/encoder/layer_...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `convbert_config_file`

Occurrences: 4

Context: ...rig_tf1_checkpoint_to_pytorch(tf_checkpoint_path, convbert_config_file, pytorch_dump_path):     conf = ConvBertConfig.fr...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `convert_orig_tf1_checkpoint_to_pytorch`

Occurrences: 2

Context: ...       result.data = value     return model   def convert_orig_tf1_checkpoint_to_pytorch(tf_checkpoint_path, convbert_config_file, pytorch...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `depthwise_kernel`

Occurrences: 2

Context: ...ra/encoder/layer_{j}/attention/self/conv_attn_key/depthwise_kernel"         )         param_mapping[f"encoder.layer....

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `embeddings_project`

Occurrences: 4

Context: ...s": "electra/embeddings/LayerNorm/beta",         "embeddings_project.weight": "electra/embeddings_project/kernel",    ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...le, pytorch_dump_path):     conf = ConvBertConfig.from_json_file(convbert_config_file)     model = ConvBertModel(c...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...= param_mapping[param_name]         value = torch.from_numpy(tf_data[tf_name])         logger.info(f"TF: {tf_n...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `g_dense`

Occurrences: 3

Context: ...onfig.num_groups > 1:         group_dense_name = "g_dense"     else:         group_dense_name = "dense"    ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `group_dense_name`

Occurrences: 6

Context: ...ias",     }     if config.num_groups > 1:         group_dense_name = "g_dense"     else:         group_dense_name = ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_data = ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `key_conv_attn_layer`

Occurrences: 3

Context: ... param_mapping[f"encoder.layer.{j}.attention.self.key_conv_attn_layer.depthwise.weight"] = (             f"electra/enco...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_data = {}     for name, shape in ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_convbert`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_convbert(model, config, tf_checkpoint_path):     """Load t...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         tf_data[name] = array     ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...fig, ConvBertModel from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...j}/output/LayerNorm/beta"      for param in model.named_parameters():         param_name = param[0]         retrieve...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ...tra/embeddings_project/bias",     }     if config.num_groups > 1:         group_dense_name = "g_dense"     els...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...p_dense_name = "dense"      for j in range(config.num_hidden_layers):         param_mapping[f"encoder.layer.{j}.atten...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `operator`

Occurrences: 1

Context: ...RT checkpoint."""  import argparse import os from operator import attrgetter  import torch  from transformer...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `param_mapping`

Occurrences: 25

Context: ...tf_path, name)         tf_data[name] = array      param_mapping = {         "embeddings.word_embeddings.weight": ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...   for param in model.named_parameters():         param_name = param[0]         retriever = attrgetter(param_n...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_orig_tf1_checkpoint_to_pytorch(args...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `pointwise_kernel`

Occurrences: 2

Context: ...ra/encoder/layer_{j}/attention/self/conv_attn_key/pointwise_kernel"         )         param_mapping[f"encoder.layer....

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: .../embeddings/word_embeddings",         "embeddings.position_embeddings.weight": "electra/embeddings/position_embeddings"...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 4

Context: ...pytorch(tf_checkpoint_path, convbert_config_file, pytorch_dump_path):     conf = ConvBertConfig.from_json_file(convbe...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...nvbert(model, conf, tf_checkpoint_path)     model.save_pretrained(pytorch_dump_path)   if __name__ == "__main__":  ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_convbert(model, config...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ts in a pytorch model."""     try:         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...   def load_tf_weights_in_convbert(model, config, tf_checkpoint_path):     """Load tf checkpoints in a pytorch model."...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `tf_data`

Occurrences: 3

Context: ... init_vars = tf.train.list_variables(tf_path)     tf_data = {}     for name, shape in init_vars:         lo...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `tf_name`

Occurrences: 9

Context: ...m_name)         result = retriever(model)         tf_name = param_mapping[param_name]         value = torch...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...eddings/position_embeddings",         "embeddings.token_type_embeddings.weight": "electra/embeddings/token_type_embedding...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...import os from operator import attrgetter  import torch  from transformers import ConvBertConfig, ConvBer...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...om operator import attrgetter  import torch  from transformers import ConvBertConfig, ConvBertModel from transfo...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...formers import ConvBertConfig, ConvBertModel from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ... array      param_mapping = {         "embeddings.word_embeddings.weight": "electra/embeddings/word_embeddings",   ...

[View in documentation](convert_convbert_original_tf1_checkpoint_to_pytorch.py_docs.md)

