# Keywords: convert_bigbird_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/big_bird/convert_bigbird_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 74

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...ppend(f"{scope_names[0]}")                 except AttributeError:                     logger.info(f"Skipping {m_na...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BigBird`

Occurrences: 1

Context: ...s and # limitations under the License. """Convert BigBird checkpoint."""  import argparse import math impor...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BigBirdConfig`

Occurrences: 2

Context: ...import os  import torch  from transformers import BigBirdConfig, BigBirdForPreTraining, BigBirdForQuestionAnsweri...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BigBirdForPreTraining`

Occurrences: 2

Context: ...rt torch  from transformers import BigBirdConfig, BigBirdForPreTraining, BigBirdForQuestionAnswering from transformers.ut...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `BigBirdForQuestionAnswering`

Occurrences: 2

Context: ...mers import BigBirdConfig, BigBirdForPreTraining, BigBirdForQuestionAnswering from transformers.utils import logging   logger =...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...attention/self",     "output_layer_norm": "output/LayerNorm",     "attention_output": "attention/output/dense...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 8

Context: ...error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be installed. Please see ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._path)      if len(init_vars) <= 0:         raise ValueError("Loaded trained variables cannot be empty.")     ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...  name = txt_name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...ame]         name = txt_name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...icense. """Convert BigBird checkpoint."""  import argparse import math import os  import torch  from transfo...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `attention_output`

Occurrences: 1

Context: ...    "output_layer_norm": "output/LayerNorm",     "attention_output": "attention/output/dense",     "output": "output...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `big_bird_attention`

Occurrences: 1

Context: ...et_verbosity_info()   _TRIVIA_QA_MAPPING = {     "big_bird_attention": "attention/self",     "output_layer_norm": "out...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `big_bird_config_file`

Occurrences: 4

Context: ...vert_tf_checkpoint_to_pytorch(tf_checkpoint_path, big_bird_config_file, pytorch_dump_path, is_trivia_qa):     # Initiali...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")      if is_trivia_qa:         model =...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ...: {', '.join(pt_names)}.")     return model   def convert_tf_checkpoint_to_pytorch(tf_checkpoint_path, big_bird_config_file, pytorch...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...itialise PyTorch model     config = BigBirdConfig.from_json_file(big_bird_config_file)     print(f"Building PyTorc...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...} from {txt_name}.")         pointer.data = torch.from_numpy(array)         tf_weights.pop(txt_name, None)    ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   _TRIVIA_...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...htDecayOptimizer", "AdamWeightDecayOptimizer_1", "global_step"]             for n in name         ):           ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 9

Context: ...a pytorch model."""      def load_tf_weights_bert(init_vars, tf_path):         names = []         tf_weights ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `is_trivia_qa`

Occurrences: 9

Context: ...tf_weights_in_big_bird(model, tf_checkpoint_path, is_trivia_qa=False):     """Load tf checkpoints in a pytorch m...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_name_items`

Occurrences: 4

Context: ...ormer_scaffold" in name_items[0]:                 layer_name_items = name_items[0].split("_")                 if len...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...  "layer_normalization": "output/LayerNorm",     "layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifi...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_normalization`

Occurrences: 1

Context: ...dings",     "embeddings": "bert/embeddings",     "layer_normalization": "output/LayerNorm",     "layer_norm": "LayerNor...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...(tf_path).variables if is_trivia_qa else tf.train.list_variables(tf_path)      if len(init_vars) <= 0:         rai...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_bert`

Occurrences: 2

Context: ...ad tf checkpoints in a pytorch model."""      def load_tf_weights_bert(init_vars, tf_path):         names = []         t...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_big_bird`

Occurrences: 2

Context: ...iate/dense",     "dense_1": "qa_outputs", }   def load_tf_weights_in_big_bird(model, tf_checkpoint_path, is_trivia_qa=False):  ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_trivia_qa`

Occurrences: 2

Context: ... array          return names, tf_weights      def load_tf_weights_trivia_qa(init_vars):         names = []         tf_weights...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ... shape in init_vars:             array = tf.train.load_variable(tf_path, name)             name = name.replace("b...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rQuestionAnswering from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 8

Context: ... pointer = model         pt_name = []         for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `math`

Occurrences: 3

Context: ...rt BigBird checkpoint."""  import argparse import math import os  import torch  from transformers import...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `name_items`

Occurrences: 5

Context: ...  for i, var in enumerate(init_vars):             name_items = var.name.split("/")              if "transforme...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...ape {var.shape}")             array = var.value().numpy()             names.append(name)             tf_w...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 1

Context: ...end("weight")             elif scope_names[0] == "output_bias" or scope_names[0] == "beta":                 poi...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_layer_norm`

Occurrences: 1

Context: ...     "big_bird_attention": "attention/self",     "output_layer_norm": "output/LayerNorm",     "attention_output": "at...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 1

Context: ...ppend("bias")             elif scope_names[0] == "output_weights":                 pointer = getattr(pointer, "wei...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...l with a trivia_qa head."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(         a...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...eddings": "bert/embeddings/word_embeddings",     "position_embedding": "bert/embeddings/position_embeddings",     "typ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ings",     "position_embedding": "bert/embeddings/position_embeddings",     "type_embeddings": "bert/embeddings/token_t...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pt_name`

Occurrences: 12

Context: ...         continue         pointer = model         pt_name = []         for m_name in name:             if r...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pt_names`

Occurrences: 3

Context: ..."Loaded trained variables cannot be empty.")      pt_names = list(model.state_dict().keys())      if is_triv...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pt_weight_name`

Occurrences: 3

Context: ...ter.shape, array.shape)             raise         pt_weight_name = ".".join(pt_name)         logger.info(f"Initial...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 5

Context: ...pytorch(tf_checkpoint_path, big_bird_config_file, pytorch_dump_path, is_trivia_qa):     # Initialise PyTorch model   ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `qa_classifier`

Occurrences: 1

Context: ..."layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifier",     "dense": "intermediate/dense",     "dense_1...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `qa_outputs`

Occurrences: 1

Context: ...   "dense": "intermediate/dense",     "dense_1": "qa_outputs", }   def load_tf_weights_in_big_bird(model, tf_c...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)   if __name__ == "__main__":  ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `saved_model`

Occurrences: 1

Context: ...  # Load weights from TF model     init_vars = tf.saved_model.load(tf_path).variables if is_trivia_qa else tf.t...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 13

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `self_attention_layer_norm`

Occurrences: 1

Context: ...output/dense",     "output": "output/dense",     "self_attention_layer_norm": "attention/output/LayerNorm",     "intermediate...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   _TRIVIA_QA_MAPPING = {     "big_bird_attentio...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...les cannot be empty.")      pt_names = list(model.state_dict().keys())      if is_trivia_qa:         names, tf...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...r.add_argument(         "--is_trivia_qa", action="store_true", help="Whether to convert a model with a trivia_...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 6

Context: ...puts", }   def load_tf_weights_in_big_bird(model, tf_checkpoint_path, is_trivia_qa=False):     """Load tf checkpoints ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 7

Context: ...odel."""      def load_tf_weights_bert(init_vars, tf_path):         names = []         tf_weights = {}     ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 11

Context: ...t(init_vars, tf_path):         names = []         tf_weights = {}          for name, shape in init_vars:      ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 1

Context: ...eddings",     "type_embeddings": "bert/embeddings/token_type_embeddings",     "embeddings": "bert/embeddings",     "layer...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...""  import argparse import math import os  import torch  from transformers import BigBirdConfig, BigBirdF...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformer_scaffold`

Occurrences: 1

Context: ...name_items = var.name.split("/")              if "transformer_scaffold" in name_items[0]:                 layer_name_ite...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...rgparse import math import os  import torch  from transformers import BigBirdConfig, BigBirdForPreTraining, BigB...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...dForPreTraining, BigBirdForQuestionAnswering from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `trivia_qa`

Occurrences: 1

Context: ...re_true", help="Whether to convert a model with a trivia_qa head."     )     args = parser.parse_args()     c...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `trivia_qa_head`

Occurrences: 1

Context: ...t/LayerNorm",     "layer_norm": "LayerNorm",     "trivia_qa_head": "qa_classifier",     "dense": "intermediate/den...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `txt_name`

Occurrences: 11

Context: ...load_tf_weights_bert(init_vars, tf_path)      for txt_name in names:         array = tf_weights[txt_name]   ...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `type_embeddings`

Occurrences: 1

Context: ...ing": "bert/embeddings/position_embeddings",     "type_embeddings": "bert/embeddings/token_type_embeddings",     "e...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...",     "intermediate": "intermediate/dense",     "word_embeddings": "bert/embeddings/word_embeddings",     "positio...

[View in documentation](convert_bigbird_original_tf_checkpoint_to_pytorch.py_docs.md)

