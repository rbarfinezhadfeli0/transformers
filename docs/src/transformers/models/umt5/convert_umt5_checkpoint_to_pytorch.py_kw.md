# Keywords: convert_umt5_checkpoint_to_pytorch.py

**File**: `src/transformers/models/umt5/convert_umt5_checkpoint_to_pytorch.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(description="Converts a native T5X checkpoint int...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `DenseReluDense`

Occurrences: 8

Context: ...p_wi:             new[f"encoder.block.{i}.layer.1.DenseReluDense.wi_0.weight"] = wi[0].T             new[f"encoder...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `EncDecAttention`

Occurrences: 4

Context: ..._norm             new[f"decoder.block.{i}.layer.1.EncDecAttention.k.weight"] = k.T             new[f"decoder.block....

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Google LLC and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `MT5Config`

Occurrences: 2

Context: ... t5x import checkpoints  from transformers import MT5Config, UMT5EncoderModel, UMT5ForConditionalGeneration f...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...Split MLP:", split_mlp_wi)      new = collections.OrderedDict()      # Shared embeddings.     new["shared.weigh...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 9

Context: ... under the License. """ Convert T5X checkpoint to PyTorch  Steps: - Install gsutil according to https://clo...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `SelfAttention`

Occurrences: 12

Context: ...ayer_norm         new[f"encoder.block.{i}.layer.0.SelfAttention.k.weight"] = k.T         new[f"encoder.block.{i}....

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...heckpoint.")     # Required parameters     parser.add_argument(         "--t5x_checkpoint_path", default=None, t...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...mp_path=$HOME/t5_1_1_small_pt     ``` """  import argparse import collections  import numpy as np import tor...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `checkpoints`

Occurrences: 6

Context: ...oogle-research/t5x/blob/main/docs/models.md#t5-11-checkpoints Example:     `gsutil -m cp -r gs://t5-data/pretra...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 3

Context: ..._1_1_small_pt     ``` """  import argparse import collections  import numpy as np import torch from flax import...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `config_file`

Occurrences: 5

Context: ...rch.py --t5x_checkpoint_path=$HOME/t5_1_1_small --config_file=config.json\       --pytorch_dump_path=$HOME/t5_1...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `configuration`

Occurrences: 1

Context: ...fig_file)     print(f"Building PyTorch model from configuration: {config}")     # Non-v1.1 checkpoints could also...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `convert_t5x_checkpoint_to_pytorch`

Occurrences: 3

Context: ...b/main/config.json - Convert:     ```     python3 convert_t5x_checkpoint_to_pytorch.py --t5x_checkpoint_path=$HOME/t5_1_1_small --con...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `convert_t5x_to_pytorch`

Occurrences: 2

Context: ...prefix}/{prefix}/{layer_name}/scale"][:, i]   def convert_t5x_to_pytorch(     variables: dict, *, num_layers: int, is_enco...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `converted_params`

Occurrences: 2

Context: .../kernel"].T      return new   def make_state_dict(converted_params, is_encoder_only: bool):     """Prepares a state ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `decoder_norm`

Occurrences: 1

Context: ..."decoder.final_layer_norm.weight"] = old["decoder/decoder_norm/scale"]          # LM Head (only in v1.1 checkpoi...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...s()])      # Add what is missing.     if "encoder.embed_tokens.weight" not in state_dict:         state_dict["en...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `encoder_decoder_attention`

Occurrences: 1

Context: ..., q, v = t5x_attention_lookup(old, i, "decoder", "encoder_decoder_attention")             new[f"decoder.block.{i}.layer.1.lay...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `encoder_norm`

Occurrences: 1

Context: ..."encoder.final_layer_norm.weight"] = old["encoder/encoder_norm/scale"]      if not scalable_attention:         n...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...d, i, "encoder"             ).T      new["encoder.final_layer_norm.weight"] = old["encoder/encoder_norm/scale"]     ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `flatten_dict`

Occurrences: 1

Context: ... Transformers-PyTorch."""     old = traverse_util.flatten_dict(variables["target"])     old = {"/".join(k): v fo...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `flax`

Occurrences: 1

Context: ...collections  import numpy as np import torch from flax import traverse_util from t5x import checkpoints ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...# Initialise PyTorch model     config = MT5Config.from_json_file(config_file)     print(f"Building PyTorch model f...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...  state_dict = collections.OrderedDict([(k, torch.from_numpy(v.copy())) for (k, v) in converted_params.items()...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...Verify that we can load the checkpoint.     model.from_pretrained(pytorch_dump_path)     print("Done")   if __name_...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `gsutil_install`

Occurrences: 1

Context: ...ccording to https://cloud.google.com/storage/docs/gsutil_install - Get a T5X checkpoint at https://github.com/goog...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `is_encoder_only`

Occurrences: 13

Context: ...pytorch(     variables: dict, *, num_layers: int, is_encoder_only: bool, scalable_attention: bool = False ):     ""...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `k_tmp`

Occurrences: 5

Context: ...s of (self-)attention. Does not transpose."""     k_tmp = np.ascontiguousarray(params[f"{prefix}/{prefix}...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `layer_name`

Occurrences: 7

Context: ... :]   def t5x_attention_lookup(params, i, prefix, layer_name="attention"):     """Returns the KOQV parameters ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 15

Context: ...     # Block i, layer 0 (Self Attention).         layer_norm = t5x_layer_norm_lookup(old, i, "encoder", "pre_a...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...der/logits_dense/kernel" in old:             new["lm_head.weight"] = old["decoder/logits_dense/kernel"].T  ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ..._state_dict(converted, is_encoder_only)     model.load_state_dict(state_dict, strict=True)   def convert_t5x_checkp...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `load_t5x_weights_in_t5`

Occurrences: 2

Context: ...ict["shared.weight"]      return state_dict   def load_t5x_weights_in_t5(model, config, t5x_checkpoint_path, is_encoder_on...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ditionalGeneration from transformers.utils import logging   logging.set_verbosity_info()   def t5x_relpos_b...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `logits_dense`

Occurrences: 2

Context: ... embeddings are used instead)         if "decoder/logits_dense/kernel" in old:             new["lm_head.weight"]...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `make_state_dict`

Occurrences: 2

Context: ...der/logits_dense/kernel"].T      return new   def make_state_dict(converted_params, is_encoder_only: bool):     """...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...f convert_t5x_to_pytorch(     variables: dict, *, num_layers: int, is_encoder_only: bool, scalable_attention: ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...` """  import argparse import collections  import numpy as np import torch from flax import traverse_util...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `o_tmp`

Occurrences: 5

Context: ...mp.shape[0], k_tmp.shape[1] * k_tmp.shape[2])     o_tmp = np.ascontiguousarray(params[f"{prefix}/{prefix}...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...",         default=False,     )     args = parser.parse_args()     convert_t5x_checkpoint_to_pytorch(         ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pre_attention_layer_norm`

Occurrences: 1

Context: ..._norm = t5x_layer_norm_lookup(old, i, "encoder", "pre_attention_layer_norm")         k, o, q, v = t5x_attention_lookup(old, ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pre_cross_attention_layer_norm`

Occurrences: 1

Context: ..._norm = t5x_layer_norm_lookup(old, i, "decoder", "pre_cross_attention_layer_norm")             k, o, q, v = t5x_attention_lookup(o...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pre_mlp_layer_norm`

Occurrences: 2

Context: ..._norm = t5x_layer_norm_lookup(old, i, "encoder", "pre_mlp_layer_norm")         wi, wo = t5x_mlp_lookup(old, i, "encode...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pre_self_attention_layer_norm`

Occurrences: 1

Context: ..._norm = t5x_layer_norm_lookup(old, i, "decoder", "pre_self_attention_layer_norm")             k, o, q, v = t5x_attention_lookup(o...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pretrained_models`

Occurrences: 1

Context: ...points Example:     `gsutil -m cp -r gs://t5-data/pretrained_models/t5x/t5_1_1_small $HOME/` - Create or download a c...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_path`

Occurrences: 7

Context: ...E/t5_1_1_small --config_file=config.json\       --pytorch_dump_path=$HOME/t5_1_1_small_pt     ``` """  import argpars...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `q_tmp`

Occurrences: 5

Context: ...mp.shape[0] * o_tmp.shape[1], o_tmp.shape[2])     q_tmp = np.ascontiguousarray(params[f"{prefix}/{prefix}...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `rel_embedding`

Occurrences: 3

Context: ...    return params[f"{prefix}/{prefix}/relpos_bias/rel_embedding"][:, i, :]   def t5x_attention_lookup(params, i, ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `relative_attention_bias`

Occurrences: 4

Context: ...    new[f"encoder.block.{i}.layer.0.SelfAttention.relative_attention_bias.weight"] = t5x_relpos_bias_lookup(               ...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `relpos_bias`

Occurrences: 1

Context: ...anspose."""     return params[f"{prefix}/{prefix}/relpos_bias/rel_embedding"][:, i, :]   def t5x_attention_look...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... PyTorch model to {pytorch_dump_path}")     model.save_pretrained(pytorch_dump_path)      # Verify that we can load...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `scalable_attention`

Occurrences: 11

Context: ... dict, *, num_layers: int, is_encoder_only: bool, scalable_attention: bool = False ):     """Converts the parameters f...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ..., q, v = t5x_attention_lookup(old, i, "decoder", "self_attention")             new[f"decoder.block.{i}.layer.0.lay...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info()   def t5x_relpos_bias_lookup(params, i, prefix)...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `split_mlp_wi`

Occurrences: 8

Context: ..., o, q, v   def t5x_mlp_lookup(params, i, prefix, split_mlp_wi=False):     """Returns the MLP parameters of a la...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 13

Context: ..."     # Make a state dict with torch tensors.     state_dict = collections.OrderedDict([(k, torch.from_numpy(v...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...dd_argument(         "--is_encoder_only", action="store_true", help="Check if the model is encoder-decoder mod...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `t5x_attention_lookup`

Occurrences: 4

Context: ...refix}/relpos_bias/rel_embedding"][:, i, :]   def t5x_attention_lookup(params, i, prefix, layer_name="attention"):     "...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `t5x_layer_norm_lookup`

Occurrences: 6

Context: .../mlp/wo/kernel"][:, i, :]     return wi, wo   def t5x_layer_norm_lookup(params, i, prefix, layer_name):     """Returns th...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `t5x_mlp_lookup`

Occurrences: 3

Context: ...[1] * v_tmp.shape[2])     return k, o, q, v   def t5x_mlp_lookup(params, i, prefix, split_mlp_wi=False):     """Re...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `t5x_relpos_bias_lookup`

Occurrences: 5

Context: ...port logging   logging.set_verbosity_info()   def t5x_relpos_bias_lookup(params, i, prefix):     """Returns the Relative P...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `token_embedder`

Occurrences: 1

Context: ...hared embeddings.     new["shared.weight"] = old["token_embedder/embedding"]      # Encoder.     for i in range(nu...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...rse import collections  import numpy as np import torch from flax import traverse_util from t5x import ch...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...t traverse_util from t5x import checkpoints  from transformers import MT5Config, UMT5EncoderModel, UMT5ForCondit...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...T5EncoderModel, UMT5ForConditionalGeneration from transformers.utils import logging   logging.set_verbosity_info()   d...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `traverse_util`

Occurrences: 2

Context: ... import numpy as np import torch from flax import traverse_util from t5x import checkpoints  from transformers im...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

### `v_tmp`

Occurrences: 5

Context: ...mp.shape[0], q_tmp.shape[1] * q_tmp.shape[2])     v_tmp = np.ascontiguousarray(params[f"{prefix}/{prefix}...

[View in documentation](convert_umt5_checkpoint_to_pytorch.py_docs.md)

