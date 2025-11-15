# Keywords: convert_transfo_xl_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/deprecated/transfo_xl/convert_transfo_xl_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 88

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 1

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculated m and v         # which are not req...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dum...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 2

Context: ...t p_i.shape == arr_i.shape                 except AssertionError as e:                     e.args += (p_i.shape, a...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CONFIG_NAME`

Occurrences: 2

Context: ... VOCAB_FILES_NAMES from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logger = logging.get_log...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CORPUS_NAME`

Occurrences: 2

Context: ...recated.transfo_xl.tokenization_transfo_xl import CORPUS_NAME, VOCAB_FILES_NAMES from transformers.utils import...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `CoreNet`

Occurrences: 4

Context: ...        layer_str + "ff/layer_1/kernel": b.pos_ff.CoreNet[0].weight,                 layer_str + "ff/layer_...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...          {                 layer_str + "rel_attn/LayerNorm/gamma": b.dec_attn.layer_norm.weight,            ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..._l.bias})             else:                 raise NotImplementedError                 # I don't think this is implement...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 12

Context: ... config):     """     A map of modules from TF to PyTorch. This time I use a map to keep the PyTorch model ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 5

Context: ...ror:         logger.error(             "Loading a TensorFlow models in PyTorch, requires TensorFlow to be inst...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TransfoXLConfig`

Occurrences: 3

Context: ...mport sys  import torch  from transformers import TransfoXLConfig, TransfoXLLMHeadModel from transformers.models.de...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 1

Context: ...    array = tf_weights[name]         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 1

Context: ...eights         array = tf_weights[name]         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adaptive_embed`

Occurrences: 1

Context: ...mb.emb_projs)):         layer_str = f"transformer/adaptive_embed/cutoff_{i}/"         tf_to_pt_map.update({layer_s...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adaptive_softmax`

Occurrences: 3

Context: ...pdate(             {                 "transformer/adaptive_softmax/cutoff_0/cluster_W": model.crit.cluster_weight,  ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--pytorch_dump_folder_path",         de...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ransformer XL checkpoint and datasets."""  import argparse import os import pickle import sys  import torch ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `arr_i`

Occurrences: 4

Context: ...for i, p_i in enumerate(pointer):                 arr_i = array[i, ...]                 try:             ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `build_tf_to_pytorch_map`

Occurrences: 2

Context: ...tils sys.modules["vocabulary"] = data_utils   def build_tf_to_pytorch_map(model, config):     """     A map of modules from...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `cluster_b`

Occurrences: 1

Context: ...           "transformer/adaptive_softmax/cutoff_0/cluster_b": model.crit.cluster_bias,             }         ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `cluster_bias`

Occurrences: 1

Context: .../adaptive_softmax/cutoff_0/cluster_b": model.crit.cluster_bias,             }         )         for i, (out_l, p...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `cluster_weight`

Occurrences: 1

Context: .../adaptive_softmax/cutoff_0/cluster_W": model.crit.cluster_weight,                 "transformer/adaptive_softmax/cu...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `config_path`

Occurrences: 2

Context: ... # Convert a pre-trained TensorFlow model         config_path = os.path.abspath(transfo_xl_config_file)        ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 2

Context: ...file)         print(f"Building PyTorch model from configuration: {config}")         model = TransfoXLLMHeadModel(...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_transfo_xl_checkpoint_to_pytorch`

Occurrences: 2

Context: ...join(tf_weights.keys())}")     return model   def convert_transfo_xl_checkpoint_to_pytorch(     tf_checkpoint_path, transfo_xl_config_file, ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `corpus_dict_no_vocab`

Occurrences: 3

Context: ...pus_vocab_dict, pytorch_vocab_dump_path)          corpus_dict_no_vocab = corpus.__dict__         corpus_dict_no_vocab.po...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `corpus_vocab_dict`

Occurrences: 2

Context: ...vocabulary to {pytorch_vocab_dump_path}")         corpus_vocab_dict = corpus.vocab.__dict__         torch.save(corpus...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `data_utils`

Occurrences: 8

Context: ...ated.transfo_xl import tokenization_transfo_xl as data_utils from transformers.models.deprecated.transfo_xl.to...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `dec_attn`

Occurrences: 7

Context: ...        layer_str + "rel_attn/LayerNorm/gamma": b.dec_attn.layer_norm.weight,                 layer_str + "r...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `emb_layers`

Occurrences: 1

Context: ...(embed_l, proj_l) in enumerate(zip(model.word_emb.emb_layers, model.word_emb.emb_projs)):         layer_str = ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `emb_projs`

Occurrences: 1

Context: ...ate(zip(model.word_emb.emb_layers, model.word_emb.emb_projs)):         layer_str = f"transformer/adaptive_emb...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `embed_l`

Occurrences: 2

Context: ...= model.transformer      # Embeddings     for i, (embed_l, proj_l) in enumerate(zip(model.word_emb.emb_laye...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...       else:             config = TransfoXLConfig.from_json_file(transfo_xl_config_file)         print(f"Building ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ... for layer {i}")                 p_i.data = torch.from_numpy(arr_i)         else:             try:            ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...IG_NAME, WEIGHTS_NAME, logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()  # We do t...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ...el, config)      # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_weights...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...ayer_str + "rel_attn/LayerNorm/gamma": b.dec_attn.layer_norm.weight,                 layer_str + "rel_attn/Lay...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `layer_str`

Occurrences: 20

Context: ...t_projs, config.tie_projs)         ):             layer_str = f"transformer/adaptive_softmax/cutoff_{i}/"    ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     tf_weights = {}     for name, shape ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_transfo_xl`

Occurrences: 2

Context: ...w_bias": r_w_list})     return tf_to_pt_map   def load_tf_weights_in_transfo_xl(model, config, tf_path):     """Load tf checkpoin...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         tf_weights[name] = array  ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `lookup_table`

Occurrences: 2

Context: ...                tf_to_pt_map.update({layer_str + "lookup_table": out_l.weight, layer_str + "b": out_l.bias})    ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...nts in a pytorch model"""     try:         import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `o_net`

Occurrences: 1

Context: ...      layer_str + "rel_attn/o/kernel": b.dec_attn.o_net.weight,                 layer_str + "rel_attn/qkv...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `out_l`

Occurrences: 4

Context: ...ter_bias,             }         )         for i, (out_l, proj_l, tie_proj) in enumerate(             zip(...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `out_layers`

Occurrences: 1

Context: ...ie_proj) in enumerate(             zip(model.crit.out_layers, model.crit.out_projs, config.tie_projs)         ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `out_projs`

Occurrences: 1

Context: ...            zip(model.crit.out_layers, model.crit.out_projs, config.tie_projs)         ):             layer_s...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ing it files you trust.",     )     args = parser.parse_args()     convert_transfo_xl_checkpoint_to_pytorch(  ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pickle`

Occurrences: 3

Context: ...nd datasets."""  import argparse import os import pickle import sys  import torch  from transformers impor...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pos_ff`

Occurrences: 6

Context: ...              layer_str + "ff/LayerNorm/gamma": b.pos_ff.layer_norm.weight,                 layer_str + "f...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pretrained_vocab_file`

Occurrences: 1

Context: ...torch_dump_folder_path + "/" + VOCAB_FILES_NAMES["pretrained_vocab_file"]         print(f"Save vocabulary to {pytorch_voc...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `proj_l`

Occurrences: 4

Context: ...s,             }         )         for i, (out_l, proj_l, tie_proj) in enumerate(             zip(model.cr...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_config_dump_path`

Occurrences: 3

Context: ...n(pytorch_dump_folder_path, WEIGHTS_NAME)         pytorch_config_dump_path = os.path.join(pytorch_dump_folder_path, CONFIG_N...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dataset_dump_path`

Occurrences: 3

Context: ...  corpus_dict_no_vocab.pop("vocab", None)         pytorch_dataset_dump_path = pytorch_dump_folder_path + "/" + CORPUS_NAME   ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...(     tf_checkpoint_path, transfo_xl_config_file, pytorch_dump_folder_path, transfo_xl_dataset_file ):     if transfo_xl_dat...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_vocab_dump_path`

Occurrences: 3

Context: ...be better than pickles for the long-term)         pytorch_vocab_dump_path = pytorch_dump_folder_path + "/" + VOCAB_FILES_NA...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_weights_dump_path`

Occurrences: 3

Context: ...ig, tf_path)         # Save pytorch-model         pytorch_weights_dump_path = os.path.join(pytorch_dump_folder_path, WEIGHTS_...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `qkv_net`

Occurrences: 1

Context: ...    layer_str + "rel_attn/qkv/kernel": b.dec_attn.qkv_net.weight,                 layer_str + "rel_attn/r/k...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_net`

Occurrences: 1

Context: ...      layer_str + "rel_attn/r/kernel": b.dec_attn.r_net.weight,                 layer_str + "ff/LayerNorm...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_r_bias`

Occurrences: 4

Context: ...el.layers:             r_r_list.append(b.dec_attn.r_r_bias)             r_w_list.append(b.dec_attn.r_w_bias)...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_r_list`

Occurrences: 4

Context: ...positioning biases     if config.untie_r:         r_r_list = []         r_w_list = []         for b in model...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_w_bias`

Occurrences: 4

Context: ....r_r_bias)             r_w_list.append(b.dec_attn.r_w_bias)     else:         r_r_list = [model.r_r_bias]   ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `r_w_list`

Occurrences: 4

Context: ... if config.untie_r:         r_r_list = []         r_w_list = []         for b in model.layers:             r...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `rel_attn`

Occurrences: 5

Context: ...pdate(             {                 layer_str + "rel_attn/LayerNorm/gamma": b.dec_attn.layer_norm.weight,  ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()  # We do this to be able to load python 2 datas...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ch_weights_dump_path)}")         torch.save(model.state_dict(), pytorch_weights_dump_path)         print(f"Sav...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...   try:         import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 5

Context: ...def convert_transfo_xl_checkpoint_to_pytorch(     tf_checkpoint_path, transfo_xl_config_file, pytorch_dump_folder_path...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 6

Context: ... def load_tf_weights_in_transfo_xl(model, config, tf_path):     """Load tf checkpoints in a pytorch model""...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_to_pt_map`

Occurrences: 11

Context: ...iginal     PyTorch model as possible.     """     tf_to_pt_map = {}      if hasattr(model, "transformer"):      ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_weights`

Occurrences: 8

Context: ... init_vars = tf.train.list_variables(tf_path)     tf_weights = {}     for name, shape in init_vars:         lo...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tie_proj`

Occurrences: 2

Context: ...       }         )         for i, (out_l, proj_l, tie_proj) in enumerate(             zip(model.crit.out_lay...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tie_projs`

Occurrences: 1

Context: ...del.crit.out_layers, model.crit.out_projs, config.tie_projs)         ):             layer_str = f"transformer...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...aptive_softmax/cutoff_{i}/"             if config.tie_word_embeddings:                 tf_to_pt_map.update({layer_str +...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...ncoding="utf-8") as f:             f.write(config.to_json_string())   if __name__ == "__main__":     parser = argp...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tokenization_transfo_xl`

Occurrences: 2

Context: ... transformers.models.deprecated.transfo_xl import tokenization_transfo_xl as data_utils from transformers.models.deprecated...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 6

Context: ...gparse import os import pickle import sys  import torch  from transformers import TransfoXLConfig, Transf...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transfo_xl`

Occurrences: 2

Context: ...XLLMHeadModel from transformers.models.deprecated.transfo_xl import tokenization_transfo_xl as data_utils from...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transfo_xl_config_file`

Occurrences: 6

Context: ...xl_checkpoint_to_pytorch(     tf_checkpoint_path, transfo_xl_config_file, pytorch_dump_folder_path, transfo_xl_dataset_fil...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transfo_xl_dataset_file`

Occurrences: 5

Context: ...transfo_xl_config_file, pytorch_dump_folder_path, transfo_xl_dataset_file ):     if transfo_xl_dataset_file:         # Conv...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...t os import pickle import sys  import torch  from transformers import TransfoXLConfig, TransfoXLLMHeadModel from...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.deprecated.transfo_xl`

Occurrences: 2

Context: ...import TransfoXLConfig, TransfoXLLMHeadModel from transformers.models.deprecated.transfo_xl import tokenization_transfo_xl as data_utils from...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.models.deprecated.transfo_xl.tokenization_transfo_xl`

Occurrences: 1

Context: ...import tokenization_transfo_xl as data_utils from transformers.models.deprecated.transfo_xl.tokenization_transfo_xl import CORPUS_NAME, VOCAB_FILES_NAMES from transf...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...sfo_xl import CORPUS_NAME, VOCAB_FILES_NAMES from transformers.utils import CONFIG_NAME, WEIGHTS_NAME, logging   logge...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `untie_r`

Occurrences: 1

Context: ...      # Relative positioning biases     if config.untie_r:         r_r_list = []         r_w_list = []     ...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

### `word_emb`

Occurrences: 2

Context: ...  for i, (embed_l, proj_l) in enumerate(zip(model.word_emb.emb_layers, model.word_emb.emb_projs)):         l...

[View in documentation](convert_transfo_xl_original_tf_checkpoint_to_pytorch.py_docs.md)

