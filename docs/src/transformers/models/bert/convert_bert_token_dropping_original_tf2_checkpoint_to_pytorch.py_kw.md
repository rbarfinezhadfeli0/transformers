# Keywords: convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py

**File**: `src/transformers/models/bert/convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py`
**Keywords extracted**: 53

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--tf_checkpoi...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...flow as tf import torch  from transformers import BertConfig, BertForMaskedLM from transformers.models.bert.mo...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertIntermediate`

Occurrences: 2

Context: ...ansformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertPooler,  ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ....modeling_bert import (     BertIntermediate,     BertLayer,     BertOutput,     BertPooler,     BertSelfAtte...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertOutput`

Occurrences: 2

Context: ...import (     BertIntermediate,     BertLayer,     BertOutput,     BertPooler,     BertSelfAttention,     BertS...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertPooler`

Occurrences: 4

Context: ...tIntermediate,     BertLayer,     BertOutput,     BertPooler,     BertSelfAttention,     BertSelfOutput, ) fro...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...   BertLayer,     BertOutput,     BertPooler,     BertSelfAttention,     BertSelfOutput, ) from transformers.utils im...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `BertSelfOutput`

Occurrences: 2

Context: ...utput,     BertPooler,     BertSelfAttention,     BertSelfOutput, ) from transformers.utils import logging   loggi...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...se.bias.data.shape         )          self_output.LayerNorm.weight.data = get_encoder_layer_array(layer_index...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...t from the "Token Dropping" implementation into a PyTorch-compatible BERT model. The official implementatio...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 2

Context: ...mentation of "Token Dropping" can be found in the TensorFlow Models repository:  https://github.com/tensorflow...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--tf_checkpoint_path", type=str, requir...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ster/official/projects/token_dropping """  import argparse  import tensorflow as tf import torch  from trans...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 2

Context: ... path."     )     parser.add_argument(         "--bert_config_file",         type=str,         required=True,       ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `bert_output`

Occurrences: 5

Context: ...termediate_dense/bias")          # Output         bert_output: BertOutput = layer.output          bert_output.d...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 3

Context: ...rt_checkpoint_to_pytorch(tf_checkpoint_path: str, config_path: str, pytorch_dump_path: str):     def get_masked...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `convert_checkpoint_to_pytorch`

Occurrences: 2

Context: ...port logging   logging.set_verbosity_info()   def convert_checkpoint_to_pytorch(tf_checkpoint_path: str, config_path: str, pytorc...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `embedding_table`

Occurrences: 1

Context: ...ord_embeddings.weight.data = get_masked_lm_array("embedding_table")      # Pooling     model.bert.pooler = BertPool...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...g from {config_path}...")     config = BertConfig.from_json_file(config_path)     model = BertForMaskedLM(config) ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 4

Context: ...  array = array.transpose()          return torch.from_numpy(array)      def get_encoder_array(name: str):    ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...out any errors ;)     new_model = BertForMaskedLM.from_pretrained(pytorch_dump_path)     print(new_model.eval())   ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `full_name`

Occurrences: 8

Context: ...:     def get_masked_lm_array(name: str):         full_name = f"masked_lm/{name}/.ATTRIBUTES/VARIABLE_VALUE" ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `get_encoder_array`

Occurrences: 7

Context: ...          return torch.from_numpy(array)      def get_encoder_array(name: str):         full_name = f"encoder/{name}/...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `get_encoder_attention_layer_array`

Occurrences: 9

Context: ...          return torch.from_numpy(array)      def get_encoder_attention_layer_array(layer_index: int, name: str, original_shape):    ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `get_encoder_layer_array`

Occurrences: 9

Context: ...          return torch.from_numpy(array)      def get_encoder_layer_array(layer_index: int, name: str):         full_name =...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `get_masked_lm_array`

Occurrences: 6

Context: ...onfig_path: str, pytorch_dump_path: str):     def get_masked_lm_array(name: str):         full_name = f"masked_lm/{name...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `layer_index`

Occurrences: 22

Context: ...rom_numpy(array)      def get_encoder_layer_array(layer_index: int, name: str):         full_name = f"encoder/_...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...head.LayerNorm.weight.data = get_masked_lm_array("layer_norm/gamma")     lm_head.LayerNorm.bias.data = get_mas...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...("_embedding_norm_layer/beta")      # LM Head     lm_head = model.cls.predictions.transform      lm_head.de...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 4

Context: ...TRIBUTES/VARIABLE_VALUE"         array = tf.train.load_variable(tf_checkpoint_path, full_name)          if "kerne...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ... BertSelfOutput, ) from transformers.utils import logging   logging.set_verbosity_info()   def convert_chec...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `masked_lm`

Occurrences: 1

Context: ...masked_lm_array(name: str):         full_name = f"masked_lm/{name}/.ATTRIBUTES/VARIABLE_VALUE"         array ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ig, BertForMaskedLM from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `new_model`

Occurrences: 2

Context: ...tion test - should load without any errors ;)     new_model = BertForMaskedLM.from_pretrained(pytorch_dump_pa...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...  # Layers     for layer_index in range(0, config.num_hidden_layers):         layer: BertLayer = model.bert.encoder.l...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `original_shape`

Occurrences: 2

Context: ...ttention_layer_array(layer_index: int, name: str, original_shape):         full_name = f"encoder/_transformer_laye...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e output PyTorch model.",     )     args = parser.parse_args()     convert_checkpoint_to_pytorch(args.tf_check...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...eta")      # Embeddings     model.bert.embeddings.position_embeddings.weight.data = get_encoder_array("_position_embedd...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...ytorch(tf_checkpoint_path: str, config_path: str, pytorch_dump_path: str):     def get_masked_lm_array(name: str):   ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..._layer/bias")      # Export final model     model.save_pretrained(pytorch_dump_path)      # Integration test - shou...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 13

Context: ...er[layer_index]          # Self-attention         self_attn: BertSelfAttention = layer.attention.self        ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `self_output`

Occurrences: 7

Context: ...       )          # Self-attention Output         self_output: BertSelfOutput = layer.attention.output         ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()   def convert_checkpoint_to_pytorch(tf_checkpoi...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...TensorFlow Models repository:  https://github.com/tensorflow/models/tree/master/official/projects/token_droppi...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 7

Context: ...bosity_info()   def convert_checkpoint_to_pytorch(tf_checkpoint_path: str, config_path: str, pytorch_dump_path: str): ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `token_dropping`

Occurrences: 1

Context: ...m/tensorflow/models/tree/master/official/projects/token_dropping """  import argparse  import tensorflow as tf imp...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 1

Context: ...ding_layer/embeddings")     model.bert.embeddings.token_type_embeddings.weight.data = get_encoder_array("_type_embedding_...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 5

Context: ...  import argparse  import tensorflow as tf import torch  from transformers import BertConfig, BertForMask...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...parse  import tensorflow as tf import torch  from transformers import BertConfig, BertForMaskedLM from transform...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.bert.modeling_bert`

Occurrences: 1

Context: ...nsformers import BertConfig, BertForMaskedLM from transformers.models.bert.modeling_bert import (     BertIntermediate,     BertLayer,    ...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...    BertSelfAttention,     BertSelfOutput, ) from transformers.utils import logging   logging.set_verbosity_info()   d...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...ray("layer_norm/beta")      model.bert.embeddings.word_embeddings.weight.data = get_masked_lm_array("embedding_tabl...

[View in documentation](convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py_docs.md)

