# Keywords: convert_xlnet_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/xlnet/convert_xlnet_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 1

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 2

Context: ...hed"                     )                 except AssertionError as e:                     e.args += (p_i.shape, a...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ...LNetLMHeadModel, ) from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   GLUE_TASKS_NUM_LABELS = ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...          {                 layer_str + "rel_attn/LayerNorm/gamma": b.rel_attn.layer_norm.weight,            ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 12

Context: ...ts=None):     """     A map of modules from TF to PyTorch. I use a map to keep the PyTorch model as identic...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow models in PyTorch, requires TensorFlow to be inst...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 1

Context: ...    array = tf_weights[name]         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 1

Context: ...ntinue         array = tf_weights[name]         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--tf_checkpoint_path", default=None, ty...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert BERT checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `arr_i`

Occurrences: 5

Context: ...for i, p_i in enumerate(pointer):                 arr_i = array[i, ...]                 try:             ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `bert_config_file`

Occurrences: 2

Context: ...et_checkpoint_to_pytorch(     tf_checkpoint_path, bert_config_file, pytorch_dump_folder_path, finetuning_task=None )...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `build_tf_xlnet_to_pytorch_map`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def build_tf_xlnet_to_pytorch_map(model, config, tf_weights=None):     """     A ma...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 2

Context: ...PyTorch XLNetForSequenceClassification model from configuration: {config}")         config.finetuning_task = fine...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_xlnet_checkpoint_to_pytorch`

Occurrences: 2

Context: ...join(tf_weights.keys())}")     return model   def convert_xlnet_checkpoint_to_pytorch(     tf_checkpoint_path, bert_config_file, pytorc...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `finetuning_task`

Occurrences: 17

Context: ...attr(model, "logits_proj")             and config.finetuning_task is not None             and f"model/regression_{c...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...Initialise PyTorch model     config = XLNetConfig.from_json_file(bert_config_file)      finetuning_task = finetuni...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ... for layer {i}")                 p_i.data = torch.from_numpy(arr_i)         else:             try:            ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...}   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def build_tf_xlnet_to_pytorch_map(mod...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ...       raise     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_weights...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...ayer_str + "rel_attn/LayerNorm/gamma": b.rel_attn.layer_norm.weight,                 layer_str + "rel_attn/Lay...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_str`

Occurrences: 14

Context: ...s     for i, b in enumerate(model.layer):         layer_str = f"model/transformer/layer_{i}/"         tf_to_p...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_weights = {}     for name, shape ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `lm_loss`

Occurrences: 3

Context: ...model, "transformer"):         if hasattr(model, "lm_loss"):             # We will load also the output bia...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_xlnet`

Occurrences: 2

Context: ...st,         }     )     return tf_to_pt_map   def load_tf_weights_in_xlnet(model, config, tf_path):     """Load tf checkpoin...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         tf_weights[name] = array  ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logits_proj`

Occurrences: 3

Context: ...ary.bias         if (             hasattr(model, "logits_proj")             and config.finetuning_task is not N...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `lookup_table`

Occurrences: 1

Context: ...  {             "model/transformer/word_embedding/lookup_table": model.word_embedding.weight,             "model...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `mask_emb`

Occurrences: 3

Context: ..._embedding.weight,             "model/transformer/mask_emb/mask_emb": model.mask_emb,         }     )      #...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ....finetuning_task = finetuning_task         config.num_labels = GLUE_TASKS_NUM_LABELS[finetuning_task]         ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nts in a pytorch model"""     try:         import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ow model was fine-tuned",     )     args = parser.parse_args()     print(args)      convert_xlnet_checkpoint_t...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 3

Context: ....join(pytorch_dump_folder_path, WEIGHTS_NAME)     pytorch_config_dump_path = os.path.join(pytorch_dump_folder_path, CONFIG_N...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 5

Context: ...ytorch(     tf_checkpoint_path, bert_config_file, pytorch_dump_folder_path, finetuning_task=None ):     # Initialise PyTorch...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...tf_checkpoint_path)      # Save pytorch-model     pytorch_weights_dump_path = os.path.join(pytorch_dump_folder_path, WEIGHTS_...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_r_bias`

Occurrences: 3

Context: ...del.layer:             r_r_list.append(b.rel_attn.r_r_bias)             r_w_list.append(b.rel_attn.r_w_bias)...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_r_list`

Occurrences: 4

Context: ...positioning biases     if config.untie_r:         r_r_list = []         r_w_list = []         r_s_list = [] ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_s_bias`

Occurrences: 3

Context: ....r_w_bias)             r_s_list.append(b.rel_attn.r_s_bias)             seg_embed_list.append(b.rel_attn.seg...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_s_list`

Occurrences: 4

Context: ...      r_r_list = []         r_w_list = []         r_s_list = []         seg_embed_list = []         for b in...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_w_bias`

Occurrences: 3

Context: ....r_r_bias)             r_w_list.append(b.rel_attn.r_w_bias)             r_s_list.append(b.rel_attn.r_s_bias)...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_w_list`

Occurrences: 4

Context: ... if config.untie_r:         r_r_list = []         r_w_list = []         r_s_list = []         seg_embed_list...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `rel_attn`

Occurrences: 18

Context: ...pdate(             {                 layer_str + "rel_attn/LayerNorm/gamma": b.rel_attn.layer_norm.weight,  ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `seg_embed`

Occurrences: 3

Context: ...ias)             seg_embed_list.append(b.rel_attn.seg_embed)     else:         r_r_list = [model.r_r_bias]   ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `seg_embed_list`

Occurrences: 4

Context: ...      r_w_list = []         r_s_list = []         seg_embed_list = []         for b in model.layer:             r_...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `sequence_summary`

Occurrences: 3

Context: ...] = model.lm_loss.bias         if hasattr(model, "sequence_summary") and "model/sequnece_summary/summary/kernel" in ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `sequnece_summary`

Occurrences: 3

Context: ... if hasattr(model, "sequence_summary") and "model/sequnece_summary/summary/kernel" in tf_weights:             # We w...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...nli": 2,     "rte": 2,     "wnli": 2, }   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def bui...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ytorch_weights_dump_path)}")     torch.save(model.state_dict(), pytorch_weights_dump_path)     print(f"Save co...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...   try:         import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 4

Context: ...el   def convert_xlnet_checkpoint_to_pytorch(     tf_checkpoint_path, bert_config_file, pytorch_dump_folder_path, fine...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 3

Context: ...map   def load_tf_weights_in_xlnet(model, config, tf_path):     """Load tf checkpoints in a pytorch model""...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_to_pt_map`

Occurrences: 12

Context: ...ginal PyTorch     model as possible.     """      tf_to_pt_map = {}      if hasattr(model, "transformer"):      ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 12

Context: ... def build_tf_xlnet_to_pytorch_map(model, config, tf_weights=None):     """     A map of modules from TF to Py...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...", encoding="utf-8") as f:         f.write(config.to_json_string())   if __name__ == "__main__":     parser = argp...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import (     XLNetConfig,     ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import (     XLNetConfig,     XLNetForQuestionAns...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...uenceClassification,     XLNetLMHeadModel, ) from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   GLUE_...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `untie_r`

Occurrences: 1

Context: ...      # Relative positioning biases     if config.untie_r:         r_r_list = []         r_w_list = []     ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `word_embedding`

Occurrences: 2

Context: ....update(         {             "model/transformer/word_embedding/lookup_table": model.word_embedding.weight,      ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

### `xlnet_config_file`

Occurrences: 2

Context: ... path."     )     parser.add_argument(         "--xlnet_config_file",         default=None,         type=str,        ...

[View in documentation](convert_xlnet_original_tf_checkpoint_to_pytorch.py_docs.md)

