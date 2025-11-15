# Keywords: convert_fnet_original_flax_checkpoint_to_pytorch.py

**File**: `src/transformers/models/fnet/convert_fnet_original_flax_checkpoint_to_pytorch.py`
**Keywords extracted**: 46

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `FNetConfig`

Occurrences: 2

Context: ...port restore_checkpoint  from transformers import FNetConfig, FNetForPreTraining from transformers.utils impor...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ..."bias"]     )     new_state_dict["fnet.embeddings.LayerNorm.weight"] = torch.tensor(         pretrained_model...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `PreTrained`

Occurrences: 1

Context: ...model.load_state_dict(new_state_dict)      # Save PreTrained     print(f"Saving pretrained model to {save_path...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...h, fnet_config_file, save_path):     # Initialise PyTorch model     config = FNetConfig.from_json_file(fnet...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...=None, type=str, required=True, help="Path to the TensorFlow checkpoint path."     )     parser.add_argument( ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--flax_checkpoint_path", default=None, ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...e License. """Convert FNet checkpoint."""  import argparse  import torch from flax.training.checkpoints impo...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_dict`

Occurrences: 2

Context: ...etraining_model = FNetForPreTraining(config)      checkpoint_dict = restore_checkpoint(flax_checkpoint_path, None) ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     fnet_pretraining_model = FNetForP...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `convert_flax_checkpoint_to_pytorch`

Occurrences: 2

Context: ...port logging   logging.set_verbosity_info()   def convert_flax_checkpoint_to_pytorch(flax_checkpoint_path, fnet_config_file, save_path...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `feed_forward_`

Occurrences: 4

Context: ...             pretrained_model_params["encoder"][f"feed_forward_{layer}"]["intermediate"]["kernel"]         ).T   ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax.training.checkpoints`

Occurrences: 1

Context: ...heckpoint."""  import argparse  import torch from flax.training.checkpoints import restore_checkpoint  from transformers impo...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `flax_checkpoint_path`

Occurrences: 4

Context: ...y_info()   def convert_flax_checkpoint_to_pytorch(flax_checkpoint_path, fnet_config_file, save_path):     # Initialise P...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `fnet_config_file`

Occurrences: 4

Context: ..._flax_checkpoint_to_pytorch(flax_checkpoint_path, fnet_config_file, save_path):     # Initialise PyTorch model     c...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `fnet_pretraining_model`

Occurrences: 4

Context: ... PyTorch model from configuration: {config}")     fnet_pretraining_model = FNetForPreTraining(config)      checkpoint_dict...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ... Initialise PyTorch model     config = FNetConfig.from_json_file(fnet_config_file)     print(f"Building PyTorch mo...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `hidden_mapping_in`

Occurrences: 2

Context: ...  pretrained_model_params["encoder"]["embedder"]["hidden_mapping_in"]["kernel"]     ).T     new_state_dict["fnet.embe...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...  pretrained_model_params["encoder"]["embedder"]["layer_norm"]["scale"]     )     new_state_dict["fnet.embeddi...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...     # Load State Dict     fnet_pretraining_model.load_state_dict(new_state_dict)      # Save PreTrained     print(...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...FNetForPreTraining from transformers.utils import logging   logging.set_verbosity_info()   def convert_flax...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `mixing_layer_norm`

Occurrences: 2

Context: ...ined_model_params["encoder"][f"encoder_{layer}"]["mixing_layer_norm"]["scale"]         )         new_state_dict[f"fne...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 28

Context: ... = state_dict["fnet.embeddings.position_ids"]     new_state_dict = {"fnet.embeddings.position_ids": position_ids} ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...   # Encoder Layers     for layer in range(config.num_hidden_layers):         new_state_dict[f"fnet.encoder.layer.{la...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `output_bias`

Occurrences: 3

Context: ...   pretrained_model_params["predictions_output"]["output_bias"]     )     new_state_dict["cls.predictions.bias"...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `output_kernel`

Occurrences: 1

Context: ...       pretrained_model_params["classification"]["output_kernel"]     )     new_state_dict["cls.seq_relationship....

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `output_layer_norm`

Occurrences: 2

Context: ...ined_model_params["encoder"][f"encoder_{layer}"]["output_layer_norm"]["scale"]         )         new_state_dict[f"fne...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...lp="Path to the output model.")     args = parser.parse_args()     convert_flax_checkpoint_to_pytorch(args.fla...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...dding"]     )     new_state_dict["fnet.embeddings.position_embeddings.weight"] = torch.tensor(         pretrained_model...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...e_dict = fnet_pretraining_model.state_dict()      position_ids = state_dict["fnet.embeddings.position_ids"]     ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `predictions_dense`

Occurrences: 2

Context: ... = torch.tensor(         pretrained_model_params["predictions_dense"]["kernel"]     ).T     new_state_dict["cls.predi...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `predictions_layer_norm`

Occurrences: 2

Context: ... = torch.tensor(         pretrained_model_params["predictions_layer_norm"]["scale"]     )     new_state_dict["cls.predicti...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `predictions_output`

Occurrences: 2

Context: ... = torch.tensor(         pretrained_model_params["predictions_output"]["output_bias"]     )     new_state_dict["cls.pr...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `pretrained_model_params`

Occurrences: 27

Context: ...estore_checkpoint(flax_checkpoint_path, None)     pretrained_model_params = checkpoint_dict["target"]      # Embeddings    ...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `restore_checkpoint`

Occurrences: 2

Context: ...mport torch from flax.training.checkpoints import restore_checkpoint  from transformers import FNetConfig, FNetForPreT...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `save_path`

Occurrences: 5

Context: ...o_pytorch(flax_checkpoint_path, fnet_config_file, save_path):     # Initialise PyTorch model     config = FNe...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...model to {save_path}")     fnet_pretraining_model.save_pretrained(save_path)   if __name__ == "__main__":     parse...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `seq_relationship`

Occurrences: 2

Context: ...# Seq Relationship Layers     new_state_dict["cls.seq_relationship.weight"] = torch.tensor(         pretrained_model...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()   def convert_flax_checkpoint_to_pytorch(flax_c...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...target"]      # Embeddings     # Position IDs     state_dict = fnet_pretraining_model.state_dict()      positi...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `token_type_embeddings`

Occurrences: 1

Context: ...ng"][0]     )     new_state_dict["fnet.embeddings.token_type_embeddings.weight"] = torch.tensor(         pretrained_model...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 27

Context: ...vert FNet checkpoint."""  import argparse  import torch from flax.training.checkpoints import restore_che...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ining.checkpoints import restore_checkpoint  from transformers import FNetConfig, FNetForPreTraining from transf...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ormers import FNetConfig, FNetForPreTraining from transformers.utils import logging   logging.set_verbosity_info()   d...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 1

Context: ...edding Layers     new_state_dict["fnet.embeddings.word_embeddings.weight"] = torch.tensor(         pretrained_model...

[View in documentation](convert_fnet_original_flax_checkpoint_to_pytorch.py_docs.md)

