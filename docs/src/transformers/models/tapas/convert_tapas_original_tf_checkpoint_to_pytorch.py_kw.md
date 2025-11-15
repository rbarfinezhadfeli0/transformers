# Keywords: convert_tapas_original_tf_checkpoint_to_pytorch.py

**File**: `src/transformers/models/tapas/convert_tapas_original_tf_checkpoint_to_pytorch.py`
**Keywords extracted**: 69

---

## Keyword Index

### `AdamWeightDecayOptimizer`

Occurrences: 2

Context: ...        # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to calculate m and v         # which are not requ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ...y shape {array.shape} mismatched")         except AssertionError as e:             e.args += (pointer.shape, array...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...r(pointer, scope_names[0])                 except AttributeError:                     logger.info(f"Skipping {'/'....

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... as np         import tensorflow as tf     except ImportError:         logger.error(             "Loading a Ten...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 7

Context: ...point_path):     """     Load tf checkpoints in a PyTorch model. This is an adaptation from load_tf_weights...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TapasConfig`

Occurrences: 4

Context: ... os  import torch  from transformers import (     TapasConfig,     TapasForMaskedLM,     TapasForQuestionAnswer...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TapasForQuestionAnswering`

Occurrences: 4

Context: ...port (     TapasConfig,     TapasForMaskedLM,     TapasForQuestionAnswering,     TapasForSequenceClassification,     TapasMod...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TapasForSequenceClassification`

Occurrences: 4

Context: ...asForMaskedLM,     TapasForQuestionAnswering,     TapasForSequenceClassification,     TapasModel,     TapasTokenizer, ) from trans...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TapasModel`

Occurrences: 4

Context: ...nswering,     TapasForSequenceClassification,     TapasModel,     TapasTokenizer, ) from transformers.utils im...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TapasTokenizer`

Occurrences: 2

Context: ...pasForSequenceClassification,     TapasModel,     TapasTokenizer, ) from transformers.utils import logging   logge...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...ror:         logger.error(             "Loading a TensorFlow model in PyTorch, requires TensorFlow to be insta...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...inter.shape != array.shape:                 raise ValueError(f"Pointer shape {pointer.shape} and array shape {...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_m`

Occurrences: 2

Context: ...      name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayOptimizer to...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `adam_v`

Occurrences: 2

Context: ...arrays):         name = name.split("/")         # adam_v and adam_m are variables used in AdamWeightDecayO...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--task", default="SQA", type=str, help=...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `aggregation_classifier`

Occurrences: 2

Context: ...agg":                 pointer = getattr(pointer, "aggregation_classifier")                 pointer = getattr(pointer, "bia...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `allow_empty_column_selection`

Occurrences: 2

Context: ...   config.select_one_column = True         config.allow_empty_column_selection = False         config.temperature = 0.0352513   ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `answer_loss_cutoff`

Occurrences: 2

Context: ...         # hparam_utils.py hparams         config.answer_loss_cutoff = 0.664694         config.cell_selection_preferen...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... License. """Convert TAPAS checkpoint."""  import argparse import os  import torch  from transformers import...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `cell_selection_preference`

Occurrences: 2

Context: ...nfig.answer_loss_cutoff = 0.664694         config.cell_selection_preference = 0.207951         config.huber_loss_delta = 0.12...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `column_output_bias`

Occurrences: 2

Context: ...put_weights")             elif scope_names[0] == "column_output_bias":                 pointer = getattr(pointer, "col...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `column_output_weights`

Occurrences: 2

Context: ...output_bias")             elif scope_names[0] == "column_output_weights":                 pointer = getattr(pointer, "col...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 3

Context: ... of     # TapasConfig to False.      # initialize configuration from json file     config = TapasConfig.from_json...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `convert_tf_checkpoint_to_pytorch`

Occurrences: 2

Context: ... = torch.from_numpy(array)     return model   def convert_tf_checkpoint_to_pytorch(     task, reset_position_index_per_cell, tf_chec...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...iguration from json file     config = TapasConfig.from_json_file(tapas_config_file)     # set absolute/relative po...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...ay = np.array(array)         pointer.data = torch.from_numpy(array)     return model   def convert_tf_checkpoi...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...   "AdamWeightDecayOptimizer_1",                 "global_step",                 "seq_relationship",            ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `hparam_utils`

Occurrences: 2

Context: ...config.use_answer_as_supervision = True         # hparam_utils.py hparams         config.answer_loss_cutoff = 0....

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `huber_loss_delta`

Occurrences: 2

Context: ...ll_selection_preference = 0.207951         config.huber_loss_delta = 0.121194         config.init_cell_selection_wei...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_cell_selection_weights_to_zero`

Occurrences: 2

Context: ...config.huber_loss_delta = 0.121194         config.init_cell_selection_weights_to_zero = True         config.select_one_column = True   ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `init_vars`

Occurrences: 2

Context: ... {tf_path}")     # Load weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 2

Context: ...ig to False.      # initialize configuration from json file     config = TapasConfig.from_json_file(tapa...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `list_variables`

Occurrences: 1

Context: ...ad weights from TF model     init_vars = tf.train.list_variables(tf_path)     names = []     arrays = []     for n...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_bert`

Occurrences: 1

Context: ...ts in a PyTorch model. This is an adaptation from load_tf_weights_in_bert      - add cell selection and aggregation heads  ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_tf_weights_in_tapas`

Occurrences: 2

Context: ...gger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_tapas(model, config, tf_checkpoint_path):     """     L...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `load_variable`

Occurrences: 1

Context: ...me} with shape {shape}")         array = tf.train.load_variable(tf_path, name)         names.append(name)        ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ... TapasTokenizer, ) from transformers.utils import logging   logger = logging.get_logger(__name__) logging.s...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `m_name`

Occurrences: 7

Context: ...[0] = "tapas"         pointer = model         for m_name in name:             if re.fullmatch(r"[A-Za-z]+_...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ocab_file=tf_checkpoint_path[:-10] + "vocab.txt", model_max_length=512)     tokenizer.save_pretrained(pytorch_dump_p...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `num_aggregation_labels`

Occurrences: 2

Context: ...        # run_task_main.py hparams         config.num_aggregation_labels = 4         config.use_answer_as_supervision = Tr...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...   """     try:         import re          import numpy as np         import tensorflow as tf     except ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 6

Context: ... model is TapasForSequenceClassification, we skip output_bias and output_weights         # since these are not ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias_agg`

Occurrences: 1

Context: ...regation head             elif scope_names[0] == "output_bias_agg":                 pointer = getattr(pointer, "agg...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_bias_cls`

Occurrences: 3

Context: ... TapasModel, we skip output_bias, output_weights, output_bias_cls and output_weights_cls         # since this model...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights`

Occurrences: 6

Context: ...orSequenceClassification, we skip output_bias and output_weights         # since these are not used for classifica...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights_agg`

Occurrences: 1

Context: ...nter, "bias")             elif scope_names[0] == "output_weights_agg":                 pointer = getattr(pointer, "agg...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `output_weights_cls`

Occurrences: 3

Context: ... output_bias, output_weights, output_bias_cls and output_weights_cls         # since this model does not have MLM and ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_tf_checkpoint_to_pytorch(         a...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 7

Context: ..._per_cell, tf_checkpoint_path, tapas_config_file, pytorch_dump_path ):     # Initialise PyTorch model.     # If you w...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `reset_position_index_per_cell`

Occurrences: 7

Context: ...  def convert_tf_checkpoint_to_pytorch(     task, reset_position_index_per_cell, tf_checkpoint_path, tapas_config_file, pytorch_d...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `run_task_main`

Occurrences: 2

Context: ...(config=config)     elif task == "WTQ":         # run_task_main.py hparams         config.num_aggregation_labels ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)      # Save tokenizer files   ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `scope_names`

Occurrences: 16

Context: ...lmatch(r"[A-Za-z]+_\d+", m_name):                 scope_names = re.split(r"_(\d+)", m_name)             else:  ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `select_one_column`

Occurrences: 2

Context: ...l_selection_weights_to_zero = True         config.select_one_column = True         config.allow_empty_column_selectio...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `seq_relationship`

Occurrences: 1

Context: ...,                 "global_step",                 "seq_relationship",             ]             for n in name        ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__) logging.set_verbosity_info()   def load_tf_weights_in_tapas(model, config, t...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...per_cell",         default=False,         action="store_true",         help="Whether to use relative position ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tapas_config_file`

Occurrences: 4

Context: ...eset_position_index_per_cell, tf_checkpoint_path, tapas_config_file, pytorch_dump_path ):     # Initialise PyTorch mo...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tensorflow`

Occurrences: 2

Context: ...ort re          import numpy as np         import tensorflow as tf     except ImportError:         logger.erro...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_checkpoint_path`

Occurrences: 7

Context: ...o()   def load_tf_weights_in_tapas(model, config, tf_checkpoint_path):     """     Load tf checkpoints in a PyTorch mo...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `tf_path`

Occurrences: 4

Context: ...lation instructions."         )         raise     tf_path = os.path.abspath(tf_checkpoint_path)     logger....

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 2

Context: ...checkpoint."""  import argparse import os  import torch  from transformers import (     TapasConfig,     ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...""  import argparse import os  import torch  from transformers import (     TapasConfig,     TapasForMaskedLM,  ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ation,     TapasModel,     TapasTokenizer, ) from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `use_answer_as_supervision`

Occurrences: 2

Context: ... config.num_aggregation_labels = 4         config.use_answer_as_supervision = True         # hparam_utils.py hparams         ...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

### `vocab_file`

Occurrences: 1

Context: ...torch_dump_path}")     tokenizer = TapasTokenizer(vocab_file=tf_checkpoint_path[:-10] + "vocab.txt", model_max...

[View in documentation](convert_tapas_original_tf_checkpoint_to_pytorch.py_docs.md)

